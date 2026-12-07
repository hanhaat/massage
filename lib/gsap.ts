"use client";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

if (typeof window !== "undefined") gsap.registerPlugin(ScrollTrigger);

export { gsap, ScrollTrigger };
export const EASE = [0.22, 1, 0.36, 1] as const;
export const DESKTOP_MOTION = "(min-width: 1024px) and (pointer: fine) and (prefers-reduced-motion: no-preference)";
export const MOBILE_OR_TOUCH = "(max-width: 767px), (pointer: coarse)";
