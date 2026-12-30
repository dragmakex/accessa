"use strict";
const menu = document.querySelector(".menu");
const drawer = document.querySelector("#drawer");
const header = document.querySelector("header");
function updateHeader() {
  header.classList.toggle("compact", scrollY > 96);
}
window.addEventListener("scroll", updateHeader, { passive: true });
updateHeader();
for (const group of drawer.querySelectorAll("details"))
  group.name = "navigation";
menu.onclick = () => {
  const services = drawer
    .querySelector('a[aria-current="page"][href^="/services/"]')
    ?.closest("details");
  if (services) services.open = true;
  drawer.showModal();
  drawer.scrollTop = 0;
  menu.setAttribute("aria-expanded", "true");
};
function dismiss() {
  if (reduced.matches) return drawer.close();
  drawer.classList.add("closing");
}
drawer.addEventListener("animationend", (e) => {
  if (e.animationName === "away") drawer.close();
});
drawer.oncancel = (e) => {
  e.preventDefault();
  dismiss();
};
drawer.querySelector(".close").onclick = dismiss;
drawer.onclick = (e) => {
  if (e.clientX > drawer.getBoundingClientRect().right) dismiss();
};
drawer.onclose = () => {
  drawer.classList.remove("closing");
  menu.setAttribute("aria-expanded", "false");
  menu.focus({ preventScroll: true });
  for (const group of drawer.querySelectorAll("details")) group.open = false;
};
const current = location.pathname;
for (const link of drawer.querySelectorAll("a"))
  if (new URL(link.href).pathname === current)
    link.setAttribute("aria-current", "page");
window.addEventListener("pageshow", () => {
  if (drawer.open) drawer.close();
});
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
// Animate the content, leaving native summary activation and focus intact.
const easing = [0.25, 1, 0.5, 1];
for (const group of document.querySelectorAll("details")) {
  const summary = group.querySelector("summary");
  const panel = document.createElement("div");
  panel.className = "disclosure";
  while (summary.nextSibling) panel.append(summary.nextSibling);
  group.append(panel);
  let active;
  function reset() {
    active?.stop();
    active = null;
    panel.style.removeProperty("height");
    panel.style.removeProperty("opacity");
    panel.classList.remove("moving-panel");
    panel.inert = false;
  }
  group.addEventListener("toggle", () => {
    if (!group.open) reset();
  });
  reduced.addEventListener("change", () => {
    if (active) {
      group.open = !panel.inert;
      reset();
    }
  });
  summary.addEventListener("click", (event) => {
    if (reduced.matches || !window.Motion || !panel.animate) return;
    event.preventDefault();
    const opening = !group.open || panel.inert;
    const h = group.open ? panel.getBoundingClientRect().height : 0;
    const opacity = group.open ? Number(getComputedStyle(panel).opacity) : 0;
    reset();
    group.open = true;
    const target = opening ? panel.getBoundingClientRect().height : 0;
    panel.inert = !opening;
    panel.classList.add("moving-panel");
    const animation = Motion.animate(
      panel,
      {
        height: [`${h}px`, `${target}px`],
        opacity: [opacity, opening ? 1 : 0],
      },
      { duration: opening ? 0.46 : 0.34, ease: easing },
    );
    active = animation;
    animation.then(() => {
      if (active !== animation) return;
      group.open = opening;
      reset();
    });
  });
}
function carousel(hero) {
  const slides = hero.querySelectorAll(".scene");
  const titles = [
    ["Side by Side.", "From Challenge to Success."],
    ["Beyond Advice.", "Into Action."],
    ["Your Partner in", "Progress and Performance."],
  ];
  const heading = hero.querySelector("h1");
  let index = 0,
    timer,
    start;
  function show(n) {
    slides[index].classList.remove("current");
    index = (n + slides.length) % slides.length;
    slides[index].classList.add("current");
    const [line, end] = titles[index];
    const span = document.createElement("span");
    span.append(line, document.createElement("br"), end);
    heading.replaceChildren(span);
  }
  function play(on) {
    clearInterval(timer);
    timer = null;
    if (on && !reduced.matches)
      timer = setInterval(() => {
        if (
          !document.hidden &&
          !drawer.open &&
          hero.getBoundingClientRect().bottom > 0
        )
          show(index + 1);
      }, 8500);
    heading.setAttribute("aria-live", on ? "off" : "polite");
  }
  function step(direction) {
    show(index + direction);
    play(!reduced.matches);
  }
  document.addEventListener("keydown", (e) => {
    if (
      drawer.open ||
      e.defaultPrevented ||
      hero.getBoundingClientRect().bottom <= 0
    )
      return;
    if (e.key === "ArrowRight") step(1);
    if (e.key === "ArrowLeft") step(-1);
  });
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
      "main h2:not(.step h2),.rail a,.team article,.area,.scope li:not(.highlights li, details li),.map,form label,footer",
    )
    .forEach((el) => reveal.observe(el));
}
const rail = document.querySelector(".rail");
if (rail) {
  let visible = false;
  let timer;
  function schedule() {
    clearTimeout(timer);
    if (
      !visible ||
      reduced.matches ||
      document.hidden ||
      drawer.open ||
      rail.matches(":focus-within,:active")
    )
      return;
    timer = setTimeout(rotate, 2200);
  }
  let frame;
  function stopSlide() {
    cancelAnimationFrame(frame);
    rail.style.removeProperty("scroll-snap-type");
  }
  function rotate() {
    if (drawer.open || rail.matches(":focus-within,:active")) return;
    const from = rail.scrollLeft;
    const to = nextPosition(1) ?? 0;
    const start = performance.now();
    const duration = to === 0 ? 780 : 580;
    // Native snapping would pull intermediate frames back to a card edge.
    rail.style.scrollSnapType = "none";
    function slide(now) {
      const progress = Math.min(1, Math.max(0, (now - start) / duration));
      const eased = (1 - Math.cos(Math.PI * progress)) / 2;
      rail.scrollLeft = from + (to - from) * eased;
      if (progress < 1) frame = requestAnimationFrame(slide);
      else {
        stopSlide();
        schedule();
      }
    }
    frame = requestAnimationFrame(slide);
  }
  for (const event of ["pointerdown", "focusin", "wheel", "keydown"])
    rail.addEventListener(event, stopSlide, { passive: true });
  reduced.addEventListener("change", stopSlide);
  new IntersectionObserver(
    ([entry]) => {
      visible = entry.intersectionRatio >= 0.4;
      schedule();
    },
    { threshold: 0.4 },
  ).observe(rail);
  for (const event of [
    "scroll",
    "focusin",
    "pointerup",
    "pointercancel",
    "pointermove",
  ])
    rail.addEventListener(event, schedule, { passive: true });
  rail.addEventListener("focusout", () => queueMicrotask(schedule));
  rail.addEventListener("pointerdown", () => clearTimeout(timer));
  document.addEventListener("visibilitychange", schedule);
  reduced.addEventListener("change", schedule);
  drawer.addEventListener("toggle", schedule);
  function nextPosition(direction) {
    const end = rail.scrollWidth - rail.clientWidth;
    const positions = [...rail.children].map((card) =>
      Math.min(end, card.offsetLeft),
    );
    return direction > 0
      ? positions.find((x) => x > rail.scrollLeft + 2)
      : positions.findLast((x) => x < rail.scrollLeft - 2);
  }
  function advance(direction) {
    const target = nextPosition(direction);
    if (target === undefined) return false;
    rail.scrollTo({
      left: target,
      behavior: reduced.matches ? "instant" : "smooth",
    });
    return true;
  }
  rail.onkeydown = (e) => {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    e.preventDefault();
    advance(e.key === "ArrowRight" ? 1 : -1);
  };
  let lastWheel = -Infinity;
  rail.addEventListener(
    "wheel",
    (e) => {
      if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY) || !e.deltaY)
        return;
      const now = performance.now();
      const inertia = now - lastWheel < 190;
      if (inertia || advance(Math.sign(e.deltaY))) {
        lastWheel = now;
        e.preventDefault();
      }
    },
    { passive: false },
  );
}
function enter(element, transform) {
  if (!element || reduced.matches || !window.Motion) return;
  Motion.animate(
    element,
    { opacity: [0, 1], transform: [transform, "none"] },
    { duration: 0.65, ease: easing },
  );
}
enter(document.querySelector("main"), "translateY(16px)");
window.addEventListener("pageshow", (event) => {
  if (event.persisted)
    enter(document.querySelector("main"), "translateY(16px)");
});
for (const trigger of document.querySelectorAll("button.profile")) {
  trigger.onclick = () => {
    const panel = trigger
      .closest("article")
      .querySelector("template")
      .content.querySelector("dialog")
      .cloneNode(true);
    document.body.append(panel);
    panel.onclose = () => {
      panel.remove();
      trigger.focus({ preventScroll: true });
    };
    panel.querySelector(".bio-close").onclick = () => panel.close();
    panel.onclick = (e) => {
      if (e.target === panel) panel.close();
    };
    panel.showModal();
    enter(panel, "translateX(60px)");
  };
}
const contact = document.querySelector('form[action^="mailto:"]');
if (contact)
  contact.onsubmit = (event) => {
    event.preventDefault();
    const data = new FormData(contact);
    const body = `${data.get("message").replace(/\r?\n/g, "\r\n")}\r\n\r\n${data.get("name")}\r\n${data.get("mail")}`;
    const link = document.createElement("a");
    link.href = `${contact.action}?subject=${encodeURIComponent(data.get("title"))}&body=${encodeURIComponent(body)}`;
    contact.append(link);
    link.click();
    link.remove();
  };
// A native document scroll drives both directions; never capture wheel or touch.
const journey = document.querySelector(".journey");
if (journey) {
  const steps = [...journey.querySelectorAll(".step")];

  let current = -1,
    frame,
    pin,
    stride;
  function sync() {
    frame = 0;
    if (!journey.classList.contains("pinned")) return;
    const index = Math.max(
      0,
      Math.min(
        steps.length - 1,
        Math.floor((pin - journey.getBoundingClientRect().top) / stride),
      ),
    );
    if (current === index) return;
    steps[current]?.removeAttribute("aria-current");
    steps[index].setAttribute("aria-current", "step");
    current = index;
  }
  function layout() {
    journey.classList.remove("pinned");
    steps[current]?.removeAttribute("aria-current");
    current = -1;
    if (reduced.matches) return;
    const available = window.innerHeight - (window.innerWidth < 900 ? 48 : 0);
    const height = Math.max(...steps.map((step) => step.offsetHeight));
    if (height > available) return;
    pin = window.innerHeight - available + (available - height) / 2;
    stride = Math.round(available * 0.76);
    journey.style.setProperty("--pin", `${pin}px`);
    journey.style.setProperty("--stage", `${height}px`);
    journey.style.setProperty("--travel", `${stride * steps.length}px`);
    journey.classList.add("pinned");
    sync();
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!frame) frame = requestAnimationFrame(sync);
    },
    { passive: true },
  );
  window.addEventListener("resize", layout);
  reduced.addEventListener("change", layout);
  window.addEventListener("pageshow", layout);
  document.fonts.ready.then(layout);
  layout();
}
