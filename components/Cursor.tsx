"use client";
import { useEffect, useRef, useState } from "react";

/** Small soft circle; grows over [data-cursor="media"]. Fine pointers only. */
export default function Cursor() {
  const ref = useRef<HTMLDivElement>(null);
  const [on, setOn] = useState(false);

  useEffect(() => {
    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    setOn(true);
    document.documentElement.classList.add("has-cursor");
    let x = -100, y = -100, cx = x, cy = y, s = 1, ts = 1, o = 0, to = 0, raf = 0;

    const move = (e: PointerEvent) => {
      x = e.clientX; y = e.clientY; to = 1;
      const t = e.target as Element | null;
      ts = t?.closest('[data-cursor="media"]') ? 5 : t?.closest("a,button,input,select,textarea,label") ? 2.2 : 1;
    };
    const leave = () => { to = 0; };
    const loop = () => {
      cx += (x - cx) * 0.16; cy += (y - cy) * 0.16;
      s += (ts - s) * 0.1; o += (to - o) * 0.1;
      if (ref.current) {
        ref.current.style.transform = `translate3d(${cx}px, ${cy}px, 0) translate(-50%, -50%) scale(${s})`;
        ref.current.style.opacity = String(o * 0.85);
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
    <div
      ref={ref}
      aria-hidden
      className="pointer-events-none fixed left-0 top-0 z-[100] h-3 w-3 rounded-full bg-cream opacity-0 mix-blend-difference"
      style={{ willChange: "transform" }}
    />
  );
}
