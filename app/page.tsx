import Nav from "@/components/Nav";
import Hero from "@/components/Hero";
import VariantSwitcher from "@/components/VariantSwitcher";
import { heroOptions, heroVariant } from "@/content/site";

/** Current scope: first screen. Other sections live in /components, import here to switch on. */
export default function Page() {
  const current = heroOptions.find((o) => o.id === heroVariant)?.n ?? 0;
  return (
    <>
      {!String(heroVariant).startsWith("intro") && <Nav />}
      <main><Hero /></main>
      <VariantSwitcher current={current} />
    </>
  );
}
