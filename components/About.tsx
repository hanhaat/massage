"use client";
import { useEffect, useRef } from "react";
import { about } from "@/content/site";
import { Photo, Video } from "./Media";
import Parallax from "./Parallax";
import Reveal from "./Reveal";
import { gsap } from "@/lib/gsap";

export default function About() {
  const arch = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const mm = gsap.matchMedia();
    mm.add("(prefers-reduced-motion: no-preference)", () => {
      gsap.fromTo(arch.current,
        { clipPath: "inset(40% 0% 0% 0% round 999px 999px 0px 0px)" },
        { clipPath: "inset(0% 0% 0% 0% round 999px 999px 0px 0px)", ease: "none",
          scrollTrigger: { trigger: arch.current, start: "top 95%", end: "bottom 60%", scrub: 1.2 } });
    });
    return () => mm.revert();
  }, []);

  return (
    <section id="about" className="bg-blush px-5 py-[18vh] md:px-10">
      <div className="grid gap-16 md:grid-cols-12 md:gap-8">
        <Reveal className="md:col-span-6">
          <Parallax className="aspect-[4/5.4] bg-[#e7d6ce]">
            <div className="kenburns h-full w-full">
              <Photo src="interior.webp" alt={about.imageAlt} />
            </div>
          </Parallax>
        </Reveal>

        <div className="md:col-span-5 md:col-start-8 md:pt-[22vh]">
          <Reveal><h2 className="display text-6xl text-ink md:text-8xl">{about.heading}</h2></Reveal>
          {/* Signature arch: mask opens 60% → 100% height on scroll */}
          <div ref={arch} className="mt-12 w-[72%] md:ml-[18%]" style={{ clipPath: "inset(0% 0% 0% 0% round 999px 999px 0px 0px)" }}>
            <Video name="arch" className="aspect-[3/4.4] bg-[#e7d6ce]" />
          </div>
          <Reveal className="mt-12 max-w-sm">
            <p className="text-[15px] leading-relaxed text-ink/80">{about.text}</p>
            <a href="#contact" className="caption link-underline mt-8 inline-block text-ink">{about.link}</a>
          </Reveal>
        </div>
      </div>
    </section>
  );
}
