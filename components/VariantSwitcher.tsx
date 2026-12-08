import { heroOptions, showVariantSwitcher } from "@/content/site";
import { asset } from "@/lib/asset";

/** Small fixed switcher so the client can compare hero options. */
export default function VariantSwitcher({ current }: { current: number }) {
  if (!showVariantSwitcher) return null;
  return (
    <nav aria-label="Варианты первого экрана"
      className="caption fixed bottom-4 left-1/2 z-[90] flex -translate-x-1/2 items-center gap-1 rounded-full border border-cream/20 bg-night/70 px-2 py-1.5 text-cream backdrop-blur-md">
      <span className="hidden px-2 text-cream/50 md:inline">Вариант</span>
      {heroOptions.map((o) => (
        <a key={o.n} href={asset(`/v/${o.n}/`)}
          className={`whitespace-nowrap rounded-full px-3 py-1 transition-colors duration-500 ${o.n === current ? "bg-cream text-night" : "hover:bg-cream/10"}`}>
          {o.n}<span className="hidden md:inline"> · {o.label}</span>
        </a>
      ))}
    </nav>
  );
}
