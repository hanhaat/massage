import { brand, contacts, footer } from "@/content/site";

export default function Footer() {
  const { lon, lat, zoom } = contacts.map;
  const map = `https://yandex.ru/map-widget/v1/?ll=${lon}%2C${lat}&z=${zoom}&pt=${lon}%2C${lat}%2Cpm2grm`;
  const h = "caption mb-3 text-cream/45";
  return (
    <footer className="bg-night px-5 pb-8 pt-[14vh] text-cream md:px-10">
      <div className="grid gap-12 border-t border-cream/10 pt-12 md:grid-cols-12 md:gap-8">
        <div className="caption space-y-10 md:col-span-4">
          <div><p className={h}>{footer.addressLabel}</p><p>{contacts.address}</p></div>
          <div><p className={h}>{footer.hoursLabel}</p>{contacts.hours.map((x) => <p key={x}>{x}</p>)}</div>
          <div><p className={h}>{footer.socialsLabel}</p>
            <ul className="flex flex-wrap gap-x-6 gap-y-2">
              {contacts.socials.map((s) => <li key={s.href}><a className="link-underline" href={s.href} target="_blank" rel="noopener">{s.label}</a></li>)}
              <li><a className="link-underline" href={contacts.phoneHref}>{contacts.phoneDisplay}</a></li>
            </ul>
          </div>
        </div>
        <div className="aspect-[16/10] overflow-hidden md:col-span-7 md:col-start-6">
          <iframe
            src={map} title={footer.mapTitle} loading="lazy"
            className="h-full w-full border-0 opacity-70 [filter:grayscale(1)_sepia(0.25)_contrast(0.9)]"
          />
        </div>
      </div>
      <p className="display mt-[12vh] text-center text-[22vw] leading-none text-cream/90 md:text-[16vw]">{brand.name}</p>
      <p className="caption mt-6 text-center text-cream/40">{footer.rights}</p>
    </footer>
  );
}
