"use client";
import { asset } from "@/lib/asset";
import { useEffect, useRef, useState } from "react";
import { hero, manifesto } from "@/content/site";
import { gsap, ScrollTrigger } from "@/lib/gsap";
import { useReducedMotion } from "@/lib/useMedia";
import Reveal from "./Reveal";

/**
 * Scroll-scrubbed hero: section pinned (sticky) for ~150vh; scroll drives video time,
 * so the curtains open as the visitor scrolls. Heading surfaces in the dark "water" at the end.
 * Video: /media/hero-scroll(.webm|.mp4) 1080p, -720 for phones, encoded with GOP 4 for smooth seeking.
 * Reduced motion: no pin, last frame as a still, text visible.
 */
export default function HeroScroll() {
  const section = useRef<HTMLElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const frame = useRef<HTMLDivElement>(null);
  const hint = useRef<HTMLParagraphElement>(null);
  const head = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();
  const [ready, setReady] = useState(false);

  // scrub
  useEffect(() => {
    if (reduce !== false) return;
    const v = video.current, s = section.current;
    if (!v || !s) return;
    // loadeddata may fire before hydration — check readyState too
    if (v.readyState >= 2) setReady(true);
    const onData = () => setReady(true);
    v.addEventListener("loadeddata", onData);
    // iOS needs one play() before currentTime seeking renders frames
    v.play().then(() => v.pause()).catch(() => {});
    let target = 0, current = 0, raf = 0;
    const st = ScrollTrigger.create({
      trigger: s, start: "top top", end: "bottom bottom",
      onUpdate: (self) => { target = self.progress; },
    });
    const loop = () => {
      current += (target - current) * 0.1;
      const d = v.duration;
      if (d && isFinite(d)) {
        const t = Math.min(d - 0.04, current * d);
        if (Math.abs(v.currentTime - t) > 1 / 48 && !v.seeking) v.currentTime = t;
      }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);

    const tl = gsap.timeline({
      scrollTrigger: { trigger: s, start: "top top", end: "bottom bottom", scrub: 0.8 },
      defaults: { ease: "none" },
    });
    tl.to(hint.current, { opacity: 0, y: -10, duration: 0.08 }, 0)
      .fromTo(frame.current, { scale: 1.08 }, { scale: 1, duration: 1 }, 0)
      .fromTo(head.current, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.25 }, 0.62);

    return () => { v.removeEventListener("loadeddata", onData); st.kill(); tl.scrollTrigger?.kill(); tl.kill(); cancelAnimationFrame(raf); };
  }, [reduce]);

  const still = reduce === true;

  return (
    <>
      <section ref={section} id="top" className={`relative bg-night text-cream ${still ? "" : "h-[250vh]"}`}>
        <div className="sticky top-0 flex h-[100svh] flex-col justify-center overflow-hidden">
          {/* video: full-bleed on desktop, wide letterbox on phones */}
          <div ref={frame} data-cursor="media" className="scroll-edges relative aspect-video w-full md:absolute md:inset-x-0 md:bottom-0 md:top-[9vh] md:aspect-auto">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={asset(still ? "/media/hero-scroll-end.webp" : "/media/hero-scroll.webp")} alt="" fetchPriority="high"
              className="absolute inset-0 h-full w-full object-cover" />
            {!still && (
              <video ref={video} muted playsInline preload="auto" aria-hidden
                onLoadedData={() => setReady(true)}
                className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-700 ${ready ? "opacity-100" : "opacity-0"}`}>
                <source src={asset("/media/hero-scroll-720.webm")} type="video/webm" media="(max-width: 767px)" />
                <source src={asset("/media/hero-scroll-720.mp4")} type="video/mp4" media="(max-width: 767px)" />
                <source src={asset("/media/hero-scroll.webm")} type="video/webm" />
                <source src={asset("/media/hero-scroll.mp4")} type="video/mp4" />
              </video>
            )}
          </div>

          {/* scroll hint */}
          {!still && (
            <p ref={hint} className="caption absolute inset-x-0 bottom-8 text-center text-cream/70">листайте — шторы откроются</p>
          )}

          {/* heading in the dark water */}
          <div ref={head} className="relative mt-8 px-5 text-center md:absolute md:inset-x-0 md:bottom-[7vh] md:mt-0" style={still ? undefined : { opacity: 0 }}>
            <h1 className="display text-[11vw] leading-none md:text-[4.4vw]">{hero.heading}</h1>
            <p className="caption mx-auto mt-4 max-w-md text-cream/65">{hero.lead}</p>
          </div>
        </div>
      </section>

      <section className="bg-night px-5 pb-[14vh] pt-[6vh] text-cream md:px-[8vw]">
        <Reveal><p className="caption mx-auto max-w-3xl text-center text-cream/70">{manifesto.text}</p></Reveal>
        <Reveal delay={0.15} className="mt-10 text-center">
          <a href="#contact" className="caption link-underline">Записаться</a>
        </Reveal>
      </section>
    </>
  );
}
