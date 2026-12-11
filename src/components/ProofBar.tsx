import CountUp from "@/components/CountUp";
import Link from "next/link";
import Reveal from "@/components/Reveal";

/** Swiss grid stat band, replaces decorative marquee with substance.
 *  Four numbers that a prospect actually weighs, on hairline rules. */
const stats = [
  { value: "₹4Cr+", label: "Ad spend managed profitably", note: "Total across our client accounts", href: "/about" },
  { value: "5.5X", label: "ROAS over a 120-day programme", note: "TheAudioLearning: ₹18.6L spent, ₹1.02Cr returned", href: "/case-studies/theaudiolearning" },
  { value: "51%", label: "Cost-per-result reduction", note: "Helping Hands Foundation: ₹175.61 to ₹85.48", href: "/case-studies/helping-hands-foundation" },
  { value: "11,246", label: "Payments captured", note: "Helping Hands Foundation, checked against Razorpay", href: "/case-studies/helping-hands-foundation" },
];

export default function ProofBar() {
  return (
    <section className="border-y border-surface-line">
      <div className="mx-auto grid max-w-6xl grid-cols-1 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((s, i) => (
          <Reveal key={s.label} delay={i * 80}>
            <div className="h-full border-b border-surface-line px-6 py-10 sm:border-b-0 sm:border-r last:border-r-0 lg:px-8 lg:py-14">
              <div className="font-mono-num text-3xl font-semibold tracking-tight text-ink lg:text-4xl">
                <CountUp value={s.value} />
              </div>
              <div className="mt-3 text-sm font-medium leading-snug text-ink">{s.label}</div>
              <div className="mt-1.5 text-xs leading-relaxed text-ink-muted">{s.note}</div>
              <Link href={s.href} className="link-line mt-3 inline-block text-xs font-medium text-ink focus-ring">
                See the source<span className="sr-only"> for {s.label}</span>
              </Link>
            </div>
          </Reveal>
        ))}
      </div>
    </section>
  );
}
