/* Nookwise — interactions & motion */
(() => {
  const root = document.documentElement;
  root.classList.remove("no-js");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* theme */
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };
  const saved = store.get("nw-theme");
  if (saved) root.dataset.theme = saved;
  document.querySelectorAll("[data-theme-toggle]").forEach((b) =>
    b.addEventListener("click", () => {
      const dark = root.dataset.theme
        ? root.dataset.theme === "dark"
        : matchMedia("(prefers-color-scheme: dark)").matches;
      const next = dark ? "light" : "dark";
      const apply = () => { root.dataset.theme = next; store.set("nw-theme", next); };
      document.startViewTransition && !reduce ? document.startViewTransition(apply) : apply();
    })
  );

  /* mobile menu */
  const menuBtn = document.querySelector(".menu-btn");
  const links = document.querySelector(".nav-links");
  menuBtn?.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", open);
  });

  /* header + progress */
  const header = document.querySelector(".site-header");
  const bar = document.querySelector(".progress");
  let lastY = 0;
  const onScroll = () => {
    const y = scrollY;
    header?.classList.toggle("scrolled", y > 8);
    header?.classList.toggle("hide", y > 320 && y > lastY && !links?.classList.contains("open"));
    lastY = y;
    if (bar) {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = `scaleX(${h > 0 ? y / h : 0})`;
    }
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* split headline words */
  document.querySelectorAll("[data-split]").forEach((el) => {
    let i = 0;
    const walk = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) return frag.append(" ");
            const w = document.createElement("span");
            w.className = "w";
            const s = document.createElement("span");
            s.textContent = part;
            s.style.animationDelay = `${120 + i++ * 70}ms`;
            w.append(s);
            frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(el);
    el.classList.add("split");
  });

  /* reveal + counters */
  const count = (el) => {
    const end = parseFloat(el.dataset.count);
    const pre = el.dataset.prefix || "", suf = el.dataset.suffix || "";
    if (reduce) return (el.textContent = pre + end + suf);
    const t0 = performance.now(), dur = 1600;
    const tick = (t) => {
      const p = Math.min((t - t0) / dur, 1);
      el.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 4))) + suf;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  const io = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        e.target.classList.add("in");
        e.target.querySelectorAll("[data-count]").forEach(count);
        if (e.target.matches("[data-count]")) count(e.target);
        io.unobserve(e.target);
      }),
    { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
  );
  document.querySelectorAll(".reveal, [data-count]").forEach((el) => io.observe(el));

  /* pointer effects (fine pointers only) */
  if (!reduce && matchMedia("(hover: hover) and (pointer: fine)").matches) {
    const glow = document.querySelector(".cursor-glow");
    addEventListener("pointermove", (e) => {
      if (glow) glow.style.transform = `translate3d(${e.clientX - 210}px, ${e.clientY - 210}px, 0)`;
    }, { passive: true });

    document.querySelectorAll("[data-tilt]").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        el.style.transform = `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) translateY(-4px)`;
      });
      el.addEventListener("pointerleave", () => (el.style.transform = ""));
    });

    document.querySelectorAll("[data-magnetic]").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect();
        el.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * 0.25}px, ${(e.clientY - r.top - r.height / 2) * 0.35}px)`;
      });
      el.addEventListener("pointerleave", () => (el.style.transform = ""));
    });
  }

  /* table of contents highlighting */
  const tocLinks = [...document.querySelectorAll(".toc a")];
  if (tocLinks.length) {
    const map = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
    const tio = new IntersectionObserver(
      (entries) =>
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          tocLinks.forEach((a) => a.classList.remove("active"));
          map.get(e.target.id)?.classList.add("active");
        }),
      { rootMargin: "-20% 0px -70% 0px" }
    );
    map.forEach((_, id) => { const h = document.getElementById(id); h && tio.observe(h); });
  }

  /* forms: no backend yet — wire to your email provider */
  document.querySelectorAll("form[data-demo]").forEach((f) =>
    f.addEventListener("submit", (e) => {
      if (f.getAttribute("action")) return; // real endpoint configured
      e.preventDefault();
      const msg = f.querySelector(".form-msg") || f.nextElementSibling;
      if (msg) msg.textContent = f.dataset.demo;
      f.reset();
    })
  );

  /* copy link */
  document.querySelectorAll("[data-copy]").forEach((b) =>
    b.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(location.href); b.textContent = "Link copied ✓"; }
      catch { b.textContent = location.href; }
    })
  );

  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
