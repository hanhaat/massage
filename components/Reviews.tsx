"use client";
import { useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { reviews } from "@/content/site";
import { Video } from "./Media";
import Reveal from "./Reveal";
import { EASE } from "@/lib/gsap";

export default function Reviews() {
  const [i, setI] = useState(0);
  const n = reviews.items.length;
  useEffect(() => {
    const t = setInterval(() => setI((x) => (x + 1) % n), 7000);
    return () => clearInterval(t);
  }, [n]);
  const r = reviews.items[i];

  return (
    <section className="bg-blush px-5 pb-[20vh] pt-[8vh] md:px-10" aria-roledescription="carousel">
      <div className="grid items-center gap-16 md:grid-cols-12 md:gap-8">
        <Reveal className="md:col-span-7 md:col-start-2">
          <p className="caption mb-10 text-muted">{reviews.label} · {String(i + 1).padStart(2, "0")} / {String(n).padStart(2, "0")}</p>
          <div className="grid min-h-[16rem] md:min-h-[22rem]" aria-live="polite">
            <AnimatePresence initial={false}>
              <motion.figure key={i} className="col-start-1 row-start-1"
                initial={{ opacity: 0, filter: "blur(6px)" }} animate={{ opacity: 1, filter: "blur(0px)" }}
                exit={{ opacity: 0, filter: "blur(6px)" }} transition={{ duration: 1.6, ease: EASE }}>
                <blockquote className="display text-4xl leading-[1.08] text-ink md:text-6xl">«{r.quote}»</blockquote>
                <figcaption className="caption mt-8 text-ink/70">{r.author}</figcaption>
              </motion.figure>
            </AnimatePresence>
          </div>
        </Reveal>
        <Reveal delay={0.2} className="md:col-span-3 md:col-start-10">
          <Video name="review" className="arch mx-auto aspect-[3/4.3] w-[62%] bg-[#e7d6ce] md:w-full" />
        </Reveal>
      </div>
    </section>
  );
}
