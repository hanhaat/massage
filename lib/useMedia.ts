"use client";
import { useEffect, useState } from "react";

/** SSR-safe matchMedia hook. Returns null until mounted. */
export function useMedia(query: string): boolean | null {
  const [match, setMatch] = useState<boolean | null>(null);
  useEffect(() => {
    const mq = window.matchMedia(query);
    const on = () => setMatch(mq.matches);
    on();
    mq.addEventListener("change", on);
    return () => mq.removeEventListener("change", on);
  }, [query]);
  return match;
}

export function useReducedMotion() {
  return useMedia("(prefers-reduced-motion: reduce)");
}
