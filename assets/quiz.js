/* quiz.js — widget de práctica para el curso de adopción de pi.
   Cada .quiz-item lleva un <button data-correct="true"> con la respuesta
   correcta y atributos data-ok / data-no / data-hint opcionales. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", function () {
    var items = document.querySelectorAll(".quiz-item");
    for (var i = 0; i < items.length; i++) {
      (function (item) {
        var fb = item.querySelector(".fb");
        var btns = item.querySelectorAll("button[data-correct]");
        for (var j = 0; j < btns.length; j++) {
          (function (btn) {
            btn.addEventListener("click", function () {
              var correct = btn.getAttribute("data-correct") === "true";
              for (var k = 0; k < btns.length; k++) {
                btns[k].disabled = true;
                if (btns[k] === btn) {
                  btns[k].classList.add(correct ? "right" : "wrong");
                } else if (btns[k].getAttribute("data-correct") === "true") {
                  btns[k].classList.add("right");
                }
              }
              if (fb) {
                fb.textContent = correct
                  ? (item.getAttribute("data-ok") || "¡Correcto!")
                  : (item.getAttribute("data-no") || "No es exacto: revisa la lección.");
                fb.classList.add("show");
              }
            });
          })(btns[j]);
        }
      })(items[i]);
    }
  });
})();
