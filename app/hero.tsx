"use client";
import { useState, useEffect, useRef } from "react";
const slides = [
  ["slide04", "Side by Side.", "From Challenge to Success."],
  ["slide01", "Beyond Advice.", "Into Action."],
  ["slide03", "Your Partner in", "Progress and Performance."],
];
export default function Hero() {
  const [index, show] = useState(0);
  const [playing, play] = useState(false);
  const start = useRef(0);
  useEffect(() => {
    const media = matchMedia("(prefers-reduced-motion: reduce)");
    const sync = () => play(!media.matches);
    sync();
    media.addEventListener("change", sync);
    return () => media.removeEventListener("change", sync);
  }, []);
  useEffect(() => {
    if (!playing) return;
    const id = setInterval(() => {
      if (!document.hidden) show((i) => (i + 1) % slides.length);
    }, 8500);
    return () => clearInterval(id);
  }, [playing]);
  function select(i: number) {
    play(false);
    show((i + slides.length) % slides.length);
  }
  return (
    <section
      className="hero"
      aria-label="ACCESSA highlights"
      aria-roledescription="carousel"
      onTouchStart={(e) => (start.current = e.touches[0].clientX)}
      onTouchEnd={(e) => {
        const delta = start.current - e.changedTouches[0].clientX;
        if (Math.abs(delta) > 65) select(index + Math.sign(delta));
      }}
      onKeyDown={(e) => {
        if (e.key === "ArrowRight") select(index + 1);
        if (e.key === "ArrowLeft") select(index - 1);
      }}
    >
      {slides.map(([image], i) => (
        <img
          key={image}
          className={index === i ? "scene current" : "scene"}
          alt=""
          src={`/img/${image}.webp`}
          fetchPriority={i === 0 ? "high" : "low"}
        />
      ))}
      <div className="caption">
        <div className="kicker">Business &amp; Management Consulting</div>
        <h1 aria-live={playing ? "off" : "polite"}>
          <span key={index}>
            {slides[index][1]}
            <br />
            {slides[index][2]}
          </span>
        </h1>
        <a className="pill frost" href="#services">
          Explore our services <span>↓</span>
        </a>
      </div>
      <div className="controls">
        <div className="count">
          0{index + 1}
          <div className="track">
            <i style={{ transform: `translateX(${index * 100}%)` }} />
          </div>
          03
        </div>
        <button
          className="frost"
          onClick={() => play(!playing)}
          aria-label={playing ? "Pause slideshow" : "Play slideshow"}
        >
          {playing ? "Ⅱ" : "▶"}
        </button>
        <button
          className="frost"
          aria-label="Previous slide"
          onClick={() => select(index - 1)}
        >
          ←
        </button>
        <button
          className="frost"
          aria-label="Next slide"
          onClick={() => select(index + 1)}
        >
          →
        </button>
      </div>
    </section>
  );
}
