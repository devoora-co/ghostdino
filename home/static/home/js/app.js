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
    active: "info",
    keys: ["info", "settings", "speaking"],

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

  // [data-parallax] scrolls with the page; [data-parallax-rel] drifts relative to
  // the nearest [data-parallax-scope] midpoint.
  const pageEls = Array.from(document.querySelectorAll("[data-parallax]"));
  const relEls = Array.from(document.querySelectorAll("[data-parallax-rel]"));

  if (!pageEls.length && !relEls.length) return;

  let ticking = false;

  const updateParallax = () => {
    ticking = false;
    if (reduceMotion.matches) return;

    const vh = window.innerHeight;
    const scrollY = window.scrollY;

    pageEls.forEach((el) => {
      const scope = el.closest("[data-parallax-scope]") || document.body;
      const rect = scope.getBoundingClientRect();
      if (rect.bottom < -160 || rect.top > vh + 160) return;
      const speed = parseFloat(el.dataset.parallax) || 0;
      el.style.transform = `translate3d(0, ${(scrollY * speed).toFixed(2)}px, 0)`;
    });

    relEls.forEach((el) => {
      const scope = el.closest("[data-parallax-scope]") || el.parentElement;
      const rect = scope.getBoundingClientRect();
      if (rect.bottom < -160 || rect.top > vh + 160) return;
      const speed = parseFloat(el.dataset.parallaxRel) || 0;
      const distance = rect.top + rect.height / 2 - vh / 2;
      el.style.transform = `translate3d(0, ${(-distance * speed).toFixed(2)}px, 0)`;
    });
  };

  const requestParallax = () => {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(updateParallax);
  };

  window.addEventListener("scroll", requestParallax, { passive: true });
  window.addEventListener("resize", requestParallax);
  updateParallax();

  reduceMotion.addEventListener("change", (event) => {
    if (event.matches) {
      pageEls.concat(relEls).forEach((el) => {
        el.style.transform = "";
      });
    } else {
      requestParallax();
    }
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

// Dino's face: pupils track the pointer, and hovering opens the smile with a quick blink.
(() => {
  const dino = document.querySelector("[data-dino]");
  if (!dino) return;

  const pupils = Array.from(dino.querySelectorAll("[data-dino-pupil]"));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let frame = 0;
  let pointer = null;

  const look = () => {
    frame = 0;
    if (!pointer || reduceMotion.matches) return;
    pupils.forEach((pupil) => {
      const eye = pupil.closest("[data-dino-eye]") || pupil;
      const rect = eye.getBoundingClientRect();
      const dx = pointer.x - (rect.left + rect.width / 2);
      const dy = pointer.y - (rect.top + rect.height / 2);
      const dist = Math.hypot(dx, dy) || 1;
      const reach = Math.min(1, dist / 140);
      const maxX = parseFloat(pupil.dataset.maxX) || 0;
      const maxY = parseFloat(pupil.dataset.maxY) || 0;
      // SVG user units, so the offset scales with the artwork.
      pupil.setAttribute(
        "transform",
        `translate(${((dx / dist) * maxX * reach).toFixed(2)} ${((dy / dist) * maxY * reach).toFixed(2)})`
      );
    });
  };

  const rest = () => {
    pointer = null;
    pupils.forEach((pupil) => pupil.removeAttribute("transform"));
  };

  window.addEventListener(
    "pointermove",
    (event) => {
      pointer = { x: event.clientX, y: event.clientY };
      if (!frame) frame = window.requestAnimationFrame(look);
    },
    { passive: true }
  );
  document.documentElement.addEventListener("pointerleave", rest);
  window.addEventListener("blur", rest);

  const blink = () => {
    dino.classList.add("is-blinking");
    window.setTimeout(() => dino.classList.remove("is-blinking"), 130);
  };
  dino.addEventListener("pointerenter", () => {
    dino.classList.add("is-smiling");
    blink();
  });
  dino.addEventListener("pointerleave", () => dino.classList.remove("is-smiling"));

  reduceMotion.addEventListener("change", (event) => {
    if (!event.matches) return;
    dino.classList.remove("is-blinking", "is-smiling");
    rest();
  });
})();
