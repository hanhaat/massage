import type { Metadata, Viewport } from "next";
import { Manrope } from "next/font/google";
import "./globals.css";
import { brand } from "@/content/site";
import SmoothScroll from "@/components/SmoothScroll";
import Cursor from "@/components/Cursor";

// Fallback while Gilroy files are absent (geometric, Cyrillic). Gilroy itself: @font-face in globals.css
const manrope = Manrope({
  subsets: ["latin", "cyrillic"],
  weight: ["200", "300", "400", "500"],
  variable: "--font-fallback",
  display: "swap",
});

export const metadata: Metadata = {
  title: `${brand.name} — массаж в Томске`,
  description: brand.description,
  openGraph: { title: `${brand.name} — массаж в Томске`, description: brand.description, locale: "ru_RU", type: "website" },
};

export const viewport: Viewport = { themeColor: "#F3E6E0", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ru" className={manrope.variable}>
      <body>
        <SmoothScroll />
        <Cursor />
        {children}
      </body>
    </html>
  );
}
