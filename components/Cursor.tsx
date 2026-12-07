"use client";
import { useEffect, useRef, useState } from "react";

/**
 * Thin ring + dot that follows the mouse; ring grows over [data-cursor="media"].
 * Size is animated via width/height (not transform: scale), so the 1px ring stays
 * pixel-sharp at every size and DPR. Fine pointers only.
 */
const SIZE = { base: 30, link: 46, media: 84 };

export default function Cursor() {
  const ring = useRef<HTMLDivElement>(null);
  const dot = useRef<HTMLDivElement>(null);
  const [on, setOn] = useState(false);

  useEffect(() => {
    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    setOn(true);
    document.documentElement.classList.add("has-cursor");
    let x = -100, y = -100, rx = x, ry = y, s = SIZE.base, ts = SIZE.base, o = 0, to = 0, raf = 0;

    const move = (e: PointerEvent) => {
      x = e.clientX; y = e.clientY; to = 1;
      const t = e.target as Element | null;
      ts = t?.closest('[data-cursor="media"]') ? SIZE.media
        : t?.closest("a,button,input,select,textarea,label") ? SIZE.link : SIZE.base;
    };
    const leave = () => { to = 0; };
    const loop = () => {
      rx += (x - rx) * 0.18; ry += (y - ry) * 0.18;
      s += (ts - s) * 0.12; o += (to - o) * 0.12;
      const r = ring.current, d = dot.current;
      if (r && d) {
        const size = Math.round(s * 2) / 2;
        r.style.width = r.style.height = `${size}px`;
        // whole-pixel positions keep the 1px border crisp
        r.style.transform = `translate3d(${Math.round(rx - size / 2)}px, ${Math.round(ry - size / 2)}px, 0)`;
        r.style.opacity = String(o);
        d.style.transform = `translate3d(${Math.round(x - 2)}px, ${Math.round(y - 2)}px, 0)`;
        d.style.opacity = String(o * (1 - (s - SIZE.base) / (SIZE.media - SIZE.base)));
      }
      raf = requestAnimationFrame(loop);
    };
    window.addEventListener("pointermove", move, { passive: true });
    document.addEventListener("pointerleave", leave);
    raf = requestAnimationFrame(loop);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("pointermove", move);
      document.removeEventListener("pointerleave", leave);
      document.documentElement.classList.remove("has-cursor");
    };
  }, []);

  if (!on) return null;
  return (
    <>
      <div ref={ring} aria-hidden
        className="pointer-events-none fixed left-0 top-0 z-[100] rounded-full border border-cream opacity-0 mix-blend-difference"
        style={{ width: SIZE.base, height: SIZE.base }} />
      <div ref={dot} aria-hidden
        className="pointer-events-none fixed left-0 top-0 z-[100] h-1 w-1 rounded-full bg-cream opacity-0 mix-blend-difference" />
    </>
  );
}
