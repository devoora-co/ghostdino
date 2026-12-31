document.addEventListener("alpine:init", () => {
  Alpine.data("site", () => ({
    dark: document.documentElement.classList.contains("dark"),
    menuOpen: false,
    scrolled: false,

    init() {
      this.onScroll = () => {
        this.scrolled = window.scrollY > 16;
      };
      this.onScroll();
      window.addEventListener("scroll", this.onScroll, { passive: true });
      this.syncThemeColor();

      this.$watch("menuOpen", (open) => {
        document.documentElement.classList.toggle("overflow-hidden", open);
      });
    },

    destroy() {
      window.removeEventListener("scroll", this.onScroll);
      document.documentElement.classList.remove("overflow-hidden");
    },

    toggleTheme() {
      this.dark = !this.dark;
      const root = document.documentElement;
      root.classList.toggle("dark", this.dark);
      root.classList.add("theme-anim");
      window.setTimeout(() => root.classList.remove("theme-anim"), 420);

      try {
        localStorage.setItem("ghostdino-theme", this.dark ? "dark" : "light");
      } catch (error) {
        /* private mode: theme just won't persist */
      }
      this.syncThemeColor();
    },

    syncThemeColor() {
      const meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", this.dark ? "#0f0d20" : "#f4eedf");
    },
  }));

  Alpine.data("panelTabs", () => ({
    active: "speaking",
    keys: ["speaking"],

    select(key) {
      this.active = key;
    },

    onKey(event) {
      const current = this.keys.indexOf(this.active);
      let next = null;

      if (event.key === "ArrowDown" || event.key === "ArrowRight") {
        next = (current + 1) % this.keys.length;
      } else if (event.key === "ArrowUp" || event.key === "ArrowLeft") {
        next = (current - 1 + this.keys.length) % this.keys.length;
      } else if (event.key === "Home") {
        next = 0;
      } else if (event.key === "End") {
        next = this.keys.length - 1;
      }

      if (next === null) return;
      event.preventDefault();
      this.active = this.keys[next];
      this.$nextTick(() => {
        const tab = document.getElementById(`tab-${this.active}`);
        if (tab) tab.focus();
      });
    },
  }));
});

(() => {
  const promptError = document.getElementById("prompt-error");
  const promptStatus = document.getElementById("prompt-status");
  const dealingMessage = document.body.dataset.msgDealing || "";

  if (promptError) {
    const isPromptButton = (event) => event.target && event.target.id === "prompt-deal";
    const showPromptError = () => {
      promptError.hidden = false;
      if (promptStatus) promptStatus.textContent = "";
    };

    document.body.addEventListener("htmx:beforeRequest", (event) => {
      if (!isPromptButton(event)) return;
      promptError.hidden = true;
      if (promptStatus) promptStatus.textContent = dealingMessage;
    });

    ["htmx:responseError", "htmx:sendError", "htmx:timeout"].forEach((name) => {
      document.body.addEventListener(name, (event) => {
        if (isPromptButton(event)) showPromptError();
      });
    });

    document.body.addEventListener("htmx:afterRequest", (event) => {
      if (!isPromptButton(event)) return;
      if (event.detail.failed) {
        showPromptError();
      } else if (promptStatus) {
        promptStatus.textContent = "";
      }
      // hx-disabled-elt disables the button mid-request, which drops keyboard
      // focus. Put it back once htmx has re-enabled the button.
      const button = event.target;
      window.setTimeout(() => {
        if (document.activeElement === document.body) button.focus({ preventScroll: true });
      }, 0);
    });
  }

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  const revealEls = Array.from(document.querySelectorAll("[data-reveal]"));

  if (revealEls.length) {
    if (!("IntersectionObserver" in window) || reduceMotion.matches) {
      revealEls.forEach((el) => el.classList.add("is-visible"));
    } else {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          });
        },
        { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
      );
      revealEls.forEach((el) => io.observe(el));

      reduceMotion.addEventListener("change", (event) => {
        if (!event.matches) return;
        revealEls.forEach((el) => el.classList.add("is-visible"));
        io.disconnect();
      });
    }
  }

})();

// Breathing Dino: remembers the visitor's pause choice and follows reduced-motion.
(() => {
  const figure = document.querySelector("[data-breath]");
  if (!figure) return;
  const button = figure.querySelector("[data-breath-toggle]");
  if (!button) return;
  const label = button.querySelector("[data-breath-label]");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const KEY = "ghostdino-breath-paused";

  const setPaused = (paused) => {
    figure.classList.toggle("dino-breath-is-paused", paused);
    figure.classList.toggle("dino-breath-force", !paused);
    button.setAttribute("aria-pressed", String(paused));
    const text = paused ? button.dataset.playLabel : button.dataset.pauseLabel;
    if (label) label.textContent = text;
    button.setAttribute("aria-label", text);
    button.title = text;
  };

  let stored = null;
  try {
    stored = localStorage.getItem(KEY);
  } catch (error) {}

  setPaused(reduceMotion.matches || stored === "1");

  button.addEventListener("click", () => {
    const paused = !figure.classList.contains("dino-breath-is-paused");
    setPaused(paused);
    try {
      localStorage.setItem(KEY, paused ? "1" : "0");
    } catch (error) {}
  });

  reduceMotion.addEventListener("change", (event) => {
    if (!event.matches) return;
    setPaused(true);
    try {
      localStorage.setItem(KEY, "1");
    } catch (error) {}
  });
})();

// Password visibility toggle
(() => {
  document.querySelectorAll("[data-password-toggle]").forEach((button) => {
    const input = document.getElementById(button.dataset.passwordToggle);
    if (!input) return;

    button.hidden = false;

    button.addEventListener("click", () => {
      const show = input.type === "password";
      input.type = show ? "text" : "password";
      button.textContent = show ? button.dataset.hideLabel : button.dataset.showLabel;
      button.setAttribute("aria-label", show ? button.dataset.hideAria : button.dataset.showAria);
      button.setAttribute("aria-pressed", String(show));
      input.focus();
    });
  });
})();
