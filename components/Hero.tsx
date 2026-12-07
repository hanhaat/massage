import { heroVariant } from "@/content/site";
import HeroArch from "./HeroArch";
import HeroCurtain from "./HeroCurtain";
import HeroEditorial from "./HeroEditorial";
import HeroScroll from "./HeroScroll";

/** Switch in content/site.ts → heroVariant */
export default function Hero() {
  if (heroVariant === "arch") return <HeroArch />;
  if (heroVariant === "curtain") return <HeroCurtain />;
  if (heroVariant === "editorial") return <HeroEditorial />;
  return <HeroScroll />;
}
