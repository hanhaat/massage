"use client";
import { useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { brand, heroVariant, nav } from "@/content/site";
import { EASE } from "@/lib/gsap";

export default function Nav() {
  const [open, setOpen] = useState(false);
  useEffect(() => {
    if (open) window.__lenis?.stop(); else window.__lenis?.start();
  }, [open]);

  return (
    <>
      <motion.header
        className="fixed inset-x-0 top-0 z-50 text-cream mix-blend-difference"
        initial={{ opacity: 0, y: -16 }} animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1.6, ease: EASE, delay: heroVariant === "curtain" ? 3.8 : heroVariant === "arch" ? 2.2 : 0.4 }}
      >
        <nav className="grid grid-cols-[1fr_auto_1fr] items-center px-5 py-5 md:px-10 md:py-7" aria-label="Основная навигация">
          <ul className="caption hidden gap-8 md:flex">
            {nav.links.map((l) => (
              <li key={l.href}><a href={l.href} className="opacity-80 transition-opacity duration-700 hover:opacity-100">{l.label}</a></li>
            ))}
          </ul>
          <button className="caption justify-self-start md:hidden" onClick={() => setOpen(true)} aria-expanded={open}>{nav.menu}</button>
          <a href={`${process.env.NEXT_PUBLIC_BASE_PATH || ""}/`} className="display text-2xl tracking-[0.08em] md:text-3xl">{brand.name}</a>
          <a href="#contact" className="caption link-underline justify-self-end">{nav.cta}</a>
        </nav>
      </motion.header>

      <AnimatePresence>
        {open && (
          <motion.div
            className="fixed inset-0 z-[60] flex flex-col bg-night px-5 py-5 text-cream"
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            transition={{ duration: 0.8, ease: EASE }}
          >
            <button className="caption self-start" onClick={() => setOpen(false)}>{nav.close}</button>
            <ul className="mt-auto mb-[12vh] space-y-4">
              {nav.links.map((l, i) => (
                <motion.li key={l.href}
                  initial={{ opacity: 0, y: 30, filter: "blur(8px)" }}
                  animate={{ opacity: 1, y: 0, filter: "blur(0px)" }}
                  transition={{ duration: 1.1, ease: EASE, delay: 0.1 + i * 0.08 }}>
                  <a href={l.href} onClick={() => setOpen(false)} className="display text-6xl">{l.label}</a>
                </motion.li>
              ))}
            </ul>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
