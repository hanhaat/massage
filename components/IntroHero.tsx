"use client";
import { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { studio } from "@/content/site";
import { gsap, ScrollTrigger, EASE } from "@/lib/gsap";
import { useReducedMotion } from "@/lib/useMedia";
import { asset } from "@/lib/asset";
import Reveal from "./Reveal";

export type HeaderLayout = "left" | "center";

/**
 * Intro hero (draft, client's variant 1):
 *   0.00–0.14  big logo in the centre flies up into its slot in the header; header items fade in
 *   0.14–0.82  scroll scrubs the video: curtains open
 *   0.76–0.94  slogan appears word by word
 * No push-in. Text block follows the pinned section.
 * Header layouts: "left" = logo left, menu centre, contacts right; "center" = logo centred over the menu row.
 */
const LOGO_END = 0.14;
const VIDEO_END = 0.82;

export default function IntroHero({ header }: { header: HeaderLayout }) {
  const section = useRef<HTMLElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const logo = useRef<HTMLImageElement>(null);
  const slot = useRef<HTMLDivElement>(null);
  const headerItems = useRef<HTMLDivElement>(null);
  const headerBg = useRef<HTMLDivElement>(null);
  const veil = useRef<HTMLDivElement>(null);
  const hint = useRef<HTMLParagraphElement>(null);
  const slogan = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();
  const [ready, setReady] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => { if (menuOpen) window.__lenis?.stop(); else window.__lenis?.start(); }, [menuOpen]);

  useEffect(() => {
    if (reduce !== false) return;
    const v = video.current, s = section.current, l = logo.current, t = slot.current;
    if (!v || !s || !l || !t) return;
    if (v.readyState >= 2) setReady(true);
    const onData = () => setReady(true);
    v.addEventListener("loadeddata", onData);
    v.play().then(() => v.pause()).catch(() => {});

    // video scrub
    let target = 0, current = 0, raf = 0;
    const st = ScrollTrigger.create({
      trigger: s, start: "top top", end: "bottom bottom",
      onUpdate: (self) => { target = Math.min(1, Math.max(0, (self.progress - LOGO_END) / (VIDEO_END - LOGO_END))); },
    });
    const loop = () => {
      current += (target - current) * 0.1;
      const d = v.duration;
      if (d && isFinite(d)) {
        const tt = Math.min(d - 0.04, current * d);
        if (Math.abs(v.currentTime - tt) > 1 / 48 && !v.seeking) v.currentTime = tt;
      }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);

    // logo flight: from centred (CSS) to the header slot
    const delta = () => {
      gsap.set(l, { xPercent: -50, yPercent: -50, x: 0, y: 0, scale: 1 });
      const a = l.getBoundingClientRect(), b = t.getBoundingClientRect();
      return { x: b.left + b.width / 2 - (a.left + a.width / 2), y: b.top + b.height / 2 - (a.top + a.height / 2), scale: b.width / a.width };
    };
    let d = delta();
    const tl = gsap.timeline({
      scrollTrigger: {
        trigger: s, start: "top top", end: "bottom bottom", scrub: 0.8, invalidateOnRefresh: true,
        onRefreshInit: () => { d = delta(); },
      },
      defaults: { ease: "none" },
    });
    tl.to(l, { x: () => d.x, y: () => d.y, scale: () => d.scale, ease: "power2.inOut", duration: LOGO_END }, 0)
      .to(hint.current, { opacity: 0, duration: 0.04 }, 0)
      .to(veil.current, { opacity: 0, duration: LOGO_END }, 0)
      .fromTo(headerItems.current, { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.05 }, LOGO_END - 0.04)
      .fromTo(headerBg.current, { opacity: 0 }, { opacity: 1, duration: 0.05 }, LOGO_END - 0.02);
    const words = slogan.current?.querySelectorAll("[data-word]") ?? [];
    words.forEach((w, i) => {
      tl.fromTo(w, { opacity: 0, y: 30, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.06 }, 0.76 + i * 0.06);
    });
    tl.to({}, { duration: 1 - tl.duration() > 0 ? 1 - tl.duration() : 0 }); // pad to full length

    return () => { v.removeEventListener("loadeddata", onData); st.kill(); tl.scrollTrigger?.kill(); tl.kill(); cancelAnimationFrame(raf); };
  }, [reduce, header]);

  const still = reduce === true;
  const toTop = () => (window.__lenis ? window.__lenis.scrollTo(0) : window.scrollTo({ top: 0, behavior: "smooth" }));

  const menu = (cls: string) => (
    <ul className={cls}>
      {studio.menu.map((m) => (
        <li key={m}><a href="#" className="whitespace-nowrap opacity-85 transition-opacity duration-500 hover:opacity-100">{m}</a></li>
      ))}
    </ul>
  );
  const contacts = (
    <div className="text-[12px] leading-[1.45] text-cream/80">
      <a href={studio.phoneHref} className="block text-[13px] font-medium text-cream">{studio.phone}</a>
      <p>{studio.address}</p>
      <p>{studio.hours}</p>
    </div>
  );

  return (
    <>
      {/* ── header ── */}
      <header className="fixed inset-x-0 top-0 z-50 text-cream">
        <div ref={headerBg} className="absolute inset-0 bg-gradient-to-b from-night/95 to-night/70 backdrop-blur-md" style={still ? undefined : { opacity: 0 }} />
        {header === "left" ? (
          <div className="relative flex items-center gap-6 px-5 py-3 md:px-8 lg:gap-8">
            <div ref={slot} className="h-[34px] w-[118px] shrink-0 md:h-[44px] md:w-[152px]">
              <button aria-label={studio.name} onClick={toTop} className="h-full w-full" />
            </div>
            <div ref={headerItems} className="flex flex-1 items-center justify-end gap-6 lg:gap-8" style={still ? undefined : { opacity: 0 }}>
              {menu("hidden flex-1 flex-nowrap items-center justify-center gap-x-7 whitespace-nowrap text-[14px] xl:flex 2xl:gap-x-9")}
              <div className="hidden xl:block">{contacts}</div>
              <button className="caption xl:hidden" onClick={() => setMenuOpen(true)}>Меню</button>
            </div>
          </div>
        ) : (
          <div className="relative px-5 pb-2 pt-3 md:px-8">
            <div className="grid grid-cols-[1fr_auto_1fr] items-center">
              <div ref={headerItems} className="contents" style={still ? undefined : { opacity: 0 }}>
                <div className="hidden text-[12px] leading-[1.45] text-cream/80 lg:block">
                  <p>{studio.address}</p><p>{studio.hours}</p>
                </div>
                <button className="caption justify-self-start lg:hidden" onClick={() => setMenuOpen(true)}>Меню</button>
              </div>
              <div ref={slot} className="h-[34px] w-[118px] md:h-[56px] md:w-[192px]">
                <button aria-label={studio.name} onClick={toTop} className="h-full w-full" />
              </div>
              <div className="justify-self-end text-right">
                <a href={studio.phoneHref} className="hidden text-[13px] font-medium lg:block">{studio.phone}</a>
                <a href="#contact" className="caption link-underline mt-1 inline-block text-cream/90">Записаться</a>
              </div>
            </div>
            {menu("mt-2 hidden justify-center gap-x-8 border-t border-cream/10 pt-2 text-[14px] lg:flex")}
          </div>
        )}
      </header>

      {/* center-layout items fade with the logo landing too */}
      {header === "center" && !still && <HeaderFade sel={headerItems} />}

      {/* ── flying logo ── */}
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        ref={logo}
        src={asset(studio.logo)}
        alt={studio.name}
        className="pointer-events-none fixed left-1/2 top-[44%] z-[60] w-[78vw] max-w-[760px] will-change-transform md:w-[52vw]"
        style={still ? { display: "none" } : { transformOrigin: "50% 50%", transform: "translate(-50%, -50%)" }}
      />
      {still && (
        // reduced motion: logo simply sits in the header
        // eslint-disable-next-line @next/next/no-img-element
        <img src={asset(studio.logo)} alt="" aria-hidden className="pointer-events-none fixed left-5 top-3 z-[60] h-[34px] md:left-8 md:h-[44px]" />
      )}

      {/* ── pinned hero ── */}
      <section ref={section} id="top" className={`relative bg-night text-cream ${still ? "" : "h-[340vh]"}`}>
        <div className="sticky top-0 h-[100svh] overflow-hidden">
          <div className="stage-edges absolute inset-x-0 bottom-0 top-[12vh] md:top-[10vh]">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={asset(still ? "/media/hero-draft-end.webp" : "/media/hero-draft.webp")} alt="" fetchPriority="high" className="absolute inset-0 h-full w-full object-cover" />
            {!still && (
              <video ref={video} muted playsInline preload="auto" aria-hidden
                className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-700 ${ready ? "opacity-100" : "opacity-0"}`}>
                <source src={asset("/media/hero-draft-720.webm")} type="video/webm" media="(max-width: 767px)" />
                <source src={asset("/media/hero-draft-720.mp4")} type="video/mp4" media="(max-width: 767px)" />
                <source src={asset("/media/hero-draft.webm")} type="video/webm" />
                <source src={asset("/media/hero-draft.mp4")} type="video/mp4" />
              </video>
            )}
            <div aria-hidden className="absolute inset-x-0 bottom-0 h-1/2 bg-gradient-to-t from-night/90 via-night/40 to-transparent" />
          </div>
          {/* dims the closed curtain while the logo is centre stage */}
          <div ref={veil} aria-hidden className="pointer-events-none absolute inset-0 bg-night/55" style={still ? { opacity: 0 } : undefined} />

          <div ref={slogan} className="absolute inset-x-0 bottom-[11vh] px-5 text-center md:bottom-[9vh]">
            <p className="font-light leading-[1.05] tracking-[-0.01em] text-[10.5vw] md:text-[4.6vw]">
              {studio.slogan.map((w, i) => (
                <span key={i} data-word className="inline-block" style={still ? undefined : { opacity: 0 }}>
                  {w}{i < studio.slogan.length - 1 ? " " : ""}
                </span>
              ))}
            </p>
          </div>

          {!still && <p ref={hint} className="caption absolute inset-x-0 bottom-20 text-center text-cream/70 md:bottom-16">листайте</p>}
        </div>
      </section>

      {/* ── text after the animation ── */}
      <section className="bg-wine-deep px-5 py-[14vh] text-cream md:px-[8vw]">
        <div className="mx-auto max-w-3xl space-y-6 text-center">
          {studio.intro.map((t, i) => (
            <Reveal key={i} delay={i * 0.12}><p className="text-[17px] leading-relaxed text-cream/85 md:text-[19px]">{t}</p></Reveal>
          ))}
          <Reveal delay={0.3} className="pt-6"><a href="#contact" className="caption link-underline">Записаться</a></Reveal>
        </div>
      </section>

      {/* ── mobile menu ── */}
      <AnimatePresence>
        {menuOpen && (
          <motion.div className="fixed inset-0 z-[70] flex flex-col bg-night px-5 py-5 text-cream"
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: 0.6, ease: EASE }}>
            <button className="caption self-end" onClick={() => setMenuOpen(false)}>Закрыть</button>
            <ul className="mt-10 space-y-4 text-[26px] font-light">
              {studio.menu.map((m) => <li key={m}><a href="#" onClick={() => setMenuOpen(false)}>{m}</a></li>)}
            </ul>
            <div className="mt-auto">{contacts}</div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}

/** For the centred header the items live in a `display: contents` wrapper, which can't be faded;
 *  fade its children with the same timing instead. */
function HeaderFade({ sel }: { sel: React.RefObject<HTMLDivElement | null> }) {
  useEffect(() => {
    const kids = sel.current ? Array.from(sel.current.children) : [];
    const els = [...kids, ...Array.from(document.querySelectorAll("header ul, header .justify-self-end"))];
    const tw = gsap.fromTo(els, { opacity: 0 }, {
      opacity: 1, ease: "none",
      scrollTrigger: { trigger: "#top", start: () => `top+=${window.innerHeight * 3.4 * (LOGO_END - 0.04)} top`, end: () => `top+=${window.innerHeight * 3.4 * LOGO_END} top`, scrub: 0.8 },
    });
    return () => { tw.scrollTrigger?.kill(); tw.kill(); };
  }, [sel]);
  return null;
}
