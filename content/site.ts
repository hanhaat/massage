/**
 * ALL site copy and contact data lives in this file.
 * Edit here; components never hard-code text.
 *
 * Items marked  // PLACEHOLDER  are invented and MUST be replaced
 * with real data before launch (name, services, prices, therapists,
 * reviews, address, phone, messengers).
 */

export const brand = {
  name: "студия", // PLACEHOLDER — wordmark shown in nav/footer/title
  city: "Томск",
  description:
    "Студия массажа в Томске. Классический, расслабляющий и лимфодренажный массаж, массаж с горячими полотенцами.", // PLACEHOLDER
};

export const contacts = {
  phoneDisplay: "+7 (900) 000-00-00", // PLACEHOLDER
  phoneHref: "tel:+79000000000", // PLACEHOLDER
  telegram: "https://t.me/username", // PLACEHOLDER
  whatsapp: "https://wa.me/79000000000", // PLACEHOLDER (digits only)
  whatsappPhone: "79000000000", // PLACEHOLDER — used to prefill booking message
  address: "Томск, пр. Ленина, 00", // PLACEHOLDER
  hours: ["Ежедневно 10:00 — 21:00"], // PLACEHOLDER
  // Yandex map centre [lon, lat] — PLACEHOLDER (Tomsk city centre)
  map: { lon: 84.9477, lat: 56.4847, zoom: 15 },
  socials: [
    { label: "Telegram", href: "https://t.me/username" }, // PLACEHOLDER
    { label: "ВКонтакте", href: "https://vk.com/username" }, // PLACEHOLDER
  ],
  /** Optional: POST endpoint for booking form (Formspree, own API, Telegram-bot proxy).
   *  Empty → form opens WhatsApp with a prefilled message. */
  bookingEndpoint: process.env.NEXT_PUBLIC_BOOKING_ENDPOINT ?? "",
};

export const nav = {
  links: [
    { label: "Главная", href: "#top" },
    { label: "О студии", href: "#about" },
    { label: "Услуги", href: "#treatments" },
    { label: "Контакты", href: "#contact" },
  ],
  cta: "Записаться",
  menu: "Меню",
  close: "Закрыть",
};

/** Default hero. New (dark, push-in to hands): "stage" | "window" | "split". Older: "scroll" | "editorial" | "curtain" | "arch" */
export const heroVariant: "introLeft" | "introCenter" | "stage" | "window" | "split" | "scroll" | "editorial" | "curtain" | "arch" = "introLeft";

/** Drafts offered for comparison: /v/1/, /v/2/ (client chose "stage"; these differ by header layout) */
export const heroOptions = [
  { n: 1, id: "introLeft", label: "Лого слева" },
  { n: 2, id: "introCenter", label: "Лого по центру" },
] as const;

/** Real studio data (from the client, 2026-12-10) */
export const studio = {
  name: "Массажная мастерская",
  logo: "/media/logo.png",
  menu: ["О нас", "Услуги и цены", "Спа программы", "Специалисты", "Сертификаты", "Наша студия", "Вакансии", "Контакты"],
  phone: "+7 (953) 921 23 23",
  phoneHref: "tel:+79539212323",
  address: "г. Томск, ул. Вершинина 17А",
  hours: "ежедневно 10:00–21:00",
  slogan: ["Перезагрузим.", "Расслабим.", "Починим."],
  intro: [
    "Пора узнать, каким должен быть идеальный массаж — глубокий, гармоничный, преображающий тело и разум. Добро пожаловать в «Массажную мастерскую», где каждая деталь создана для вашего абсолютного расслабления.",
    "Приходите к нам, чтобы оказаться на настоящем сеансе массажа, где вас ждет полный сервис, как это и должно быть: чистое полотенце, душ, музыка, аромасвечи, масла, кремы и сильные, опытные руки массажиста.",
  ],
};
export const showVariantSwitcher = true; // turn off once the client picks

export const hero = {
  heading: "возвращение к балансу",
  lead: "Оставьте тяжесть мира за дверью. Вы заслуживаете отдыха — ваше тело слушает.",
  subline: "Массаж и телесные практики",
  location: "Томск · ежедневно 10—21", // PLACEHOLDER
  sideNote: "Тёплые руки · тихий свет · время для себя",
};

export const manifesto = {
  text: "Выйдите из шума в пространство, созданное для полного восстановления. Мы снимаем напряжение современной жизни, чтобы вы наконец могли дышать, отдыхать и восстанавливаться.",
};

export const about = {
  heading: "успокоить ум",
  text: "Приглушённый свет, тёплые масла и мастера, которые слышат тело. Мы создали пространство, где можно ни о чём не думать — и выйти другим человеком.",
  link: "Записаться на сеанс",
  imageAlt: "Интерьер студии",
};

export const towel = {
  caption: "Горячие полотенца · медленный ритм",
  play: "Фильм",
  close: "Закрыть",
};

export type Service = {
  title: string;
  duration: string;
  price: string;
  benefit: string;
  media: string; // basename in /media
};

export const treatments: {
  heading: string;
  subline: string;
  items: Service[];
} = {
  heading: "осознанное восстановление",
  subline: "Четыре ритуала — от глубокой проработки до полного расслабления",
  // PLACEHOLDER — all four services, durations and prices
  items: [
    {
      title: "классический массаж спины",
      duration: "60 мин",
      price: "3 500 ₽",
      benefit: "Снимает напряжение в шее, плечах и пояснице",
      media: "s1",
    },
    {
      title: "расслабляющий массаж тела",
      duration: "90 мин",
      price: "5 200 ₽",
      benefit: "Глубокий отдых для нервной системы и сна",
      media: "s2",
    },
    {
      title: "горячие полотенца",
      duration: "75 мин",
      price: "4 600 ₽",
      benefit: "Тепло раскрывает мышцы и успокаивает дыхание",
      media: "s3",
    },
    {
      title: "лимфодренаж",
      duration: "60 мин",
      price: "4 000 ₽",
      benefit: "Лёгкость, меньше отёков, свежий тонус кожи",
      media: "s4",
    },
  ],
};

export const therapists = {
  heading: "мастера",
  subline: "Руки, которым доверяют",
  yearsLabel: (n: number) => `${n} ${plural(n, "год", "года", "лет")} практики`,
  // PLACEHOLDER — names, specialties, years
  items: [
    { name: "анна", specialty: "Классический и спортивный массаж", years: 9, media: "t1" },
    { name: "мария", specialty: "Лимфодренаж и массаж лица", years: 6, media: "t2" },
    { name: "екатерина", specialty: "Расслабляющие и тепловые ритуалы", years: 11, media: "t3" },
  ],
};

export const reviews = {
  label: "Отзывы",
  // PLACEHOLDER — replace with real reviews (with consent)
  items: [
    { quote: "впервые за год я уснула прямо на столе — и это лучший комплимент", author: "Ольга" },
    { quote: "здесь время замедляется. выходишь лёгким и очень спокойным", author: "Дмитрий" },
    { quote: "горячие полотенца — это отдельное удовольствие. вернусь обязательно", author: "Ирина" },
  ],
};

export const booking = {
  heading: "запись",
  subline: "Оставьте контакты — мы перезвоним и подберём время",
  fields: {
    name: "Имя",
    phone: "Телефон",
    service: "Услуга",
    servicePlaceholder: "Выберите услугу",
    datetime: "Дата и время",
  },
  submit: "Отправить заявку",
  sending: "Отправляем…",
  success: "Спасибо. Мы свяжемся с вами в ближайшее время",
  error: "Не удалось отправить. Позвоните нам или напишите в мессенджер",
  or: "Или напишите напрямую",
  consent: "Нажимая кнопку, вы соглашаетесь на обработку персональных данных",
  messageTemplate: (d: { name: string; phone: string; service: string; datetime: string }) =>
    `Здравствуйте! Хочу записаться.\nИмя: ${d.name}\nТелефон: ${d.phone}\nУслуга: ${d.service}\nВремя: ${d.datetime}`,
};

export const footer = {
  addressLabel: "Адрес",
  hoursLabel: "Часы работы",
  socialsLabel: "Соцсети",
  mapTitle: "Карта",
  rights: `© ${new Date().getFullYear()} ${brand.name}. Томск`,
};

function plural(n: number, one: string, few: string, many: string) {
  const m10 = n % 10;
  const m100 = n % 100;
  if (m10 === 1 && m100 !== 11) return one;
  if (m10 >= 2 && m10 <= 4 && (m100 < 10 || m100 >= 20)) return few;
  return many;
}
