"use client";
import { usePathname } from "next/navigation";
import { useRef, useState } from "react";
const links = [
  ["services", "Services"],
  ["expertise", "Areas of Expertise"],
  ["approach", "Our Approach"],
  ["about-us", "About Us"],
  ["team", "Team"],
];
export default function Header() {
  const path = usePathname();
  const [open, set] = useState(false);
  const trigger = useRef<HTMLButtonElement>(null);
  return (
    <header
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          set(false);
          trigger.current?.focus();
        }
      }}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) set(false);
      }}
    >
      <a className="brand" href="/">
        <img alt="" src="/img/mark.png" />
        ACCESSA
      </a>
      <button
        ref={trigger}
        className="menu"
        aria-expanded={open}
        aria-controls="nav"
        onClick={() => set(!open)}
      >
        {open ? "Close ×" : "Menu ☰"}
      </button>
      <nav id="nav" data-open={open}>
        {links.map(([href, title]) => (
          <a
            key={href}
            href={`/${href}/`}
            aria-current={
              path.startsWith("/" + href + "/") ? "page" : undefined
            }
          >
            {title}
          </a>
        ))}
      </nav>
      <a className="contact" href="/contact/">
        Contact <span>↗</span>
      </a>
    </header>
  );
}
