# Azaliya95 — Project Specification (CLAUDE.md)

> **Purpose:** Single source of truth for the Azaliya95 website. Written for the developer (Kerim) and for AI assistants that generate pages, sections and code. Keep it updated as decisions change. **Last updated:** 20 Nov 2026

---

## 1. Overview

| Field | Value |
| --- | --- |
| Project name | Azaliya95 — Садовый центр «Азалия» |
| Type | Corporate site / catalog / portfolio |
| Status | Redesign planned. Current live site is WordPress (WooCommerce-style theme) at azaliya95.ru |
| Main language | Russian (UI and content). No i18n planned |
| Client / owner | Хусейн (owner of the garden center) |
| Developer | Kerim @ GrozNet (info@groznet.com, github.com/groznet, groznet.com) |
| Domain | azaliya95.ru |
| Hosting | GitHub Pages (static) |
| Analytics | Yandex Metrika |

### Summary

Садовый центр «Азалия» — питомник декоративных растений и специалист по ландшафтному дизайну в Чеченской Республике, рядом с с. Чечен-Аул. Сайт презентует ассортимент растения, услуги по озеленению и благоустройствт, портфолио проектов и даёт клиентам удобные способы связи.

### Design principle

The site should feel like an **experience, not an information archive**: calm, botanical, editorial, closer to a boutique landscape studio or botanical gallery than a catalog or municipal portal. Fewer links, more atmosphere, imagery first. Full design rules are in §5 — they are enforced and mandatory for all pages.

---

## 2. Business Information

- **Company:** Садовый центр «Азалия»
- **Niche:** садовый питомник, декоративные растения, газоны, деревья и кустарник, ландшафтный дизайн, благоустройство
- **Location:** чеченская Республика, с. чечен-Аул, трасса Ростов-Баку
- **Target audience:** vladel'cy chastnykh domov i dach, landshaftnye dizaynery, organizatsii, kotorym nuzhno ozelenenie territorii
- **Monetization:** none on the site. Informational and promotional only (no cart, no online payments in the new version)

### Business goals

- Present the garden center and its plants
- Showcase landscaping services and completed projects
- Generate customer inquiries
- Build local brand awareness
- Make it easy to contact the center

### Key selling points

- Декоративные растения, деревья, кустарники, газоны
- Ландшафтный дизайн и благоустройство участка
- Свежие поставки напрямую из италии
- Бесплатный выезд дизайнера
- Растения подобраны для местного климата

### Contacts

| Channel | Value |
| --- | --- |
| Phone / WhatsApp | 8 (964) 060-02-00 |
| Email | info@azaliya95.ru |
| Telegram | @azaliya95 (t.me/azaliya95) |
| Instagram | @ozelenenie\_\_95, @ozelenenie\_\_chr |
| VK | azaliya95 |
| YouTube | to be confirmed |
| Address | Чеченская Республика, с. Чечен-Аул, трасса Ростов-Баку |

---

## 3. SEO

- **Primary keywords:** садовый центр, питомник растений, декоративные растения, садовые растения, ландшафтный дизайн, озеленение участка
- **Intent:** transactional and informational
- **Target regions:** Грозный, Чеченская Республика, соседние регионы
- **Notes:** localized Russian content, focus on local services and fresh plant deliveries. Every page needs a unique title, meta description, one H1 and a logical heading hierarchy.

---

## 4. Current Site Audit (WordPress, as of Nov 2026)

### Existing structure

- **Homepage:** header and hero, about, services block (6 items), "why choose us" (6 benefits), contact with Google map, FAQ, sitemap, footer
- **Catalog:** product grid with category list on the side, product tags, recent blog posts, pagination; each product has a detail page
- **Gallery:** about 27 videos uploaded to WordPress, likely to grow
- **Services:** grid of six services, three per row
- **Projects:** only demo projects, not real ones
- **Other pages:** blog, FAQ, contact, refund policy, cart, favorites

### Current six services

1. Ландшафтный дизайн
2. Благоустройство территории
3. Доставка растений и деревьев
4. Посадка растений и деревьев
5. Уход и поддержка
6. Помощь в выборе растений

### Problems found on the live site

- FAQ page and at least one project page still contain lorem ipsum
- Footer lists Moscow as a location
- Copyright still says 2024
- Contact page has leftover template text ("Instagram (если есть)", "Facebook (если есть)")
- Shop features (cart, favorites, refund policy) do not match the new informational-only scope

---

## 5. Design System

**This is the enforced design direction for all pages.** The immersive botanical aesthetic is not optional — every page, section, and component must follow these rules. There is no "clean corporate" fallback.

### Core principle

Design a highly creative, nature-inspired layout for a premium landscaping brand. Avoid traditional straight horizontal layouts. Instead, create a fluid, organic composition with curved, layered shapes that feel like natural terrain, hills, or forest depth.

Every page should feel immersive — as if multiple layers of nature overlap:
- **Background layer:** landscape, trees, sky gradients, subtle texture
- **Midground layer:** text, headings, CTAs — integrated into the environment, never boxed
- **Foreground layer:** leaves, branches, soft organic shapes, decorative SVG silhouettes

Elements should partially overlap and flow into each other, creating depth and intrigue. Sections blend into one another like waves or land contours. Use smooth, asymmetric curves instead of rigid lines. Introduce soft masks, blurred edges, and layered silhouettes inspired by nature.

### Mood

Peaceful, refined, artistic, grounded, emotionally warm. A luxury landscape editorial: asymmetry, overlapping layers, soft section transitions, generous negative space. Avoid rigid grids, harsh contrast, and artificial colors.

### Color palette

Choose colors that best match the botanical, immersive character of the site. The palette should evoke:
- **Greens:** deep forest, moss, olive — rich and natural, not corporate lime or neon
- **Neutrals:** warm beige, sand, linen — earthy, never cold gray
- **Accents:** warm gold or amber tones for highlights and hover states
- **Backgrounds:** off-white or very light warm beige — avoid pure white where it feels clinical

Apply subtle gradients evoking sunlight filtering through leaves. No flat solid blocks of color — always blend, layer, and transition. Dark sections should feel like deep shade under a canopy, not a black UI panel.

### Typography

- **Headings:** Montserrat (semi-bold to bold), large and expressive. For hero and immersive sections, use an elegant serif overlay if it fits the visual layer — open decision: choose one serif (Cormorant Garamond or Playfair Display are good candidates).
- **Body:** Inter, light and airy, `system-ui` as fallback
- **Base size:** 16px; line-height 1.6
- **Rule:** Typography must feel integrated into the natural environment — not boxed in containers. Headings can overlap imagery, sit on gradient overlays, or emerge from organic shapes.

### Layout and structure

- **No rigid grids.** Use CSS clip-path, SVG mask, or border-radius to create curved section edges.
- **Asymmetry is intentional.** Text blocks, images, and decorative elements should not align to a strict 12-column grid.
- **Layered depth.** Use `z-index`, `position: absolute`, and `overflow: hidden` with organic clip shapes to create foreground/midground/background depth.
- **Section transitions:** Sections must blend into each other — use overlapping shapes, wave dividers, or layered SVG silhouettes instead of horizontal lines or abrupt background changes.
- **Negative space is part of the design.** Don't fill every pixel.

### Components

- **Buttons / CTAs:** Rounded, embedded into the layout — not floating artificially. Styled with the accent color or a semi-transparent green overlay. Never a plain rectangular button on a white background.
- **Cards:** Rounded corners, imagery dominant, text minimal. Soft drop shadows or green-tinted borders.
- **Inputs:** Clean, accessible, visible focus state with green ring.
- **Icons:** Botanical-style SVG illustrations preferred for decoration. Font Awesome only for functional UI icons (phone, email, arrow).
- **Dividers:** Wave SVG, leaf silhouette, or organic blob — never `<hr>` with a straight line.

### Motion

Subtle and nature-mimicking — never fast, never mechanical:
- Gentle fade-ins and slow upward reveals on scroll (`IntersectionObserver`)
- Soft parallax: background layers move slower than foreground
- Slight floating animation on decorative leaf/branch elements
- Calm hover states: scale 1.02–1.04, smooth color transitions
- Respect `prefers-reduced-motion` — disable all animation when set

### Imagery

- Close-up botanical photography: macro leaf details, textured stone, wood, soil, linen
- Sunlit garden paths, shadows of branches, dew on grass
- Layer with organic SVG shapes, grain texture overlays, and soft blurred edges
- Background images always use `object-fit: cover` with a soft gradient overlay to ensure text legibility
- Never use stock-looking flat images — always layer them with color overlays

### Accessibility

- Semantic HTML5 throughout
- Sufficient color contrast (WCAG AA minimum) even on gradient overlays
- Keyboard-friendly navigation
- `alt` text on every image
- All motion respects `prefers-reduced-motion`

---

## 6. Pages and URLs

| Page | URL | Notes |
| --- | --- | --- |
| Home | `/` | Hero, about, services, why choose us, contact, FAQ preview |
| Catalog | `/catalog` | All plants, side filters |
| Decorative plants | `/catalog/decorative-plants` | Category |
| Trees and shrubs | `/catalog/trees-shrubs` | Category |
| Lawns and grasses | `/catalog/lawns` | Category |
| Plant | `/catalog/{slug}` | Detail page |
| Services | `/services` | Six services |
| Landscape design | `/services/landscape-design` | Detail |
| Landscaping | `/services/landscaping` | Detail |
| Greening | `/services/greening` | Detail |
| Projects | `/projects` | Portfolio, newest first, sortable |
| Project | `/projects/{year}/{month}/{slug}` | Case with before and after |
| Gallery | `/gallery` | Videos, about 27 and growing |
| Ideas | `/ideas`, `/ideas/{slug}` | Inspiration |
| About | `/about` | Company, mission, advantages |
| Blog | `/blog`, `/blog/{year}/{month}/{slug}` | Articles and news |
| FAQ | `/faq` | Questions |
| Contact | `/contact` | Map, phones, messengers |
| Privacy, Terms | `/privacy`, `/terms` | Legal |

The current site also has a gallery, which the original spec did not list; it is included above. Cart, favorites and refund pages are dropped in the new version.

---

## 7. Technical Stack

**Open decision: Hugo or stay on WordPress.** Kerim maintains the site himself and is leaning toward Hugo. The table below describes the Hugo plan.

| Layer | Technology |
| --- | --- |
| Generator | Hugo (static) |
| Frontend | HTML, TailwindCSS, Alpine.js where it adds value |
| Backend / CMS | None |
| Data | Hugo content files and `data/` JSON |
| Hosting | GitHub Pages |
| Versioning | GitHub |
| Analytics | Yandex Metrika |
| Integrations | WhatsApp, Telegram, VK, Instagram |

### How Hugo maps to the catalog

- Each plant is a content file, for example `content/catalog/rose.md`, with front matter for name, category, tags and image
- Categories and tags are Hugo taxonomies, so category and tag list pages are generated automatically
- Projects and blog posts are dated content, so newest-first ordering is built in
- Sorting by popularity needs a manual `featured` flag, since a static site has no view counts

### Not planned

Live chat, phone integration, CRM, online payments, cart. Chatbot and product reviews are possible later.

---

## 8. Projects Section (portfolio)

The current projects are demo placeholders, not real jobs. The plan is to replace them with real projects, documented by the team on site.

### Plan

- Newest projects appear first, with sorting options (for example by date, or a featured flag for the projects people like most)
- Kerim will agree the process with Хусейн, who runs the business and does not shoot photos himself; he sometimes passes on contacts of people who work with him
- For each job, the team records a **before** photo and an **after** photo, plus optional video and other material
- Real client media needs the client's permission before publishing; confirm this with Хусейн

### Single project page (proposed)

1. Title, location, year
2. Before and after slider as the main visual
3. Short story: what the client wanted, what was done, which plants were used
4. Photo gallery and optional video
5. Services involved, linking to the service pages
6. Call to action to contact the center
7. Related projects

### Project front matter (proposed)

`title`, `date`, `location`, `area`, `services`, `before_image`, `after_image`, `gallery`, `video`, `featured`, `summary`.

---

## 9. Content Rules for AI Generation

- Use only this document as the source of facts; do not invent prices, addresses, phone numbers, plant names or testimonials
- Write original, professional Russian copy; no placeholder or lorem ipsum text
- Natural keyword use; one H1 per page; unique title and meta description
- Reuse shared components (header, footer, cta) by placeholder; never regenerate their contents
- Shared components load asynchronously: initialize all JavaScript, including Alpine.js, once after every component is inserted, in a single init function
- Use Alpine.js only where it helps (menus, accordions, filters, sliders); plain HTML otherwise
- Do not add frameworks or libraries unless asked
- Reuse existing images from `assets/images/`; label any suggested new asset clearly as a future asset with a proposed filename and folder
- Output for page generation: the complete page file only, without explanations

### Asset folders

Images live under `assets/images/`, with a `visuals/` folder for backgrounds, textures, patterns, gradients, shapes, icons, illustrations and decorations, and folders such as `hero/`, `about/`, `services/`, `projects/`, `gallery/`, `blog/`, `contact/`, `logos/`, `favicons/` and `social/`.

---

## 10. Open Decisions

| # | Question | Current thinking |
| --- | --- | --- |
| 1 | Hugo or WordPress | Leaning Hugo; Kerim is the only maintainer |
| 2 | Immersive botanical design or the cleaner corporate palette | Immersive for the homepage; base tokens elsewhere |
| 3 | Heading serif font | Not chosen |
| 4 | Forms: contact form behavior | Not decided. An earlier project file required all forms to be disabled with a 152-FZ notice; confirm whether to keep that rule |
| 5 | YouTube channel and social links | Confirm exact URLs from the live footer |
| 6 | Gallery videos: host on the site, or embed from YouTube | Not decided, since about 27 videos are large for GitHub Pages |
| 7 | Real project media and client permission | To discuss with dХусейн
 |
| 8 | Catalog data: Hugo content files or JSON | Content files preferred |
| 9 | Location wording: Грозный or с. Чечен-Аул | Address is с. Чечен-Аул; Грозный используется как целевая area |
| 10 | Launch date and milestones | Not set |

---

## 11. Maintenance

### Fix on migration

- Remove lorem ipsum from FAQ and project pages
- Remove the Moscow location from the footer
- Update the copyright year
- Remove leftover template text on the contact page
- Drop shop pages (cart, favorites, refunds)

### Future ideas

Chatbot, product reviews, web forms through an external service if needed.

### Timeline

- Project start: 14 Sep 2026
- Spec drafted: 20 Nov 2026
- Launch: not set