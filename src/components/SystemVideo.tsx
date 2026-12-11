"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";

/** Hero film: 30 seconds, animated, no voiceover (on-screen text carries it; sound is optional music). The poster is the first thing
 *  painted; the video is only fetched after the page is idle, and never for
 *  visitors who prefer reduced motion or have Data Saver on. */
export default function SystemVideo() {
  const ref = useRef<HTMLVideoElement>(null);
  const [load, setLoad] = useState(false);
  const [playing, setPlaying] = useState(true);
  const [sound, setSound] = useState(false);

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
    if (reduce || conn?.saveData) {
      const id = setTimeout(() => setPlaying(false), 0);
      return () => clearTimeout(id);
    }
    // The poster is the page's largest paint. Starting the film right away
    // would replace it as the LCP element, so wait for the visitor to move,
    // scroll or touch, or for 5 seconds, whichever comes first.
    let done = false;
    const events = ["pointermove", "pointerdown", "scroll", "keydown", "touchstart"] as const;
    const go = () => {
      if (done) return;
      done = true;
      events.forEach((e) => window.removeEventListener(e, go));
      clearTimeout(timer);
      setLoad(true);
    };
    const timer = setTimeout(go, 5000);
    events.forEach((e) => window.addEventListener(e, go, { passive: true, once: true }));
    return () => {
      done = true;
      clearTimeout(timer);
      events.forEach((e) => window.removeEventListener(e, go));
    };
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

  const toggleSound = () => {
    const v = ref.current;
    if (!v) return;
    if (v.muted) {
      v.muted = false;
      v.currentTime = 0;
      v.play();
      setSound(true);
      setPlaying(true);
    } else {
      v.muted = true;
      setSound(false);
    }
  };

  return (
    <div>
      <div className="relative aspect-square w-full overflow-hidden rounded-lg border border-surface-line bg-[#0b0b0c]">
        <Image
          src="/videos/posters/system-hero.webp"
          alt="Animated film: most businesses do not have a traffic problem, they have a leak. A slow page, a weak message, no tracking and a late reply cost you money. Yashova fixes the whole system: strategy, funnels, landing pages, AI and ads. Numbers you can check, each with a source, such as 5.5X return on ad spend for one client. No hype, just revenue. Get your free audit."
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
        {load && (
          <button
            type="button"
            onClick={toggleSound}
            aria-label={sound ? "Turn sound off" : "Play with sound"}
            className="absolute bottom-3 right-3 rounded-md border border-white/25 bg-black/60 px-3 py-1.5 font-mono-num text-[11px] uppercase tracking-[0.14em] text-white transition-colors hover:border-white/60 focus-ring"
          >
            {sound ? "Sound off" : "Play with sound"}
          </button>
        )}
      </div>
      <div className="mt-3 flex items-center justify-between gap-4">
        <p className="text-sm text-ink-muted">30 seconds. Turn the sound on for the music.</p>
        <Link href="/ai-audit" className="link-line text-sm font-medium text-ink">
          Get your free audit
        </Link>
      </div>
    </div>
  );
}
