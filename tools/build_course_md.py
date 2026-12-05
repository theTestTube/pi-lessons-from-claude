#!/usr/bin/env python3
"""Genera course.md (texto plano para entrenamiento de agentes) a partir de
lessons/*.html y reference/*.html.

Uso:
    python3 tools/build_course_md.py            # escribe course.md en la raíz
    python3 tools/build_course_md.py --check    # falla si course.md está desactualizado

El HTML es la fuente canónica: si editas una lección, regenera course.md.
Sin dependencias externas: solo la librería estándar.
"""

from __future__ import annotations

import pathlib
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Nodos sin valor para entrenamiento: navegación, quizzes, laboratorio
# interactivo, checklist con casillas y el pie "pregunta a tu agente".
SKIP_CLASSES = {"lessons", "quiz-item", "lab", "check", "ask", "course-kicker", "notice"}
SKIP_TAGS = {"script", "style", "head", "nav", "footer", "input"}

LESSONS = [
    ("lessons/0001-generalidades.html", "Lección 1 — Generalidades"),
    ("lessons/0002-lo-que-pierdes.html", "Lección 2 — Lo que pierdes"),
    ("lessons/0003-lo-que-ganas.html", "Lección 3 — Lo que ganas"),
    ("lessons/0004-resumen.html", "Lección 4 — Resumen"),
    ("lessons/0005-tu-primer-gate.html", "Lección 5 — Tu primer gate"),
]

APPENDICES = [
    ("reference/pi-vs-claude-matrix.html", "Apéndice A — Matriz pi ↔ Claude Code"),
    ("reference/extensiones-cheatsheet.html", "Apéndice B — Extensiones de pi"),
]

CARD_CLASSES = {"card", "tip", "primary", "warn"}


def guess_lang(code: str) -> str:
    head = code.strip()
    if head.startswith(("import ", "const ", "export ", "pi.on(", "// ")):
        return "ts"
    if head.startswith(("mkdir", "pi ", "xdg-open", "git ", "$ ")):
        return "bash"
    return "text"


def render_table(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    norm = [r + [""] * (width - len(r)) for r in rows]
    head, body = norm[0], norm[1:]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join([" --- "] * width) + "|"]
    for r in body:
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in r) + " |")
    return "\n".join(out)


class Converter(HTMLParser):
    def __init__(self, demote: int = 1, drop_h1: bool = True) -> None:
        super().__init__(convert_charrefs=True)
        self.demote = demote
        self.drop_h1 = drop_h1
        self.blocks: list[tuple[str, str]] = []
        self.buf: list[str] = []
        self.skip_tag: str | None = None
        self.skip_depth = 0
        self.in_pre = False
        self.pre: list[str] = []
        self.lists: list[dict] = []
        self.quote = 0
        self.div_quotes: list[bool] = []
        self.table: list[list[str]] | None = None
        self.row: list[str] | None = None
        self.cell: list[str] | None = None
        self.link: str | None = None
        self.link_text: list[str] = []
        self.open_spans: list[bool] = []

    # -- helpers ---------------------------------------------------------
    def inline(self) -> str:
        text = "".join(self.buf)
        self.buf = []
        return " ".join(text.split())

    def flush(self, kind: str = "p") -> None:
        text = self.inline()
        if not text:
            return
        if self.quote and not text.startswith(("#", "```", "|")):
            text = "> " + text
        self.blocks.append((kind, text))

    def write(self, text: str) -> None:
        """Texto visible: va a la celda de tabla si estamos en una."""
        if self.cell is not None:
            self.cell.append(text)
        else:
            self.buf.append(text)

    # -- parser ----------------------------------------------------------
    def handle_starttag(self, tag, attrs):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth += 1
            return

        classes = set((dict(attrs).get("class") or "").split())
        if tag in SKIP_TAGS or classes & SKIP_CLASSES:
            if tag not in {"input", "br"}:
                self.skip_tag, self.skip_depth = tag, 1
            return

        if tag == "h1" and self.drop_h1:
            self.skip_tag, self.skip_depth = "h1", 1
            return
        if tag in {"h1", "h2", "h3", "h4"}:
            self.flush()
            level = min(int(tag[1]) + self.demote, 6)
            self.buf.append("#" * level + " ")
        elif tag == "p":
            self.flush()
        elif tag in {"ul", "ol"}:
            self.flush()
            self.lists.append({"tag": tag, "n": 0})
        elif tag == "li":
            self.flush()
            depth = max(len(self.lists) - 1, 0)
            if self.lists and self.lists[-1]["tag"] == "ol":
                self.lists[-1]["n"] += 1
                self.buf.append("  " * depth + f"{self.lists[-1]['n']}. ")
            else:
                self.buf.append("  " * depth + "- ")
        elif tag == "pre":
            self.flush()
            self.in_pre = True
            self.pre = []
        elif tag == "blockquote":
            self.flush()
            self.quote += 1
        elif tag == "div":
            self.flush()
            is_card = bool(classes & CARD_CLASSES)
            self.div_quotes.append(is_card)
            if is_card:
                self.quote += 1
        elif tag == "table":
            self.flush()
            self.table = []
        elif tag == "tr":
            self.row = []
        elif tag in {"td", "th"}:
            self.cell = []
        elif tag == "a":
            self.link = dict(attrs).get("href") or ""
            self.link_text = []
        elif tag in {"code", "strong", "b", "em", "i"} and not self.in_pre:
            self.write({"code": "`", "strong": "**", "b": "**", "em": "*", "i": "*"}[tag])
        elif tag == "span":
            is_tag = "tag" in classes
            self.open_spans.append(is_tag)
            if is_tag:
                self.write("`")

    def handle_endtag(self, tag):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth -= 1
                if self.skip_depth == 0:
                    self.skip_tag = None
            return

        if tag == "pre":
            self.in_pre = False
            code = "".join(self.pre).strip("\n")
            self.pre = []
            self.blocks.append(("pre", f"```{guess_lang(code)}\n{code}\n```"))
        elif tag in {"h1", "h2", "h3", "h4"}:
            self.flush("h")
        elif tag == "p":
            self.flush("p")
        elif tag == "li":
            self.flush("li")
        elif tag in {"ul", "ol"}:
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag == "blockquote":
            self.flush()
            self.quote = max(self.quote - 1, 0)
        elif tag == "div":
            self.flush()
            if self.div_quotes and self.div_quotes.pop():
                self.quote = max(self.quote - 1, 0)
        elif tag in {"td", "th"}:
            if self.row is not None and self.cell is not None:
                self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr":
            if self.table is not None and self.row is not None:
                self.table.append(self.row)
            self.row = None
        elif tag == "table":
            if self.table:
                self.blocks.append(("table", render_table(self.table)))
            self.table = None
        elif tag in {"code", "strong", "b", "em", "i"} and not self.in_pre:
            self.write({"code": "`", "strong": "**", "b": "**", "em": "*", "i": "*"}[tag])
        elif tag == "span":
            if self.open_spans and self.open_spans.pop():
                self.write("`")
        elif tag == "a" and self.link is not None:
            text = " ".join("".join(self.link_text).split())
            href = self.link
            self.link = None
            self.link_text = []
            if href.startswith(("#", "mailto")) or not text or href.endswith((".html", ".md")):
                self.write(text)
            else:
                self.write(f"[{text}]({href})")

    def handle_data(self, data):
        if self.skip_tag:
            return
        if self.in_pre:
            self.pre.append(data)
            return
        if self.link is not None:
            self.link_text.append(data)
            return
        self.write(data)

    # -- salida ----------------------------------------------------------
    def result(self) -> str:
        self.flush()
        out: list[str] = []
        prev = None
        for kind, text in self.blocks:
            if kind == "li" and prev == "li":
                out[-1] += "\n" + text
            else:
                out.append(text)
            prev = kind
        return "\n\n".join(out).strip() + "\n"


def convert(path: pathlib.Path, demote: int = 0) -> str:
    conv = Converter(demote=demote)
    conv.feed(path.read_text(encoding="utf-8"))
    return conv.result()


HEADER = """# Adopción de pi-agent — curso completo (texto para entrenamiento)

> **Aviso.** Material educativo público y sin garantía, contrastado con los docs de pi 1.8.0.
> El código de ejemplo se ejecuta con los permisos del usuario y no está auditado para producción.
> Este documento no contiene configuración, credenciales ni datos personales de nadie.
> Advertencias completas: `DISCLAIMER.md`. Documentación oficial: <https://github.com/earendil-works/pi/tree/main/docs>.
>
> Generado desde las lecciones HTML con `tools/build_course_md.py`. La versión canónica
> —con quizzes y ejercicios interactivos— son los HTML de `lessons/` y `reference/`.

## Índice

"""


def build() -> str:
    parts = [HEADER]
    for i, (_, title) in enumerate(LESSONS, start=1):
        parts.append(f"{i}. {title}\n")
    parts.append(f"{len(LESSONS) + 1}. Apéndice A — Matriz pi ↔ Claude Code\n")
    parts.append(f"{len(LESSONS) + 2}. Apéndice B — Extensiones de pi\n")
    parts.append(f"{len(LESSONS) + 3}. Apéndice C — Programa y alcance\n")

    for rel, title in LESSONS + APPENDICES:
        parts.append(f"\n---\n\n# {title}\n\n")
        parts.append(convert(ROOT / rel))

    parts.append("\n---\n\n# Apéndice C — Programa y alcance\n\n")
    syllabus = (ROOT / "SYLLABUS.md").read_text(encoding="utf-8")
    parts.append(syllabus.split("\n", 1)[1].strip() + "\n")
    return "".join(parts)


def main() -> int:
    target = ROOT / "course.md"
    content = build()
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != content:
            print("course.md desactualizado: ejecuta python3 tools/build_course_md.py")
            return 1
        print("course.md al día")
        return 0
    target.write_text(content, encoding="utf-8")
    print(f"course.md escrito: {len(content.splitlines())} líneas, ~{len(content.split())} palabras")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
