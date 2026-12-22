#!/usr/bin/env python3
"""Genera catalog/skills.json (lo que V3 sirve a la web) e assets/icons/ (iconos propios).

Fuentes, todas en este repo:
  catalog/own-skills.tsv       skills propias: nombre ES/EN, grupo y glifo de Lucide (o @logo para una plataforma)
  catalog/platforms.json       empresas: nombre oficial, país, archivo de logo en assets/logos/ y su fuente
  catalog/platform-titles.tsv  nombres con acción para skills de una plataforma que hacen algo concreto
  catalog/own-descriptions.tsv descripción corta ES/EN de las skills propias (la del SKILL.md suele estar en inglés)
  catalog/ranking.json         Destacados y las principales de cada grupo (orden)
Uso:  python3 scripts/catalog_build.py [--icons]   (--icons vuelve a bajar los glifos de Lucide y regenera assets/icons)
Después: python3 scripts/catalog_check.py
"""
import json, os, re, sys, subprocess, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, "catalog")
LUCIDE = "https://cdn.jsdelivr.net/npm/lucide-static@0.544.0/icons/{}.svg"  # ISC
# Colores de agente de la marca (mismo brillo y saturación). El rosa queda para la marca.
GROUP_COLOR = {"studio": "#8B5CF6", "promotion": "#2EAA6F", "business": "#4A8FD4",
               "legal": "#E7423F", "release": "#F59E0B", "royalties": "#F59E0B"}
PREFIX_GROUP = [("chatmu-dist-", "distribution"), ("chatmu-pro-", "societies"), ("chatmu-reg-", "registries"),
                ("chatmu-royalty-", "royalties"), ("chatmu-social-", "promotion")]


def tsv(name):
    with open(os.path.join(CAT, name), encoding="utf-8") as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]


def platform_key(slug):
    k = re.sub(r"^chatmu-(pro|dist|reg|royalty|social)-", "", slug)
    for base in ("revelator", "featurefm", "the-mlc", "curve"):
        if k.startswith(base + "-"):
            return base
    return k


# Región para ordenar dentro de cada grupo: EE. UU., México, resto de América, España, resto del mundo.
AMERICAS = set("AR BO BR CA CL CO CR CU DO EC SV GT HN JM MX NI PA PY PE PR UY VE BB TT LC BS BZ GY SR HT".split())
TOP_BASE, REGION_BASE, NO_ICON = 1, 100, 1000


def region_tier(country):
    if country == "US":
        return 0
    if country == "MX":
        return 1
    if country in AMERICAS:
        return 2
    if country == "ES":
        return 3
    return 4


def platform_desc(group, name):
    """Descripción corta de una skill de plataforma sin nombre de acción (las de acción la traen del SKILL.md)."""
    return {
        "distribution": (f"Sube tu música a {name} desde tu navegador", f"Release your music on {name} from your browser"),
        "societies": (f"Registra tus obras en {name} para cobrar tus derechos de autor",
                      f"Register your works with {name} to collect your royalties"),
        "registries": (f"Registra tus obras en {name}", f"Register your works with {name}"),
        "royalties": (f"Cobra tus regalías con {name}", f"Collect your royalties with {name}"),
    }.get(group)


def apply_ranking(out, ranking):
    featured = ranking.get("featured", [])
    top = ranking.get("top", {})
    for slug, e in out.items():
        lst = top.get(e.get("group"), [])
        if slug in lst:
            pr = TOP_BASE + lst.index(slug)
        else:
            pr = REGION_BASE + region_tier(e.get("country")) * 100
        if not e.get("icon"):
            pr += NO_ICON
        e["priority"] = pr
        if slug in featured:
            e["featured"] = featured.index(slug) + 1


def skill_dirs():
    return sorted(d for d in os.listdir(ROOT) if d.startswith("chatmu-") and os.path.isfile(os.path.join(ROOT, d, "SKILL.md")))


def own_icon_svg(glyph_svg, color):
    inner = re.search(r"<svg[^>]*>(.*)</svg>", glyph_svg, re.S).group(1).strip()
    inner = re.sub(r"\s+", " ", inner)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">'
            f'<rect width="64" height="64" rx="14" fill="{color}"/>'
            '<g transform="translate(14 14) scale(1.5)" fill="none" stroke="#FFFFFF" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>\n')


def main():
    regen_icons = "--icons" in sys.argv
    platforms = json.load(open(os.path.join(CAT, "platforms.json"), encoding="utf-8"))
    own = {r[0]: r for r in tsv("own-skills.tsv")}
    titled = {r[0]: r for r in tsv("platform-titles.tsv")}
    descs = {r[0]: r for r in tsv("own-descriptions.tsv")}
    ranking = json.load(open(os.path.join(CAT, "ranking.json"), encoding="utf-8"))
    # Las skills de las ramas sin fusionar también llevan entrada: al fusionarse ya salen bien.
    slugs = set(skill_dirs()) | set(own) | set(titled) | {s for p in platforms.values() for s in p.get("slugs", [])}
    out = {}
    for slug in sorted(slugs):
        if slug in own:
            _, es, en, group, glyph = own[slug]
            e = {"title": {"es": es, "en": en}, "group": group}
            if glyph.startswith("@"):
                p = platforms.get(glyph[1:])
                if p and p.get("file"):
                    e["icon"] = "assets/logos/" + p["file"]
                    if p.get("bg") == "dark":
                        e["iconBg"] = "dark"
            else:
                e["icon"] = f"assets/icons/{slug}.svg"
                path = os.path.join(ROOT, e["icon"])
                if regen_icons or not os.path.exists(path):
                    with urllib.request.urlopen(LUCIDE.format(glyph), timeout=20) as r:
                        svg = r.read().decode("utf-8")
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    open(path, "w").write(own_icon_svg(svg, GROUP_COLOR[group]))
            if slug in descs:
                e["description"] = {"es": descs[slug][1], "en": descs[slug][2]}
            out[slug] = e
            continue
        group = next((g for pre, g in PREFIX_GROUP if slug.startswith(pre)), None)
        if not group:
            print(f"AVISO: {slug} no tiene nombre (añádelo a catalog/own-skills.tsv)", file=sys.stderr)
            continue
        p = platforms.get(platform_key(slug), {})
        name = p.get("name")
        if slug in titled:
            e = {"title": {"es": titled[slug][1], "en": titled[slug][2]}}
        elif name:
            e = {"title": {"es": name, "en": name}}
        else:
            print(f"AVISO: {slug}: falta la empresa {platform_key(slug)} en catalog/platforms.json", file=sys.stderr)
            continue
        e["group"] = group
        if p.get("country"):
            e["country"] = p["country"]
        if p.get("file"):
            e["icon"] = "assets/logos/" + p["file"]
            if p.get("bg") == "dark":
                e["iconBg"] = "dark"
        if slug in descs:
            e["description"] = {"es": descs[slug][1], "en": descs[slug][2]}
        elif slug not in titled and name and platform_desc(group, name):
            es, en = platform_desc(group, name)
            e["description"] = {"es": es, "en": en}
        out[slug] = e
    missing = [s for s in ranking.get("featured", []) + [x for l in ranking.get("top", {}).values() for x in l] if s not in out]
    if missing:
        sys.exit(f"ranking.json nombra skills que no existen: {', '.join(missing)}")
    apply_ranking(out, ranking)
    json.dump({"version": 1, "skills": out}, open(os.path.join(CAT, "skills.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, sort_keys=True)
    write_logos_md(platforms)
    print(f"catalog/skills.json: {len(out)} skills; con icono: {sum(1 for e in out.values() if 'icon' in e)}")


def write_logos_md(platforms):
    rows = sorted(platforms.items(), key=lambda kv: kv[1].get("name", kv[0]).lower())
    ok = [r for r in rows if r[1].get("file")]
    miss = [r for r in rows if not r[1].get("file")]
    L = ["# Logos de plataformas", "",
         "Logos de las empresas a las que se refieren las skills (distribuidoras, sociedades de gestión, oficinas de",
         "registro, empresas de regalías, DAW). Se usan **solo para identificar la plataforma** (uso nominativo), sin",
         "alterarlos; las marcas son de sus dueños y su uso no implica patrocinio ni relación con Chatmu.",
         "Simple Icons publica sus SVG bajo CC0 con el color oficial de cada marca, que es el que se aplica aquí.",
         "", f"Con logo: **{len(ok)}** · sin logo: **{len(miss)}** (la app muestra un icono genérico).", "",
         "| Empresa | Archivo | País | Fuente |", "|---|---|---|---|"]
    for k, p in ok:
        src = p.get("source", "")
        L.append(f"| {p.get('name', k)} | `{p['file']}` | {p.get('country') or '—'} | {p.get('sourceType', '')}: {src} |")
    if miss:
        L += ["", "## Sin logo todavía", "", "| Empresa | key | Motivo |", "|---|---|---|"]
        for k, p in miss:
            L.append(f"| {p.get('name', k)} | `{k}` | {p.get('notes', '').replace('|', '/')[:160]} |")
    open(os.path.join(ROOT, "assets", "logos", "LOGOS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
