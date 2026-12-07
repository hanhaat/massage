"use client";
import { useEffect, useRef, useState } from "react";
import { treatments, type Service } from "@/content/site";
import { Photo, Video } from "./Media";
import Parallax from "./Parallax";
import Reveal from "./Reveal";
import { useMedia } from "@/lib/useMedia";

function Card({ s, i }: { s: Service; i: number }) {
  const ref = useRef<HTMLDivElement>(null);
  const fine = useMedia("(hover: hover) and (pointer: fine)");
  const [hover, setHover] = useState(false);
  const [centered, setCentered] = useState(false);

  useEffect(() => {
    if (fine !== false || !ref.current) return;
    const io = new IntersectionObserver(([e]) => setCentered(e.isIntersecting), { rootMargin: "-40% 0px -40% 0px" });
    io.observe(ref.current);
    return () => io.disconnect();
  }, [fine]);

  const play = fine ? hover : centered;

  return (
    <Reveal delay={i * 0.12} className={i % 2 === 1 ? "lg:mt-[14vh]" : ""}>
      <h3 className="display mb-5 text-3xl text-muted md:text-[2.1rem] lg:text-cream/75">{s.title}</h3>
      <div ref={ref} onMouseEnter={() => setHover(true)} onMouseLeave={() => setHover(false)}>
        <Parallax className="aspect-[3/4.6] bg-[#2a221e]" amount={4}>
          <div className="relative h-full w-full">
          <Photo src={`${s.media}.webp`} alt={s.title} />
          <div className="absolute inset-0"><Video name={s.media} poster={false} play={play} className="h-full w-full" /></div>
          </div>
        </Parallax>
      </div>
      <div className="caption mt-5 flex justify-between text-ink">
        <span>{s.duration}</span><span>{s.price}</span>
      </div>
      <p className="mt-2 text-[14px] leading-relaxed text-ink/70">{s.benefit}</p>
    </Reveal>
  );
}

export default function Treatments() {
  return (
    <section
      id="treatments"
      className="bg-[linear-gradient(to_bottom,#14100E_0%,#14100E_14%,#F3E6E0_26%)] px-5 pb-[18vh] pt-[18vh] md:px-10 lg:bg-[linear-gradient(to_bottom,#14100E_0%,#14100E_48%,#F3E6E0_86%)]"
    >
      <Reveal className="mb-[12vh] max-w-3xl text-cream">
        <h2 className="display text-[12vw] md:text-[7.5rem]">{treatments.heading}</h2>
        <p className="caption mt-6 text-cream/70">{treatments.subline}</p>
      </Reveal>
      <div className="grid gap-x-6 gap-y-20 sm:grid-cols-2 lg:grid-cols-4">
        {treatments.items.map((s, i) => <Card key={s.media} s={s} i={i} />)}
      </div>
    </section>
  );
}
