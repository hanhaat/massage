"use client";
import { asset } from "@/lib/asset";
import { useEffect, useRef, useState } from "react";
import { useReducedMotion } from "@/lib/useMedia";

const base = asset("/media/");

/** Photo with graceful fallback: on 404 it disappears and the parent's tone shows. */
export function Photo({
  src, alt = "", className = "", eager = false,
}: { src: string; alt?: string; className?: string; eager?: boolean }) {
  const [failed, setFailed] = useState(false);
  if (failed) return null;
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      src={src.startsWith("/") ? asset(src) : base + src}
      alt={alt}
      loading={eager ? "eager" : "lazy"}
      fetchPriority={eager ? "high" : "auto"}
      decoding="async"
      onError={() => setFailed(true)}
      className={`h-full w-full object-cover ${className}`}
    />
  );
}

type VideoProps = {
  /** basename in /media, e.g. "hero" → hero.webm / hero.mp4 / hero.webp (poster) */
  name: string;
  className?: string;
  mediaClassName?: string;
  eager?: boolean;
  /** show WebP poster underneath (default true) */
  poster?: boolean;
  /** autoplay+loop while visible (default true). false = parent drives via onVideo (scrub). */
  autoPlay?: boolean;
  /** controlled play state (treatment cards). Video loads only once play is first true. */
  play?: boolean;
  onVideo?: (v: HTMLVideoElement | null) => void;
  preload?: "auto" | "metadata" | "none";
  /** fires once first frame is decoded, or when the video is unavailable */
  onReady?: () => void;
};

/**
 * Silent cinematic video.
 * - lazy: sources attach only near viewport (or on first `play`)
 * - mobile gets /media/<name>-720.{webm,mp4} if present, else falls through to full size
 * - missing files → video hides, poster (or blank tone) remains
 * - prefers-reduced-motion → poster only
 */
export function Video({
  name, className = "", mediaClassName = "", eager = false, poster = true,
  autoPlay = true, play, onVideo, preload = "metadata", onReady,
}: VideoProps) {
  const wrap = useRef<HTMLDivElement>(null);
  const vid = useRef<HTMLVideoElement>(null);
  const reduce = useReducedMotion();
  const [near, setNear] = useState(eager);
  const [visible, setVisible] = useState(false);
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
  const controlled = play !== undefined;
  const [armed, setArmed] = useState(false);
  useEffect(() => { if (play) setArmed(true); }, [play]);

  useEffect(() => {
    const el = wrap.current;
    if (!el) return;
    const io = new IntersectionObserver(
      ([e]) => {
        setVisible(e.isIntersecting);
        if (e.isIntersecting) setNear(true);
      },
      { rootMargin: "300px 0px" },
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  const active = reduce === false && !failed && (controlled ? armed : near);

  useEffect(() => { onVideo?.(active ? vid.current : null); }, [active, onVideo]);

  // loadeddata can fire before React hydrates — check readyState too
  useEffect(() => {
    if (active && vid.current && vid.current.readyState >= 2) { setReady(true); onReady?.(); }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [active]);

  useEffect(() => {
    const v = vid.current;
    if (!v || !active) return;
    const shouldPlay = controlled ? !!play && visible : autoPlay && visible;
    if (shouldPlay) v.play().catch(() => {});
    else if (controlled || autoPlay) v.pause();
  }, [active, visible, play, controlled, autoPlay]);

  const show = ready && (!controlled || play);

  return (
    <div ref={wrap} data-cursor="media" className={`relative overflow-hidden ${className}`}>
      {poster && <Photo src={`${name}.webp`} eager={eager} className={mediaClassName} />}
      {active && (
        <video
          ref={vid}
          muted
          playsInline
          loop={autoPlay || controlled}
          preload={preload}
          aria-hidden
          onLoadedData={() => { setReady(true); onReady?.(); }}
          className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-[1400ms] ease-[cubic-bezier(0.22,1,0.36,1)] ${show ? "opacity-100" : "opacity-0"} ${mediaClassName}`}
        >
          <source src={`${base}${name}-720.webm`} type="video/webm" media="(max-width: 767px)" />
          <source src={`${base}${name}-720.mp4`} type="video/mp4" media="(max-width: 767px)" />
          <source src={`${base}${name}.webm`} type="video/webm" />
          <source src={`${base}${name}.mp4`} type="video/mp4" onError={() => { setFailed(true); onReady?.(); }} />
        </video>
      )}
    </div>
  );
}
