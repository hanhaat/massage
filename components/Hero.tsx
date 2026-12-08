import { heroVariant } from "@/content/site";
import HeroArch from "./HeroArch";
import HeroCurtain from "./HeroCurtain";
import HeroEditorial from "./HeroEditorial";
import HeroScroll from "./HeroScroll";
import HeroStage from "./HeroStage";

type V = typeof heroVariant;

/** Default from content/site.ts → heroVariant; /v/[n]/ pages pass an explicit variant */
export default function Hero({ variant = heroVariant }: { variant?: V }) {
  if (variant === "arch") return <HeroArch />;
  if (variant === "curtain") return <HeroCurtain />;
  if (variant === "editorial") return <HeroEditorial />;
  if (variant === "scroll") return <HeroScroll />;
  return <HeroStage layout={variant} />;
}
