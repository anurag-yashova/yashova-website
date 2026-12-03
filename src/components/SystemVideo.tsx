"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";

/** Hero film: 20 seconds, silent, animated. The poster is the first thing
 *  painted; the video is only fetched after the page is idle, and never for
 *  visitors who prefer reduced motion or have Data Saver on. */
export default function SystemVideo() {
  const ref = useRef<HTMLVideoElement>(null);
  const [load, setLoad] = useState(false);
  const [playing, setPlaying] = useState(true);

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
    if (reduce || conn?.saveData) {
      setPlaying(false);
      return;
    }
    const go = () => setLoad(true);
    const w = window as Window & { requestIdleCallback?: (cb: () => void, o?: { timeout: number }) => number };
    if (w.requestIdleCallback) w.requestIdleCallback(go, { timeout: 2500 });
    else setTimeout(go, 1200);
  }, []);

  const toggle = () => {
    const v = ref.current;
    if (!v) return;
    if (v.paused) {
      v.play();
      setPlaying(true);
    } else {
      v.pause();
      setPlaying(false);
    }
  };

  return (
    <div>
      <div className="relative aspect-square w-full overflow-hidden rounded-lg border border-surface-line bg-[#0b0b0c]">
        <Image
          src="/videos/posters/system-hero.webp"
          alt="Animation: ad spend flows down a pipe and leaks out through a slow page, missing tracking, a weak landing page and slow follow-up. Yashova seals every leak, so the money reaches revenue."
          fill
          priority
          sizes="(min-width: 1024px) 520px, 90vw"
          className="object-cover"
        />
        {load && (
          <video
            ref={ref}
            className="absolute inset-0 h-full w-full object-cover"
            src="/videos/system-hero.mp4"
            poster="/videos/posters/system-hero.webp"
            autoPlay
            muted
            loop
            playsInline
            preload="auto"
            aria-hidden="true"
          />
        )}
        <button
          type="button"
          onClick={toggle}
          aria-label={playing ? "Pause animation" : "Play animation"}
          className="absolute bottom-3 left-3 rounded-md border border-white/25 bg-black/60 px-3 py-1.5 font-mono-num text-[11px] uppercase tracking-[0.14em] text-white transition-colors hover:border-white/60 focus-ring"
        >
          {playing ? "Pause" : "Play"}
        </button>
      </div>
      <div className="mt-3 flex items-center justify-between gap-4">
        <p className="font-mono-num text-[11px] uppercase tracking-[0.14em] text-ink-muted">20 seconds. No sound needed.</p>
        <Link href="/ai-audit" className="link-line font-mono-num text-[11px] uppercase tracking-[0.14em] text-ink">
          Get your free audit
        </Link>
      </div>
    </div>
  );
}
