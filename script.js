// 慶應オムニキンサークル — サイトの挙動（依存なし）
(() => {
  "use strict";

  const header = document.getElementById("siteHeader");
  const nav = document.getElementById("siteNav");
  const toggle = document.getElementById("navToggle");

  // --- スクロールしたらヘッダーに影をつける ---
  const onScroll = () => header.classList.toggle("is-stuck", window.scrollY > 8);
  onScroll();
  addEventListener("scroll", onScroll, { passive: true });

  // --- モバイルメニュー ---
  const setNav = (open) => {
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "メニューを閉じる" : "メニューを開く");
  };

  toggle.addEventListener("click", () => {
    setNav(toggle.getAttribute("aria-expanded") !== "true");
  });

  // リンクを踏んだら閉じる
  nav.addEventListener("click", (e) => {
    if (e.target.closest("a")) setNav(false);
  });

  addEventListener("keydown", (e) => {
    if (e.key === "Escape") setNav(false);
  });

  // 幅が戻ったら開きっぱなしを解除する
  const wide = matchMedia("(min-width: 861px)");
  wide.addEventListener("change", (e) => { if (e.matches) setNav(false); });

  // --- スクロールで要素をふわっと出す ---
  const targets = document.querySelectorAll(
    ".hero-inner > *, .h2, .section-lead, .card, .point, .fact, .faq details, .note," +
    " .creed-inner > *, .join-inner > *"
  );

  if (!matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
    targets.forEach((el, i) => {
      el.classList.add("reveal");
      el.style.transitionDelay = `${(i % 4) * 70}ms`;
    });

    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        io.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });

    targets.forEach((el) => io.observe(el));
  }
})();
