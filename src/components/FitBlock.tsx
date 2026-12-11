import Reveal from "@/components/Reveal";

const fit = [
  "You have a website that works, or one we can fix quickly.",
  "You have run ads or funnels before and can share what they cost and what they returned, even when the results were poor.",
  "You have a real offer, with a price and a delivery you stand behind.",
  "You decide quickly and are ready to back growth with a serious monthly budget.",
  "You want a partner who tells you the truth about your numbers.",
];

const notFit = [
  "You want guaranteed results or a promised number of leads in week one.",
  "You are still working out what to sell and want us to find out for you.",
  "You choose an agency on the lowest price.",
  "You want ads only, with no change to the page or the follow-up.",
];

export default function FitBlock() {
  return (
    <section className="mx-auto max-w-6xl px-6 pb-20">
      <Reveal>
        <h2 className="max-w-xl text-3xl font-semibold tracking-tight text-ink md:text-4xl">
          Who we are <span className="hl">for</span>
        </h2>
        <p className="mt-3 max-w-xl text-ink-muted">
          We are selective, because the work only pays off when both sides are serious.
          Here is how to tell whether we are right for each other.
        </p>
      </Reveal>
      <div className="mt-10 grid gap-6 md:grid-cols-[1.2fr_1fr]">
        <Reveal>
          <div className="glass h-full rounded-lg p-7">
            <h3 className="text-lg font-semibold text-ink">A good fit</h3>
            <ul className="mt-4 space-y-3 text-sm leading-relaxed text-ink-muted">
              {fit.map((t) => (
                <li key={t} className="border-b border-surface-line pb-3 last:border-b-0 last:pb-0">{t}</li>
              ))}
            </ul>
          </div>
        </Reveal>
        <Reveal delay={100}>
          <div className="glass h-full rounded-lg p-7">
            <h3 className="text-lg font-semibold text-ink">Probably not a fit</h3>
            <ul className="mt-4 space-y-3 text-sm leading-relaxed text-ink-muted">
              {notFit.map((t) => (
                <li key={t} className="border-b border-surface-line pb-3 last:border-b-0 last:pb-0">{t}</li>
              ))}
            </ul>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
