"use client";
import { useEffect, useRef, useState } from "react";
import { hero, manifesto, nav } from "@/content/site";
import { gsap, ScrollTrigger } from "@/lib/gsap";
import { useReducedMotion } from "@/lib/useMedia";
import { asset } from "@/lib/asset";
import Reveal from "./Reveal";

export type StageLayout = "stage" | "window" | "split";

/**
 * Scroll-driven hero, three layouts sharing one timeline (progress 0 → 1 of the pinned section):
 *   0.00–0.70  scroll scrubs the video: curtains open
 *   0.70–1.00  camera push-in to the hands (scale → 2.3, origin on the hands)
 * stage  — wide cinematic frame, heading surfaces in the dark floor
 * window — starts as a small arch window over a huge title, opens to full screen
 * split  — text column left, tall frame right
 * Video: /media/hero-scroll(-720).{webm,mp4}. HANDS = hands position in the last frame (% of video).
 */
const HANDS = "55% 77%";
const OPEN_END = 0.7;
const ZOOM = 2.1;

export default function HeroStage({ layout }: { layout: StageLayout }) {
  const section = useRef<HTMLElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const frame = useRef<HTMLDivElement>(null);
  const zoom = useRef<HTMLDivElement>(null);
  const hint = useRef<HTMLParagraphElement>(null);
  const head = useRef<HTMLDivElement>(null);
  const bigTitle = useRef<HTMLHeadingElement>(null);
  const reduce = useReducedMotion();
  const [ready, setReady] = useState(false);

  useEffect(() => {
    if (reduce !== false) return;
    const v = video.current, s = section.current;
    if (!v || !s) return;
    if (v.readyState >= 2) setReady(true);
    const onData = () => setReady(true);
    v.addEventListener("loadeddata", onData);
    v.play().then(() => v.pause()).catch(() => {}); // iOS: unlock seeking

    let target = 0, current = 0, raf = 0;
    const st = ScrollTrigger.create({
      trigger: s, start: "top top", end: "bottom bottom",
      onUpdate: (self) => { target = Math.min(1, self.progress / OPEN_END); },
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

    const mobile = window.matchMedia("(max-width: 767px)").matches;
    const tl = gsap.timeline({
      scrollTrigger: { trigger: s, start: "top top", end: "bottom bottom", scrub: 0.9 },
      defaults: { ease: "none" },
    });
    tl.to(hint.current, { opacity: 0, y: -10, duration: 0.06 }, 0)
      .fromTo(zoom.current, { scale: 1, transformOrigin: mobile ? "55% 90%" : HANDS }, { scale: mobile ? 1.45 : ZOOM, ease: "power1.inOut", duration: 1 - OPEN_END }, OPEN_END);

    if (layout === "stage") {
      tl.fromTo(frame.current, { scale: 1.06 }, { scale: 1, duration: OPEN_END }, 0)
        .fromTo(head.current, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.15 }, 0.5);
    }
    if (layout === "window") {
      const from = mobile ? "inset(36% 10% 14% 10% round 999px 999px 0px 0px)" : "inset(16% 37% 12% 37% round 999px 999px 0px 0px)";
      const to = mobile ? "inset(8% 0% 20% 0% round 0px 0px 0px 0px)" : "inset(0% 0% 0% 0% round 0px 0px 0px 0px)";
      tl.fromTo(frame.current, { clipPath: from }, { clipPath: to, duration: 0.55, ease: "power2.inOut" }, 0)
        .to(bigTitle.current, { opacity: 0, scale: 0.94, filter: "blur(8px)", duration: 0.35 }, 0.15)
        .fromTo(head.current, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.15 }, 0.55);
    }
    if (layout === "split") {
      tl.fromTo(frame.current, { clipPath: "inset(8% 0% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: OPEN_END }, 0);
    }

    return () => { v.removeEventListener("loadeddata", onData); st.kill(); tl.scrollTrigger?.kill(); tl.kill(); cancelAnimationFrame(raf); };
  }, [reduce, layout]);

  const still = reduce === true;

  const media = (
    <div ref={zoom} className="absolute inset-0 will-change-transform" style={{ transformOrigin: HANDS }}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src={asset(still ? "/media/hero-scroll-end.webp" : "/media/hero-scroll.webp")} alt="" fetchPriority="high"
        className="absolute inset-0 h-full w-full object-cover" />
      {!still && (
        <video ref={video} muted playsInline preload="auto" aria-hidden
          className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-700 ${ready ? "opacity-100" : "opacity-0"}`}>
          {layout !== "window" && <source src={asset("/media/hero-scroll-720.webm")} type="video/webm" media="(max-width: 767px)" />}
          {layout !== "window" && <source src={asset("/media/hero-scroll-720.mp4")} type="video/mp4" media="(max-width: 767px)" />}
          <source src={asset("/media/hero-scroll.webm")} type="video/webm" />
          <source src={asset("/media/hero-scroll.mp4")} type="video/mp4" />
        </video>
      )}
      {/* soft vignette (footage is already graded in the studio's burgundy) */}
      <div aria-hidden className="grade absolute inset-0" />
    </div>
  );

  const heading = (
    <>
      <h1 className="display leading-none">{hero.heading}</h1>
      <p className="caption mt-4 max-w-md text-cream/65">{hero.lead}</p>
    </>
  );

  const hintEl = !still && (
    <p ref={hint} className="caption absolute inset-x-0 bottom-20 z-10 text-center text-cream/70 md:bottom-16">листайте — шторы откроются</p>
  );

  let body: React.ReactNode;
  if (layout === "split") {
    body = (
      <div className="grid h-full grid-rows-[auto_1fr] md:grid-cols-12 md:grid-rows-1">
        <div className="relative z-10 flex flex-col justify-end px-5 pb-6 pt-24 md:col-span-5 md:justify-center md:px-[5vw] md:pb-0 md:pt-0">
          <Reveal><div className="text-[11vw] md:text-[4.6vw] [&_p]:mt-6">{heading}</div></Reveal>
          <Reveal delay={0.2} className="mt-8 hidden md:block"><a href="#contact" className="caption link-underline">{nav.cta}</a></Reveal>
        </div>
        <div className="relative md:col-span-7 md:my-[10vh] md:mr-[4vw]">
          <div ref={frame} data-cursor="media" className="absolute inset-0 overflow-hidden">{media}</div>
        </div>
      </div>
    );
  } else if (layout === "window") {
    body = (
      <>
        <h2 ref={bigTitle} aria-hidden className="display pointer-events-none absolute inset-x-0 top-[13vh] px-5 text-center text-[13vw] leading-[0.95] text-wine-soft md:top-1/2 md:-translate-y-1/2 md:px-0 md:text-[12vw] md:leading-[0.9]">
          {hero.heading}
        </h2>
        <div ref={frame} data-cursor="media" className="absolute inset-0 overflow-hidden"
          style={still ? undefined : { clipPath: "inset(16% 37% 12% 37% round 999px 999px 0px 0px)" }}>
          {media}
          <div aria-hidden className="absolute inset-x-0 bottom-0 h-1/3 bg-gradient-to-t from-night/90 to-transparent" />
        </div>
        <div ref={head} className="absolute inset-x-0 bottom-[7vh] px-5 text-center text-[9vw] md:bottom-[8vh] md:text-[4.4vw] [&_p]:mx-auto" style={still ? undefined : { opacity: 0 }}>{heading}</div>
      </>
    );
  } else {
    body = (
      <div className="flex h-full flex-col justify-center">
        <div ref={frame} data-cursor="media" className="stage-edges relative aspect-video w-full overflow-hidden md:absolute md:inset-x-0 md:bottom-0 md:top-[9vh] md:aspect-auto">
          {media}
          <div aria-hidden className="absolute inset-x-0 bottom-0 h-1/2 bg-gradient-to-t from-night/90 via-night/40 to-transparent" />
        </div>
        <div ref={head} className="relative z-10 mt-8 px-5 text-center text-[11vw] md:absolute md:inset-x-0 md:bottom-[7vh] md:mt-0 md:text-[4.4vw] [&_p]:mx-auto" style={still ? undefined : { opacity: 0 }}>{heading}</div>
      </div>
    );
  }

  return (
    <>
      <section ref={section} id="top" className={`relative bg-night text-cream ${still ? "" : "h-[320vh]"}`}>
        <div className="sticky top-0 h-[100svh] overflow-hidden">
          {body}
          {hintEl}
        </div>
      </section>
      <section className="bg-wine-deep px-5 py-[12vh] text-cream md:px-[8vw]">
        <Reveal><p className="caption mx-auto max-w-3xl text-center text-cream/75">{manifesto.text}</p></Reveal>
        <Reveal delay={0.15} className="mt-10 text-center"><a href="#contact" className="caption link-underline">{nav.cta}</a></Reveal>
      </section>
    </>
  );
}
