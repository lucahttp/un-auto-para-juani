# -*- coding: utf-8 -*-
"""Genera el bloque HTML del radar ampliado (más marcas y modelos)."""
import json
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "datos"
OUT = DATA / "radar_html.txt"

radar = json.loads((DATA / "radar_ml.json").read_text(encoding="utf-8"))
modelos = radar["modelos"]


def money_short(v):
    return "$ " + f"{v:.1f}".replace(".", ",") + "M"


brand_totals = [
    ("Volkswagen", 1126, "Gol, Gol Trend, Voyage, Fox, Suran y Polo"),
    ("Renault", 956, "Clio, Sandero, Stepway, Logan, Fluence, Mégane III, Symbol"),
    ("Peugeot", 941, "207, 208, 307, 308 y 408"),
    ("Ford", 930, "Ka, Fiesta, Fiesta Kinetic, Focus y EcoSport"),
    ("Fiat", 920, "Palio, Siena, Grand Siena, Uno, Mobi, Punto, Idea y Línea"),
    ("Chevrolet", 679, "Onix, Prisma, Classic, Agile, Corsa, Sonic, Cobalt, Spin y Cruze"),
    ("Citroën", 405, "C3, C4, C4 Lounge, C-Elysée y C3 Aircross"),
    ("Honda", 128, "Fit, City y Civic"),
    ("Chery", 109, "QQ, Tiggo, Tiggo 2 y Face"),
    ("Nissan", 68, "Tiida, March y Sentra (sin Versa)"),
    ("Hyundai", 45, "i10, i30, Accent, Elantra, Tucson y Santa Fe"),
    ("Suzuki", 18, "Swift (casi todos de los 90)"),
    ("Mitsubishi", 14, "Lancer (casi todos de los 90)"),
    ("Kia", 13, "Rio, Cerato, Sportage, Picanto y Carnival"),
    ("Seat", 13, "Ibiza y León"),
    ("Geely", 4, "LC"),
    ("Toyota", 3, "Etios (sin Corolla ni Yaris)"),
]

max_brand = max(v for _, v, _ in brand_totals)
brand_bars = []
for name, count, detail in brand_totals:
    pct = count / max_brand * 100
    brand_bars.append(
        f'<div class="bar-row"><div class="bar-label"><strong>{escape(name)}</strong><span>{escape(detail)}</span></div>'
        f'<div class="bar-track"><div class="bar-fill under" style="width:{pct:.1f}%"></div></div>'
        f'<div class="bar-value under">{count:,}</div></div>'.replace(",", ".")
    )

scan_rows = []
for m in sorted(modelos, key=lambda x: (-x["avisos"], x["marca"], x["modelo"])):
    scan_rows.append(
        f'<tr><td><strong>{escape(m["marca"])}</strong></td><td>{escape(m["modelo"])}</td>'
        f'<td class="num">{m["avisos"]}</td><td class="num">{m["automaticos"]}</td>'
        f'<td class="num">{money_short(m["desde"])}</td>'
        f'<td class="wrap small">{escape(m["ejemplo"])}</td><td class="wrap small">{escape(m["lectura"])}</td></tr>'
    )

# ---------------- Joyas ocultas (cards) ----------------
joyas = [
    {
        "rank": "1", "name": "Ford Fiesta Kinetic 1.6 manual full (2011-2014)", "pill": "La joya integral", "kind": "ok",
        "price": "$8M-$10M (Titanium 2011-2012, 160.000-200.000 km; SE 2014, 195.000 km) · 2011 Trend Plus 113.000 km $8,5M · US$ 6.500 (2017 S, 160.000 km)",
        "why": "Es la mejor combinación de seguridad, confiabilidad y precio que apareció ≤ $11M: las versiones full Titanium / SE Plus declaran 7 airbags + ESP, motor 1.6 Sigma de 120 cv con correa seca, buen andar y repuestos razonables. Hay 22 Fiesta Kinetic manuales ≤ $11M.",
        "but": "Solo manual: la Powershift automática es una trampa. La mayoría son 2011-2012 con 160.000-200.000 km o 2014 con 195.000 km. Revisar correa, bomba de agua, amortiguadores traseros, desagües del techo (mojan el módulo SYNC) y embrague/selectora. Verificar por VIN que la unidad tenga 7 airbags y ESP: no todas las versiones los traen.",
        "note": "Avisos: 2012 Titanium 176.000 km $8M; 2014 SE 195.000 km $10M; 2011 Titanium 160.000 km $10M; 2011 Trend Plus 113.000 km $8,5M. El 2018 S Plus 110.000 km está justo en $11M."
    },
    {
        "rank": "2", "name": "Peugeot 408 2.0 manual (2012-2014)", "pill": "Más auto por plata", "kind": "ok",
        "price": "US$ 5.900-6.000 (≈ $9,74-9,90M) · 2014, 110.000-155.000 km · $9,6M (2013, 260k, distribución hecha)",
        "why": "Sedán grande con 143 cv, caja manual de 5ª y mucho equipamiento por menos de $10M. El 2014 Feline con 110.000 km declara ESP y es la unidad más interesante; el Allure 2014 con 155.000 km está casi primer dueño y con mantenimiento al día.",
        "but": "Solo manual y aspirado: evitar el 1.6 THP y las automáticas AL4/AT8. Las Allure básicas declaran 2 airbags; las full podían sumar 6 airbags + ESP (verificar por VIN). Repuestos de carrocería específicos, reventa menor que Corolla y sin test Latin NCAP local del 408. Revisar correa, bobinas, tren delantero y embrague.",
        "note": "Avisos: 408 2.0 Feline 2014, 110.000 km, US$ 6.000 (CABA, particular) y 408 2.0 Allure 2014, 155.000 km, US$ 5.900 (Tigre, particular)."
    },
    {
        "rank": "3", "name": "Renault Fluence 2.0 manual (prioridad Privilege, 2011-2015)", "pill": "Familiar racional", "kind": "ok",
        "price": "US$ 5.900 (≈ $9,74M; 2011 Dynamique, 145.000 km) · $10,1M (2012 Dynamique, 145.000 km) · $8M (2014, 215.000 km, necesita cubiertas y cielo)",
        "why": "Sedán mediano con motor 2.0 M4R de 143 cv y cadena, caja manual de 6ª, muy cómodo y amplio. La versión Privilege es la más deseable: suma 6 airbags y ESP (verificar por VIN). Por $9,7-10,2M es más auto que un Gol Trend o Sandero equivalente.",
        "but": "Evitar la CVT: es cara de reparar y no siempre tuvo mantenimiento. Las Dynamique/Luxe suelen tener solo 2 airbags y no declaran ESP. El 1.6 K4M usa correa. Revisar cadena/tensor en frío, consumo de aceite, soportes, bobinas, tarjeta/UCH, tren delantero y embrague. Reventa menor que Toyota.",
        "note": "Avisos: 2.0 Dynamique 2011, 145.000 km, US$ 5.900 (concesionaria, Malvinas Argentinas); 2.0 Dynamique 2012, 145.000 km, $10,1M (particular, Lanús); 2.0 Privilege 2012, 152.400 km, $9,9M con falla de bobina declarada (negociable)."
    },
    {
        "rank": "4", "name": "Chevrolet Cruze 1.8 manual o LTZ AT (2011-2015)", "pill": "Joya con reparos", "kind": "warn",
        "price": "Manual desde US$ 4.500 (≈ $7,43M; 2012, 207.000 km) · $9,8M-$10,5M (2014-2015, 160.000-246.000 km) · LTZ AT 2013 135.000 km $10,9M",
        "why": "Segmento C por plata de un Onix/Gol: 141 cv, más espacio, confort y seguridad. El LTZ tiene 6 airbags, ESP y control de tracción; el LTZ AT 2013 de $10,9M con 135.000 km es la mejor unidad automática del radar.",
        "but": "El 1.8 gasta (10-12 L/100 km urbano) y usa correa seca. Fallas conocidas: termostato/bomba de agua, enfriador de aceite, PCV, bobinas. La automática 6T40 puede dar tirones, patinaje o problemas de placa 3-5-R: probarla mucho y escanear códigos. Verificar recall de airbag Takata. Evitar el Cruze II 1.4T a ciegas (pistón/LSPI).",
        "note": "La opción más segura es el manual (LT 2012, 2014 o 2015); si va por el LTZ AT 2013, no lo compre sin historial de aceite de caja y prueba en frío y en caliente."
    },
    {
        "rank": "5", "name": "Ford Focus manual: Mk2 2.0 Ghia o Mk3 1.6 Sigma", "pill": "Para entendidos", "kind": "warn",
        "price": "US$ 5.500 (≈ $9,08M; Focus II 2.0 Ghia 2007, 160.000 km) · Focus III 1.6 Style 2013, 240.000 km, $10,3M",
        "why": "Chasis y comportamiento superiores a cualquier Gol/Onix del mismo precio. El Focus II 2.0 Duratec HE tiene cadena y 143 cv; el Focus III 1.6 Sigma tiene 5★/4★ Latin NCAP (2013, 2 airbags) y ABS; ambos manuales son mecánicas nobles y repuestos Ford disponibles.",
        "but": "El Focus II tiene 18-19 años, 2 airbags y sin ESP; el Focus III suele estar cerca de los 240.000 km. Más consumo y repuestos específicos. En Focus III evitar Powershift: si la Ghia automática no aclara caja, asumir lo peor. Revisar bobinas, cuerpo de aceleración, tren delantero, embrague, ABS y desagües.",
        "note": "El Focus II Ghia 2007 a US$ 5.500 está sin multas, con cuero y VTV 2027; el Focus III 1.6 manual ofrece mejor seguridad y años, pero con más kilometraje."
    },
    {
        "rank": "6", "name": "Nissan Tiida 1.8 manual (2010-2014)", "pill": "El Corolla barato", "kind": "ok",
        "price": "$8,4M-$8,9M (2009-2010, 133.000-166.000 km) · US$ 5.500 (≈ $9,08M; 2014, 140.000 km)",
        "why": "Motor MR18DE cadenero, caja manual de 6ª, habitáculo enorme y muy buena visibilidad. Es más grande, potente y confiable que un Gol Trend u Onix del mismo precio, y cuesta bastante menos que un Corolla similar.",
        "but": "Sin ESP y con 2 airbags; estética antigua y reventa menor. Repuestos de mantenimiento normales, algunos de carrocería específicos y caros. Revisar bomba de agua, termostato, tren delantero, bobinas y embrague. Evitar unidades GNC con multas.",
        "note": "Avisos: 2014 Visia manual, 140.000 km, US$ 5.500 (particular, Pilar) y 2010 Visia 6MT, 133.278 km, $8,8M (único dueño, Pilar)."
    },
    {
        "rank": "7", "name": "VW Suran 1.6 manual (2010-2014)", "pill": "Familiar barato", "kind": "ok",
        "price": "$7,4M (2014 Comfortline, 198.000 km) · $9,5M-$9,98M (2010-2012, 129.000-210.000 km)",
        "why": "Monovolumen con 5 plazas amplias, baúl enorme y puertas traseras corredizas por precio de hatchback. Misma familia mecánica que Gol Trend/Voyage: simple y barata de mantener. La opción más lógica si entra un bebé o viaja con frecuencia. Latin NCAP 2019: 3★/3★ con 2 airbags.",
        "but": "Sin ESP y 2 airbags; evitar i-Motion. Revisar correa/tensor/bomba (hecha en algunas unidades a los 187.000 km), bujes traseros, refrigeración, embrague y plásticos. La 2012 Highline tiene la calefacción anulada; la 2014 de $7,4M tiene descripción automática y 198.000 km.",
        "note": "Avisos: 2010 Highline 210.000 km $9,8M con correa/bomba hechas a los 187.000 km; 2008 Highline 129.000 km $9,975M (único dueño); 2012 Confort 203.498 km $9,5M. La unidad 2015 Highline a $9,5M es anticipo (contado $14,5M)."
    },
    {
        "rank": "8", "name": "VW Voyage 1.6 manual (2011-2017)", "pill": "Sólido sin vueltas", "kind": "ok",
        "price": "$7,8M (2015 Comfortline, 160.000 km) · $8,3M-$8,5M (2011-2012, 120.000-190.000 km) · $10,78M (2017 GNC, 290.000 km)",
        "why": "Es el Gol Trend con baúl: misma mecánica 1.6 8v, repuestos baratos en cualquier taller y suele salir $0,5-1,5M menos que un Gol Trend equivalente. El 2015 Comfortline con 160.000 km a $7,8M es una de las compras más sensatas del radar.",
        "but": "Sin ESP; algunas fichas 2011-2012 declaran “sin airbag” (verificar ABS y airbags por VIN). Evitar i-Motion (automatizado). Correa seca, embrague, tren delantero y bobinas. La unidad 2017 tiene GNC y 290.000 km.",
        "note": "Es la opción para quien quiere un Gol Trend barato con baúl; si necesita más espacio, la Suran usa la misma mecánica."
    },
    {
        "rank": "9", "name": "Renault Mégane III 2.0 manual (2013)", "pill": "Joya de nicho", "kind": "ok",
        "price": "$9,9M-$10M (2013 Privilege Ph2, 167.000 km; 2011 Luxe, 174.300 km)",
        "why": "Hatchback mediano con 2.0 de 143 cv, cadena y caja manual de 6ª: otro nivel de manejo y confort por $10M. La 2013 Privilege Ph2 declara ESP y control de tracción y tiene VTV al día; la 2011 Luxe no declara ESP.",
        "but": "Muy poca oferta (3-5 unidades): repuestos de carrocería, ópticas y tiras LED específicos, caros y difíciles; reventa lenta. Revisar embrague, bobinas, tren delantero y degradación interior. No es auto para reventa rápida.",
        "note": "Si aparece una 2012-2013 Privilege manual con ESP, es una gran alternativa; si no, el Fluence 2.0 es más fácil de mantener y vender."
    },
    {
        "rank": "10", "name": "Honda Civic 8ª generación (2006-2008)", "pill": "Joya con peros", "kind": "warn",
        "price": "US$ 5.500-6.500 (≈ $9,08-10,73M) · 140.000-250.000 km",
        "why": "Motor 1.8 i-VTEC de 140 cv, cadena y automática de 5ª con convertidor (robusta si se le cambia aceite). Calidad Honda y muy buen andar por $9-10,7M. El 2008 LXS AT con 171.000 km a US$ 6.000 es la unidad más razonable.",
        "but": "18-20 años, 2 airbags y sin ESP; repuestos Honda más caros que Chevrolet/Fiat. Varios avisos tienen el aire acondicionado roto y hubo reportes de bloque/fuga de refrigerante en 2006-2008. No hay Civic 2012+ (9ª gen) por ≤ $11M: los baratos son todos 2006-2008 (el 2012 cotiza ~$15,9M).",
        "note": "Si el aire funciona, la caja no golpea y el motor no pierde refrigerante ni aceite, es un muy buen auto; si no, los repuestos premium borran la ventaja de precio."
    },
]

joyas_cards = []
for j in joyas:
    joyas_cards.append(f"""
    <article class="alt-card">
      <div class="alt-rank">{j["rank"]}</div>
      <div class="alt-body">
        <div class="rel-head"><h3>{escape(j["name"])}</h3><span class="pill pill-{j["kind"]}">{escape(j["pill"])}</span></div>
        <div class="alt-price">{escape(j["price"])}</div>
        <p><strong>Por qué:</strong> {escape(j["why"])}</p>
        <p><strong>Pero:</strong> {escape(j["but"])}</p>
        <p class="small muted">{escape(j["note"])}</p>
      </div>
    </article>""")

# Segunda línea table (selección verificada)
segunda = [
    ("Peugeot 308 1.6 Allure manual 2013", "120.000 km · $10,5M · CABA", "1.6 aspirado manual, 2 airbags; ficha declara ESP (verificar). Evitar THP y AL4."),
    ("Citroën C3 1.5 Tendance 2013", "88.000 km · US$ 5.800 (≈ $9,57M) · CABA", "City car con pocos km reales; 2 airbags, sin ESP. Revisar correa y tren delantero."),
    ("Citroën C-Elysée 1.6 VTi 2018", "150.000 km · $9,99M · Vicente López", "El auto más nuevo del radar, sedán con baúl; 2 airbags, baja reventa. Buscar 2017+ con 4 airbags y ESP, pero las unidades vistas no lo confirman."),
    ("Honda Fit 2011 LX-L AT", "175.000 km · $10M · CABA", "5AT con convertidor y cadena; gran mecánica, pero granizo en el techo, 2 airbags y sin ESP. Caro para su año."),
    ("Honda City 2011 LX manual", "201.600 km · $10,5M", "Mecánica Honda confiable y sedán con baúl; 201.600 km, 2 airbags, sin ESP y repuestos caros."),
    ("Chevrolet Sonic 1.6 LT manual 2012", "106.000 km · $8.239.502 · CABA", "Barato y con pocos km; repuestos de carrocería y reventa flojos. La LTZ manual declara ESP."),
    ("Fiat Línea 1.8 Absolute manual 2012", "196.000 km · $8,8M · CABA", "Sedán grande barato; 2 airbags, repuestos específicos. Evitar Dualogic."),
    ("Hyundai i10 1.2 GLS 2014", "112.470 km reales · $9,9M · CABA", "Ciudad puro, cadenero y con pocos km; a $9,9M compite con un Gol Trend 2015 más grande."),
    ("Renault Symbol 1.6 Expression 2013", "120.000 km · $6,95M · CABA", "Sedán barato y simple; seguridad básica. Confirmar que el precio sea total y no anticipo."),
    ("Ford Fiesta Max One 1.6 2013", "133.497 km · $8,49M", "Plataforma vieja (no Kinetic), 1.6 8v Rocam; barato y simple, seguridad de otra época."),
]
segunda_rows = "".join(f'<tr><td><strong>{escape(a)}</strong></td><td class="wrap small">{escape(b)}</td><td class="wrap small">{escape(c)}</td></tr>' for a, b, c in segunda)

# ---------------- SUVs, familiares y chinas ----------------
suv_rows_data = [
    ("Ford EcoSport 2.0 XLS 4x2 manual 2009", "162.500 km · $10.000.000 · Avellaneda", "2.0 Duratec cadenero, ABS + 2 airbags, sin ESP; cubiertas nuevas, VTV 03/2027.", "https://auto.mercadolibre.com.ar/MLA-2413223507-ford-ecosport-20-xls-4x2-_JM"),
    ("Ford EcoSport 2.0 XLS 4x2 manual 2012", "234.000 km · $10.550.000 · Lomas de Zamora", "“Nada por hacerle” según el aviso; 2 airbags + ABS, sin ESP. Consumo alto.", "https://auto.mercadolibre.com.ar/MLA-4261408316-ford-ecosport-20-my10-xls-4x2-_JM"),
    ("Ford EcoSport 2.0 XLS 4x2 manual 2012 · GNC", "265.000 km · $9.500.000 · CABA", "Piso real del modelo: GNC 5ª, 265.000 km, 2 airbags + ABS. Solo con revisión de válvulas y GNC.", "https://auto.mercadolibre.com.ar/MLA-2386298395-ford-ecosport-20-my10-xls-4x2-_JM"),
    ("Renault Duster 1.6 4x2 Confort Plus ABS 2014", "128.000 km · $10.500.000 · San Isidro", "Titular, ABS + 2 airbags, sin ESP; “detalles de uso”. La unidad más razonable del modelo.", "https://auto.mercadolibre.com.ar/MLA-2409181193-renault-duster-16-4x2-confort-plus-abs-110cv-_JM"),
    ("Renault Duster 1.6 4x2 Confort Plus ABS 2014 · GNC", "230.000 km · $9.063.523 · CABA", "Distribución, embrague y frenos nuevos; GNC de 2 tubos. Verificar VTV y ABS/airbags.", "https://auto.mercadolibre.com.ar/MLA-4308238654-renault-duster-16-4x2-confort-plus-abs-110cv-_JM"),
    ("Chevrolet Spin 1.8 LTZ 5as 2014", "250.000 km · $10.500.000 · CABA", "Único dueño, distribución completa recién hecha; 5 plazas, 2 airbags. Solo si necesitás baúl/espacio.", "https://auto.mercadolibre.com.ar/MLA-4231500160-chevrolet-spin-18-ltz-5as-105cv-_JM"),
]
suv_rows = "".join(
    f'<tr><td><strong>{escape(a)}</strong></td><td class="wrap small">{escape(b)}</td><td class="wrap small">{escape(c)}</td><td>{f"<a href=\"{d}\" target=\"_blank\" rel=\"noopener\">Ver aviso</a>"}</td></tr>'
    for a, b, c, d in suv_rows_data
)

suv_section = f"""
  <div class="section-head" style="margin-top:34px">
    <div class="eyebrow">SUV, familiares, pickups y chinas ≤ $11M</div>
    <h2>¿Vale la pena una SUV o un familiar viejo antes que un hatch/sedán?</h2>
    <p>No hay un crossover moderno y seguro por ≤ $11M en CABA/GBA: la oferta en pesos es de SUVs 2007-2015, monovolúmenes 2008-2014, furgones y pickups livianas. Para la mayoría de los casos, un hatch o sedán de los relevantes es más nuevo, más seguro y más barato de mantener. Solo tres excepciones tienen sentido si el uso lo justifica: <strong>Suran manual</strong> (ya en el top 10), <strong>EcoSport 2.0 manual</strong> y <strong>Duster 1.6 manual con historial</strong>.</p>
  </div>
  <div class="market-notes">
    <div class="note-card"><h3>1. Ford EcoSport 2.0 manual (2008-2012)</h3><p><strong>La SUV más racional ≤ $11M.</strong> Motor 2.0 Duratec HE cadenero de 143 cv, caja manual de 5ª, 2 airbags + ABS, sin ESP. Precios: <strong>$9,5M-$10,55M</strong> con 162.000-265.000 km. Preferir 2.0 sobre 1.6 8v (98 cv) y evitar PowerShift (2013+) y 1.5 Dragon (correa bañada). Consumo 10-12 L/100 km. Es de diseño 2003: seguridad y eficiencia de otra época.</p></div>
    <div class="note-card"><h3>2. Renault Duster 1.6 4x2 manual (2014-2015)</h3><p><strong>Solo con historial y unidad verificada.</strong> La limpia con 128.000 km está a <strong>$10,5M</strong>; la de 230.000 km con GNC y distribución nueva, a $9,06M. Muchas fichas declaran ABS/airbags “No” o directamente son ex taxi, GNC o tienen deudas. El 2.0 4x4 de $11M suma $800.000 de multas. Latin NCAP 2021 con 2 airbags + ESC: <strong>0★/0★</strong>. No es mejor que un hatch/sedán por la misma plata.</p></div>
    <div class="note-card"><h3>3. Chevrolet Spin: solo por espacio</h3><p>En pesos ≤ $11M solo hay <strong>5 plazas</strong> y unidades de 200.000-250.000 km. La más razonable es una 2014 LTZ con 250.000 km y distribución recién hecha a <strong>$10,5M</strong>; la 2016 LT con GNC y 213.000 km está en $11M + transferencia. Correa + bomba de agua son críticas; sin test Latin NCAP propio. Una Suran manual 2010-2012 con menos km y menor precio es mejor compra.</p></div>
    <div class="note-card"><h3>4. Para trabajo, no para familia</h3><p><strong>Hoggar 2014</strong> desde $9M (GNC, 175.000 km), <strong>Strada 1.4 Working CD 2015</strong> $9,8M (234.500 km, ABS + 2 airbags), <strong>Montana 2012</strong> desde $10M (200.000 km). Son 2 plazas o pickup chica, con seguridad muy baja. <strong>Evitar:</strong> Chery Tiggo I (Tiggo 3 sacó 0★/1★), Tucson CRDi 2007-09 (diésel viejo, 155.000-440.000 km), Kia Sportage 1998-2002, Lancer 2015 CVT, furgones Partner/Kangoo/Berlingo 2 plazas y cualquier SUV publicada a $6M-$9M: casi siempre es anticipo, deuda o motor roto.</p></div>
  </div>
  <div class="card table-wrap" style="margin-top:14px">
    <table class="tabla">
      <thead><tr><th>Aviso verificado</th><th>Año · km · precio · ubicación</th><th>Lectura</th><th>Link</th></tr></thead>
      <tbody>{suv_rows}</tbody>
    </table>
  </div>
  <div class="callout callout-light" style="margin-top:14px"><strong>Trampas de SUV que conviene conocer:</strong> un Duster 2013 Luxe Nav a $9.299.000 era <strong>anticipo</strong> (la tarjeta de MercadoLibre lo muestra como precio); un EcoSport 2013 Freestyle con 87.300 km publicado a $6M en Facebook tenía <strong>contado $14,9M</strong>; un Duster 2017 a $10,5M era <strong>ex taxi con 319.684 km</strong>, despintado y con GNC; un Tucson 2009 a $8,8M debía <strong>$1,2M de infracciones</strong> y tenía el tren delantero para reparar. Siempre leer la descripción y separar “anticipo” de precio total.</div>
"""

radar_html = f"""<section id="ampliado" class="section">
  <div class="section-head">
    <div class="eyebrow">Radar ampliado · más marcas y modelos ≤ $11M</div>
    <h2>Más allá de los cinco favoritos: dónde está la plata y dónde están las trampas</h2>
    <p>Escaneamos <strong>63 modelos de 25 marcas</strong> en MercadoLibre (usados ≤ $11M, búsqueda nacional) y abrimos los avisos más interesantes de CABA/GBA. La oferta se concentra en <strong>Volkswagen, Renault, Peugeot, Ford, Fiat y Chevrolet</strong>; los modelos modernos de Honda, Hyundai, Kia, las SUV y las marcas chinas casi no aparecen bajo el tope. La mayor parte de las oportunidades reales del barrido estaba en <strong>avisos publicados en dólares</strong> (referencia oficial $1.650; en la práctica suelen pagarse a otro tipo de cambio).</p>
  </div>

  <div class="card chart-card">
    <div class="chart-legend"><span><i class="sw under"></i> Avisos usados ≤ $11M por marca (sin los 5 favoritos del informe principal)</span></div>
    <div class="chart">{''.join(brand_bars)}</div>
    <p class="footnote">Conteo de tarjetas de resultados de MercadoLibre al 19/12/2026; incluye avisos en USD, unidades muy caminadas y publicaciones repetidas. No equivale a unidades recomendables. No incluye pickups ni furgones (Saveiro, Partner, Kangoo, Strada, Berlingo, Hoggar) ni los cinco favoritos del informe principal.</p>
  </div>

  <div class="section-head" style="margin-top:32px">
    <div class="eyebrow">Las joyas ocultas del radar ampliado</div>
    <h2>Diez modelos que conviene mirar fuera de las cinco marcas favoritas</h2>
    <p>Ordenados por relación precio/producto/confiabilidad/seguridad para un primer auto. El Fiesta Kinetic manual full y el Fluence 2.0 Privilege manual son los que mejor combinan seguridad y confiabilidad; el resto tiene algún compromiso claro que se explica en cada ficha. Son candidatos, no recomendaciones a ciegas: la revisión mecánica y de papeles sigue siendo obligatoria.</p>
  </div>
  <div class="alt-grid">{''.join(joyas_cards)}</div>

  <div class="callout callout-light" style="margin-top:16px"><strong>Regla de oro con los avisos en dólares:</strong> el precio en USD no es el precio final en pesos. Varios se pagan en billetes o a un tipo de cambio distinto del oficial, y algunos publican un valor y piden otro en la descripción (por ejemplo, un Fit 2011 listado a US$ 6.390 que en la descripción pide US$ 7.500). Confirmar por escrito moneda, tipo de cambio y si el precio incluye transferencia.</div>

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Segunda línea y nichos</div>
    <h2>Otras opciones verificadas que no llegan al top 10</h2>
    <p>Sirven si aparece una unidad excepcional o si el presupuesto es más ajustado; no son mejores que las joyas ocultas ni que las alternativas del informe principal.</p>
  </div>
  <div class="card table-wrap">
    <table class="tabla">
      <thead><tr><th>Modelo / versión</th><th>Año · km · precio · ubicación</th><th>Lectura</th></tr></thead>
      <tbody>{segunda_rows}</tbody>
    </table>
  </div>

  {suv_section}

  <div class="section-head" style="margin-top:32px">
    <div class="eyebrow">Lo que no entra y las trampas del radar</div>
    <h2>Qué marcas quedan afuera de $11M y qué evitar en el camino</h2>
  </div>
  <div class="market-notes">
    <div class="note-card"><h3>No entran ≤ $11M</h3><p><strong>Onix II (2020+), Onix Plus, Cruze II 1.4T, Civic 2012+, Corolla 2017+, Yaris 2021+, Polo 2018+, Virtus, HB20, HR-V, ASX, SX4, Kia Cerato y Captur</strong> quedan arriba del tope. De las marcas chinas solo hay <strong>Chery QQ/Face y Geely LC</strong>, con red de repuestos y reventa muy malas; BAIC, DFSK, Changan, BYD y MG no tienen hatch/sedán ≤ $11M en CABA/GBA.</p></div>
    <div class="note-card"><h3>THP: tentación carísima</h3><p>Peugeot 308/408 1.6 THP y Citroën C4 Lounge THP se consiguen por $7-10,5M con pocos km, pero cadena, bomba de alta presión, carbonilla y fugas pueden costar $2-5M. No es un motor para un primer auto con presupuesto ajustado. El 2.0 aspirado manual o el HDi con historial son otra cosa; el C4 Lounge 2.0 manual es casi inexistente ≤ $11M.</p></div>
    <div class="note-card"><h3>AL4, i-Motion y Dualogic</h3><p>Las automáticas AL4/AT8 de Peugeot/Citroën, la i-Motion de VW y la Dualogic de Fiat son cajas automatizadas o de convertidor antiguo con fama de tirones y reparaciones caras. Si el aviso no dice “manual”, asumir automática y buscar otra unidad. En Focus III y Fiesta Kinetic, evitar Powershift.</p></div>
    <div class="note-card"><h3>Anticipos disfrazados</h3><p>VW Voyage 2016 a $9,9M (“anticipo”), Renault Fluence 2015 a $8,5M (final $13,5M), Peugeot 308 2014 a $8M (final $13,8M), VW Suran 2015 a $9,5M (contado $14,5M), Agile 2013 a $7,5M + 24 cuotas y Duster 2013 a $9,3M (anticipo). Si el precio parece bueno, leer la descripción completa y pedir el total por escrito.</p></div>
    <div class="note-card"><h3>Deudas, chocados y “para valientes”</h3><p>Focus 2009 a $4,9M con $900.000 de patente y 147 infracciones; Tiida 2009 a $6,5M con $2M de multas; Voyage 2016 “choque sin arreglar” a $10,2M; Sonic 2014 con motor para hacer a $7M; Duster 2017 ex taxi con 319.684 km a $10,5M. El precio bajo puede esconder meses de trámites o una reparación mayor.</p></div>
    <div class="note-card"><h3>SUV viejas y chinas: mucho auto, poca seguridad</h3><p>Chery Tiggo, Tucson CRDi 2007-09, Kia Sportage 1998-2002, Lancer CVT, furgones 2 plazas y pickups livianas no son un ahorro real: seguridad muy baja, repuestos caros o inciertos y mantenimiento exigente. La Tiggo 3 sacó 0★/1★ (2019), la Strada 2022 1★ y el Duster 2021 0★/0★ con 2 airbags + ESC. La Suran (3★/3★) y una EcoSport/Duster manual sana son lo único pasable, y solo si el uso lo justifica.</p></div>
    <div class="note-card"><h3>Cruze II 1.4T y Onix II: no a ciegas</h3><p>El Cruze II 1.4T (2016-2019) tiene casos de rotura de pistón n.º 1/consumo de aceite y exige aceite Dexos1 Gen2 y compresión verificada; a ≤ $11M solo aparecería una unidad castigada. El Onix II/Onix Plus 2020+ directamente no entra y usa correa bañada en aceite. No estirarse por una unidad dudosa solo por tener un año más.</p></div>
    <div class="note-card"><h3>Fichas de ML poco confiables</h3><p>Varias fichas declaran “sin airbag”, “ABS: No” o “ESP: Sí” donde no corresponde, y las descripciones automáticas de agencias son genéricas. Verificar equipamiento por VIN, pedir fotos del interior (volante, airbags, comandos) y escanear el auto antes de comprar.</p></div>
  </div>

  <details class="details-card">
    <summary>Ver el escaneo completo de 63 modelos ≤ $11M en MercadoLibre</summary>
    <div class="table-wrap">
      <table class="tabla">
        <thead><tr><th>Marca</th><th>Modelo</th><th>Avisos ≤ $11M</th><th>Automáticos</th><th>Piso observado</th><th>Ejemplo</th><th>Lectura</th></tr></thead>
        <tbody>{''.join(scan_rows)}</tbody>
      </table>
    </div>
    <p class="footnote">Conteos de tarjetas de resultados de MercadoLibre al 19/12/2026. El “piso observado” es el menor precio publicado en el barrido (puede ser USD, un anticipo o una unidad con problemas). Los modelos con “no encontrado” en el slug no se incluyeron. Los automáticos son los que declara el filtro de MercadoLibre; pueden incluir cajas automatizadas.</p>
  </details>
</section>"""

OUT.write_text(radar_html, encoding="utf-8")
print(f"OK -> {OUT} ({len(radar_html):,} chars)")
