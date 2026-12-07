import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import "./globals.css";
import { brand } from "@/content/site";
import SmoothScroll from "@/components/SmoothScroll";
import Cursor from "@/components/Cursor";

// Gilroy (licensed by the client). Subset to Latin + Cyrillic, only the weights in use.
const gilroy = localFont({
  src: [
    { path: "./fonts/Gilroy-Light.woff2", weight: "300", style: "normal" },
    { path: "./fonts/Gilroy-Regular.woff2", weight: "400", style: "normal" },
    { path: "./fonts/Gilroy-Medium.woff2", weight: "500", style: "normal" },
  ],
  variable: "--font-gilroy",
  display: "swap",
  fallback: ["system-ui", "Helvetica Neue", "Arial", "sans-serif"],
});

export const metadata: Metadata = {
  title: `${brand.name} — массаж в Томске`,
  description: brand.description,
  openGraph: { title: `${brand.name} — массаж в Томске`, description: brand.description, locale: "ru_RU", type: "website" },
};

export const viewport: Viewport = { themeColor: "#F3E6E0", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ru" className={gilroy.variable}>
      <body>
        <SmoothScroll />
        <Cursor />
        {children}
      </body>
    </html>
  );
}
