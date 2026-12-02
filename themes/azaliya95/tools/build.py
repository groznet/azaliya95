#!/usr/bin/env python3
"""Azaliya95 static page builder.

Run from anywhere:  python3 tools/build.py

Reads assets/data/*.json and (re)generates:
  /catalog/{category}/            category pages
  /catalog/{slug}/                one page per plant        (assets/data/plants.json)
  /projects/{YYYY}/{MM}/{slug}/   one page per project      (assets/data/projects.json)
  /blog/ and /blog/{YYYY}/{MM}/{slug}/                       (assets/data/blog.json)
  /ideas/ and /ideas/{slug}/                                 (assets/data/ideas.json)
  /privacy/, /terms/ (drafts, noindex), /404.html, /robots.txt, /sitemap.xml

Pages that are written by hand (/, /services, /about, /contact, /faq, /catalog, /projects, /gallery) are not touched.
Generated folders are wiped and rebuilt on every run, so edit the data or this script, not the generated files.
When the site moves to Hugo (CLAUDE.md §7) these templates become layouts and the JSON becomes content/ front matter.
"""
import datetime
import glob
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://azaliya95.ru"
TODAY = datetime.date.today().isoformat()


def esc(s):
    return html.escape(str(s), quote=True)


def load(name):
    p = os.path.join(ROOT, "assets", "data", name)
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    return d if isinstance(d, list) else []


def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)


def fill(tpl, **kw):
    for k, v in kw.items():
        tpl = tpl.replace("@@" + k + "@@", v)
    return tpl


def ymd(d):
    m = re.match(r"(\d{4})-(\d{2})", d or "")
    return (m.group(1), m.group(2)) if m else ("0000", "00")


def ru_date(d):
    months = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]
    try:
        y, m, dd = [int(x) for x in d.split("-")]
        return f"{dd} {months[m - 1]} {y}"
    except Exception:
        return d or ""


CATS = {
    "decorative-plants": dict(name="Декоративные растения", h1a="Декоративные", h1b="растения", icon="fa-leaf",
        title="Декоративные растения — каталог питомника в Чеченской Республике | Азалия",
        desc="Декоративные растения в каталоге садового центра «Азалия»: свежие поставки напрямую из Италии, подбор для местного климата.",
        lead="Растения, которые украшают участок. Свежие поставки напрямую из Италии, подобранные для местного климата.",
        intro="Декоративные растения украшают участок и создают настроение сада. Мы получаем свежие поставки напрямую из Италии и подбираем растения для местного климата."),
    "trees-shrubs": dict(name="Деревья и кустарники", h1a="Деревья", h1b="и кустарники", icon="fa-tree",
        title="Деревья и кустарники — каталог питомника в Чеченской Республике | Азалия",
        desc="Деревья и кустарники в каталоге садового центра «Азалия»: свежие поставки напрямую из Италии, подбор для местного климата, доставка и посадка.",
        lead="Основа сада: деревья и кустарники. Привозим, помогаем выбрать и сажаем.",
        intro="Деревья и кустарники — основа сада. Мы помогаем выбрать их для вашего участка и местного климата, привозим и сажаем."),
    "lawns": dict(name="Газоны и травы", h1a="Газоны", h1b="и травы", icon="fa-spa",
        title="Газоны и травы — каталог питомника в Чеченской Республике | Азалия",
        desc="Газоны и травы в каталоге садового центра «Азалия»: подбор для местного климата, помощь в выборе, озеленение участка.",
        lead="Газоны и травы для ровного зелёного покрытия участка.",
        intro="Газоны и травы делают участок цельным. Подскажем, что подойдёт вашему участку и местному климату."),
}

SVC = {
    "landscape-design": ("Ландшафтный дизайн", "/services/landscape-design"),
    "landscaping": ("Благоустройство территории", "/services/landscaping"),
    "greening": ("Озеленение", "/services/greening"),
    "planting": ("Посадка растений и деревьев", "/services/greening"),
    "delivery": ("Доставка растений и деревьев", "/services#delivery"),
    "care": ("Уход и поддержка", "/services#care"),
    "plant-selection": ("Помощь в выборе растений", "/services#plant-selection"),
}

# ---------------------------------------------------------------- shell
SHELL = '''<!DOCTYPE html>
<html lang="ru" class="scroll-smooth">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>@@TITLE@@</title>
  <meta name="description" content="@@DESC@@">
@@ROBOTS@@  <meta name="theme-color" content="#0e2418">
  <link rel="canonical" href="@@URL@@">
  <meta property="og:type" content="@@OGTYPE@@">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:title" content="@@OGTITLE@@">
  <meta property="og:description" content="@@DESC@@">
  <meta property="og:url" content="@@URL@@">
  <script>document.documentElement.classList.add('js');</script>
  <!-- GENERATED by tools/build.py. Edit the data in assets/data/ or the template, not this file. -->

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Inter:wght@300;400;500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

  <link rel="stylesheet" href="/assets/css/site.css">
@@CSS@@  <link rel="preload" href="/components/header.html" as="fetch" crossorigin>
@@CTAPRELOAD@@  <link rel="preload" href="/components/footer.html" as="fetch" crossorigin>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="/assets/js/tailwind-config.js"></script>
  <script defer src="/assets/js/main.js"></script>
</head>

<body>
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-3 focus:top-3 focus:z-[100] focus:rounded-full focus:bg-linen focus:px-5 focus:py-2 focus:text-forest">К содержимому</a>

  <div data-component="header"></div>

@@BODY@@
@@CTA@@  <div data-component="footer"></div>

@@LD@@
</body>
</html>
'''


def page(url_path, title, desc, body, css=(), ld=None, ogtype="website", cta=True, noindex=False, ogtitle=None):
    css_links = "".join(f'  <link rel="stylesheet" href="/assets/css/{c}">\n' for c in css)
    ld_html = ""
    if ld:
        ld_html = '  <script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n  </script>\n"
    return fill(SHELL, TITLE=esc(title), DESC=esc(desc), URL=esc(SITE + url_path), OGTYPE=ogtype, OGTITLE=esc(ogtitle or title),
                ROBOTS='  <meta name="robots" content="noindex">\n' if noindex else "", CSS=css_links,
                CTAPRELOAD='  <link rel="preload" href="/components/cta.html" as="fetch" crossorigin>\n' if cta else "",
                BODY=body, CTA='  <div data-component="cta"></div>\n' if cta else "", LD=ld_html)


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


# ---------------------------------------------------------------- shared blocks
HERO = '''  <section id="hero" class="relative isolate min-h-[@@MINH@@svh] overflow-hidden text-linen" aria-labelledby="page-title">

    <div class="absolute inset-0 -z-10" aria-hidden="true">
      <div class="sky absolute inset-0"></div>
      <div class="walk absolute inset-0 overflow-hidden" data-zoom="0.14" data-rise="40" data-depth="0.02">
        <img src="/assets/images/hero/garden-path.jpg" alt="Солнечная садовая дорожка между цветущими кустарниками" class="kenburns h-full w-full object-cover opacity-80" fetchpriority="high" onerror="this.remove()">
      </div>
      <div class="photo-shade absolute inset-0"></div>
      <div class="shafts absolute -inset-[15%]"></div>
      <div class="shafts s2 absolute -inset-[15%]"></div>
      <div class="cursor-glow absolute inset-0"></div>
    </div>

    <!-- Foliage panes (approved, kept on every hero) -->
    <div class="walk pane pane-l absolute left-0 top-0 h-[92%] w-[36%] sm:w-[30%] lg:w-[26%]" data-zoom="0.5" data-spread="-170" data-depth="0.12" aria-hidden="true">
      <img src="/assets/images/hero/foliage-left.jpg" alt="Густая листва по левую сторону садовой аллеи" class="h-full w-full object-cover" onerror="this.remove()">
    </div>
    <div class="walk pane pane-r absolute right-0 top-[4%] h-[88%] w-[30%] sm:w-[26%] lg:w-[22%]" data-zoom="0.5" data-spread="170" data-depth="0.12" aria-hidden="true">
      <img src="/assets/images/hero/foliage-right.jpg" alt="Густая листва по правую сторону садовой аллеи" class="h-full w-full object-cover" onerror="this.remove()">
    </div>
@@ARCH@@
    <div id="drifters" class="pointer-events-none absolute inset-0 z-10 overflow-hidden" aria-hidden="true">
      <span class="butterfly fly-a"><i></i><i></i></span>
    </div>

    <div id="main" class="relative z-20 mx-auto flex min-h-[@@MINH@@svh] w-full max-w-[90rem] items-center px-5 pb-40 pt-44 sm:px-8 lg:px-14">
      <div class="walk max-w-3xl text-left" data-rise="-30" data-fade="1.1" data-depth="-0.04">
        <nav aria-label="Хлебные крошки" class="reveal d1 mb-7">
          <ol class="crumbs">@@CRUMBS@@</ol>
        </nav>
        <p class="reveal d2 mb-5 flex items-center gap-3 font-head text-xs font-medium uppercase tracking-[.28em] text-amber sm:text-sm">
          <span class="block h-2.5 w-10 [border-radius:100%_0_100%_0] bg-amber" aria-hidden="true"></span>
          @@EYEBROW@@
        </p>
        <h1 id="page-title" class="font-head font-bold leading-[1.02] tracking-tight" style="text-shadow:0 6px 40px rgba(8,22,14,.6)">
@@H1@@
        </h1>
@@LEAD@@@@BUTTONS@@      </div>
    </div>

    <div class="pointer-events-none absolute inset-0 z-30 overflow-hidden" aria-hidden="true">
      <div class="walk absolute inset-0" data-zoom="1.1" data-spread="0" data-fade="1.4" data-depth="0.5">
        <span class="fg-leaf" style="--r:-20deg;left:-5%;bottom:6%;width:22vmax;height:12vmax;transform:rotate(-20deg)"></span>
        <span class="fg-leaf" style="--r:-55deg;left:-2%;bottom:20%;width:16vmax;height:8vmax;transform:rotate(-55deg);animation-delay:-3s"></span>
        <span class="fg-leaf gold" style="--r:-35deg;left:12%;bottom:-3%;width:12vmax;height:6vmax;transform:rotate(-35deg);animation-delay:-5s"></span>
        <span class="fg-leaf" style="--r:200deg;right:-6%;top:22%;width:20vmax;height:10vmax;transform:rotate(200deg);animation-delay:-2s;transform-origin:100% 0"></span>
        <span class="fg-leaf gold" style="--r:160deg;right:6%;top:8%;width:11vmax;height:5.5vmax;transform:rotate(160deg);animation-delay:-6s;transform-origin:100% 0"></span>
      </div>
    </div>

    <div class="pointer-events-none absolute inset-x-0 bottom-0 z-30 h-[24%] min-h-[8rem]" aria-hidden="true">
      <div class="walk absolute inset-0" data-rise="-20" data-depth="0.1">
        <div class="hill" style="left:-15%;bottom:-60%;width:70%;height:115%;background:linear-gradient(180deg,#c9cf8d,#8fa05a)"></div>
        <div class="hill" style="right:-15%;bottom:-70%;width:80%;height:120%;background:linear-gradient(180deg,#e8dcc3,#d9c79b)"></div>
        <div class="hill" style="left:12%;bottom:-88%;width:75%;height:115%;background:linear-gradient(180deg,#5b7a3f,#2b5232)"></div>
        <div class="hill" style="left:-25%;bottom:-118%;width:150%;height:125%;background:linear-gradient(180deg,#efe6d2,#f6f0e3 40%)"></div>
      </div>
    </div>
@@CUE@@  </section>
'''

ARCH = '''
    <div class="walk absolute bottom-[14%] right-[6%] z-10 hidden w-[11rem] sm:block sm:right-[9%] sm:w-[14rem] lg:right-[16%] lg:w-[min(22vw,20rem)]" data-zoom="0.28" data-rise="-30" data-depth="0.2">
      <div class="floaty relative" style="animation-duration:14s">
        <span class="ring r2" aria-hidden="true"></span>
        <span class="ring" aria-hidden="true"></span>
        <figure class="arch aspect-[3/4.3]">
          <img src="@@SRC@@" alt="@@ALT@@" class="relative z-0 h-full w-full object-cover" onerror="this.remove()">
        </figure>@@CHIP@@
      </div>
    </div>
'''


def hero(crumbs, eyebrow, h1a, h1b, lead="", buttons=(), chip=None, cue="#content", minh=78, big=True, arch=("/assets/images/hero/arch-window.jpg", "Цветущие кустарники в садовом центре «Азалия»"), show_arch=True):
    crumb_html = '<li><a href="/">Главная</a></li>'
    for n, u in crumbs[:-1]:
        crumb_html += f'<li><a href="{u}">{esc(n)}</a></li>'
    crumb_html += f'<li aria-current="page">{esc(crumbs[-1][0])}</li>'
    if big:
        l1, l2 = "text-[2.6rem] sm:text-6xl lg:text-7xl", "text-[3.4rem] sm:text-7xl lg:text-[6rem]"
    else:
        l1, l2 = "text-[1.6rem] sm:text-3xl lg:text-4xl", "text-[2.3rem] sm:text-5xl lg:text-[4rem] leading-[1.08]"
    h1 = ""
    if h1a:
        h1 += f'          <span class="reveal d3 block {l1}">{esc(h1a)}</span>\n'
    h1 += f'          <span class="reveal d4 -mt-1 block text-left font-serif {l2} font-semibold italic"><span class="shimmer">{esc(h1b)}</span></span>'
    lead_html = ""
    if lead:
        lead_html = f'        <p class="reveal d4 mt-7 max-w-lg text-base font-light leading-relaxed text-linen/90 sm:text-lg" style="text-shadow:0 2px 18px rgba(8,22,14,.8)">{esc(lead)}</p>\n'
    btn_html = ""
    if buttons:
        parts = []
        for i, (t, u) in enumerate(buttons):
            if i == 0:
                parts.append(f'          <a href="{u}" class="btn-gold">{esc(t)} <i class="fa-solid fa-arrow-right text-sm" aria-hidden="true"></i></a>')
            else:
                parts.append(f'          <a href="{u}" class="btn-glass">{esc(t)}</a>')
        btn_html = '        <div class="reveal d5 mt-9 flex flex-wrap items-center gap-4">\n' + "\n".join(parts) + "\n        </div>\n"
    chip_html = ""
    if chip:
        chip_html = f'\n        <p class="chip floaty -left-24 top-[18%] hidden lg:flex" style="animation-duration:9s;animation-delay:-2s"><b><i class="fa-solid {chip[0]}" aria-hidden="true"></i></b>{esc(chip[1])}</p>'
    arch_html = fill(ARCH, SRC=arch[0], ALT=esc(arch[1]), CHIP=chip_html) if show_arch else ""
    cue_html = f'''    <a href="{cue}" class="cue absolute bottom-8 left-1/2 z-40 grid h-12 w-12 -translate-x-1/2 place-items-center rounded-[60%_40%_62%_38%/50%_60%_40%_50%] bg-forest/80 text-amber ring-1 ring-amber/30 backdrop-blur transition duration-700 hover:scale-105 focus-visible:outline-none focus-visible:ring-4 focus-visible:ring-amber/60 sm:left-[14%]" aria-label="Прокрутить вниз">
      <i class="fa-solid fa-chevron-down" aria-hidden="true"></i>
    </a>
'''
    return fill(HERO, MINH=str(minh), ARCH=arch_html, CRUMBS=crumb_html, EYEBROW=esc(eyebrow), H1=h1, LEAD=lead_html, BUTTONS=btn_html, CUE=cue_html)


BOT_LIGHT = '''    <div class="pointer-events-none absolute inset-x-0 bottom-0 h-40 sm:h-52" aria-hidden="true">
      <div class="ab-hill" data-par="-0.03" style="left:-10%;bottom:-70%;width:70%;height:120%;background:linear-gradient(180deg,#c9cf8d,#8fa05a)"></div>
      <div class="ab-hill" style="right:-15%;bottom:-85%;width:80%;height:130%;background:linear-gradient(180deg,#e8dcc3,#d9c79b)"></div>
      <div class="ab-hill" style="left:15%;bottom:-100%;width:75%;height:120%;background:linear-gradient(180deg,#5b7a3f,#2b5232)"></div>
    </div>
'''
LIGHT_DECOR = '''    <span class="bokeh" style="left:5%;top:12%;width:10rem;height:10rem;animation-duration:22s" aria-hidden="true"></span>
    <span class="bokeh" style="right:6%;top:50%;width:13rem;height:13rem;animation-duration:27s;animation-delay:-8s" aria-hidden="true"></span>
    <div class="pointer-events-none absolute inset-0 hidden sm:block" aria-hidden="true">
      <span class="hl" data-par="-0.05" style="--r:-200deg;right:-2rem;top:6%;width:9rem;height:4rem;transform-origin:100% 0"></span>
      <span class="hl gold" data-par="-0.08" style="--r:-60deg;left:1rem;top:36%;width:5rem;height:2.2rem;animation-delay:-3s"></span>
    </div>
'''
EYEBROW_LIGHT = '''<p class="rv mb-5 flex items-center gap-3 font-head text-xs font-medium uppercase tracking-[.28em] text-moss sm:text-sm">
            <span class="block h-2.5 w-10 [border-radius:100%_0_100%_0] bg-gradient-to-r from-gold to-amber" aria-hidden="true"></span>@@T@@
          </p>'''


def eyebrow(t):
    return fill(EYEBROW_LIGHT, T=esc(t))


def sv_card(href, name, sub, img_src, i=0, demo=False):
    palettes = [("#b4bf6b", "#4c6a3a", "#17382a"), ("#d9c79b", "#6b7a3f", "#12301f"), ("#f1cf7e", "#5b7a3f", "#0e2418"), ("#9ab05f", "#3f5a37", "#17382a")]
    g = palettes[i % 4]
    r = ["r1", "r2", "r1"][i % 3]
    style = f"background:radial-gradient(ellipse 70% 45% at 30% 25%,{g[0]},transparent 70%),linear-gradient(160deg,{g[1]},{g[2]})"
    img = f'<img src="{esc(img_src)}" alt="{esc(name)}" loading="lazy" onerror="this.remove()">' if img_src else ""
    badge = '<span class="demo-badge">Демо</span>' if demo else ""
    return f'''<div class="rv" style="transition-delay:{min(i, 6) * .08:.2f}s">
          <a href="{href}" class="sv-card {r} aspect-[4/5]" style="{style}">
            {img}
            {badge}
            <span class="sv-go" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>
            <span class="sv-body"><h3 class="font-head text-xl font-semibold leading-snug">{esc(name)}</h3><p class="mt-2 text-sm font-light text-linen/85">{esc(sub)}</p></span>
          </a>
        </div>'''


def prose(blocks):
    out = []
    for b in blocks or []:
        if isinstance(b, str):
            out.append(f"<p>{esc(b)}</p>")
        elif "h" in b:
            out.append(f"<h2>{esc(b['h'])}</h2>")
        elif "ul" in b:
            out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in b["ul"]) + "</ul>")
        elif "ol" in b:
            out.append("<ol>" + "".join(f"<li>{esc(x)}</li>" for x in b["ol"]) + "</ol>")
        elif "quote" in b:
            out.append(f"<blockquote>{esc(b['quote'])}</blockquote>")
    return "\n            ".join(out)


DEMO_NOTE = '<p class="demo-note mt-8">Демонстрационная страница: это образец оформления. Настоящие материалы заменят эту запись.</p>'
PRIVATE_CTA = ""


# ================================================================== CATALOG CATEGORIES
def build_categories():
    for key, c in CATS.items():
        others = [(k, v) for k, v in CATS.items() if k != key]
        other_html = "\n".join(
            f'          <a href="/catalog/{k}" class="fq-chip"><i class="fa-solid {v["icon"]}" aria-hidden="true"></i>{esc(v["name"])}</a>' for k, v in others)
        body = hero([("Каталог", "/catalog"), (c["name"], "")], "Каталог", c["h1a"], c["h1b"], c["lead"],
                    buttons=[("Смотреть растения", "#list"), ("Помощь в выборе", "/services#plant-selection")],
                    chip=(c["icon"], "Свежие поставки из Италии"), cue="#list", minh=74)
        body += f'''
  <!-- =================== LIST =================== -->
  <section id="list" class="cg-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="list-title" x-data="categoryPage('{key}')">
{LIGHT_DECOR}
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="grid items-end gap-8 lg:grid-cols-[1.2fr_1fr] lg:gap-16">
        <div class="text-left">
          {eyebrow("Каталог")}
          <h2 id="list-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl lg:text-6xl" style="transition-delay:.1s">
            {esc(c["h1a"])}
            <span class="block font-serif text-[3rem] font-semibold italic text-moss sm:text-6xl lg:text-[4.6rem]">{esc(c["h1b"])}</span>
          </h2>
        </div>
        <p class="rv max-w-md text-base font-light leading-relaxed text-forest/90 sm:text-lg lg:pb-3" style="transition-delay:.2s">{esc(c["intro"])}</p>
      </div>

      <p class="sr-only" aria-live="polite" x-text="loaded ? ('Найдено растений: ' + list.length) : ''"></p>

      <div class="mt-14 grid gap-x-8 gap-y-12 sm:grid-cols-2 lg:mt-20 lg:grid-cols-4" x-show="list.length" x-cloak>
        <template x-for="(p, i) in list" :key="p.slug">
          <a :href="'/catalog/' + p.slug" class="sv-card aspect-[4/5]" :class="i % 3 === 1 ? 'r2' : 'r1'" :style="fallback(i)">
            <img :src="p.image" :alt="p.name" loading="lazy" onerror="this.remove()">
            <span class="demo-badge" x-show="p.demo">Демо</span>
            <span class="sv-go" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>
            <span class="sv-body"><h3 class="font-head text-lg font-semibold leading-snug" x-text="p.name"></h3><p class="mt-1 text-sm font-light text-linen/85" x-text="p.summary || ''"></p></span>
          </a>
        </template>
      </div>

      <div class="relative mt-12 overflow-hidden p-8 text-linen sm:p-12" style="border-radius:4rem .8rem 4rem .8rem;background:radial-gradient(ellipse 60% 50% at 85% 0%,rgba(234,182,86,.28),transparent 70%),linear-gradient(145deg,#2b5232,#12301f 75%,#0b2016);box-shadow:0 40px 70px -32px rgba(14,36,24,.8),0 0 0 1px rgba(234,182,86,.3)" x-show="loaded && !list.length" x-cloak>
        <p class="font-serif text-2xl italic text-amber">В этой категории пока пусто</p>
        <p class="mt-3 max-w-xl text-base font-light leading-relaxed text-linen/85">Карточки растений скоро появятся. А пока расскажем об ассортименте по телефону или в мессенджерах.</p>
        <div class="mt-7 flex flex-wrap gap-4">
          <a href="tel:+79640600200" class="btn-gold"><i class="fa-solid fa-phone text-sm" aria-hidden="true"></i> 8 (964) 060-02-00</a>
          <a href="https://wa.me/79640600200" target="_blank" rel="noopener" class="btn-glass"><i class="fa-brands fa-whatsapp text-lg" aria-hidden="true"></i> WhatsApp</a>
        </div>
      </div>

      <div class="rv mt-20 text-left">
        <h3 class="font-serif text-3xl font-semibold italic text-moss sm:text-4xl">Другие категории</h3>
        <div class="mt-6 flex flex-wrap gap-4">
{other_html}
          <a href="/catalog" class="fq-chip"><i class="fa-solid fa-seedling" aria-hidden="true"></i>Весь каталог</a>
        </div>
      </div>
    </div>
{BOT_LIGHT}  </section>

  <script>
    /* Category page: lists the plants of one category from /assets/data/plants.json */
    function categoryPage(cat) {{
      return {{
        plants: [], loaded: false,
        init: function () {{
          var self = this;
          fetch('/assets/data/plants.json').then(function (r) {{ return r.ok ? r.json() : []; }})
            .then(function (d) {{ self.plants = Array.isArray(d) ? d : []; }}).catch(function () {{ self.plants = []; }})
            .then(function () {{ self.loaded = true; }});
        }},
        fallback: function (i) {{
          var g = [['#b4bf6b', '#4c6a3a', '#17382a'], ['#d9c79b', '#6b7a3f', '#12301f'], ['#f1cf7e', '#5b7a3f', '#0e2418'], ['#9ab05f', '#3f5a37', '#17382a']][i % 4];
          return 'background:radial-gradient(ellipse 70% 45% at 30% 25%,' + g[0] + ',transparent 70%),linear-gradient(160deg,' + g[1] + ',' + g[2] + ')';
        }},
        get list() {{
          return this.plants.filter(function (p) {{ return p.category === cat; }})
            .sort(function (a, b) {{ return (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || (a.name || '').localeCompare(b.name || '', 'ru'); }});
        }}
      }};
    }}
  </script>
'''
        ld = {"@context": "https://schema.org", "@graph": [
            crumbs_ld([("Главная", "/"), ("Каталог", "/catalog"), (c["name"], f"/catalog/{key}")]),
            {"@type": "CollectionPage", "name": c["name"], "url": f"{SITE}/catalog/{key}", "description": c["desc"]}]}
        write(f"catalog/{key}/index.html", page(f"/catalog/{key}", c["title"], c["desc"], body, css=("catalog.css", "faq.css"), ld=ld))


# ================================================================== PLANT PAGES
def build_plants():
    plants = load("plants.json")
    for i, p in enumerate(plants):
        cat = CATS.get(p.get("category"), None)
        cat_name = cat["name"] if cat else "Растения"
        cat_url = f"/catalog/{p['category']}" if cat else "/catalog"
        name = p["name"]
        url = f"/catalog/{p['slug']}"
        desc_list = p.get("description") or []
        if isinstance(desc_list, str):
            desc_list = [desc_list]
        summary = p.get("summary", "")
        title = f"{name} — {cat_name.lower()} | Азалия"
        meta_desc = (summary or f"{name} в каталоге садового центра «Азалия».") + " Свежие поставки из Италии, подбор для местного климата."
        tags = "".join(f'<span class="tag-chip mr-2">{esc(t)}</span>' for t in p.get("tags", []))
        related = [x for x in plants if x.get("category") == p.get("category") and x["slug"] != p["slug"]][:3]
        rel_html = ""
        if related:
            cards = "\n        ".join(sv_card(f"/catalog/{x['slug']}", x["name"], x.get("summary", ""), x.get("image"), j, x.get("demo")) for j, x in enumerate(related))
            rel_html = f'''
  <section id="related" class="dt-bg2 relative isolate overflow-hidden pb-44 pt-16 sm:pb-52 lg:pt-24" aria-labelledby="related-title">
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="text-left">
        {eyebrow("Из той же категории")}
        <h2 id="related-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl" style="transition-delay:.1s">Смотрите также</h2>
      </div>
      <div class="mt-12 grid gap-8 sm:grid-cols-2 lg:grid-cols-3 lg:gap-10">
        {cards}
      </div>
    </div>
  </section>
'''
        body = hero([("Каталог", "/catalog"), (cat_name, cat_url), (name, "")], cat_name, "", name,
                    p.get("summary", ""), buttons=[("Узнать о наличии", "#plant"), ("В каталог", cat_url)],
                    chip=("fa-leaf", "Свежие поставки из Италии"), cue="#plant", minh=74, big=False,
                    arch=(p.get("image") or "/assets/images/hero/arch-window.jpg", name))
        body += f'''
  <!-- =================== PLANT =================== -->
  <section id="plant" class="dt-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="plant-title">
{LIGHT_DECOR}
    <div class="relative mx-auto grid w-full max-w-[90rem] items-center gap-16 px-5 sm:px-8 lg:grid-cols-[1fr_1.05fr] lg:gap-20 lg:px-14">
      <div class="relative mx-auto w-full max-w-md lg:max-w-none" data-par="0.03">
        <div class="rv rv-l relative">
          <span class="ab-ring" aria-hidden="true"></span>
          <span class="ab-ring r2" aria-hidden="true"></span>
          <figure class="ab-main aspect-[4/5] w-full">
            <img src="{esc(p.get('image', ''))}" alt="{esc(name)}" class="relative z-0 h-full w-full object-cover" loading="lazy" onerror="this.remove()">
          </figure>
          <p class="chip-gold floaty absolute -right-3 top-[8%] sm:-right-8" style="animation-duration:9s"><b><i class="fa-solid fa-leaf" aria-hidden="true"></i></b>{esc(cat_name)}</p>
        </div>
      </div>
      <div class="text-left">
        {eyebrow("О растении")}
        <h2 id="plant-title" class="rv font-head text-3xl font-bold leading-[1.1] tracking-tight text-forest sm:text-4xl lg:text-5xl" style="transition-delay:.1s">{esc(name)}</h2>
        <p class="rv mt-4" style="transition-delay:.15s"><a href="{cat_url}" class="tag-chip mr-2">{esc(cat_name)}</a>{tags}</p>
        <div class="az-prose rv mt-6 max-w-xl" style="transition-delay:.2s">
          {prose(desc_list) or "<p>Описание растения скоро появится.</p>"}
        </div>
        {DEMO_NOTE if p.get("demo") else ""}
        <div class="rv mt-9 flex flex-wrap items-center gap-4" style="transition-delay:.3s">
          <a href="tel:+79640600200" class="btn-forest"><i class="fa-solid fa-phone text-sm" aria-hidden="true"></i> Узнать о наличии</a>
          <a href="https://wa.me/79640600200" target="_blank" rel="noopener" class="dt-link"><i class="fa-brands fa-whatsapp text-lg" aria-hidden="true"></i>Написать в WhatsApp</a>
        </div>
        <ul class="mt-10 grid max-w-xl gap-3 sm:grid-cols-2">
          <li class="rv dt-panel a !p-5" style="transition-delay:.35s"><span class="dt-ico"><i class="fa-solid fa-leaf" aria-hidden="true"></i></span><p class="mt-3 font-head text-sm font-semibold">Свежие поставки напрямую из Италии</p></li>
          <li class="rv dt-panel b !p-5" style="transition-delay:.42s"><span class="dt-ico"><i class="fa-solid fa-seedling" aria-hidden="true"></i></span><p class="mt-3 font-head text-sm font-semibold">Подбор для местного климата</p></li>
        </ul>
      </div>
    </div>
{BOT_LIGHT}  </section>
{rel_html}'''
        ld = {"@context": "https://schema.org", "@graph": [
            crumbs_ld([("Главная", "/"), ("Каталог", "/catalog"), (cat_name, cat_url), (name, url)]),
            {"@type": "WebPage", "name": name, "url": SITE + url, "description": meta_desc}]}
        write(f"catalog/{p['slug']}/index.html", page(url, title, meta_desc, body, css=("catalog.css", "detail.css"), ld=ld, noindex=bool(p.get("demo"))))
    return plants


# ================================================================== PROJECT PAGES
def build_projects():
    projects = load("projects.json")
    projects.sort(key=lambda x: x.get("date", ""), reverse=True)
    for i, p in enumerate(projects):
        y, m = ymd(p.get("date"))
        url = f"/projects/{y}/{m}/{p['slug']}"
        title_full = p["title"]
        meta = " · ".join(x for x in [p.get("location"), y if y != "0000" else "", p.get("area")] if x)
        desc = (p.get("summary") or f"Проект «{title_full}».") + " Фото до и после, использованные растения и услуги."
        svc_links = "".join(
            f'<a href="{SVC[s][1]}" class="dt-link mr-2 mb-2">{esc(SVC[s][0])}</a>' for s in p.get("services", []) if s in SVC)
        plants = p.get("plants") or []
        gal = p.get("gallery") or []
        gal_html = ""
        if gal:
            shots = "\n        ".join(f'<figure class="pj-shot rv" style="transition-delay:{min(j, 6) * .07:.2f}s"><img src="{esc(g)}" alt="{esc(title_full)} — фото {j + 1}" loading="lazy" onerror="this.remove()"></figure>' for j, g in enumerate(gal))
            gal_html = f'''
      <div class="mt-24 text-left">
        <h2 class="rv font-serif text-3xl font-semibold italic text-moss sm:text-4xl">Фотографии</h2>
        <div class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {shots}
        </div>
      </div>'''
        vid_html = ""
        if p.get("video"):
            vid_html = f'''
      <div class="mt-24 text-left">
        <h2 class="rv font-serif text-3xl font-semibold italic text-moss sm:text-4xl">Видео</h2>
        <div class="rv mt-8 aspect-video max-w-4xl overflow-hidden rounded-[3rem_.8rem_3rem_.8rem] shadow-2xl">
          <iframe class="h-full w-full" src="https://www.youtube-nocookie.com/embed/{esc(p['video'])}" title="Видео: {esc(title_full)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
        </div>
      </div>'''
        related = [x for x in projects if x["slug"] != p["slug"]][:2]
        rel_html = ""
        if related:
            cards = []
            for j, x in enumerate(related):
                xy, xm = ymd(x.get("date"))
                cards.append(sv_card(f"/projects/{xy}/{xm}/{x['slug']}", x["title"], x.get("summary", ""), x.get("after_image"), j, x.get("demo")))
            rel_html = f'''
  <section id="related" class="dt-bg2 relative isolate overflow-hidden pb-44 pt-16 sm:pb-52 lg:pt-24" aria-labelledby="related-title">
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="text-left">
        {eyebrow("Другие работы")}
        <h2 id="related-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl" style="transition-delay:.1s">Похожие проекты</h2>
      </div>
      <div class="mt-12 grid max-w-4xl gap-8 sm:grid-cols-2 lg:gap-12">
        {chr(10).join(cards)}
      </div>
      <div class="rv mt-12"><a href="/projects" class="btn-forest">Все проекты <i class="fa-solid fa-arrow-right text-sm" aria-hidden="true"></i></a></div>
    </div>
  </section>
'''
        body = hero([("Проекты", "/projects"), (title_full, "")], "Проект", "", title_full, p.get("summary", ""),
                    buttons=[("Смотреть до и после", "#compare"), ("Обсудить ваш участок", "/contact")],
                    chip=("fa-camera", "Фото до и после"), cue="#compare", minh=74, big=False,
                    arch=(p.get("after_image") or "/assets/images/hero/arch-window.jpg", title_full))
        body += f'''
  <!-- =================== BEFORE / AFTER + STORY =================== -->
  <section id="compare" class="dt-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="compare-title">
{LIGHT_DECOR}
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="grid items-end gap-6 lg:grid-cols-[1.2fr_1fr] lg:gap-16">
        <div class="text-left">
          {eyebrow("До и после")}
          <h2 id="compare-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl lg:text-6xl" style="transition-delay:.1s">
            Было
            <span class="font-serif text-[3rem] font-semibold italic text-moss sm:text-6xl lg:text-[4.6rem]">и стало</span>
          </h2>
        </div>
        <p class="rv text-base font-light leading-relaxed text-forest/90 sm:text-lg lg:pb-3" style="transition-delay:.2s">{esc(meta) if meta else "Проведите по фото, чтобы сравнить участок до и после."}</p>
      </div>
      {DEMO_NOTE if p.get("demo") else ""}

      <!-- Slider: the range input covers the picture, so mouse, touch and keyboard all work -->
      <div class="rv mt-12" style="transition-delay:.1s" x-data="{{ pos: 50 }}">
        <div class="ba aspect-[4/3] w-full sm:aspect-[16/10]">
          <div class="layer" style="background:radial-gradient(ellipse 70% 50% at 50% 30%,#f1cf7e,transparent 70%),linear-gradient(180deg,#8a8a45,#3f5a37 70%,#17382a)"><img src="{esc(p.get('after_image', ''))}" alt="{esc(title_full)} — после" onerror="this.remove()"></div>
          <div class="layer" :style="'clip-path:inset(0 ' + (100 - pos) + '% 0 0)'" style="background:radial-gradient(ellipse 70% 50% at 50% 30%,#d9c79b,transparent 70%),linear-gradient(180deg,#a88a5a,#6e5a3a 70%,#3a2e1f)"><img src="{esc(p.get('before_image', ''))}" alt="{esc(title_full)} — до" onerror="this.remove()"></div>
          <span class="ba-label left-6">До</span>
          <span class="ba-label right-6">После</span>
          <div class="ba-handle" :style="'left:' + pos + '%'"><span><i class="fa-solid fa-arrows-left-right" aria-hidden="true"></i></span></div>
          <input type="range" min="0" max="100" step="1" x-model.number="pos" aria-label="Сравнение: до и после">
        </div>
      </div>

      <div class="mt-24 grid gap-8 lg:grid-cols-3">
        <div class="rv dt-panel a" style="transition-delay:.05s"><span class="dt-ico"><i class="fa-solid fa-comments" aria-hidden="true"></i></span><h3 class="mt-4 font-head text-xl font-semibold">Задача</h3><p class="mt-3 text-base font-light leading-relaxed text-forest/85">{esc(p.get("brief", "Расскажем, чего хотел заказчик."))}</p></div>
        <div class="rv dt-panel b lg:mt-10" style="transition-delay:.15s"><span class="dt-ico"><i class="fa-solid fa-trowel" aria-hidden="true"></i></span><h3 class="mt-4 font-head text-xl font-semibold">Что сделали</h3><p class="mt-3 text-base font-light leading-relaxed text-forest/85">{esc(p.get("done", "Расскажем, что было сделано."))}</p></div>
        <div class="rv dt-panel a" style="transition-delay:.25s"><span class="dt-ico"><i class="fa-solid fa-seedling" aria-hidden="true"></i></span><h3 class="mt-4 font-head text-xl font-semibold">Растения</h3><div class="az-prose mt-3 !text-base">{prose([{"ul": plants}]) if plants else "<p>Список растений появится здесь.</p>"}</div></div>
      </div>
{gal_html}{vid_html}
      <div class="mt-24 text-left">
        <h2 class="rv font-serif text-3xl font-semibold italic text-moss sm:text-4xl">Услуги в проекте</h2>
        <div class="rv mt-6">{svc_links or '<a href="/services" class="dt-link">Все услуги</a>'}</div>
      </div>
    </div>
{BOT_LIGHT}  </section>
{rel_html}'''
        ld = {"@context": "https://schema.org", "@graph": [
            crumbs_ld([("Главная", "/"), ("Проекты", "/projects"), (title_full, url)]),
            {"@type": "WebPage", "name": title_full, "url": SITE + url, "description": desc}]}
        write(f"projects/{y}/{m}/{p['slug']}/index.html", page(url, f"{title_full} — проект | Азалия", desc, body, css=("detail.css",), ld=ld, noindex=bool(p.get("demo"))))
    return projects


# ================================================================== BLOG + IDEAS
def article_pages(kind, items):
    cfg = {"blog": dict(label="Блог", root="/blog", eyebrow="Блог", url=lambda x: f"/blog/{ymd(x['date'])[0]}/{ymd(x['date'])[1]}/{x['slug']}", path=lambda x: f"blog/{ymd(x['date'])[0]}/{ymd(x['date'])[1]}/{x['slug']}"),
           "ideas": dict(label="Идеи", root="/ideas", eyebrow="Идеи", url=lambda x: f"/ideas/{x['slug']}", path=lambda x: f"ideas/{x['slug']}")}[kind]
    items = sorted(items, key=lambda x: x.get("date", ""), reverse=True)
    for x in items:
        url = cfg["url"](x)
        body = hero([(cfg["label"], cfg["root"]), (x["title"], "")], x.get("tag") or cfg["eyebrow"], "", x["title"], "",
                    buttons=[("Читать", "#article")] if kind == "blog" else [("Смотреть идею", "#article")],
                    chip=("fa-calendar", ru_date(x.get("date"))), cue="#article", minh=72, big=False,
                    arch=(x.get("image") or "/assets/images/hero/arch-window.jpg", x["title"]))
        related = [y for y in items if y["slug"] != x["slug"]][:3]
        rel = ""
        if related:
            cards = "\n        ".join(sv_card(cfg["url"](y), y["title"], y.get("summary", ""), y.get("image"), j, y.get("demo")) for j, y in enumerate(related))
            rel = f'''
  <section id="related" class="dt-bg2 relative isolate overflow-hidden pb-44 pt-16 sm:pb-52 lg:pt-24" aria-labelledby="related-title">
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="text-left">
        {eyebrow("Читайте также" if kind == "blog" else "Ещё идеи")}
        <h2 id="related-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl" style="transition-delay:.1s">{"Другие статьи" if kind == "blog" else "Другие идеи"}</h2>
      </div>
      <div class="mt-12 grid gap-8 sm:grid-cols-2 lg:grid-cols-3 lg:gap-10">
        {cards}
      </div>
      <div class="rv mt-12"><a href="{cfg['root']}" class="btn-forest">{"Весь блог" if kind == "blog" else "Все идеи"} <i class="fa-solid fa-arrow-right text-sm" aria-hidden="true"></i></a></div>
    </div>
  </section>
'''
        body += f'''
  <!-- =================== ARTICLE =================== -->
  <section id="article" class="dt-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="article-title">
{LIGHT_DECOR}
    <div class="relative mx-auto grid w-full max-w-[90rem] gap-14 px-5 sm:px-8 lg:grid-cols-[1fr_20rem] lg:px-14">
      <article class="text-left">
        <p class="rv flex flex-wrap items-center gap-3"><span class="tag-chip">{esc(x.get("tag") or cfg["eyebrow"])}</span><time class="font-head text-sm font-medium text-moss" datetime="{esc(x.get("date", ""))}">{esc(ru_date(x.get("date")))}</time></p>
        <h2 id="article-title" class="rv mt-5 font-head text-3xl font-bold leading-[1.1] tracking-tight text-forest sm:text-4xl lg:text-5xl" style="transition-delay:.1s">{esc(x["title"])}</h2>
        {DEMO_NOTE if x.get("demo") else ""}
        <div class="az-prose rv mt-8 max-w-3xl" style="transition-delay:.2s">
            {prose(x.get("body"))}
        </div>
      </article>
      <aside class="lg:pt-24" data-par="-0.02">
        <div class="rv dt-panel a" style="transition-delay:.2s">
          <span class="dt-ico"><i class="fa-solid fa-phone" aria-hidden="true"></i></span>
          <h3 class="mt-4 font-head text-lg font-semibold">Остались вопросы?</h3>
          <p class="mt-2 text-sm font-light leading-relaxed text-forest/85">Позвоните или напишите — подскажем, а дизайнер приедет на участок бесплатно.</p>
          <a href="tel:+79640600200" class="btn-forest mt-5 !px-5 !py-3 !text-sm">8 (964) 060-02-00</a>
        </div>
      </aside>
    </div>
{BOT_LIGHT}  </section>
{rel}'''
        desc = (x.get("summary") or x["title"])
        ld = {"@context": "https://schema.org", "@graph": [
            crumbs_ld([("Главная", "/"), (cfg["label"], cfg["root"]), (x["title"], url)]),
            {"@type": "Article", "headline": x["title"], "datePublished": x.get("date"), "description": desc, "mainEntityOfPage": SITE + url,
             "publisher": {"@type": "Organization", "name": "Садовый центр «Азалия»", "url": SITE + "/"}}]}
        write(cfg["path"](x) + "/index.html", page(url, f"{x['title']} | Азалия", desc, body, css=("detail.css",), ld=ld, ogtype="article", noindex=bool(x.get("demo"))))


def list_page(kind):
    if kind == "blog":
        cfg = dict(root="/blog", file="blog.json", h1a="Блог", h1b="о саде", eyebrow="Читайте", label="Блог",
                   title="Блог — статьи и новости садового центра «Азалия»", desc="Статьи и новости садового центра «Азалия»: растения, питомник, советы по саду.",
                   lead="Статьи и новости о растениях, питомнике и нашем деле.", h2a="Новости и", h2b="советы", chip=("fa-pen-nib", "Новые материалы"),
                   func="blogPage", itemurl="'/blog/' + p.year + '/' + p.month + '/' + p.slug", empty_t="Статьи скоро появятся", empty_p="Мы готовим первые материалы. А пока посмотрите наши услуги или напишите нам.")
    else:
        cfg = dict(root="/ideas", file="ideas.json", h1a="Идеи", h1b="для вашего сада", eyebrow="Вдохновение", label="Идеи",
                   title="Идеи для сада — вдохновение от садового центра «Азалия»", desc="Идеи оформления участка от садового центра «Азалия»: вдохновение для частного дома, дачи и территории организации.",
                   lead="Идеи для вашего участка: смотрите, вдохновляйтесь и обсуждайте с нами.", h2a="Вдохновение", h2b="для участка", chip=("fa-lightbulb", "Идеи для сада"),
                   func="ideasPage", itemurl="'/ideas/' + p.slug", empty_t="Идеи скоро появятся", empty_p="Мы готовим подборку идей. А пока посмотрите наши проекты или напишите нам.")
    body = hero([(cfg["label"], "")], cfg["eyebrow"], cfg["h1a"], cfg["h1b"], cfg["lead"],
                buttons=[("Смотреть", "#items"), ("Связаться с нами", "/contact")], chip=cfg["chip"], cue="#items", minh=74)
    body += f'''
  <!-- =================== LIST =================== -->
  <section id="items" class="cg-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="items-title" x-data="{cfg['func']}()">
{LIGHT_DECOR}
    <div class="relative mx-auto w-full max-w-[90rem] px-5 sm:px-8 lg:px-14">
      <div class="text-left">
        {eyebrow(cfg["label"])}
        <h2 id="items-title" class="rv font-head text-4xl font-bold leading-[1.05] tracking-tight text-forest sm:text-5xl lg:text-6xl" style="transition-delay:.1s">
          {cfg["h2a"]}
          <span class="block font-serif text-[3.2rem] font-semibold italic text-moss sm:text-6xl lg:text-[5rem]">{cfg["h2b"]}</span>
        </h2>
      </div>

      <div class="rv mt-8 flex flex-wrap gap-3" role="group" aria-label="Темы" style="transition-delay:.2s" x-show="tags.length" x-cloak>
        <button type="button" class="fq-chip" :aria-pressed="(tag === 'all').toString()" @click="tag = 'all'"><i class="fa-solid fa-seedling" aria-hidden="true"></i>Все</button>
        <template x-for="t in tags" :key="t"><button type="button" class="fq-chip" :aria-pressed="(tag === t).toString()" @click="tag = t"><i class="fa-solid fa-leaf" aria-hidden="true"></i><span x-text="t"></span></button></template>
      </div>

      <p class="demo-note rv mt-8" x-show="items.some(function (p) {{ return p.demo; }})" x-cloak><strong class="font-semibold">Демонстрационные примеры.</strong> Это образцы оформления карточек: настоящие материалы появятся здесь вместо них.</p>
      <p class="sr-only" aria-live="polite" x-text="loaded ? ('Найдено: ' + list.length) : ''"></p>

      <div class="mt-12 grid gap-x-8 gap-y-12 sm:grid-cols-2 lg:grid-cols-3" x-show="list.length" x-cloak>
        <template x-for="(p, i) in list" :key="p.slug">
          <a :href="{cfg['itemurl']}" class="bl-card" :class="i % 2 ? 'r2' : 'r1'">
            <span class="bl-img" :style="fallback(i)"><img :src="p.image" :alt="p.title" loading="lazy" onerror="this.remove()"><span class="demo-badge" x-show="p.demo">Демо</span></span>
            <span class="block p-6 sm:p-7">
              <span class="tag-chip" x-show="p.tag" x-text="p.tag"></span>
              <span class="mt-3 block font-head text-xl font-semibold leading-snug" x-text="p.title"></span>
              <span class="mt-2 block text-sm font-light leading-relaxed text-forest/80" x-text="p.summary || ''"></span>
              <span class="mt-4 block font-head text-xs font-medium text-moss" x-text="p.dateText"></span>
            </span>
          </a>
        </template>
      </div>

      <div class="relative mt-12 overflow-hidden p-8 text-linen sm:p-12" style="border-radius:4rem .8rem 4rem .8rem;background:radial-gradient(ellipse 60% 50% at 85% 0%,rgba(234,182,86,.28),transparent 70%),linear-gradient(145deg,#2b5232,#12301f 75%,#0b2016);box-shadow:0 40px 70px -32px rgba(14,36,24,.8),0 0 0 1px rgba(234,182,86,.3)" x-show="loaded && !list.length" x-cloak>
        <p class="font-serif text-2xl italic text-amber">{cfg["empty_t"]}</p>
        <p class="mt-3 max-w-xl text-base font-light leading-relaxed text-linen/85">{cfg["empty_p"]}</p>
        <div class="mt-7 flex flex-wrap gap-4"><a href="/services" class="btn-gold">Наши услуги <i class="fa-solid fa-arrow-right text-sm" aria-hidden="true"></i></a></div>
      </div>
    </div>
{BOT_LIGHT}  </section>

  <script>
    /* Reads /assets/data/{cfg['file']}, newest first. */
    function {cfg['func']}() {{
      var months = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
      return {{
        items: [], loaded: false, tag: 'all',
        init: function () {{
          var self = this;
          fetch('/assets/data/{cfg['file']}').then(function (r) {{ return r.ok ? r.json() : []; }})
            .then(function (d) {{
              self.items = (Array.isArray(d) ? d : []).map(function (p) {{
                var m = /^(\\d{{4}})-(\\d{{2}})-(\\d{{2}})/.exec(p.date || '') || [];
                p.year = m[1] || '0000'; p.month = m[2] || '00';
                p.dateText = m[1] ? (parseInt(m[3], 10) + ' ' + months[parseInt(m[2], 10) - 1] + ' ' + m[1]) : '';
                return p;
              }});
            }}).catch(function () {{ self.items = []; }}).then(function () {{ self.loaded = true; }});
        }},
        fallback: function (i) {{
          var g = [['#b4bf6b', '#4c6a3a', '#17382a'], ['#d9c79b', '#6b7a3f', '#12301f'], ['#f1cf7e', '#5b7a3f', '#0e2418'], ['#9ab05f', '#3f5a37', '#17382a']][i % 4];
          return 'background:radial-gradient(ellipse 70% 45% at 30% 25%,' + g[0] + ',transparent 70%),linear-gradient(160deg,' + g[1] + ',' + g[2] + ')';
        }},
        get tags() {{ var seen = {{}}; return this.items.map(function (p) {{ return p.tag; }}).filter(function (t) {{ if (!t || seen[t]) return false; seen[t] = 1; return true; }}); }},
        get list() {{ var tag = this.tag; return this.items.filter(function (p) {{ return tag === 'all' || p.tag === tag; }}).sort(function (a, b) {{ return String(b.date).localeCompare(String(a.date)); }}); }}
      }};
    }}
  </script>
'''
    ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Главная", "/"), (cfg["label"], cfg["root"])]),
          {"@type": "CollectionPage", "name": cfg["title"], "url": SITE + cfg["root"], "description": cfg["desc"]}]}
    write(cfg["root"].strip("/") + "/index.html", page(cfg["root"], cfg["title"], cfg["desc"], body, css=("catalog.css", "faq.css", "detail.css"), ld=ld))


# ================================================================== LEGAL + 404
LEGAL_BANNER = '''      <p class="demo-note rv"><strong class="font-semibold">Черновик.</strong> Этот текст — шаблон для проверки юристом. Перед публикацией заполните данные оператора в квадратных скобках, сверьте формулировки с требованиями 152-ФЗ и уберите метку noindex.</p>'''


def legal_page(slug, title, h1b, desc, sections):
    secs = "\n".join(f"<h2>{esc(h)}</h2>\n            " + "\n            ".join(blocks) for h, blocks in sections)
    body = hero([(title, "")], "Документы", "", h1b, "", buttons=[("Читать", "#doc")], cue="#doc", minh=56, big=False, show_arch=False)
    body += f'''
  <section id="doc" class="dt-bg relative isolate overflow-hidden pb-48 pt-20 sm:pb-56 lg:pt-28" aria-labelledby="doc-title">
{LIGHT_DECOR}
    <div class="relative mx-auto w-full max-w-4xl px-5 sm:px-8 lg:px-14">
      <div class="text-left">
        {eyebrow("Редакция от 21 ноября 2026")}
        <h2 id="doc-title" class="rv font-head text-3xl font-bold leading-[1.1] tracking-tight text-forest sm:text-4xl lg:text-5xl" style="transition-delay:.1s">{esc(title)}</h2>
{LEGAL_BANNER}
        <div class="az-prose rv mt-8" style="transition-delay:.2s">
            {secs}
        </div>
      </div>
    </div>
{BOT_LIGHT}  </section>
'''
    write(f"{slug}/index.html", page(f"/{slug}", f"{title} | Азалия", desc, body, css=("detail.css",), noindex=True, cta=False,
          ld={"@context": "https://schema.org", "@graph": [crumbs_ld([("Главная", "/"), (title, f"/{slug}")])]}))


def build_legal():
    P = lambda t: f"<p>{t}</p>"
    legal_page("privacy", "Политика конфиденциальности", "Политика конфиденциальности",
        "Как садовый центр «Азалия» обрабатывает персональные данные посетителей сайта azaliya95.ru.", [
        ("1. Общие положения", [
            P("Настоящая политика описывает, как садовый центр «Азалия» (далее — «Центр») обрабатывает персональные данные посетителей сайта azaliya95.ru в соответствии с Федеральным законом от 27.07.2006 № 152-ФЗ «О персональных данных»."),
            P("Оператор персональных данных: <strong>[полное наименование или ФИО, ИНН/ОГРНИП]</strong>. Адрес: Чеченская Республика, с. Чечен-Аул, трасса Ростов-Баку. Почта для обращений: <a href=\"mailto:info@azaliya95.ru\">info@azaliya95.ru</a>.")]),
        ("2. Какие данные могут обрабатываться", [
            P("На сайте нет форм заявок и онлайн-оплаты. Данные могут поступать к нам, когда вы сами связываетесь с нами по телефону, в мессенджерах или по почте: имя, номер телефона, имя пользователя в мессенджере и содержание вашего обращения."),
            P("Кроме того, сервисы аналитики (Яндекс Метрика) могут собирать технические данные: файлы cookie, IP-адрес, сведения о браузере и устройстве, действия на сайте.")]),
        ("3. Цели обработки", ["<ul><li>ответить на ваше обращение;</li><li>договориться о выезде дизайнера и об услугах;</li><li>улучшать сайт и понимать, какие страницы интересны посетителям.</li></ul>"]),
        ("4. Основания обработки", [P("Мы обрабатываем данные на основании вашего согласия, которое вы выражаете, обращаясь к нам, и в иных случаях, предусмотренных законом.")]),
        ("5. Файлы cookie и сторонние сервисы", [
            P("Сайт использует сервис Яндекс Метрика. Страницы с картой подгружают Google Карты, а при просмотре видео — YouTube. Эти сервисы обрабатывают данные по своим правилам. Вы можете отключить cookie в настройках браузера."),
            P("<strong>[Если подключён баннер согласия на cookie, опишите его работу здесь.]</strong>")]),
        ("6. Передача данных", [P("Мы не продаём персональные данные. Данные могут передаваться только сервисам, перечисленным выше, и по требованию закона уполномоченным органам.")]),
        ("7. Хранение и защита", [P("Мы храним данные не дольше, чем нужно для целей обработки, и принимаем разумные меры, чтобы защитить их от потери и неправомерного доступа. <strong>[Уточните сроки хранения.]</strong>")]),
        ("8. Ваши права", [P("Вы вправе запросить сведения о своих данных, потребовать их уточнения или удаления и отозвать согласие. Для этого напишите на <a href=\"mailto:info@azaliya95.ru\">info@azaliya95.ru</a>.")]),
        ("9. Изменения", [P("Мы можем обновлять эту политику. Актуальная редакция всегда размещена на этой странице.")])])
    legal_page("terms", "Условия использования", "Условия использования",
        "Условия использования сайта садового центра «Азалия» (azaliya95.ru).", [
        ("1. Общие положения", [P("Сайт azaliya95.ru принадлежит садовому центру «Азалия» (<strong>[полное наименование или ФИО, ИНН/ОГРНИП]</strong>). Используя сайт, вы соглашаетесь с этими условиями.")]),
        ("2. Информационный характер сайта", [
            P("Сайт носит информационный характер: на нём нет корзины и онлайн-оплаты. Сведения об ассортименте, услугах и условиях не являются публичной офертой. Наличие растений, сроки и условия уточняйте по телефону <a href=\"tel:+79640600200\">8 (964) 060-02-00</a> или в мессенджерах.")]),
        ("3. Материалы сайта", [P("Тексты, фотографии, видео и оформление сайта принадлежат Центру или используются с разрешения правообладателей. Копирование и распространение допускаются только с письменного согласия Центра, если иное не предусмотрено законом.")]),
        ("4. Ссылки на сторонние сервисы", [P("На сайте могут быть ссылки на сторонние сервисы: мессенджеры, социальные сети, карты и видеохостинги. Центр не отвечает за их содержание и правила.")]),
        ("5. Ответственность", [P("Мы стараемся поддерживать сведения на сайте актуальными, но не гарантируем их полноту и отсутствие ошибок. Внешний вид растений на фото может отличаться от натуральных образцов.")]),
        ("6. Применимое право", [P("К этим условиям применяется право Российской Федерации.")]),
        ("7. Контакты", [P("Чеченская Республика, с. Чечен-Аул, трасса Ростов-Баку. Телефон: <a href=\"tel:+79640600200\">8 (964) 060-02-00</a>. Почта: <a href=\"mailto:info@azaliya95.ru\">info@azaliya95.ru</a>.")])])


def build_404():
    body = '''  <section id="hero" class="relative isolate min-h-[100svh] overflow-hidden text-linen" aria-labelledby="page-title">
    <div class="absolute inset-0 -z-10" aria-hidden="true">
      <div class="sky absolute inset-0"></div>
      <div class="walk absolute inset-0 overflow-hidden" data-zoom="0.14" data-rise="40" data-depth="0.02">
        <img src="/assets/images/hero/garden-path.jpg" alt="" class="kenburns h-full w-full object-cover opacity-80" onerror="this.remove()">
      </div>
      <div class="photo-shade absolute inset-0"></div>
      <div class="shafts absolute -inset-[15%]"></div>
      <div class="cursor-glow absolute inset-0"></div>
    </div>
    <div class="walk pane pane-l absolute left-0 top-0 h-[92%] w-[36%] sm:w-[30%] lg:w-[26%]" data-zoom="0.5" data-spread="-170" data-depth="0.12" aria-hidden="true">
      <img src="/assets/images/hero/foliage-left.jpg" alt="" class="h-full w-full object-cover" onerror="this.remove()">
    </div>
    <div class="walk pane pane-r absolute right-0 top-[4%] h-[88%] w-[30%] sm:w-[26%] lg:w-[22%]" data-zoom="0.5" data-spread="170" data-depth="0.12" aria-hidden="true">
      <img src="/assets/images/hero/foliage-right.jpg" alt="" class="h-full w-full object-cover" onerror="this.remove()">
    </div>
    <div id="drifters" class="pointer-events-none absolute inset-0 z-10 overflow-hidden" aria-hidden="true"><span class="butterfly fly-a"><i></i><i></i></span></div>

    <div id="main" class="relative z-20 mx-auto flex min-h-[100svh] w-full max-w-[90rem] items-center px-5 pb-32 pt-44 sm:px-8 lg:px-14">
      <div class="max-w-2xl text-left">
        <p class="reveal d2 mb-5 flex items-center gap-3 font-head text-xs font-medium uppercase tracking-[.28em] text-amber sm:text-sm"><span class="block h-2.5 w-10 [border-radius:100%_0_100%_0] bg-amber" aria-hidden="true"></span>Ошибка 404</p>
        <h1 id="page-title" class="font-head font-bold leading-[1.02] tracking-tight" style="text-shadow:0 6px 40px rgba(8,22,14,.6)">
          <span class="reveal d3 block text-[2.6rem] sm:text-6xl lg:text-7xl">Здесь пока</span>
          <span class="reveal d4 -mt-1 block font-serif text-[3.4rem] font-semibold italic sm:text-7xl lg:text-[6rem]"><span class="shimmer">ничего не выросло</span></span>
        </h1>
        <p class="reveal d4 mt-7 max-w-lg text-base font-light leading-relaxed text-linen/90 sm:text-lg" style="text-shadow:0 2px 18px rgba(8,22,14,.8)">Такой страницы нет или она переехала. Вернитесь на главную или посмотрите наши услуги и каталог.</p>
        <div class="reveal d5 mt-9 flex flex-wrap items-center gap-4">
          <a href="/" class="btn-gold">На главную <i class="fa-solid fa-arrow-right text-sm" aria-hidden="true"></i></a>
          <a href="/services" class="btn-glass">Услуги</a>
          <a href="/catalog" class="btn-glass">Каталог</a>
        </div>
      </div>
    </div>

    <div class="pointer-events-none absolute inset-0 z-30 overflow-hidden" aria-hidden="true">
      <span class="fg-leaf" style="--r:-20deg;left:-5%;bottom:6%;width:22vmax;height:12vmax;transform:rotate(-20deg)"></span>
      <span class="fg-leaf gold" style="--r:-35deg;left:12%;bottom:-3%;width:12vmax;height:6vmax;transform:rotate(-35deg);animation-delay:-5s"></span>
      <span class="fg-leaf" style="--r:200deg;right:-6%;top:22%;width:20vmax;height:10vmax;transform:rotate(200deg);animation-delay:-2s;transform-origin:100% 0"></span>
    </div>
    <div class="pointer-events-none absolute inset-x-0 bottom-0 z-30 h-[18%] min-h-[6rem]" aria-hidden="true">
      <div class="hill" style="left:-15%;bottom:-60%;width:70%;height:115%;background:linear-gradient(180deg,#c9cf8d,#8fa05a)"></div>
      <div class="hill" style="right:-15%;bottom:-70%;width:80%;height:120%;background:linear-gradient(180deg,#5b7a3f,#2b5232)"></div>
      <div class="hill" style="left:-25%;bottom:-118%;width:150%;height:125%;background:linear-gradient(180deg,#14301f,#0b2016 40%)"></div>
    </div>
  </section>
'''
    write("404.html", page("/404", "Страница не найдена | Азалия", "Такой страницы нет. Вернитесь на главную страницу садового центра «Азалия».", body, noindex=True, cta=False))


# ================================================================== sitemap + robots
def build_seo():
    urls = []
    for f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        if rel.startswith(("components", "tools", "node_modules")):
            continue
        txt = open(f, encoding="utf-8").read()
        if 'name="robots" content="noindex"' in txt:
            continue
        path = "/" + os.path.dirname(rel).replace(os.sep, "/")
        path = "/" if path == "/." or path == "/" else path
        urls.append(path)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        loc = SITE + (u if u == "/" else u)
        xml += f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod></url>\n"
    xml += "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    return urls


def wipe_generated(plants, projects):
    # category folders, plant folders, project years, blog, ideas, legal: removed first so deleted data leaves no stale pages
    keep_catalog = {"index.html"}
    cat_dir = os.path.join(ROOT, "catalog")
    for name in os.listdir(cat_dir):
        p = os.path.join(cat_dir, name)
        if os.path.isdir(p):
            shutil.rmtree(p)
    for d in ("blog", "ideas", "privacy", "terms"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    proj_dir = os.path.join(ROOT, "projects")
    for name in os.listdir(proj_dir):
        p = os.path.join(proj_dir, name)
        if os.path.isdir(p) and re.fullmatch(r"\d{4}", name):
            shutil.rmtree(p)


def main():
    wipe_generated(None, None)
    build_categories()
    plants = build_plants()
    projects = build_projects()
    article_pages("blog", load("blog.json"))
    article_pages("ideas", load("ideas.json"))
    list_page("blog")
    list_page("ideas")
    build_legal()
    build_404()
    urls = build_seo()
    print(f"built: {len(CATS)} categories, {len(plants)} plants, {len(projects)} projects, "
          f"{len(load('blog.json'))} articles, {len(load('ideas.json'))} ideas, legal x2, 404, sitemap ({len(urls)} urls)")


if __name__ == "__main__":
    main()
