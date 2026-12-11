import type { Metadata } from "next";
import { cookies, headers } from "next/headers";
import { COUNTRY_COOKIE } from "@/lib/region";
import PageHero from "@/components/PageHero";
import { MarkTalk } from "@/components/icons";
import Reveal from "@/components/Reveal";
import ContactForm from "@/components/ContactForm";
import BookingEmbed from "@/components/BookingEmbed";
import { pageMeta } from "@/lib/seo";

export const metadata: Metadata = pageMeta({
  title: "Book a Free Strategy Call",
  description:
    "Talk to Yashova about your ads, funnel and lead quality. A real conversation about what is leaking and what to fix first, not a sales pitch.",
  path: "/strategy-call",
});

export default async function StrategyCall() {
  const h = await headers();
  const jar = await cookies();
  const country = h.get("x-vercel-ip-country") ?? jar.get(COUNTRY_COOKIE)?.value ?? "";
  return (
    <>
      <PageHero
        icon={MarkTalk}
        index="06"
        title={<>Let&apos;s discuss your <span className="hl">growth</span></>}
        lead="Tell us where you're losing money on ads, we'll come back with a clear read on what to fix first."
      />

      <section className="mx-auto max-w-5xl px-6 py-16">
        <div className="grid gap-12 lg:grid-cols-2">
          <Reveal>
            <div className="space-y-8">
              <div className="glass rounded-lg p-6">
                <p className="eyebrow">What happens next</p>
                <ol className="mt-4 space-y-3 text-sm leading-relaxed text-ink-muted">
                  <li><span className="font-mono-num text-gold">01</span> You pick a 30-minute slot, or message us.</li>
                  <li><span className="font-mono-num text-gold">02</span> We look at your ads, page and follow-up before we talk, if you share your site.</li>
                  <li><span className="font-mono-num text-gold">03</span> You get a clear read on what is leaking and what to fix first.</li>
                </ol>
                <p className="mt-4 text-sm leading-relaxed text-ink-muted">We reply to every message within one working day.</p>
              </div>
              <div className="glass rounded-lg p-6">
                <p className="eyebrow">Helpful to have ready</p>
                <ul className="mt-4 space-y-3 text-sm leading-relaxed text-ink-muted">
                  <li>Your website link.</li>
                  <li>Any funnels you have run before, and how they went.</li>
                  <li>Past ad numbers: spend, leads or sales, and cost per result. Rough figures are fine.</li>
                </ul>
              </div>
              <div className="glass rounded-lg p-6">
                <p className="eyebrow">How we work together</p>
                <ul className="mt-4 space-y-3 text-sm leading-relaxed text-ink-muted">
                  <li>Most clients start with a monthly retainer that covers ads, funnels and brand direction.</li>
                  <li>Website design, automations and other build work are scoped and quoted separately, so you only pay for what you need.</li>
                  <li>The price depends on your goals and ad budget, so we agree it with you after the call.</li>
                </ul>
              </div>
              <div className="glass card-hover rounded-lg p-6">
                <p className="eyebrow">Call Anytime</p>
                <a href="tel:+919818086846" className="mt-1 block text-xl font-medium text-ink hover:text-gold">
                  +91 981 808 6846
                </a>
              </div>
              <div className="glass card-hover rounded-lg p-6">
                <p className="eyebrow">E-Mail Us</p>
                <a href="mailto:anurag@yashova.com" className="mt-1 block text-xl font-medium text-ink hover:text-gold">
                  anurag@yashova.com
                </a>
              </div>
              <div className="glass card-hover rounded-lg p-6">
                <p className="eyebrow">Visit Us. We&apos;re Here</p>
                <p className="mt-1 text-xl font-medium text-ink">741, Sector-23, Faridabad</p>
              </div>
            </div>
          </Reveal>
          <Reveal delay={120}>
            <BookingEmbed fallback={<ContactForm />} country={country} />
          </Reveal>
        </div>
      </section>
    </>
  );
}
