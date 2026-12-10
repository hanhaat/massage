import Nav from "@/components/Nav";
import Hero from "@/components/Hero";
import VariantSwitcher from "@/components/VariantSwitcher";
import { heroOptions } from "@/content/site";

export const dynamicParams = false;
export function generateStaticParams() {
  return heroOptions.map((o) => ({ n: String(o.n) }));
}

export default async function VariantPage({ params }: { params: Promise<{ n: string }> }) {
  const { n } = await params;
  const opt = heroOptions.find((o) => String(o.n) === n) ?? heroOptions[0];
  return (
    <>
      {!String(opt.id).startsWith("intro") && <Nav />}
      <main><Hero variant={opt.id} /></main>
      <VariantSwitcher current={opt.n} />
    </>
  );
}
