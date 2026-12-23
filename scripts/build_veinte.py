# -*- coding: utf-8 -*-
"""Genera el bloque HTML del escenario presupuesto ampliado a $20M (actualización 23-dic-2026)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "datos" / "veinte_html.txt"

auto_rows = [
    ("1", "Toyota Corolla XEI Pack CVT 2017",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2176378813-toyota-corolla-xei-pack-18-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "83.200 km · <strong>$20M + $750.000 de deuda</strong> (~$20,75M) · Avellaneda · Sorice",
     "7 airbags + ESP · 5★ Latin NCAP (2017/2019)",
     "1.8 2ZR-FE + CVT. La seguridad y confiabilidad más completas del lote; cuero y 83.200 km. Alternativa: XEI AT 2017, 220.000 km, $19M (Toyota Federico, CABA; financiación con anticipo de $7,45M: confirmar contado).",
     "La deuda de $750.000 la deja arriba de $20M: negociar o mirar la de 220.000 km. No hay Corolla 2018+ de contado ≤$20M: el piso es ~$21,1M (Kavak, 2019 XLI CVT, 124.000 km). Si podés estirar a $21M-$23M, un Corolla 2018-2020 CVT con menos km es la mejor compra de todas. Exigir historial de CVT."),
    ("2", "Fiat Argo 1.8 Precision AT 2018 (Kavak) · alternativa 2020 Córdoba",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4251796016-fiat-argo-18-precision-auto-_JM" target="_blank" rel="noopener">Ver 2018 · 31.387 km</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4356110928-fiat-argo-18-precision-at-_JM" target="_blank" rel="noopener">Ver 2020 · 58.000 km</a>',
     "31.387 km · <strong>$18.677.953</strong> · CABA · Kavak · también 2020 · 58.000 km · $19,5M · Córdoba · particular",
     "4 airbags + ESP (verificar VIN)",
     "1.8 E.torQ + AT6 Aisin de convertidor. El Argo 2018 de Kavak tiene 31.387 km, precio de contado explícito y 7 días/300 km de prueba: la mejor relación seguridad/caja/km/precio dentro de CABA. El 2020 de Córdoba es de único dueño, con services oficiales, cuero y 58.000 km.",
     "El 2018 tiene 8 años: revisar correa, refrigeración, tren delantero y caja aunque venga de Kavak. El 1.8 consume 10-11 L/100 km en ciudad. La seguridad es media (4 airbags; estructura evaluada como inestable por NCAP en la versión de 2 airbags)."),
    ("3", "VW Virtus 1.6 MSI AT 2019 (Trendline / Comfortline)",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4236031812-volkswagen-virtus-16-msi-trendline-at-_JM" target="_blank" rel="noopener">Trendline 72.000 km</a> · <a href="https://auto.mercadolibre.com.ar/MLA-2380008737-volkswagen-virtus-16-comfortline-at-_JM" target="_blank" rel="noopener">Comfortline 50.000 km</a>',
     "72.000 km · <strong>$19.041.583</strong> · Malvinas Argentinas (particular, único dueño) · 50.000 km · <strong>$20M</strong> · CABA (particular, único dueño)",
     "4 airbags + ESP · Virtus 5★ Latin NCAP (2018, 4 airbags)",
     "1.6 MSI 110 cv + Aisin AT6 de convertidor (no CVT ni DSG). El Trendline de 72.000 km y el Comfortline de 50.000 km son las mejores relaciones seguridad/caja/km por ≤$20M. También hay 2021 Comfortline AT 119.000 km a $19,9M.",
     "Solo 4 airbags (no 6). Revisar el eje trasero: hay reportes brasileños de fisuras en Virtus; también correa seca, tren delantero y caja. El Comfortline 50.000 km está publicado hace 3 meses: confirmar disponibilidad y precio total. Evitar el 1.0 TSI DSG."),
    ("4", "Chevrolet Onix Plus 1.0 Turbo Premier AT 2020-2021",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2431631249-chevrolet-onix-plus-10-turbo-premier-at-_JM" target="_blank" rel="noopener">2021 · 81.300 km</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4363580752-chevrolet-onix-plus-10-turbo-premier-at-_JM" target="_blank" rel="noopener">2020 · 88.968 km</a>',
     "81.300 km · <strong>$19,3M</strong> · Avellaneda (Zento Toyota) · 88.968 km · <strong>$19,5M</strong> · CABA (JR Automotores)",
     "6 airbags + ESP · 5★ Latin NCAP (2019)",
     "1.0 turbo 3 cilindros + caja automática GM de 6 marchas. La automática moderna más equilibrada: sedán con baúl, 6 airbags, ESP y 5 estrellas. La unidad 2021 tiene 81.300 km, garantía de tienda oficial y 1 día publicada. También hay Onix hatch 2020 Premier II AT, 73.000 km, $18M (Castelar).",
     "Correa de distribución bañada en aceite y turbo: exigir aceite Dexos1 Gen2, services cada 10.000 km e historial; presupuestar correa preventiva si no hay comprobante. Ambas tienen etiqueta de “Anticipo” ($9,8M y $5M) y financiación: confirmar el precio de contado. Tiene 6 airbags (la descripción de JR solo menciona frontales: verificar VIN)."),
    ("5", "Chevrolet Onix 1.4 LTZ AT 2019 (y 2018)",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2382974119-chevrolet-onix-14-ltz-at-98cv-_JM" target="_blank" rel="noopener">2019 · 35.300 km</a> · <a href="https://auto.mercadolibre.com.ar/MLA-2339427295-chevrolet-onix-14-ltz-at-_JM" target="_blank" rel="noopener">2018 · 39.157 km</a>',
     "35.300 km · <strong>$18M</strong> · La Matanza · particular · 39.157 km · <strong>$18.431.814</strong> · Tigre · Kavak",
     "2 airbags + ABS · 3★ Latin NCAP (2018, 2 airbags) · sin ESP",
     "1.4 8v + caja automática de 6 marchas. El Onix 2019 de 35.300 km es particular, está libre de deuda, con VTV 2027, grabado y verificación hecha; el 2018 de Kavak tiene 39.157 km. Son el mejor kilometraje/precio del mercado.",
     "Seguridad vieja: 2 airbags y sin ESP (el 2019 tampoco suma ESP). Es la generación anterior del Onix: motor y caja simples y baratos, pero si vas a rutear o llevar gente, un Argo Precision/Virtus/Onix Plus es mejor. Revisar correa, tren delantero y caja."),
    ("6", "Fiat Cronos 1.8 Precision AT6 2021",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2349711393-fiat-cronos-18-precision-auto-_JM" target="_blank" rel="noopener">Kavak · 88.027 km</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4135778460-fiat-cronos-18-16v-precision-at6-_JM" target="_blank" rel="noopener">84.000 km · US$ 11.000</a>',
     "88.027 km · <strong>$18.775.074</strong> · Tigre · Kavak · 84.000 km · US$ 11.000 (~$18,2M BNA) · CABA",
     "4 airbags + ESP (verificar VIN)",
     "1.8 E.torQ + AT6 Aisin: la combinación mecánica más robusta de Fiat, con más empuje que el 1.3 y repuestos baratos. La unidad de Kavak tiene 88.027 km y precio de contado explícito; la de US$ 11.000 tiene 84.000 km.",
     "El 1.8 consume 10-11 L/100 km en ciudad; revisar refrigeración, correa y caja. La seguridad es aceptable pero la estructura fue evaluada como inestable por NCAP. Confirmar tipo de cambio y contado en la unidad en dólares. Ojo: el Cronos 2021 de $17,5M en Escobar (136.600 km) tiene anticipo de $8M + cuotas."),
    ("7", "Chevrolet Cruze 1.4T LTZ / LTZ Plus AT 2019 (y 2018)",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4277859982-chevrolet-cruze-14-ltz-at-sedan-_JM" target="_blank" rel="noopener">LTZ Plus 148.000 km · $19M</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4364316796-chevrolet-cruze-14-ltz-at-sedan-_JM" target="_blank" rel="noopener">LTZ 100.000 km · $20M</a>',
     "148.000 km reales · <strong>$19M</strong> · La Plata · particular · 100.000 km · <strong>$20M</strong> · Rosario · agencia",
     "6 airbags + ESP · 5★ Latin NCAP (desde mayo 2019; el 2018 tiene 4 airbags)",
     "1.4 turbo 153 cv + automática de 6 marchas. El LTZ Plus de La Plata es 2.º dueño, km de ruta y suma punto ciego, detector de carril, luces altas automáticas y estacionamiento asistido. También hay 2018 LTZ AT sedán, 79.410 km, US$ 11.900 (~$19,7M BNA / $20,3M blue), único dueño.",
     "El 1.4T exige aceite Dexos1 Gen2 y servicios al día: en unidades tempranas hubo consumo de aceite y rotura de pistón. Solo con historial, compresión y escáner. El Cruze 2020 Premier de 77.400 km a $19M (Sorice) tiene <strong>$2.000.000 de deuda</strong> a cargo del comprador: costo real ~$21M. El 2018 en dólares puede superar $20M según el tipo de cambio."),
    ("8", "Fiat Cronos 1.3 Drive GSE CVT 2023",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2431623177-fiat-cronos-drive-13-gse-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "64.932 km · <strong>$19,3M</strong> · CABA · Darc Usados (concesionaria)",
     "2 airbags + ESP",
     "1.3 Firefly + CVT Aisin K312 (misma familia que el Yaris) y cadena. El auto más nuevo y con menos km de las automáticas verificadas en CABA; concesionaria con garantía y facturación.",
     "1.3 CVT es lento y glotón en tránsito pesado (un dueño reportó 15,3 L/100 km en CABA con A/C); <strong>2 airbags</strong> y NCAP pobre. No es para ruta cargada ni para quien prioriza seguridad. Confirmar que $19,3M sea contado."),
    ("9", "Nissan Versa 1.6 Advance CVT 2021",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4173644542-nissan-versa-16-advance-at-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "80.000 km · <strong>$19,75M</strong> · Hurlingham · Diler Automóviles",
     "6 airbags + ESP (si es la generación nueva con CVT)",
     "1.6 HR16 + CVT Jatco. Buen equipamiento y 80.000 km; también hay 2021 Advance AT 122.000 km a $19,59M y V-Drive AT 93.000 km a US$ 11.900.",
     "El aviso tiene “Anticipo de $10,9M” y financiación: confirmar que $19,75M sea el precio de contado. La CVT Jatco exige fluido NS-3 y services cada 40.000-50.000 km: solo con historial. Ojo: el Versa 2020 Sense AT de $18,9M en San Fernando describe caja de 4 velocidades y doble airbag (generación vieja): verificar VIN."),
    ("10", "Toyota Yaris 1.5 S CVT 2018",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4318281916-toyota-yaris-15-107cv-s-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "189.000 km · <strong>$18,5M</strong> · CABA · particular",
     "7 airbags + VSC (versión S; verificar VIN)",
     "1.5 2NR-FE + CVT. Primera mano, todos los services en Toyota y uso de ruta según el aviso. Es la única Yaris automática de contado ≤$20M en todo el país.",
     "189.000 km: presupuestar tren delantero, suspensión y service de CVT. La estructura del Yaris fue evaluada como inestable por Latin NCAP en la versión de 2 airbags (1★); no pagar sobreprecio “por ser Toyota”. Las Yaris 2021+ CVT con pocos km piden $22M-$25M."),
]

auto_tr = []
for n, name, link, price, safe, mech, risk in auto_rows:
    auto_tr.append(
        f'<tr><td class="num"><strong>{n}</strong></td>'
        f'<td><div class="model-cell"><strong>{name}</strong>{link}</div></td>'
        f'<td class="wrap small">{price}</td><td class="wrap small">{safe}</td>'
        f'<td class="wrap small">{mech}</td><td class="wrap small">{risk}</td></tr>'
    )

manual_cards = """
<div class="market-notes">
  <div class="note-card"><h3>Mejor manual: Nissan Versa 1.6 MT 2020</h3><p><strong>6 airbags + ESP, sin riesgo de CVT.</strong> La <strong>versión Advance</strong> con 63.500 km está a <strong>$18.990.000</strong> en Córdoba (<a href="https://auto.mercadolibre.com.ar/MLA-2164681139-nissan-versa-16-advance-mt-_JM" target="_blank" rel="noopener">ver aviso</a>; 6 meses publicado). En CABA hay una <strong>Sense MT 2020 con 55.000 km a $19M</strong> (Masiv Motors; service completo recién hecho, cubiertas nuevas; <a href="https://auto.mercadolibre.com.ar/MLA-4353389394-nissan-versa-16-sense-mt-_JM" target="_blank" rel="noopener">ver aviso</a>). La mejor relación seguridad/km/caja si aceptás caja manual.</p></div>
  <div class="note-card"><h3>Toyota manuales: Corolla 2017 XLI o Yaris 2019 XS</h3><p><strong>Corolla XLI 2017, 167.000 km, $19,8M, Santa Fe:</strong> 7 airbags + ESP y caja manual de 6ª; lejos y con km alto, pero misma seguridad que el Corolla automático. <strong>Yaris XS 2019, 105.000 km, $17,99M, Lanús:</strong> 1.5 cadenero y manual de 6ª; al ser XS 2019 (antes de MY2021) no tiene los 7 airbags de las versiones tope. Verificar equipamiento y precio contado.</p></div>
  <div class="note-card"><h3>Manuales alternativos: Duster 2019 o 208 Active 2018</h3><p><strong>Renault Duster 1.6 Ph2 4x2 Expression MT 2019, 62.000 km, $16,9M, Morón (Liv Motors):</strong> VTV al día, papeles listos; el mejor km/año entre las SUV manuales, aunque la seguridad es básica. <strong>Peugeot 208 Active 2018 MT, 80.000 km, $13,4M, CABA (Entredueños):</strong> primer dueño, deja $6,6M de margen; es el 208 viejo, con seguridad y mecánica simples (no el 208 II).</p></div>
  <div class="note-card"><h3>Económico con correa húmeda y “manuales” truchos</h3><p><strong>Chevrolet Onix Plus 1.2 LT MT 2023, 59.000 km, $17,9M, Avellaneda:</strong> 6 airbags, ESP y 5★, pero correa bañada en aceite: solo con services documentados (confirmar ficha). <strong>Ojo:</strong> los Cronos y Argo 2024 con 28.000 km publicados a $15M son <strong>“solo financiado, anticipo + cuotas”</strong>: no son precio de contado.</p></div>
</div>
"""

trap_cards = """
<div class="market-notes">
  <div class="note-card"><h3>Peugeot 208 “baratos” (Nexo y planes)</h3><p>Los 208 Feline/Allure 2019-2022 de $12M-$18,5M publicados por <strong>Nexo Automotriz</strong> son <strong>solo financiación: el precio publicado es el anticipo</strong> (anticipos desde $6,5M-$7M + cuotas). El “208 2024 Active Pack 50.000 km a $13,5M” es un <strong>plan de ahorro</strong> (38 de 120 cuotas pagas). Además, el 208 II tiene 4 airbags y 2★ NCAP; el 1.2 PureTech usa correa bañada en aceite. No son el “208 seguro barato”.</p></div>
  <div class="note-card"><h3>Cronos y Argo 2024 a $15M</h3><p><strong>No es precio final.</strong> La descripción dice: “Solo financiado, anticipo más cuotas fijas. No es precio final”. El Argo muestra anticipo de $6,5M. Son anuncios de financiación, no unidades de $15M.</p></div>
  <div class="note-card"><h3>Yaris “baratos”</h3><p><strong>Yaris 2024 XS MT 98.000 km a $14,9M:</strong> anticipo de $14,9M + 24 cuotas de $650.000 (unidad prendada). <strong>Yaris 2020 XLS 79.000 km a $15M:</strong> anticipo + cuotas de $475.000. <strong>Yaris 2021 XS 126.000 km a $20M:</strong> la descripción dice “valor de contado $21.800.000”. Ninguno es un Yaris de contado ≤$20M.</p></div>
  <div class="note-card"><h3>Deudas que cambian el precio: Sorice</h3><p><strong>Corolla XEI Pack CVT 2017, 83.200 km:</strong> $20M + <strong>$750.000</strong> de patente e infracciones a cargo del comprador (~$20,75M). <strong>Cruze 2020 Premier AT, 77.400 km:</strong> $19M + <strong>$2.000.000</strong> de deuda a cargo del comprador (~$21M). Negociar la deuda o descartar.</p></div>
  <div class="note-card"><h3>“Financiación con DNI” y precios señuelo</h3><p><strong>Onix 2021 Premier II AT 93.000 km a $19,7M:</strong> la descripción dice “Precio total $21.000.000; resto en 24 cuotas”. <strong>T-Cross 2019 MT a $15M:</strong> precio final $22M. <strong>Tracker 2024 LTZ AT a $18M:</strong> es el anticipo. <strong>Nivus 2023 AT a $18M:</strong> “$17M + cuotas con DNI”. <strong>Onix Plus 2020 a $15M</strong> (Vanguardia) y <strong>Tracker 2023 MT a $18M</strong> (Lem133): confirmar contado y deudas antes de viajar.</p></div>
  <div class="note-card"><h3>Etiquetas de “Anticipo de $X”</h3><p>Onix Plus 2021 ($19,3M, anticipo $9,8M), Onix Plus 2020 ($19,5M, anticipo $5M), Versa 2021 ($19,75M, anticipo $10,9M), Cronos 2021 ($17,5M, anticipo $8M), Onix hatch 2020 ($18M, anticipo $10M), Corolla 2017 AT ($19M, anticipo $7,45M) y Cronos 2022 CVT ($20M, “solo con DNI”). En MercadoLibre el anticipo suele ser el mínimo para financiar; <strong>pedir por escrito el valor de contado total</strong>.</p></div>
  <div class="note-card"><h3>Versa 2020 Sense AT y Onix de Merlo</h3><p>El <strong>Versa 2020 Sense AT de $18,9M</strong> (San Fernando) describe <strong>caja de 4 velocidades y doble airbag</strong>: es la generación vieja, no la Versa nueva con CVT, 6 airbags y ESP. Confirmar VIN o descartar. El <strong>Onix 2020 de Merlo a $16,9M</strong> dice 123.000 km en el listado y <strong>132.000 km</strong> en la descripción: verificar odómetro y services.</p></div>
  <div class="note-card"><h3>Lo que sigue igual de riesgoso</h3><p>Powershift (Fiesta/Focus y EcoSport pre-2018; la EcoSport 2018+ pasó a caja 6F de convertidor, pero la 1.5 Dragon mantiene correa húmeda y las SE/Freestyle bajaron a 2 airbags), THP (308/408/C4 Lounge), AL4 (PSA), i-Motion/Dualogic (VW/Fiat), CVT Jatco sin historial y correas bañadas en aceite (Onix 1.0/1.2, EcoSport Dragon, PureTech) sin services. El presupuesto más alto no elimina esos riesgos.</p></div>
</div>
"""

veinte_html = f"""<section id="veinte" class="section">
  <div class="section-head">
    <div class="eyebrow">Actualización · 23-dic-2026 · Presupuesto ampliado a $20M</div>
    <h2>Con $20 millones: los favoritos ya entran, pero el automático bueno todavía exige elegir bien</h2>
    <p>El salto de $11M a $20M cambia el panorama: aparecen <strong>Corolla 2017+ CVT, Argo 1.8 AT 2018 con pocos km, Virtus 1.6 AT, Onix Plus 1.0T AT, Onix 1.4 LTZ AT 2019, Cronos 2021 1.8 AT6, 208 Tiptronic y Versa 2020+</strong>. Pero las unidades realmente buenas siguen concentradas en <strong>$18M-$20M</strong>, muchas publicaciones bajas son anticipos o financiación, y <strong>no hay Corolla 2018+ ni Yaris 2021+ CVT de contado ≤$20M</strong>: los pisos reales son ~$21,1M y ~$22M-$25M. Si el automático es obligatorio, este es el ranking real verificado.</p>
  </div>

  <div class="verdict-grid">
    <div class="vg-box vg-good">
      <h3>Mejor equilibrio dentro de $20M: Fiat Argo 1.8 Precision AT 2018 (Kavak)</h3>
      <p><strong>31.387 km · $18.677.953 · CABA · Kavak.</strong> 4 airbags + ESP (verificar VIN), motor 1.8 E.torQ y caja Aisin AT6 de convertidor, con 7 días/300 km de prueba y precio de contado explícito. Es la mejor relación seguridad/caja/km/precio dentro de CABA. Alternativa 2020 en Córdoba: 58.000 km, único dueño, $19,5M. <a href="https://auto.mercadolibre.com.ar/MLA-4251796016-fiat-argo-18-precision-auto-_JM" target="_blank" rel="noopener">Ver Argo 2018</a>.</p>
    </div>
    <div class="vg-box vg-good">
      <h3>Mejor seguridad y confiabilidad: Toyota Corolla 2017+ CVT (con letra chica)</h3>
      <p><strong>7 airbags + ESP y 5★ NCAP.</strong> El <strong>XEI Pack CVT 2017 con 83.200 km a $20M</strong> tiene $750.000 de deuda a cargo del comprador (real ~$20,75M); el <strong>XEI AT 2017 con 220.000 km a $19M</strong> tiene anticipo de $7,45M + financiación. No hay Corolla 2018+ ≤$20M: el piso es <strong>$21,1M</strong> (Kavak, 2019 XLI CVT, 124.000 km). Si podés estirar a $21M-$23M, es la mejor compra de todas. <a href="https://auto.mercadolibre.com.ar/MLA-2176378813-toyota-corolla-xei-pack-18-cvt-_JM" target="_blank" rel="noopener">Ver XEI Pack CVT</a>.</p>
    </div>
    <div class="vg-box vg-good">
      <h3>Mejor caja + seguridad + pocos km: VW Virtus 1.6 MSI AT 2019</h3>
      <p><strong>Trendline 2019 con 72.000 km a $19.041.583</strong> (Malvinas Argentinas, particular, único dueño) y <strong>Comfortline 2019 con 50.000 km a $20M</strong> (CABA, particular, único dueño). 4 airbags + ESP, Virtus 5★ NCAP 2018 y caja Aisin AT6 de convertidor. Revisar eje trasero (fisuras reportadas en Brasil), correa y tren delantero. <a href="https://auto.mercadolibre.com.ar/MLA-4236031812-volkswagen-virtus-16-msi-trendline-at-_JM" target="_blank" rel="noopener">Ver Trendline</a> · <a href="https://auto.mercadolibre.com.ar/MLA-2380008737-volkswagen-virtus-16-comfortline-at-_JM" target="_blank" rel="noopener">Ver Comfortline</a>.</p>
    </div>
    <div class="vg-box vg-warn">
      <h3>La automática moderna más equilibrada: Onix Plus 1.0T Premier AT 2020-2021</h3>
      <p><strong>6 airbags + ESP y 5★ NCAP.</strong> El <strong>2021 con 81.300 km a $19,3M</strong> (Zento Toyota, Avellaneda, 1 día publicado) y el <strong>2020 con 88.968 km a $19,5M</strong> (JR Automotores, CABA); también Onix hatch 2020 Premier II AT, 73.000 km, $18M. La contra: correa bañada en aceite y turbo; exigir Dexos1 Gen2 y services cada 10.000 km. Tienen etiqueta de “Anticipo” y financiación: confirmar contado. <a href="https://auto.mercadolibre.com.ar/MLA-2431631249-chevrolet-onix-plus-10-turbo-premier-at-_JM" target="_blank" rel="noopener">Ver 2021</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4363580752-chevrolet-onix-plus-10-turbo-premier-at-_JM" target="_blank" rel="noopener">Ver 2020</a>.</p>
    </div>
    <div class="vg-box vg-warn">
      <h3>Mejor kilometraje por precio, con seguridad vieja: Onix 1.4 LTZ AT 2019</h3>
      <p><strong>35.300 km · $18M · La Matanza · particular.</strong> Libre de deuda, VTV 2027, grabado y verificación hechos; también Onix 2018 LTZ AT con 39.157 km a $18.431.814 en Kavak. Motor 1.4 8v y caja AT6 simples y baratos. Pero es la generación vieja: <strong>2 airbags, sin ESP y 3★ NCAP</strong>. Si la seguridad importa, pagar $0,7M-$1M más por el Argo Precision 2018 (4 airbags + ESP) o el Virtus. <a href="https://auto.mercadolibre.com.ar/MLA-2382974119-chevrolet-onix-14-ltz-at-98cv-_JM" target="_blank" rel="noopener">Ver Onix 2019</a>.</p>
    </div>
    <div class="vg-box vg-warn">
      <h3>Si podés estirar $1M-$3M más: Corolla 2018-2020 CVT o Yaris 2021+ CVT</h3>
      <p>Con <strong>$21M-$25M</strong> aparecen Corolla 2018-2021 CVT (piso $21,1M: 2019 XLI CVT, 124.000 km, Kavak) y Yaris 2021+ CVT con 7 airbags y ESP, con historial oficial. Son la compra más lógica a largo plazo. Si el automático no es obligatorio, la <strong>Versa 2020 manual</strong> (6 airbags + ESP, 55.000-63.500 km, $18,99M-$19M) es la mejor relación seguridad/km/precio.</p>
    </div>
  </div>

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Ranking de automáticas ≤ $20 millones</div>
    <h2>Las diez automáticas que vale la pena mirar (con sus letras chicas)</h2>
    <p>Ordenadas por relación confiabilidad/seguridad/estado/precio. No todas son “de contado” ni están en CABA/GBA: cada fila aclara dónde está y qué confirmar antes de viajar.</p>
  </div>
  <div class="card table-wrap">
    <table class="tabla">
      <thead><tr><th>#</th><th>Modelo / aviso</th><th>Precio · km · ubicación</th><th>Seguridad</th><th>Motor / caja</th><th>Riesgos y qué confirmar</th></tr></thead>
      <tbody>{''.join(auto_tr)}</tbody>
    </table>
  </div>
  <p class="footnote">Precios y avisos relevados el 23/12/2026. Las etiquetas de “Anticipo de $X” de MercadoLibre pueden ser el mínimo para financiar y no el precio total; siempre pedir por escrito el valor de contado, verificar deudas y hacer inspección mecánica. La seguridad indicada corresponde al equipamiento declarado por versión; confirmar por VIN y ficha física.</p>

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Si el automático no es obligatorio</div>
    <h2>Manuales que valen la pena y “baratos” que no lo son</h2>
  </div>
  {manual_cards}

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Letra chica del presupuesto $20M</div>
    <h2>Trampas y avisos que parecen mejores de lo que son</h2>
  </div>
  {trap_cards}

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Comparación $11M vs $20M</div>
    <h2>Qué cambia (y qué no) al duplicar el presupuesto</h2>
  </div>
  <div class="market-notes">
    <div class="note-card"><h3>Lo que ahora sí entra</h3><p>Corolla 2017+ con 7 airbags y ESP, Argo 1.8 Precision AT con pocos km, Onix 1.4 LTZ AT 2019 de 35.000 km, Virtus 1.6 AT, Onix II/Onix Plus con 6 airbags y ESP, Cruze II 1.4T AT 2019, Cronos 2021 1.8 AT6 / 2023 CVT y 208 Tiptronic. En varios casos con caja automática y 30.000-100.000 km.</p></div>
    <div class="note-card"><h3>Lo que sigue afuera</h3><p><strong>Corolla 2018+</strong> (piso ~$21,1M), <strong>Yaris 2021+ CVT</strong> (no hay de contado ≤$20M; solo 2018 S con 189.000 km), <strong>Civic/HR-V/City</strong> (desde ~$29M-$31M), <strong>T-Cross AT</strong> (~$26,5M), <strong>Nivus AT</strong> (solo financiación), <strong>Duster AT</strong> (~$27,5M), <strong>HB20</strong> (desde $21,45M MT / $24,05M AT) y <strong>Tracker 2024 real</strong> (solo anticipos).</p></div>
    <div class="note-card"><h3>La estrategia con $20M</h3><p>No gastar los $20M completos: reservar <strong>$800.000-$1.200.000</strong> para transferencia, cubiertas, service completo y primer imprevisto. Priorizar <strong>seguridad (airbags + ESP)</strong> y caja con historial por sobre el año o la pantalla. Si el auto pide deuda, anticipo o “solo DNI”, descontarlo del precio o descartarlo.</p></div>
    <div class="note-card"><h3>Qué caja conviene</h3><p><strong>Aisin 6AT de convertidor</strong> (Virtus/Polo 1.6, Cronos/Argo 1.8, 208 1.6) es la más tranquilizadora. <strong>CVT Toyota</strong> (Corolla/Yaris) es confiable con fluido al día. <strong>GM 6AT</strong> (Onix/Onix Plus/Cruze 1.4T) es buena con service y diagnóstico. <strong>CVT Jatco</strong> (Versa/Kicks/Captur) solo con historial NS-3. <strong>Powershift, DSG, AL4, i-Motion, Dualogic</strong>: evitar.</p></div>
  </div>

  <div class="callout" style="margin-top:16px"><strong>Conclusión:</strong> con $20M, si el automático es obligatorio, la compra más equilibrada dentro de CABA es el <strong>Fiat Argo 1.8 Precision AT 2018 de Kavak (31.387 km, $18,68M)</strong>; si querés más seguridad y caja Aisin, el <strong>VW Virtus 1.6 AT 2019 (72.000 km por $19,04M o 50.000 km por $20M)</strong>; si preferís la automática moderna más completa, el <strong>Onix Plus 1.0T Premier AT 2020-21</strong> (6 airbags + ESP, 5★, siempre que la correa húmeda tenga historial y el precio sea de contado); y si el presupuesto manda, el <strong>Onix 1.4 LTZ AT 2019 de 35.300 km por $18M</strong> (con seguridad vieja). El <strong>Corolla 2017 XEI CVT</strong> es la mejor seguridad/confiabilidad si negociás la deuda o estirás a $21M-$23M por un 2018-2020 con menos km. Si el automático no es obligatorio, la <strong>Versa 2020 manual</strong> es la mejor relación seguridad/km/precio.</div>
</section>"""

OUT.write_text(veinte_html, encoding="utf-8")
print(f"OK -> {OUT} ({len(veinte_html):,} chars)")
