"use client";
import { useState } from "react";
import { booking, contacts, treatments } from "@/content/site";
import { Video } from "./Media";
import Reveal from "./Reveal";

type Status = "idle" | "sending" | "ok" | "error";

export default function Booking() {
  const [status, setStatus] = useState<Status>("idle");

  async function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const data = {
      name: String(f.get("name") ?? ""),
      phone: String(f.get("phone") ?? ""),
      service: String(f.get("service") ?? ""),
      datetime: String(f.get("datetime") ?? "").replace("T", " "),
    };
    if (String(f.get("company") ?? "")) return; // honeypot
    if (!contacts.bookingEndpoint) {
      // No backend configured: hand off to WhatsApp with a prefilled message.
      const url = `https://wa.me/${contacts.whatsappPhone}?text=${encodeURIComponent(booking.messageTemplate(data))}`;
      window.open(url, "_blank", "noopener");
      setStatus("ok");
      return;
    }
    setStatus("sending");
    try {
      const r = await fetch(contacts.bookingEndpoint, {
        method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(data),
      });
      setStatus(r.ok ? "ok" : "error");
    } catch { setStatus("error"); }
  }

  const label = "caption block text-cream/60";

  return (
    <section id="contact" className="relative overflow-hidden bg-night px-5 py-[18vh] text-cream md:px-10">
      {/* dim blurred candlelight */}
      <div className="pointer-events-none absolute inset-0 opacity-30" aria-hidden>
        <Video name="candle" className="h-full w-full scale-110 blur-md" />
      </div>

      <div className="relative grid gap-16 md:grid-cols-12 md:gap-8">
        <Reveal className="md:col-span-5">
          <h2 className="display text-7xl md:text-[9rem]">{booking.heading}</h2>
          <p className="caption mt-6 max-w-xs text-cream/70">{booking.subline}</p>
          <p className="caption mt-16 text-cream/50">{booking.or}</p>
          <ul className="caption mt-4 flex flex-wrap gap-x-8 gap-y-3">
            <li><a className="link-underline" href={contacts.telegram} target="_blank" rel="noopener">Telegram</a></li>
            <li><a className="link-underline" href={contacts.whatsapp} target="_blank" rel="noopener">WhatsApp</a></li>
            <li><a className="link-underline" href={contacts.phoneHref}>{contacts.phoneDisplay}</a></li>
          </ul>
        </Reveal>

        <Reveal delay={0.15} className="md:col-span-6 md:col-start-7 md:pt-6">
          <form onSubmit={submit} className="space-y-10" noValidate={false}>
            <label className="block"><span className={label}>{booking.fields.name}</span>
              <input className="field" name="name" required autoComplete="name" /></label>
            <label className="block"><span className={label}>{booking.fields.phone}</span>
              <input className="field" name="phone" type="tel" required autoComplete="tel" inputMode="tel" pattern="[\d\s\-\+\(\)]{7,}" /></label>
            <label className="block"><span className={label}>{booking.fields.service}</span>
              <select className="field" name="service" required defaultValue="">
                <option value="" disabled>{booking.fields.servicePlaceholder}</option>
                {treatments.items.map((s) => <option key={s.media} value={s.title}>{s.title} · {s.duration} · {s.price}</option>)}
              </select></label>
            <label className="block"><span className={label}>{booking.fields.datetime}</span>
              <input className="field" name="datetime" type="datetime-local" /></label>
            <input name="company" tabIndex={-1} autoComplete="off" className="hidden" aria-hidden />

            <div className="flex flex-col gap-6 pt-4 md:flex-row md:items-center md:justify-between">
              <button type="submit" disabled={status === "sending"} className="caption link-underline self-start text-cream disabled:opacity-50">
                {status === "sending" ? booking.sending : booking.submit}
              </button>
              <p className="max-w-[18rem] text-[11px] leading-relaxed text-cream/40">{booking.consent}</p>
            </div>
            <p className="caption min-h-[1.5em] text-cream/80" aria-live="polite">
              {status === "ok" && booking.success}
              {status === "error" && booking.error}
            </p>
          </form>
        </Reveal>
      </div>
    </section>
  );
}
