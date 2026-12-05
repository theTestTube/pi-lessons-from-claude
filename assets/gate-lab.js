/* gate-lab.js — laboratorio de patrones para un gate de tool_call.
   Uso: <div class="lab" id="gate-lab"
             data-patterns="una regex por línea"
             data-commands="un comando de ejemplo por línea"></div>
   Muestra qué haría el gate del alumno con cada comando: preguntar (TUI),
   bloquear sin UI (-p) o dejar pasar. Sin dependencias, sin red. */
(function () {
  "use strict";

  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    if (attrs) {
      for (var k in attrs) {
        if (k === "class") node.className = attrs[k];
        else if (k === "text") node.textContent = attrs[k];
        else node.setAttribute(k, attrs[k]);
      }
    }
    (children || []).forEach(function (c) { node.appendChild(c); });
    return node;
  }

  function parsePatterns(text) {
    return text
      .split("\n")
      .map(function (line) { return line.trim(); })
      .filter(function (line) { return line && line.charAt(0) !== "#"; })
      .map(function (line) {
        try {
          return { source: line, re: new RegExp(line, "i"), error: null };
        } catch (e) {
          return { source: line, re: null, error: e.message };
        }
      });
  }

  function init() {
    var root = document.getElementById("gate-lab");
    if (!root) return;

    var patterns = parsePatterns(root.getAttribute("data-patterns") || "");
    var presets = (root.getAttribute("data-commands") || "")
      .split("\n")
      .map(function (s) { return s.trim(); })
      .filter(Boolean);

    var patternBox = el("textarea", { rows: "5", spellcheck: "false" });
    patternBox.value = patterns.map(function (p) { return p.source; }).join("\n");

    var commandBox = el("input", { type: "text", spellcheck: "false" });
    commandBox.value = presets[0] || "";

    var chips = el("div", { class: "chips" });
    presets.forEach(function (cmd) {
      var b = el("button", { type: "button", text: cmd });
      b.addEventListener("click", function () {
        commandBox.value = cmd;
        update();
      });
      chips.appendChild(b);
    });

    var verdict = el("div", { class: "verdict" });

    function update() {
      var command = commandBox.value;
      var list = parsePatterns(patternBox.value);

      while (verdict.firstChild) verdict.removeChild(verdict.firstChild);
      verdict.className = "verdict";

      var broken = list.filter(function (p) { return p.error; });
      if (broken.length) {
        verdict.classList.add("err");
        verdict.appendChild(el("b", { text: "Regex inválida · " }));
        verdict.appendChild(document.createTextNode(broken[0].source + " — " + broken[0].error));
        return;
      }
      if (!command.trim()) {
        verdict.appendChild(el("span", { class: "muted", text: "Escribe un comando para probar." }));
        return;
      }

      var hit = null;
      for (var i = 0; i < list.length && !hit; i++) {
        if (list[i].re.test(command)) hit = list[i];
      }

      if (hit) {
        verdict.classList.add("ask");
        verdict.appendChild(el("b", { text: "Coincide · " }));
        verdict.appendChild(document.createTextNode("«" + hit.source + "»"));
        verdict.appendChild(el("div", {
          class: "muted",
          text: "Con humano delante: pregunta y puede denegar. Sin UI (-p, --mode json): bloquea."
        }));
      } else {
        verdict.classList.add("pass");
        verdict.appendChild(el("b", { text: "Pasa · " }));
        verdict.appendChild(document.createTextNode("ningún patrón coincide: el gate calla y la herramienta se ejecuta."));
      }
    }

    patternBox.addEventListener("input", update);
    commandBox.addEventListener("input", update);

    var body = el("div", { class: "lab-body" }, [
      el("label", { text: "Tus patrones (uno por línea, sin barras)" }),
      patternBox,
      el("label", { text: "Comando bash" }),
      commandBox,
      chips,
      verdict
    ]);

    root.appendChild(el("div", { class: "lab-title", text: "Laboratorio de patrones" }));
    root.appendChild(body);
    update();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
