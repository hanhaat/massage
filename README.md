# Сайт массажной студии — Томск

Next.js 16 (static export) · Tailwind 4 · Framer Motion · GSAP ScrollTrigger · Lenis.

## Запуск
```bash
npm install
npm run dev      # http://localhost:3000
npm run build    # статический сайт в ./out — залить на любой хостинг (Timeweb, Beget, Netlify, Vercel)
```

## Что редактировать
- **Все тексты, услуги, цены, мастера, отзывы, контакты, название** — `content/site.ts`. Всё, что помечено `// PLACEHOLDER`, выдумано и должно быть заменено.
- **Шрифт** Gilroy (лицензия клиента): Light 300 — заголовки, Regular 400 — текст, Medium 500 — подписи. Файлы в `app/fonts/` (woff2, латиница + кириллица).
- **Вариант первого экрана**: `heroVariant` в `content/site.ts` — "scroll" (видео Kling, шторы открываются скроллом; по умолчанию), "editorial", "curtain", "arch".
- Видео для "scroll" уже лежит в `public/media/hero-scroll*` (1080p/720p, MP4+WebM, GOP 4 для плавной перемотки, постеры WebP).
- **Сейчас на странице только первый экран** (`app/page.tsx`). Остальные секции готовы в `components/` — подключаются импортом.
- **Форма записи**: без бэкенда открывает WhatsApp с готовым текстом заявки. Чтобы заявки приходили на сервер/в Telegram-бота/CRM, задайте `NEXT_PUBLIC_BOOKING_ENDPOINT` (POST JSON: name, phone, service, datetime) при сборке.

## Медиа (`public/media/`)
Если файла нет — блок показывает спокойную цветовую плашку, сайт не ломается.

| Файл | Секция | Что снимать |
|---|---|---|
| `hero.{webm,mp4,webp}` | Hero | массаж спины на бесшовном фоне **#F3E6E0** (края растворяются маской) |
| `interior.webp` | О студии | вертикальное фото интерьера |
| `arch.{webm,mp4,webp}` | О студии | руки на коже, крупно, вертикально (маска-арка) |
| `towel.{webm,mp4,webp}` | Полотенце | тёплое полотенце катится по спине, низкий тёплый свет, широкий кадр |
| `film.{webm,mp4,webp}` | Лайтбокс | фильм о студии 30–60 с (может быть со звуком) |
| `s1…s4.{webm,mp4,webp}` | Услуги | 4 с, вертикально 3:4.6; `.webp` — статичный кадр карточки |
| `t1…t3.{webm,mp4,webp}` | Мастера | «живое фото» 3 с: почти статично, дыхание/моргание |
| `review.{webm,mp4,webp}` | Отзывы | расслабленный клиент с закрытыми глазами |
| `candle.{webm,mp4,webp}` | Запись | свечи, тёмный кадр (идёт с размытием и 30% прозрачностью) |

Мобильные версии (необязательно): `<name>-720.webm` / `<name>-720.mp4` — подхватываются на экранах до 767px.

Требования: без звука, ≤ 4 МБ, 1080p десктоп / 720p мобайл, poster WebP на каждый ролик.

```bash
# 1080p MP4 + WebM + постер. Для towel добавьте -g 6 (короткий GOP), иначе скраб будет дёргаться
ffmpeg -i src.mov -an -vf "scale=-2:1080,fps=25" -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart hero.mp4
ffmpeg -i src.mov -an -vf "scale=-2:1080,fps=25" -c:v libvpx-vp9 -crf 36 -b:v 0 -row-mt 1 hero.webm
ffmpeg -i hero.mp4 -frames:v 1 -q:v 80 hero.webp
# 720p мобильная версия
ffmpeg -i src.mov -an -vf "scale=-2:720,fps=25" -c:v libx264 -crf 27 -pix_fmt yuv420p -movflags +faststart hero-720.mp4
```

## Поведение
- `prefers-reduced-motion` → только постеры, без скраба, без Lenis и Ken Burns.
- Полотенце: десктоп — секция закреплена на 200vh, видео прокручивается скроллом; телефон — обычный цикл.
- Карточки услуг: десктоп — видео по наведению; телефон — когда карточка в центре экрана.
- Курсор-кружок только для мыши.
- Lighthouse (mobile, без медиа): Performance 100, A11y 97, BP 96, SEO 100. С реальными видео перепроверьте — главный риск это вес hero.mp4.
