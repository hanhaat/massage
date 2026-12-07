"use client";
import { useEffect } from "react";
import { motion, useMotionValue, useReducedMotion, useSpring, useTransform } from "framer-motion";
import { hero, manifesto } from "@/content/site";
import { Video } from "./Media";
import { EASE } from "@/lib/gsap";

/**
 * Editorial hero (after reference): figures on a seamless blush backdrop, thin display heading
 * on the right, small uppercase lead, dark band underneath.
 * Motion: image develops in (blur 10→0, scale 1.05→1), heading letters sharpen one by one,
 * lead + band text rise softly, idle slow zoom 1→1.03 (24s), desktop mouse parallax.
 * /media/hero.webp = photo (poster); /media/hero.mp4|webm = optional living version on top.
 */
export default function HeroEditorial() {
  const reduce = useReducedMotion();
  const mx = useMotionValue(0), my = useMotionValue(0);
  const sx = useSpring(mx, { stiffness: 30, damping: 20 }), sy = useSpring(my, { stiffness: 30, damping: 20 });
  const ix = useTransform(sx, (v) => v * -12), iy = useTransform(sy, (v) => v * -6);
  const tx = useTransform(sx, (v) => v * 8), ty = useTransform(sy, (v) => v * 5);

  useEffect(() => {
    if (reduce || !matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    const move = (e: PointerEvent) => { mx.set(e.clientX / innerWidth - 0.5); my.set(e.clientY / innerHeight - 0.5); };
    addEventListener("pointermove", move, { passive: true });
    return () => removeEventListener("pointermove", move);
  }, [reduce, mx, my]);

  const words = hero.heading.split(" ");
  let n = 0;
  const T = 0.7, STEP = 0.045;
  const after = T + hero.heading.replace(/ /g, "").length * STEP + 0.2;
  const bandWords = manifesto.text.split(" ");

  return (
    <>
      <section id="top" className="relative h-[100svh] min-h-[600px] overflow-hidden bg-blush md:h-[92vh]">
        {/* image layer: anchored to bottom, edges dissolve into the page */}
        <motion.div className="hero-edges absolute inset-x-0 bottom-0 h-[56%] md:left-[3vw] md:right-auto md:h-[80%] md:w-[70vw]" style={{ x: ix, y: iy }}>
          <motion.div
            className="h-full w-full"
            initial={reduce ? false : { opacity: 0, scale: 1.05, filter: "blur(10px)" }}
            animate={{ opacity: 1, scale: 1, filter: "blur(0px)" }}
            transition={{ duration: 2.2, ease: EASE, delay: 0.1 }}
          >
            <div className={`h-full w-full ${reduce ? "" : "animate-[breathe_24s_ease-in-out_infinite_alternate]"}`}>
              <Video name="hero" eager preload="auto" className="h-full w-full" mediaClassName="object-[8%_100%] md:object-contain md:object-[0%_100%]" />
            </div>
          </motion.div>
        </motion.div>

        {/* text */}
        <motion.div
          className="absolute left-5 right-5 top-[16vh] md:left-auto md:right-[6vw] md:top-[30%]"
          style={{ x: tx, y: ty }}
        >
          <h1 aria-label={hero.heading} className="display text-[12.5vw] leading-[1] text-ink md:whitespace-nowrap md:text-[3.7vw]">
            {words.map((w, wi) => (
              <span key={wi} aria-hidden className="inline-block whitespace-nowrap">
                {[...w].map((ch) => {
                  const d = T + n++ * STEP;
                  return reduce ? <span key={d}>{ch}</span> : (
                    <motion.span key={d} className="inline-block"
                      initial={{ opacity: 0, filter: "blur(12px)" }}
                      animate={{ opacity: 1, filter: "blur(0px)" }}
                      transition={{ duration: 1.4, ease: EASE, delay: d }}>{ch}</motion.span>
                  );
                })}
                {wi < words.length - 1 && <span>&nbsp;</span>}
              </span>
            ))}
          </h1>
          <motion.p
            className="caption mt-5 max-w-[22rem] text-muted md:mt-6"
            initial={reduce ? false : { opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 1.6, ease: EASE, delay: after }}
          >{hero.lead}</motion.p>
        </motion.div>
      </section>

      {/* dark band */}
      <section className="bg-night px-5 py-[9vh] text-cream md:px-[8vw] md:py-[10vh]">
        <motion.p
          className="caption max-w-4xl text-cream/75"
          initial={reduce ? false : "hidden"} whileInView="show" viewport={{ once: true, amount: 0.5 }}
          transition={{ staggerChildren: 0.06 }}
        >
          {bandWords.map((w, i) => (
            <motion.span key={i} className="inline-block"
              variants={{ hidden: { opacity: 0, y: 8, filter: "blur(4px)" }, show: { opacity: 1, y: 0, filter: "blur(0px)" } }}
              transition={{ duration: 1.2, ease: EASE }}>
              {w}{i < bandWords.length - 1 ? " " : ""}
            </motion.span>
          ))}
        </motion.p>
      </section>
    </>
  );
}
