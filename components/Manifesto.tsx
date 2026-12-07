"use client";
import { motion, useReducedMotion } from "framer-motion";
import { manifesto } from "@/content/site";
import { EASE } from "@/lib/gsap";

export default function Manifesto() {
  const reduce = useReducedMotion();
  const words = manifesto.text.split(" ");
  return (
    <section className="bg-night px-6 py-[22vh] text-cream">
      <motion.p
        className="mx-auto max-w-4xl text-center text-[13px] uppercase leading-[2.1] tracking-[0.22em] md:text-[17px]"
        initial={reduce ? false : "hidden"} whileInView="show" viewport={{ once: true, amount: 0.6 }}
        transition={{ staggerChildren: 0.14 }}
      >
        {words.map((w, i) => (
          <motion.span key={i} className="inline-block"
            variants={{ hidden: { opacity: 0.06, filter: "blur(6px)" }, show: { opacity: 1, filter: "blur(0px)" } }}
            transition={{ duration: 1.2, ease: EASE }}>
            {w}{i < words.length - 1 ? " " : ""}
          </motion.span>
        ))}
      </motion.p>
    </section>
  );
}
