"use strict";
const menu = document.querySelector(".menu");
const drawer = document.querySelector("#drawer");
menu.onclick = () => {
  drawer.showModal();
  menu.setAttribute("aria-expanded", "true");
};
drawer.querySelector(".close").onclick = () => drawer.close();
drawer.onclick = (e) => {
  if (e.clientX > drawer.getBoundingClientRect().right) drawer.close();
};
drawer.onclose = () => {
  menu.setAttribute("aria-expanded", "false");
  menu.focus({ preventScroll: true });
};
for (const link of drawer.querySelectorAll("a"))
  if (link.pathname === location.pathname)
    link.setAttribute("aria-current", "page");
const desktop = matchMedia("(min-width:981px)");
function footerLayout() {
  for (const group of document.querySelectorAll("footer details"))
    group.open = desktop.matches;
}
footerLayout();
desktop.addEventListener("change", footerLayout);
window.addEventListener("pageshow", () => {
  if (drawer.open) drawer.close();
});
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
function carousel(hero) {
  const slides = hero.querySelectorAll(".scene");
  const titles = [
    ["Side by Side.", "From Challenge to Success."],
    ["Beyond Advice.", "Into Action."],
    ["Your Partner in", "Progress and Performance."],
  ];
  const heading = hero.querySelector("h1");
  const [toggle, prev, next] = hero.querySelectorAll("button");
  let index = 0,
    timer,
    start;
  function play(on) {
    clearInterval(timer);
    timer = null;
    if (on)
      timer = setInterval(() => {
        if (!document.hidden && hero.getBoundingClientRect().bottom > 0)
          show(index + 1);
      }, 8500);
    toggle.textContent = on ? "Ⅱ" : "▶";
    toggle.setAttribute(
      "aria-label",
      on ? "Pause slideshow" : "Play slideshow",
    );
    heading.setAttribute("aria-live", on ? "off" : "polite");
  }
  function show(n) {
    slides[index].classList.remove("current");
    index = (n + slides.length) % slides.length;
    slides[index].classList.add("current");
    const [line, end] = titles[index];
    const span = document.createElement("span");
    span.append(line, document.createElement("br"), end);
    heading.replaceChildren(span);
    hero.querySelector(".count span").textContent = String(index + 1).padStart(
      2,
      "0",
    );
    hero.querySelector(".track i").style.transform =
      `translateX(${100 * index}%)`;
  }
  function step(direction) {
    play(false);
    show(index + direction);
  }
  toggle.onclick = () => play(!timer);
  prev.onclick = () => step(-1);
  next.onclick = () => step(1);
  hero.onkeydown = (e) => {
    if (e.key === "ArrowRight") step(1);
    if (e.key === "ArrowLeft") step(-1);
  };
  hero.ontouchstart = (e) => {
    start = e.touches[0];
  };
  hero.ontouchend = (e) => {
    if (!start) return;
    const end = e.changedTouches[0];
    const dx = start.clientX - end.clientX;
    if (Math.abs(dx) > Math.max(55, Math.abs(start.clientY - end.clientY)))
      step(Math.sign(dx));
    start = null;
  };
  reduced.addEventListener("change", () => play(!reduced.matches));
  play(!reduced.matches);
}
const hero = document.querySelector(".hero");
if (hero) carousel(hero);
if ("IntersectionObserver" in window) {
  const reveal = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      reveal.unobserve(entry.target);
      if (!reduced.matches)
        entry.target.animate(
          [
            { opacity: 0.55, translate: "0 14px" },
            { opacity: 1, translate: "0 0" },
          ],
          { duration: 520, easing: "cubic-bezier(.2,.7,.25,1)" },
        );
    }
  });
  document
    .querySelectorAll(
      "main h2,main .pad h1,.rows a,.team article,.area,.step,.scope li,.map,form label,footer",
    )
    .forEach((el) => reveal.observe(el));
}
