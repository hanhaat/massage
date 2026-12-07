"use client";
import { motion, useReducedMotion } from "framer-motion";
import { EASE } from "@/lib/gsap";

export default function Reveal({
  children, className, delay = 0, as = "div",
}: { children: React.ReactNode; className?: string; delay?: number; as?: "div" | "section" | "li" }) {
  const reduce = useReducedMotion();
  const M = motion[as];
  if (reduce) return <M className={className}>{children}</M>;
  return (
    <M
      className={className}
      initial={{ opacity: 0, y: 40, filter: "blur(8px)" }}
      whileInView={{ opacity: 1, y: 0, filter: "blur(0px)" }}
      viewport={{ once: true, amount: 0.15 }}
      transition={{ duration: 1.4, ease: EASE, delay }}
    >
      {children}
    </M>
  );
}
