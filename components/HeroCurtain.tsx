"use client";
import { useEffect, useState } from "react";
import { animate, motion, useMotionValue, useReducedMotion, useSpring, useTransform } from "framer-motion";
import { brand, hero, nav } from "@/content/site";
import { Video } from "./Media";
import { EASE } from "@/lib/gsap";

/**
 * Multi-stage hero ("curtain"). Only transform / opacity / clip-path on the hot path;
 * the one blur on the video runs on desktop only.
 *
 * Stage 1  0–~1.4s  dark preloader: wordmark breathes in (tracking 0.6em → 0.16em), counter 00 → 100
 *                   (waits for the first video frame, max 2.4s)
 * Stage 2  go       preloader lifts & blurs away; 6 dark panels peel off the video from the centre
 *                   outward (alternating up/down), video counter-zooms 1.22 → 1 (+ blur 10 → 0 on desktop)
 * Stage 3  go+0.9   heading words rise out of masks, tracking tightens 0.14em → 0.01em
 * Stage 4  go+1.7   subline, vertical side note, bottom row, nav
 * Idle              warm light drifts across the frame (16s), video breathes (9s),
 *                   desktop: 3-layer mouse parallax (video / heading / captions)
 * Reduced motion    static frame, no preloader
 */
const PANELS = 6;

export default function HeroCurtain() {
  const reduce = useReducedMotion();
  const [desktop, setDesktop] = useState(false);
  const [videoReady, setVideoReady] = useState(false);
  const [minTime, setMinTime] = useState(false);
  const [go, setGo] = useState(false);

  // counter 00 → 100
  const count = useMotionValue(0);
  const countText = useTransform(count, (v) => String(Math.round(v)).padStart(2, "0"));

  useEffect(() => {
    setDesktop(window.matchMedia("(hover: hover) and (pointer: fine) and (min-width: 768px)").matches);
    if (reduce) { setGo(true); return; }
    const c = animate(count, 100, { duration: 1.3, ease: [0.45, 0, 0.2, 1] });
    const t1 = setTimeout(() => setMinTime(true), 1400);
    const t2 = setTimeout(() => setGo(true), 2400); // never wait longer than this
    return () => { c.stop(); clearTimeout(t1); clearTimeout(t2); };
  }, [reduce, count]);

  useEffect(() => { if (minTime && videoReady) setGo(true); }, [minTime, videoReady]);

  // mouse parallax (desktop)
  const mx = useMotionValue(0), my = useMotionValue(0);
  const sx = useSpring(mx, { stiffness: 35, damping: 20 }), sy = useSpring(my, { stiffness: 35, damping: 20 });
  const vx = useTransform(sx, (v) => v * -18), vy = useTransform(sy, (v) => v * -12);
  const hx = useTransform(sx, (v) => v * 10), hy = useTransform(sy, (v) => v * 6);
  const cx = useTransform(sx, (v) => v * 18), cy = useTransform(sy, (v) => v * 10);
  useEffect(() => {
    if (reduce || !desktop) return;
    const move = (e: PointerEvent) => { mx.set(e.clientX / innerWidth - 0.5); my.set(e.clientY / innerHeight - 0.5); };
    addEventListener("pointermove", move, { passive: true });
    return () => removeEventListener("pointermove", move);
  }, [reduce, desktop, mx, my]);

  const show = go || !!reduce;
  const words = hero.heading.split(" ");
  const mid = (PANELS - 1) / 2;

  return (
    <section id="top" className="relative h-[100svh] min-h-[560px] overflow-hidden bg-blush">
      {/* ── video layer ── */}
      <motion.div className="absolute -inset-8" style={{ x: vx, y: vy }}>
        <motion.div
          className="h-full w-full"
          initial={reduce ? false : { scale: 1.22, filter: desktop ? "blur(10px)" : "blur(0px)" }}
          animate={show ? { scale: 1, filter: "blur(0px)" } : undefined}
          transition={{ duration: 2.8, ease: EASE }}
        >
          <div className={`h-full w-full ${reduce ? "" : "animate-[breathe_9s_ease-in-out_infinite_alternate]"}`}>
            <Video name="hero" eager preload="auto" className="radial-fade h-full w-full" onReady={() => setVideoReady(true)} />
          </div>
        </motion.div>
      </motion.div>

      {/* idle warm light drift */}
      {!reduce && (
        <motion.div
          aria-hidden
          className="pointer-events-none absolute inset-0 mix-blend-soft-light animate-[drift_16s_ease-in-out_infinite_alternate]"
          style={{ backgroundImage: "radial-gradient(40% 50% at 50% 50%, rgba(255,214,176,0.55), transparent 70%)", backgroundSize: "200% 200%" }}
          initial={{ opacity: 0 }} animate={show ? { opacity: 1 } : undefined}
          transition={{ duration: 3, ease: EASE, delay: 1.2 }}
        />
      )}

      {/* ── curtain panels ── */}
      {!reduce && (
        <div aria-hidden className="pointer-events-none absolute inset-0 flex">
          {Array.from({ length: PANELS }).map((_, i) => (
            <motion.div
              key={i}
              className="h-full flex-1 bg-night"
              style={{ transformOrigin: i % 2 ? "50% 0%" : "50% 100%", marginLeft: -1 }}
              initial={{ scaleY: 1 }}
              animate={go ? { scaleY: 0 } : undefined}
              transition={{ duration: 1.5, ease: EASE, delay: 0.15 + Math.abs(i - mid) * 0.09 }}
            />
          ))}
        </div>
      )}

      {/* ── preloader ── */}
      {!reduce && (
        <motion.div
          aria-hidden
          className="pointer-events-none absolute inset-0 z-10 flex flex-col items-center justify-center text-cream"
          initial={{ opacity: 1 }}
          animate={go ? { opacity: 0, y: -30, filter: "blur(8px)" } : undefined}
          transition={{ duration: 0.9, ease: EASE }}
        >
          <motion.p
            className="display text-4xl md:text-6xl"
            initial={{ opacity: 0, letterSpacing: "0.6em" }}
            animate={{ opacity: 1, letterSpacing: "0.16em" }}
            transition={{ duration: 1.6, ease: EASE }}
          >{brand.name}</motion.p>
          <motion.span className="caption mt-6 text-muted tabular-nums">{countText}</motion.span>
        </motion.div>
      )}

      {/* ── heading ── */}
      <motion.div className="absolute inset-x-0 bottom-[17vh] px-5 text-center md:bottom-[15vh]" style={{ x: hx, y: hy }}>
        <motion.h1
          aria-label={hero.heading}
          className="display text-[14vw] text-ink md:text-[8vw]"
          initial={reduce ? false : { letterSpacing: "0.14em" }}
          animate={show ? { letterSpacing: "0.01em" } : undefined}
          transition={{ duration: 2.6, ease: EASE, delay: 0.8 }}
        >
          {words.map((w, i) => (
            <span key={i} aria-hidden className="-mb-[0.14em] inline-block overflow-hidden pb-[0.14em] align-bottom">
              <motion.span
                className="inline-block"
                initial={reduce ? false : { y: "115%", opacity: 0 }}
                animate={show ? { y: "0%", opacity: 1 } : undefined}
                transition={{ duration: 1.5, ease: EASE, delay: 0.9 + i * 0.14 }}
              >{w}</motion.span>
              {i < words.length - 1 && <span>&nbsp;</span>}
            </span>
          ))}
        </motion.h1>
        <motion.p
          className="caption mt-4 text-ink/70"
          initial={reduce ? false : { opacity: 0, y: 14, filter: "blur(6px)" }}
          animate={show ? { opacity: 1, y: 0, filter: "blur(0px)" } : undefined}
          transition={{ duration: 1.6, ease: EASE, delay: 1.7 }}
        >{hero.subline}</motion.p>
      </motion.div>

      {/* ── captions layer ── */}
      <motion.div className="pointer-events-none absolute inset-0" style={{ x: cx, y: cy }}>
        <motion.p
          className="caption absolute right-5 top-1/2 hidden -translate-y-1/2 text-ink/60 [writing-mode:vertical-rl] md:right-10 md:block"
          initial={reduce ? false : { clipPath: "inset(0 0 100% 0)" }}
          animate={show ? { clipPath: "inset(0 0 0% 0)" } : undefined}
          transition={{ duration: 1.8, ease: EASE, delay: 1.9 }}
        >{hero.sideNote}</motion.p>
      </motion.div>

      <motion.div
        className="caption absolute inset-x-0 bottom-6 flex items-end justify-between px-5 text-ink/70 md:bottom-8 md:px-10"
        initial={reduce ? false : { opacity: 0, y: 10 }}
        animate={show ? { opacity: 1, y: 0 } : undefined}
        transition={{ duration: 1.6, ease: EASE, delay: 2.1 }}
      >
        <span>{hero.location}</span>
        <a href="#contact" className="link-underline text-ink">{nav.cta}</a>
      </motion.div>
    </section>
  );
}
