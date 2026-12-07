"use client";
import { useEffect, useRef } from "react";
import { gsap, DESKTOP_MOTION } from "@/lib/gsap";

/** Subtle parallax of content inside a fixed frame. Desktop only. */
export default function Parallax({ children, className = "", amount = 6 }: { children: React.ReactNode; className?: string; amount?: number }) {
  const frame = useRef<HTMLDivElement>(null);
  const inner = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const mm = gsap.matchMedia();
    mm.add(DESKTOP_MOTION, () => {
      gsap.set(inner.current, { scale: 1 + amount / 50 });
      gsap.fromTo(inner.current, { yPercent: -amount }, {
        yPercent: amount, ease: "none",
        scrollTrigger: { trigger: frame.current, start: "top bottom", end: "bottom top", scrub: true },
      });
    });
    return () => mm.revert();
  }, [amount]);
  return (
    <div ref={frame} className={`overflow-hidden ${className}`}>
      <div ref={inner} className="h-full w-full will-change-transform">{children}</div>
    </div>
  );
}
