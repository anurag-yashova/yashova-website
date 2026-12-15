"use client";

import { useEffect } from "react";
import { bookingEmbedSrc } from "@/lib/booking";
import { track } from "@/lib/track";

/** The booking calendar. It is only shown after someone has filled in the
 *  strategy-call form, and only for visitors outside India. */
export default function BookingFrame() {
  const src = bookingEmbedSrc();

  /* Calendly tells the parent page when a booking is completed. Count it as a
     Schedule event in Meta, so booked calls show up in ad reporting. */
  useEffect(() => {
    if (!src) return;
    function onMessage(e: MessageEvent) {
      if (typeof e.origin === "string" && e.origin.includes("calendly.com") && e.data?.event === "calendly.event_scheduled") {
        track("Schedule", { content_name: "Calendly Strategy Call" });
      }
    }
    window.addEventListener("message", onMessage);
    return () => window.removeEventListener("message", onMessage);
  }, [src]);

  if (!src) return null;
  return (
    <div className="overflow-hidden rounded-lg border border-surface-line">
      <iframe src={src} title="Pick a time for your strategy call" loading="lazy" className="h-[660px] w-full" />
    </div>
  );
}
