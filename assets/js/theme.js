(function () {
    "use strict";

    const root = document.documentElement;
    const toggle = document.querySelector(".theme-toggle");
    let savedTheme;

    try {
        savedTheme = localStorage.getItem("portfolio-theme");
    } catch (error) {
        savedTheme = null;
    }

    if (savedTheme === "light" || savedTheme === "dark") {
        root.dataset.theme = savedTheme;
    }

    if (!toggle) {
        return;
    }

    function updateButton() {
        const light = root.dataset.theme === "light";
        toggle.textContent = light ? "☾" : "☀";
        toggle.setAttribute("aria-pressed", String(light));
    }

    updateButton();
    toggle.addEventListener("click", function () {
        root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
        updateButton();
        try {
            localStorage.setItem("portfolio-theme", root.dataset.theme);
        } catch (error) {
            // The theme still works when storage is unavailable.
        }
    });
})();
