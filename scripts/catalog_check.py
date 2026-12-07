#!/usr/bin/env python3
"""Valida el catálogo antes de que V3 lo lea (lo corre la GitHub Action en cada push y PR).

- Cada carpeta chatmu-*/SKILL.md tiene entrada en catalog/skills.json con nombre ES y EN.
- El nombre visible no es un slug ni dice «Chatmu».
- Cada icono existe, pesa < 300 KB y es seguro: SVG sin scripts, eventos, foreignObject ni enlaces externos;
  PNG de verdad y de al menos 96 px de lado mayor (se pinta a 40 px; los logotipos apaisados son bajos por naturaleza).
Sale con código 1 si hay errores. Los avisos (skill sin icono) no fallan.
"""
import json
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG_LIKE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)+$")
ICON_RE = re.compile(r"^assets/(logos|icons)/[a-z0-9][a-z0-9-]{0,80}\.(svg|png)$")


def svg_problems(text):
    p = []
    if not re.search(r"<svg[\s>]", text, re.I):
        p.append("no es SVG")
    if re.search(r"<script|<foreignObject|<iframe|<embed|<object", text, re.I):
        p.append("contenido activo")
    if re.search(r"\son[a-z]+\s*=", text, re.I):
        p.append("atributo on*")
    if re.search(r"(?:xlink:)?href\s*=\s*[\"']\s*(?!#|data:image/)", text, re.I):
        p.append("enlace externo")
    if re.search(r"url\(\s*[\"']?\s*(?:https?:|//|javascript:)", text, re.I):
        p.append("url() externa")
    if re.search(r"<!ENTITY", text, re.I):
        p.append("ENTITY")
    if re.search(r"prefers-color-scheme", text, re.I):
        p.append("cambia de color en modo oscuro (la baldosa es siempre blanca u oscura fija: deja solo la versión clara)")
    if not re.search(r"viewBox", text):
        p.append("sin viewBox")
    return p


def png_size(b):
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", b[16:24])


def main():
    errors, warns = [], []
    cat = json.load(open(os.path.join(ROOT, "catalog", "skills.json"), encoding="utf-8"))["skills"]
    dirs = [d for d in os.listdir(ROOT) if d.startswith("chatmu-") and os.path.isfile(os.path.join(ROOT, d, "SKILL.md"))]
    for d in sorted(dirs):
        if d not in cat:
            errors.append(f"{d}: falta en catalog/skills.json (añade su nombre en catalog/own-skills.tsv "
                          "o su empresa en catalog/platforms.json y corre scripts/catalog_build.py)")
    for slug, e in sorted(cat.items()):
        t = e.get("title") or {}
        for lang in ("es", "en"):
            v = (t.get(lang) or "").strip()
            if not v:
                errors.append(f"{slug}: falta el nombre en {lang}")
            elif SLUG_LIKE.match(v) or "chatmu" in v.lower():
                errors.append(f"{slug}: nombre «{v}» parece técnico o dice Chatmu")
        d = e.get("description")
        if d is not None:
            for lang in ("es", "en"):
                v = (d.get(lang) or "").strip() if isinstance(d, dict) else ""
                if not v or len(v) > 140:
                    errors.append(f"{slug}: descripción {lang} vacía o de más de 140 caracteres")
        if not isinstance(e.get("priority"), int):
            errors.append(f"{slug}: falta priority (corre scripts/catalog_build.py)")
        icon = e.get("icon")
        if not icon:
            warns.append(f"{slug}: sin icono (se verá el genérico)")
            continue
        if not ICON_RE.match(icon):
            errors.append(f"{slug}: ruta de icono no válida {icon}")
            continue
        path = os.path.join(ROOT, icon)
        if not os.path.isfile(path):
            errors.append(f"{slug}: no existe {icon}")
            continue
        b = open(path, "rb").read()
        if len(b) > 300 * 1024:
            errors.append(f"{icon}: pesa más de 300 KB")
        if icon.endswith(".svg"):
            for p in svg_problems(b.decode("utf-8", "replace")):
                errors.append(f"{icon}: {p}")
        else:
            s = png_size(b)
            if not s:
                errors.append(f"{icon}: no es PNG")
            elif max(s) < 96:
                errors.append(f"{icon}: {s[0]}x{s[1]} px, mínimo 96 de lado mayor")
    feat = sorted((e["featured"], s) for s, e in cat.items() if e.get("featured"))
    if len(feat) > 8 or len({n for n, _ in feat}) != len(feat):
        errors.append(f"destacadas: {len(feat)} (máximo 8, sin posiciones repetidas)")
    for w in warns[:20]:
        print("aviso:", w)
    if len(warns) > 20:
        print(f"aviso: … y {len(warns) - 20} más sin icono")
    for e in errors:
        print("ERROR:", e)
    print(f"{len(cat)} entradas, {len(dirs)} skills en el repo, {len(errors)} errores, {len(warns)} sin icono")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
