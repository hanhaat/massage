"use client";
import { useEffect } from "react";
import { motion, useMotionValue, useReducedMotion, useSpring, useTransform } from "framer-motion";
import { hero, nav } from "@/content/site";
import { Video } from "./Media";
import { EASE } from "@/lib/gsap";

/**
 * Hero animation timeline (all on cubic-bezier(0.22,1,0.36,1)):
 * 0.0s  blush screen; video sits inside a small arch in the centre
 * 0.2s  arch mask opens to full screen (2.4s) while the video counter-zooms 1.18 → 1
 * 1.3s  heading appears letter by letter: blur 16px → 0, rise 24px → 0, opacity 0 → 1
 * ~2.6s subline + bottom row fade up; nav fades down
 * idle  video "breathes" (scale 1 → 1.035, 9s loop); desktop: soft mouse parallax (video vs text)
 * reduced motion: static frame, poster only
 */
export default function HeroArch() {
  const reduce = useReducedMotion();
  const mx = useMotionValue(0);
  const my = useMotionValue(0);
  const sx = useSpring(mx, { stiffness: 40, damping: 20, mass: 1 });
  const sy = useSpring(my, { stiffness: 40, damping: 20, mass: 1 });
  const vx = useTransform(sx, (v) => v * -14);
  const vy = useTransform(sy, (v) => v * -10);
  const tx = useTransform(sx, (v) => v * 8);
  const ty = useTransform(sy, (v) => v * 5);

  useEffect(() => {
    if (reduce || !window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    const move = (e: PointerEvent) => {
      mx.set(e.clientX / window.innerWidth - 0.5);
      my.set(e.clientY / window.innerHeight - 0.5);
    };
    window.addEventListener("pointermove", move, { passive: true });
    return () => window.removeEventListener("pointermove", move);
  }, [reduce, mx, my]);

  const words = hero.heading.split(" ");
  let n = 0;
  const T = 1.3; // heading start
  const STEP = 0.05;
  const totalChars = hero.heading.replace(/ /g, "").length;
  const after = T + totalChars * STEP + 0.4;

  return (
    <section id="top" className="relative h-[100svh] min-h-[560px] overflow-hidden bg-blush">
      {/* 1. arch opens to full screen */}
      <motion.div
        className="absolute inset-0"
        initial={reduce ? false : { clipPath: "inset(24% 38% 22% 38% round 999px 999px 0px 0px)" }}
        animate={{ clipPath: "inset(0% 0% 0% 0% round 0px 0px 0px 0px)" }}
        transition={{ duration: 2.4, ease: EASE, delay: 0.2 }}
      >
        {/* 2. counter-zoom + mouse parallax */}
        <motion.div
          className="absolute -inset-6"
          style={{ x: vx, y: vy }}
          initial={reduce ? false : { scale: 1.18 }}
          animate={{ scale: 1 }}
          transition={{ duration: 3, ease: EASE, delay: 0.2 }}
        >
          {/* 3. idle breathing */}
          <div className={`h-full w-full ${reduce ? "" : "animate-[breathe_9s_ease-in-out_infinite_alternate]"}`}>
            {/* shot on #F3E6E0 seamless; radial mask dissolves edges into the page */}
            <Video name="hero" eager preload="auto" className="radial-fade h-full w-full" />
          </div>
        </motion.div>
      </motion.div>

      {/* 4. heading, letter by letter */}
      <motion.div className="absolute inset-x-0 bottom-[16vh] px-5 text-center md:bottom-[15vh]" style={{ x: tx, y: ty }}>
        <h1 aria-label={hero.heading} className="display text-[14vw] text-ink md:text-[8vw]">
          {words.map((w, wi) => (
            <span key={wi} aria-hidden className="inline-block whitespace-nowrap">
              {[...w].map((ch) => {
                const d = T + n++ * STEP;
                return reduce ? <span key={d}>{ch}</span> : (
                  <motion.span key={d} className="inline-block"
                    initial={{ opacity: 0, y: 24, filter: "blur(16px)" }}
                    animate={{ opacity: 1, y: 0, filter: "blur(0px)" }}
                    transition={{ duration: 1.5, ease: EASE, delay: d }}>{ch}</motion.span>
                );
              })}
              {wi < words.length - 1 && <span>&nbsp;</span>}
            </span>
          ))}
        </h1>
        <motion.p className="caption mt-6 text-ink/70"
          initial={reduce ? false : { opacity: 0, y: 14, filter: "blur(6px)" }}
          animate={{ opacity: 1, y: 0, filter: "blur(0px)" }}
          transition={{ duration: 1.6, ease: EASE, delay: after }}>
          {hero.subline}
        </motion.p>
      </motion.div>

      {/* 5. bottom row */}
      <motion.div
        className="caption absolute inset-x-0 bottom-6 flex items-end justify-between px-5 text-ink/70 md:bottom-8 md:px-10"
        initial={reduce ? false : { opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1.6, ease: EASE, delay: after + 0.3 }}
      >
        <span>{hero.location}</span>
        <a href="#contact" className="link-underline text-ink">{nav.cta}</a>
      </motion.div>
    </section>
  );
}
