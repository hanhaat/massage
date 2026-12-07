"use client";
import { asset } from "@/lib/asset";
import { useCallback, useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { towel } from "@/content/site";
import { Video } from "./Media";
import { gsap, ScrollTrigger, EASE, MOBILE_OR_TOUCH } from "@/lib/gsap";
import { useMedia } from "@/lib/useMedia";

/**
 * Signature moment. Desktop: section pinned (sticky) for 200vh, video currentTime scrubbed by scroll.
 * Mobile/touch: plain autoplay loop. Reduced motion: poster only.
 * NOTE: for smooth scrubbing encode towel.mp4 with short GOP (e.g. ffmpeg -g 6).
 */
export default function Towel() {
  const section = useRef<HTMLElement>(null);
  const [video, setVideo] = useState<HTMLVideoElement | null>(null);
  const [film, setFilm] = useState(false);
  const mobile = useMedia(MOBILE_OR_TOUCH);
  const reduce = useMedia("(prefers-reduced-motion: reduce)");
  const scrub = mobile === false && reduce === false;

  // section height changes once we know the device → recompute all triggers below
  useEffect(() => { requestAnimationFrame(() => ScrollTrigger.refresh()); }, [scrub]);

  useEffect(() => {
    if (!scrub || !video || !section.current) return;
    let target = 0, current = 0, raf = 0;
    const st = ScrollTrigger.create({
      trigger: section.current, start: "top top", end: "bottom bottom",
      onUpdate: (self) => { target = self.progress; },
    });
    const loop = () => {
      current += (target - current) * 0.08;
      const d = video.duration;
      if (d && isFinite(d)) {
        const t = current * (d - 0.05);
        if (Math.abs(video.currentTime - t) > 1 / 60) video.currentTime = t;
      }
      raf = requestAnimationFrame(loop);
    };
    video.pause();
    raf = requestAnimationFrame(loop);
    return () => { st.kill(); cancelAnimationFrame(raf); };
  }, [scrub, video]);

  // caption fades in as pin progresses
  const cap = useRef<HTMLParagraphElement>(null);
  useEffect(() => {
    if (!scrub) return;
    const tw = gsap.fromTo(cap.current, { opacity: 0, y: 20 }, {
      opacity: 1, y: 0, ease: "none",
      scrollTrigger: { trigger: section.current, start: "top top", end: "30% top", scrub: true },
    });
    return () => { tw.scrollTrigger?.kill(); tw.kill(); };
  }, [scrub]);

  useEffect(() => {
    if (film) window.__lenis?.stop(); else window.__lenis?.start();
    const esc = (e: KeyboardEvent) => e.key === "Escape" && setFilm(false);
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, [film]);

  const onVideo = useCallback((v: HTMLVideoElement | null) => setVideo(v), []);

  return (
    <section ref={section} className={`relative bg-night ${scrub ? "h-[300vh]" : "h-[100svh]"}`}>
      <div className="sticky top-0 h-[100svh] overflow-hidden">
        <Video
          key={scrub ? "scrub" : "loop"}
          name="towel"
          autoPlay={!scrub}
          preload={scrub ? "auto" : "metadata"}
          onVideo={onVideo}
          className="absolute inset-0 bg-night"
        />
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-b from-night/40 via-transparent to-night/60" />
        <p ref={cap} className="caption absolute bottom-10 left-5 text-cream/80 md:left-10">{towel.caption}</p>
        <button
          onClick={() => setFilm(true)}
          className="caption absolute left-1/2 top-1/2 flex h-24 w-24 -translate-x-1/2 -translate-y-1/2 items-center justify-center rounded-full border border-cream/60 text-cream transition-[transform,border-color] duration-1000 ease-[cubic-bezier(0.22,1,0.36,1)] hover:scale-110 hover:border-cream md:h-28 md:w-28"
          aria-label="Смотреть фильм о студии"
        >
          {towel.play}
        </button>
      </div>

      <AnimatePresence>
        {film && (
          <motion.div
            className="fixed inset-0 z-[80] flex items-center justify-center bg-night/95 p-4 md:p-12"
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            transition={{ duration: 0.9, ease: EASE }}
            onClick={() => setFilm(false)} role="dialog" aria-modal="true"
          >
            <button className="caption absolute right-5 top-5 text-cream md:right-10 md:top-8" onClick={() => setFilm(false)}>{towel.close}</button>
            <video className="max-h-full w-full max-w-6xl bg-black" controls autoPlay playsInline poster={asset("/media/film.webp")} onClick={(e) => e.stopPropagation()}>
              <source src={asset("/media/film.webm")} type="video/webm" />
              <source src={asset("/media/film.mp4")} type="video/mp4" />
            </video>
          </motion.div>
        )}
      </AnimatePresence>
    </section>
  );
}
