import { therapists } from "@/content/site";
import { Video } from "./Media";
import Reveal from "./Reveal";

export default function Therapists() {
  return (
    <section className="bg-blush px-5 py-[18vh] md:px-10">
      <Reveal className="mb-[10vh] md:ml-[8.33%]">
        <h2 className="display text-6xl text-ink md:text-8xl">{therapists.heading}</h2>
        <p className="caption mt-5 text-muted">{therapists.subline}</p>
      </Reveal>
      <div className="grid gap-16 md:grid-cols-3 md:gap-8">
        {therapists.items.map((t, i) => (
          <Reveal key={t.media} delay={i * 0.12} className={i === 1 ? "md:mt-[16vh]" : i === 2 ? "md:mt-[6vh]" : ""}>
            {/* "living photo": 3s near-still loop (breathing, blinking) */}
            <Video name={t.media} className="aspect-[3/4] bg-[#e7d6ce]" />
            <h3 className="display mt-6 text-4xl text-ink">{t.name}</h3>
            <p className="caption mt-2 text-ink/80">{t.specialty}</p>
            <p className="caption text-muted">{therapists.yearsLabel(t.years)}</p>
          </Reveal>
        ))}
      </div>
    </section>
  );
}
