import type { Metadata, Viewport } from "next";
import { Montserrat, Poiret_One } from "next/font/google";
import "./globals.css";
import { brand } from "@/content/site";
import SmoothScroll from "@/components/SmoothScroll";
import Cursor from "@/components/Cursor";

// Thin geometric display with Cyrillic, closest free match to the reference heading
const poiret = Poiret_One({ subsets: ["latin", "cyrillic"], weight: "400", variable: "--font-poiret", display: "swap" });
const montserrat = Montserrat({ subsets: ["latin", "cyrillic"], weight: ["400", "500", "600"], variable: "--font-mont", display: "swap" });

export const metadata: Metadata = {
  title: `${brand.name} — массаж в Томске`,
  description: brand.description,
  openGraph: { title: `${brand.name} — массаж в Томске`, description: brand.description, locale: "ru_RU", type: "website" },
};

export const viewport: Viewport = { themeColor: "#F3E6E0", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ru" className={`${poiret.variable} ${montserrat.variable}`}>
      <body>
        <SmoothScroll />
        <Cursor />
        {children}
      </body>
    </html>
  );
}
