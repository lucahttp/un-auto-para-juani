# -*- coding: utf-8 -*-
"""Genera el informe HTML autocontenido a partir de datos/informe.json."""
import json
import html
import csv
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "datos" / "informe.json"
OUT = ROOT / "informe-autos.html"


def esc(v):
    return html.escape(str(v if v is not None else ""), quote=True)


def money(v, short=False):
    if v is None:
        return "s/d"
    if short:
        m = v / 1_000_000
        s = f"{m:.2f}".rstrip("0").rstrip(".")
        return f"${s}M"
    return "$ " + f"{int(round(v)):,}".replace(",", ".")


def km(v):
    if v is None:
        return "s/d"
    return f"{int(v):,}".replace(",", ".") + " km"


def link(url, text=None):
    if not url:
        return esc(text or "")
    return f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(text or url)}</a>'


def stars(n):
    if n is None:
        return '<span class="muted">s/d</span>'
    n = int(max(0, min(5, n)))
    return f'<span class="stars" aria-label="{n} de 5">{"★" * n}{"☆" * (5 - n)}</span>'


def pill(text, kind="neutro"):
    return f'<span class="pill pill-{esc(kind)}">{esc(text)}</span>'


def score_dots(n, kind="ok"):
    n = int(n or 0)
    dots = "".join(f'<span class="dot dot-{kind if i < n else "off"}"></span>' for i in range(5))
    return f'<span class="dots" title="{n}/5">{dots}</span>'


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    for extra_key in ("avisos", "fuentes", "costos"):
        extra_path = ROOT / "datos" / f"{extra_key}_extra.json"
        if extra_path.exists():
            extra = json.loads(extra_path.read_text(encoding="utf-8"))
            if isinstance(d.get(extra_key), list) and extra_key != "costos":
                d[extra_key] = d.get(extra_key, []) + extra
            else:
                d[extra_key] = extra
    amp_path = ROOT / "datos" / "avisos_ampliados.json"
    avisos_ampliados = json.loads(amp_path.read_text(encoding="utf-8")) if amp_path.exists() else []
    veinte_path = ROOT / "datos" / "avisos_veinte.json"
    avisos_veinte = json.loads(veinte_path.read_text(encoding="utf-8")) if veinte_path.exists() else []
    csv_avisos = list(d.get("avisos", [])) + list(avisos_ampliados) + list(avisos_veinte)
    radar_path = ROOT / "datos" / "radar_html.txt"
    if radar_path.exists():
        d["radar_html"] = radar_path.read_text(encoding="utf-8")
    veinte_html_path = ROOT / "datos" / "veinte_html.txt"
    if veinte_html_path.exists():
        d["veinte_html"] = veinte_html_path.read_text(encoding="utf-8")
    P = d.get("portada", {})
    stats = "".join(
        f'<div class="stat"><div class="stat-v">{esc(s.get("valor"))}</div><div class="stat-l">{esc(s.get("label"))}</div></div>'
        for s in P.get("stats", [])
    )

    # ---- Veredicto ----
    v = d.get("veredicto", {})
    veredicto_html = f"""
    <section id="veredicto" class="section">
      <div class="verdict-card">
        <div class="eyebrow">Análisis original con tope $11M · 19-dic-2026</div>
        <h2>{esc(v.get("titulo", ""))}</h2>
        <p class="lead">{esc(v.get("bajada", ""))}</p>
        <div class="verdict-grid">
          <div class="vg-box vg-good">
            <h3>{esc(v.get("si_titulo", "Si puede estirar el presupuesto"))}</h3>
            <p>{v.get("si_html", "")}</p>
          </div>
          <div class="vg-box vg-warn">
            <h3>{esc(v.get("no_titulo", "Si el tope es rígido: $11M"))}</h3>
            <p>{v.get("no_html", "")}</p>
          </div>
        </div>
        <div class="callout">{v.get("alerta_html", "")}</div>
      </div>
    </section>
    """

    # ---- Favoritos ----
    fav_rows = []
    for f in d.get("favoritos", []):
        fav_rows.append(f"""
        <tr>
          <td>
            <div class="model-cell"><strong>{esc(f.get("modelo"))}</strong><span class="sub">{esc(f.get("version_clave", ""))}</span><p class="lectura">{esc(f.get("resumen", ""))}</p></div>
          </td>
          <td>{pill(f.get("veredicto", ""), f.get("veredicto_kind", "neutro"))}</td>
          <td class="num">{esc(f.get("precio_entrada", ""))}</td>
          <td>{score_dots(f.get("confiabilidad"), "ok")}</td>
          <td>{score_dots(f.get("seguridad"), "warn")}</td>
          <td>{score_dots(f.get("costo"), "ok")}</td>
        </tr>""")
    favoritos_html = f"""
    <section id="favoritos" class="section">
      <div class="section-head">
        <div class="eyebrow">Los cinco que le gustaron</div>
        <h2>Qué tan lejos está cada uno de $11 millones</h2>
        <p>{esc(d.get("favoritos_intro", ""))}</p>
      </div>
      <div class="card table-wrap">
        <table class="tabla tabla-favoritos">
          <colgroup><col style="width:39%"><col style="width:14%"><col style="width:20%"><col style="width:9%"><col style="width:9%"><col style="width:9%"></colgroup>
          <thead><tr><th>Modelo y lectura</th><th>Veredicto</th><th>Entrada real</th><th>Confiab.</th><th>Seguridad</th><th>Costo</th></tr></thead>
          <tbody>{''.join(fav_rows)}</tbody>
        </table>
      </div>
      <p class="footnote">Confiabilidad, seguridad y costo son notas orientativas de este informe (0 a 5), construidas con las fuentes citadas; no son una medición estadística de fallas. "Entrada real" = precio de la unidad más accesible que razonablemente se consigue, no la guía CCA.</p>
    </section>
    """

    # ---- Chart CCA ----
    ch = d.get("chart_presupuesto", {})
    items = ch.get("items", [])
    maxv = max([ch.get("escala_max", 20000000)] + [i.get("precio", 0) for i in items])
    budget = ch.get("presupuesto", 11000000)
    bleft = budget / maxv * 100
    bars = []
    for i in items:
        pct = i.get("precio", 0) / maxv * 100
        over = i.get("precio", 0) > budget
        bars.append(f"""
        <div class="bar-row">
          <div class="bar-label"><strong>{esc(i.get("modelo"))}</strong><span>{esc(i.get("detalle", ""))}</span></div>
          <div class="bar-track">
            <div class="bar-fill {'over' if over else 'under'}" style="width:{pct:.1f}%"></div>
            <div class="budget-line" style="left:{bleft:.1f}%"></div>
          </div>
          <div class="bar-value {'over' if over else 'under'}">{esc(i.get("precio_txt", money(i.get("precio"), short=True)))}</div>
        </div>""")
    chart_html = f"""
    <section id="mercado" class="section">
      <div class="section-head">
        <div class="eyebrow">Contexto de mercado · Guía CCA dic-2026</div>
        <h2>El problema no es la marca: es el precio</h2>
        <p>{esc(ch.get("intro", ""))}</p>
      </div>
      <div class="card chart-card">
        <div class="chart-legend">
          <span><i class="sw under"></i> Dentro de $11M</span>
          <span><i class="sw over"></i> Por encima de $11M</span>
          <span><i class="sw line"></i> Línea de presupuesto: {money(budget, short=True)}</span>
        </div>
        <div class="chart">{''.join(bars)}</div>
        <p class="footnote">{ch.get("nota", "")}</p>
      </div>
      {d.get("mercado_html", "")}
    </section>
    """

    # ---- Avisos ----
    avisos = d.get("avisos", [])
    avisos_html = ""
    if avisos:
        groups = {}
        for a in avisos:
            groups.setdefault(a.get("fuente", "Otros"), []).append(a)
        blocks = []
        for fuente, arr in groups.items():
            rows = []
            for a in arr:
                extras = []
                if a.get("vendedor"):
                    extras.append(esc(a["vendedor"]))
                if a.get("alerta"):
                    extras.append(f'<span class="mini-alert">{esc(a["alerta"])}</span>')
                rows.append(f"""
                <tr>
                  <td><div class="model-cell"><strong>{esc(a.get("modelo"))}</strong><span class="sub">{esc(a.get("version", ""))}</span></div></td>
                  <td class="num">{esc(a.get("anio", "s/d"))}</td>
                  <td class="num">{km(a.get("km"))}</td>
                  <td class="num"><strong>{esc(a.get("precio_txt") or money(a.get("precio")))}</strong></td>
                  <td>{esc(a.get("ubicacion", "s/d"))}</td>
                  <td class="wrap small">{' · '.join(extras) if extras else '—'}</td>
                  <td>{link(a.get("url"), "Ver aviso")}</td>
                </tr>""")
            blocks.append(f"""
            <div class="group-title"><span class="source-pill">{esc(fuente)}</span><span class="muted">{len(arr)} aviso(s)</span></div>
            <div class="table-wrap"><table class="tabla tabla-avisos">
              <thead><tr><th>Auto</th><th>Año</th><th>Km</th><th>Precio</th><th>Ubicación</th><th>Detalle</th><th>Link</th></tr></thead>
              <tbody>{''.join(rows)}</tbody>
            </table></div>""")
        avisos_html = f"""
        <section id="avisos" class="section">
          <div class="section-head">
            <div class="eyebrow">Avisos reales relevados · 19-dic-2026</div>
            <h2>Oportunidades para mirar (y trampas a esquivar)</h2>
            <p>{esc(d.get("avisos_intro", ""))}</p>
          </div>
          {''.join(blocks)}
          <p class="footnote">{esc(d.get("avisos_nota", ""))}</p>
        </section>
        """

    # ---- Confiabilidad ----
    rel_cards = []
    for r in d.get("confiabilidad", []):
        rel_cards.append(f"""
        <article class="rel-card">
          <div class="rel-head">
            <div><h3>{esc(r.get("modelo"))}</h3><div class="sub">{esc(r.get("motor"))} · {esc(r.get("caja"))}</div></div>
            {pill(r.get("veredicto", ""), r.get("kind", "neutro"))}
          </div>
          <div class="rel-cols">
            <div><h4>Lo bueno</h4><p>{esc(r.get("fortalezas", ""))}</p></div>
            <div><h4>Ojo con</h4><p>{esc(r.get("fallas", ""))}</p></div>
          </div>
          <div class="rel-foot"><strong>Qué buscar:</strong> {esc(r.get("buscar", ""))}</div>
        </article>""")
    conf_html = f"""
    <section id="confiabilidad" class="section">
      <div class="section-head">
        <div class="eyebrow">Confiabilidad · qué dicen dueños, foros y talleres</div>
        <h2>Motor por motor, caja por caja</h2>
        <p>{esc(d.get("confiabilidad_intro", ""))}</p>
      </div>
      <div class="rel-grid">{''.join(rel_cards)}</div>
      {d.get("reddit_html", "")}
    </section>
    """

    # ---- Seguridad ----
    safe_rows = []
    for s in d.get("seguridad", []):
        adult = s.get("adulto")
        w = f"{adult}%" if adult is not None else "s/d"
        safe_rows.append(f"""
        <tr>
          <td><div class="model-cell"><strong>{esc(s.get("modelo"))}</strong><span class="sub">{esc(s.get("test", ""))}</span></div></td>
          <td>{stars(s.get("estrellas"))}</td>
          <td class="num">{w}</td>
          <td>{esc(s.get("equipo", ""))}</td>
          <td class="wrap small">{esc(s.get("nota", ""))}</td>
          <td>{link(s.get("url"), "Latin NCAP")}</td>
        </tr>""")
    safe_html = f"""
    <section id="seguridad" class="section">
      <div class="section-head">
        <div class="eyebrow">Seguridad · Latin NCAP + equipamiento local</div>
        <h2>La seguridad también cuesta: qué se gana y qué se pierde</h2>
        <p>{esc(d.get("seguridad_intro", ""))}</p>
      </div>
      <div class="card table-wrap">
        <table class="tabla">
          <thead><tr><th>Modelo / configuración testeada</th><th>Estrellas</th><th>Ocupante adulto</th><th>Equipo de seguridad</th><th>Lectura</th><th>Fuente</th></tr></thead>
          <tbody>{''.join(safe_rows)}</tbody>
        </table>
      </div>
      <div class="callout callout-light">{d.get("seguridad_alerta_html", "")}</div>
    </section>
    """

    # ---- Alternativas ----
    alt_cards = []
    for i, a in enumerate(d.get("alternativas", []), 1):
        alt_cards.append(f"""
        <article class="alt-card">
          <div class="alt-rank">{i}</div>
          <div class="alt-body">
            <div class="rel-head"><h3>{esc(a.get("modelo"))}</h3>{pill(a.get("veredicto", ""), a.get("kind", "neutro"))}</div>
            <div class="alt-price">{esc(a.get("rango", ""))}</div>
            <p><strong>Por qué:</strong> {esc(a.get("porque", ""))}</p>
            <p><strong>Pero:</strong> {esc(a.get("contra", ""))}</p>
            <p class="small muted">{esc(a.get("nota", ""))}</p>
          </div>
        </article>""")
    alt_html = f"""
    <section id="alternativas" class="section">
      <div class="section-head">
        <div class="eyebrow">Si el tope es $11M y no se puede estirar</div>
        <h2>Alternativas reales: simples, probadas y con repuestos</h2>
        <p>{esc(d.get("alternativas_intro", ""))}</p>
      </div>
      <div class="alt-grid">{''.join(alt_cards)}</div>
      {d.get("trampas_html", "")}
    </section>
    """

    # ---- Costos ----
    cost_rows = []
    for c in d.get("costos", []):
        cost_rows.append(f"""
        <tr>
          <td><strong>{esc(c.get("item"))}</strong></td>
          <td>{esc(c.get("rango"))}</td>
          <td class="wrap small">{esc(c.get("detalle", ""))}</td>
          <td class="small">{link(c.get("url"), c.get("fuente", "Fuente"))}</td>
        </tr>""")
    cost_html = f"""
    <section id="costos" class="section">
      <div class="section-head">
        <div class="eyebrow">Costos de tener el auto · conductor de 26 años</div>
        <h2>El precio de compra no es todo lo que sale</h2>
        <p>{esc(d.get("costos_intro", ""))}</p>
      </div>
      <div class="card table-wrap">
        <table class="tabla">
          <thead><tr><th>Ítem</th><th>Rango orientativo</th><th>Detalle / supuestos</th><th>Fuente</th></tr></thead>
          <tbody>{''.join(cost_rows)}</tbody>
        </table>
      </div>
      <p class="footnote">{esc(d.get("costos_nota", ""))}</p>
    </section>
    """

    # ---- Checklist ----
    checks = "".join(
        f'<div class="check"><div class="check-n">{i:02d}</div><div><strong>{esc(c.get("t"))}</strong><p>{esc(c.get("d", ""))}</p></div></div>'
        for i, c in enumerate(d.get("checklist", []), 1)
    )
    checklist_html = f"""
    <section id="checklist" class="section">
      <div class="section-head">
        <div class="eyebrow">Antes de señar</div>
        <h2>Checklist de compra de un usado</h2>
        <p>Lo barato de un usado mal elegido sale caro. Estos controles aplican a cualquier auto de la lista.</p>
      </div>
      <div class="check-grid">{checks}</div>
    </section>
    """

    # ---- Fuentes ----
    src_groups = {}
    for s in d.get("fuentes", []):
        src_groups.setdefault(s.get("tipo", "Otras"), []).append(s)
    src_html = []
    for tipo, arr in src_groups.items():
        lis = "".join(f'<li>{link(s.get("url"), s.get("titulo", s.get("url")))} <span class="muted">— {esc(s.get("nota", ""))}</span></li>' for s in arr)
        src_html.append(f'<div class="src-group"><h3>{esc(tipo)}</h3><ul>{lis}</ul></div>')
    fuentes_html = f"""
    <section id="fuentes" class="section">
      <div class="section-head">
        <div class="eyebrow">Trazabilidad</div>
        <h2>Fuentes y metodología</h2>
        <p>{esc(d.get("metodologia", ""))}</p>
      </div>
      <div class="card sources">{''.join(src_html)}</div>
      <div class="limitaciones"><strong>Limitaciones:</strong> {esc(d.get("limitaciones", ""))}</div>
    </section>
    """

    # ---- TOC ----
    auto_html = d.get("automaticos_html", "")
    radar_html = d.get("radar_html", "")
    veinte_html = d.get("veinte_html", "")
    secciones = [("veinte", "Nuevo: $20M"), ("veredicto", "Veredicto $11M"), ("favoritos", "Los 5 favoritos"), ("mercado", "Mercado"), ("avisos", "Avisos"), ("confiabilidad", "Confiabilidad"), ("seguridad", "Seguridad"), ("alternativas", "Alternativas"), ("ampliado", "Más modelos"), ("automaticos", "Automático"), ("costos", "Costos"), ("checklist", "Checklist"), ("fuentes", "Fuentes")]
    secciones = [(i, t) for i, t in secciones if f'id="{i}"' in (veinte_html + veredicto_html + favoritos_html + chart_html + avisos_html + conf_html + safe_html + alt_html + radar_html + auto_html + cost_html + checklist_html + fuentes_html)]
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in secciones)

    doc = f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(P.get("site_title", "Un auto para Juani · Usados por $11M"))}</title>
<meta name="description" content="{esc(P.get("meta_description", "Investigación de autos usados por menos de $11 millones en Argentina: MercadoLibre, Facebook Marketplace, Reddit, Latin NCAP, costos y alternativas. Diciembre 2026."))}">
<meta property="og:title" content="{esc(P.get("site_title", "Un auto para Juani · Usados por $11M"))}">
<meta property="og:description" content="{esc(P.get("meta_description", "Investigación de autos usados por menos de $11 millones en Argentina: MercadoLibre, Facebook Marketplace, Reddit, Latin NCAP, costos y alternativas. Diciembre 2026."))}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#111820">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='32' fill='%23f3c14b'/%3E%3Ctext x='32' y='45' font-size='38' text-anchor='middle' font-family='Arial' font-weight='bold' fill='%2315181d'%3EJ%3C/text%3E%3C/svg%3E">
<style>
:root {{
  --bg:#f4f1ea; --paper:#fffdf9; --ink:#15181d; --muted:#616874; --line:#e5dfd4;
  --accent:#d9482b; --accent-soft:#fbe7e1; --teal:#0b7a6a; --teal-soft:#dff3ee;
  --gold:#b8780a; --gold-soft:#fbf0d7; --dark:#111820; --dark2:#1b2a32;
  --radius:18px; --shadow:0 10px 30px rgba(20,24,31,.07);
}}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font-family: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; line-height:1.55; -webkit-font-smoothing:antialiased; }}
a {{ color:#0c5c9c; text-decoration:none; }}
a:hover {{ text-decoration:underline; }}
.wrap {{ width:min(1180px, 92vw); margin:0 auto; }}
.hero {{ background: radial-gradient(1200px 500px at 85% -10%, #2b5d57 0%, transparent 60%), linear-gradient(145deg, var(--dark), var(--dark2)); color:#f8f4ec; padding:54px 0 38px; }}
.hero-top {{ display:flex; justify-content:space-between; gap:20px; align-items:center; flex-wrap:wrap; }}
.brand {{ display:flex; align-items:center; gap:10px; font-weight:700; letter-spacing:.02em; font-size:14px; text-transform:uppercase; opacity:.9; }}
.brand-mark {{ width:34px; height:34px; border-radius:50%; display:grid; place-items:center; background:#f3c14b; color:#15181d; font-weight:900; }}
.date {{ font-size:13px; opacity:.75; }}
.hero h1 {{ font-size: clamp(34px, 5vw, 58px); line-height:1.04; margin:34px 0 14px; letter-spacing:-.03em; max-width:900px; }}
.hero h1 em {{ color:#f3c14b; font-style:normal; }}
.hero .sub {{ font-size: clamp(16px, 1.8vw, 20px); max-width:820px; opacity:.86; margin:0 0 26px; }}
.stats {{ display:grid; grid-template-columns:repeat(4, 1fr); gap:12px; margin-top:26px; }}
.stat {{ background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.12); border-radius:14px; padding:16px 16px 14px; }}
.stat-v {{ font-size:26px; font-weight:800; letter-spacing:-.02em; color:#fff; }}
.stat-l {{ font-size:12.5px; opacity:.72; margin-top:2px; }}
nav.toc {{ position:sticky; top:0; z-index:20; background:rgba(244,241,234,.92); backdrop-filter: blur(10px); border-bottom:1px solid var(--line); }}
nav.toc .wrap {{ display:flex; gap:6px; overflow-x:auto; padding:10px 0; scrollbar-width:none; }}
nav.toc a {{ flex:0 0 auto; color:var(--ink); font-size:13.5px; font-weight:600; padding:6px 12px; border-radius:999px; }}
nav.toc a:hover {{ background:#fff; text-decoration:none; box-shadow:0 2px 10px rgba(0,0,0,.05); }}
.section {{ padding:44px 0 8px; }}
.section-head {{ margin-bottom:18px; max-width:880px; }}
.eyebrow {{ color:var(--accent); text-transform:uppercase; letter-spacing:.12em; font-size:11.5px; font-weight:800; margin-bottom:8px; }}
h2 {{ font-size: clamp(25px, 3.3vw, 38px); line-height:1.12; letter-spacing:-.025em; margin:0 0 10px; }}
h3 {{ margin:0; letter-spacing:-.01em; }}
.section-head p {{ margin:0; color:var(--muted); font-size:16.5px; }}
.card {{ background:var(--paper); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); }}
details.details-card {{ background:var(--paper); border:1px solid var(--line); border-radius:16px; padding:0 20px; margin-top:14px; box-shadow:0 4px 18px rgba(20,24,31,.04); }}
details.details-card summary {{ cursor:pointer; padding:16px 0; font-weight:800; font-size:15px; }}
details.details-card[open] summary {{ border-bottom:1px solid var(--line); margin-bottom:6px; }}
details.details-card .table-wrap {{ margin:8px 0 14px; }}
.verdict-card {{ background:linear-gradient(180deg, #fffdf9, #fbf6ec); border:1px solid var(--line); border-radius:24px; padding:clamp(22px, 3vw, 38px); box-shadow:var(--shadow); }}
.verdict-card h2 {{ font-size: clamp(28px, 3.8vw, 44px); }}
.lead {{ font-size:18px; color:#3b424d; max-width:930px; }}
.verdict-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin:22px 0 18px; }}
.vg-box {{ border-radius:16px; padding:18px 20px; }}
.vg-box h3 {{ font-size:17px; margin-bottom:6px; }}
.vg-box p {{ margin:0; font-size:15px; }}
.vg-good {{ background:var(--teal-soft); border:1px solid #bfe2d9; }}
.vg-warn {{ background:var(--accent-soft); border:1px solid #f1c6b9; }}
.callout {{ border-left:5px solid var(--accent); background:#fff7f3; padding:14px 18px; border-radius:12px; font-size:15px; }}
.callout-light {{ margin-top:14px; background:#fffdf6; border-left-color:var(--gold); }}
.callout strong {{ font-weight:800; }}
.footnote {{ color:var(--muted); font-size:12.8px; margin:10px 2px 0; }}
.muted {{ color:var(--muted); }}
.small {{ font-size:13px; }}
.table-wrap {{ overflow-x:auto; }}
.tabla {{ width:100%; border-collapse:collapse; min-width:880px; font-size:14.3px; }}
.tabla th {{ text-align:left; font-size:11.5px; text-transform:uppercase; letter-spacing:.08em; color:var(--muted); padding:13px 14px; border-bottom:1px solid var(--line); background:#fbf8f2; white-space:nowrap; }}
.tabla td {{ padding:13px 14px; border-bottom:1px solid #eee8de; vertical-align:top; }}
.tabla tbody tr:last-child td {{ border-bottom:none; }}
.tabla tbody tr:hover {{ background:#fdfaf4; }}
.tabla.tabla-favoritos {{ table-layout:fixed; min-width:0; }}
.tabla.tabla-favoritos td {{ word-wrap:break-word; overflow-wrap:anywhere; }}
.tabla.tabla-favoritos td.num {{ white-space:normal; }}
.tabla.tabla-favoritos .pill {{ white-space:normal; text-align:left; line-height:1.25; }}
.tabla.tabla-favoritos td.wrap {{ min-width:0; }}
.tabla.tabla-favoritos .lectura {{ margin:6px 0 0; color:#3f4753; font-size:13.3px; line-height:1.5; }}
@media (max-width: 1000px) {{ .tabla.tabla-favoritos {{ min-width:900px; }} }}
.tabla td.num {{ white-space:nowrap; font-variant-numeric: tabular-nums; }}
.tabla td.wrap {{ min-width:240px; }}
.model-cell {{ display:flex; flex-direction:column; gap:2px; min-width:150px; }}
.model-cell .sub, .sub {{ color:var(--muted); font-size:12.5px; font-weight:400; }}
.pill {{ display:inline-block; padding:3px 9px; border-radius:999px; font-size:11.5px; font-weight:800; white-space:nowrap; letter-spacing:.01em; }}
.pill-ok {{ background:var(--teal-soft); color:#075e52; }}
.pill-warn {{ background:var(--gold-soft); color:#7a5105; }}
.pill-bad {{ background:var(--accent-soft); color:#a02d13; }}
.pill-neutro {{ background:#eceef1; color:#3f4855; }}
.stars {{ color:#d99a1a; letter-spacing:.05em; font-size:15px; white-space:nowrap; }}
.dots {{ display:inline-flex; gap:4px; }}
.dot {{ width:9px; height:9px; border-radius:50%; display:inline-block; }}
.dot-ok {{ background:var(--teal); }}
.dot-warn {{ background:#d99a1a; }}
.dot-off {{ background:#e4ded4; }}
.chart-card {{ padding:22px 24px 18px; }}
.chart-legend {{ display:flex; gap:18px; flex-wrap:wrap; font-size:12.5px; color:var(--muted); margin-bottom:18px; }}
.sw {{ display:inline-block; width:11px; height:11px; border-radius:3px; margin-right:5px; vertical-align:-1px; }}
.sw.under {{ background:var(--teal); }} .sw.over {{ background:var(--accent); }} .sw.line {{ width:3px; height:13px; background:#15181d; border-radius:1px; }}
.chart {{ display:flex; flex-direction:column; gap:13px; }}
.bar-row {{ display:grid; grid-template-columns:220px 1fr 74px; gap:14px; align-items:center; }}
.bar-label {{ display:flex; flex-direction:column; line-height:1.25; }}
.bar-label span {{ font-size:12px; color:var(--muted); }}
.bar-track {{ height:24px; background:#f1ece3; border-radius:7px; position:relative; overflow:visible; }}
.bar-fill {{ height:100%; border-radius:7px; min-width:4px; }}
.bar-fill.over {{ background:linear-gradient(90deg,#e36a4d,#d9482b); }}
.bar-fill.under {{ background:linear-gradient(90deg,#22a08d,#0b7a6a); }}
.budget-line {{ position:absolute; top:-7px; bottom:-7px; width:2px; background:#15181d; }}
.budget-line::after {{ content:"$11M"; position:absolute; top:-22px; left:50%; transform:translateX(-50%); font-size:11px; font-weight:800; white-space:nowrap; background:#15181d; color:#fff; padding:2px 6px; border-radius:5px; }}
.bar-value {{ font-weight:800; text-align:right; font-variant-numeric:tabular-nums; }}
.bar-value.over {{ color:var(--accent); }} .bar-value.under {{ color:var(--teal); }}
.market-notes {{ display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:14px; margin-top:16px; }}
.market-notes .note-card {{ min-width:0; }}
.note-card {{ background:var(--paper); border:1px solid var(--line); border-radius:16px; padding:17px 18px; }}
.note-card h3 {{ font-size:16px; margin-bottom:6px; }}
.note-card p {{ margin:0; color:#434b57; font-size:14.2px; }}
.group-title {{ display:flex; align-items:center; gap:10px; margin:22px 0 8px; }}
.source-pill {{ background:var(--dark); color:#fff; font-size:12px; font-weight:800; padding:4px 10px; border-radius:999px; letter-spacing:.03em; }}
.tabla-avisos {{ min-width:980px; }}
.mini-alert {{ color:#a02d13; font-weight:700; }}
.rel-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; }}
.rel-card {{ background:var(--paper); border:1px solid var(--line); border-radius:18px; padding:18px 20px; box-shadow:0 4px 18px rgba(20,24,31,.04); }}
.rel-head {{ display:flex; justify-content:space-between; gap:10px; align-items:flex-start; margin-bottom:10px; }}
.rel-head h3 {{ font-size:18px; }}
.rel-cols {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; }}
.rel-cols h4 {{ margin:0 0 4px; font-size:11.5px; text-transform:uppercase; letter-spacing:.08em; color:var(--muted); }}
.rel-cols p {{ margin:0; font-size:14px; color:#363d48; }}
.rel-foot {{ margin-top:12px; padding-top:10px; border-top:1px dashed var(--line); font-size:13.6px; color:#363d48; }}
.alt-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; }}
.alt-card {{ display:flex; gap:14px; background:var(--paper); border:1px solid var(--line); border-radius:18px; padding:18px 20px; box-shadow:0 4px 18px rgba(20,24,31,.04); }}
.alt-rank {{ flex:0 0 34px; width:34px; height:34px; border-radius:50%; background:var(--dark); color:#fff; display:grid; place-items:center; font-weight:800; font-size:15px; }}
.alt-body {{ flex:1; min-width:0; }}
.alt-body p {{ margin:7px 0 0; font-size:14.2px; color:#363d48; }}
.alt-price {{ margin-top:4px; font-weight:800; color:var(--teal); font-size:14.5px; }}
.traps {{ margin-top:16px; }}
.check-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; }}
.check {{ display:flex; gap:13px; background:var(--paper); border:1px solid var(--line); border-radius:15px; padding:15px 16px; }}
.check-n {{ flex:0 0 28px; height:28px; border-radius:9px; background:#f3c14b; display:grid; place-items:center; font-weight:900; font-size:12px; color:#1b1b1b; }}
.check strong {{ font-size:14.6px; }}
.check p {{ margin:3px 0 0; color:var(--muted); font-size:13.5px; }}
.sources {{ padding:8px 24px 16px; }}
.src-group h3 {{ font-size:14px; margin:18px 0 6px; text-transform:uppercase; letter-spacing:.08em; color:var(--accent); }}
.src-group ul {{ margin:0; padding-left:18px; }}
.src-group li {{ margin:5px 0; font-size:13.8px; }}
.limitaciones {{ margin-top:14px; background:#fff7f3; border:1px solid #f1d1c5; border-radius:14px; padding:14px 16px; font-size:13.8px; color:#4d352d; }}
footer {{ padding:32px 0 48px; color:var(--muted); font-size:12.5px; }}
hr.sep {{ border:0; border-top:1px solid var(--line); margin:34px 0 0; }}
@media (max-width: 900px) {{
  .stats {{ grid-template-columns:1fr 1fr; }}
  .verdict-grid, .rel-grid, .alt-grid, .check-grid {{ grid-template-columns:1fr; }}
  .market-notes {{ grid-template-columns:1fr 1fr; }}
  .bar-row {{ grid-template-columns:150px 1fr 64px; gap:8px; }}
  .rel-cols {{ grid-template-columns:1fr; }}
}}
@media (max-width: 560px) {{
  .bar-row {{ grid-template-columns:1fr 60px; }}
  .bar-label {{ grid-column:1 / -1; flex-direction:row; gap:8px; align-items:baseline; }}
  .bar-track {{ grid-column:1; }}
  .chart-legend {{ gap:8px 14px; }}
  .market-notes {{ grid-template-columns:1fr; }}
  .tabla {{ font-size:13.5px; }}
}}
@media print {{
  nav.toc {{ display:none; }} body {{ background:#fff; }} .card, .rel-card, .alt-card {{ box-shadow:none; }}
}}
</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="hero-top">
      <div class="brand"><span class="brand-mark">{esc(P.get("brand_mark", "J"))}</span> {esc(P.get("brand", "Un auto para Juani · Autos usados"))}</div>
      <div class="date">{esc(P.get("fecha", ""))}</div>
    </div>
    <h1>{P.get("titulo_html", esc(P.get("titulo", "")))}</h1>
    <p class="sub">{esc(P.get("bajada", ""))}</p>
    <div class="stats">{stats}</div>
  </div>
</header>
<nav class="toc" aria-label="Secciones"><div class="wrap">{toc}</div></nav>
<main class="wrap">
{veinte_html}
<div class="callout callout-light" style="margin-top:28px"><strong>Análisis original con tope $11M (19-dic-2026):</strong> lo que sigue se conserva como referencia y base de comparación. El escenario vigente con el presupuesto ampliado a $20M está arriba, en “Nuevo: $20M”.</div>
{veredicto_html}
{favoritos_html}
{chart_html}
{avisos_html}
{conf_html}
{safe_html}
{alt_html}
{radar_html}
{auto_html}
{cost_html}
{checklist_html}
{fuentes_html}
<hr class="sep">
</main>
<footer class="wrap">
  <p>{esc(d.get("footer", ""))}</p>
  <p><a href="avisos-relevados.csv">Descargar los {len(csv_avisos)} avisos relevados en CSV</a> · <a href="https://github.com/lucahttp/un-auto-para-juani" target="_blank" rel="noopener">Código y fuentes en GitHub</a></p>
</footer>
</body>
</html>
"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"OK -> {OUT} ({OUT.stat().st_size:,} bytes)")
    if csv_avisos:
        csv_path = ROOT / "avisos-relevados.csv"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh, delimiter=";")
            w.writerow(["Fuente", "Modelo", "Versión", "Año", "Km", "Precio", "Ubicación", "Vendedor / nota", "Alerta", "URL"])
            for a in csv_avisos:
                w.writerow([a.get("fuente", ""), a.get("modelo", ""), a.get("version", ""), a.get("anio", ""), a.get("km", ""), a.get("precio_txt") or money(a.get("precio")), a.get("ubicacion", ""), a.get("vendedor", ""), a.get("alerta", ""), a.get("url", "")])
        print(f"OK -> {csv_path} ({len(csv_avisos)} filas)")


if __name__ == "__main__":
    main()
