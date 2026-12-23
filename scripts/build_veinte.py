# -*- coding: utf-8 -*-
"""Genera el bloque HTML del escenario presupuesto ampliado a $20M (actualización 23-dic-2026)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "datos" / "veinte_html.txt"

auto_rows = [
    ("1", "Fiat Argo 1.8 Precision AT 2020",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4356110928-fiat-argo-18-precision-at-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "58.000 km · <strong>$19,5M</strong> · Córdoba · particular",
     "4 airbags + ESP (verificar VIN)",
     "1.8 E.torQ + AT6 Aisin de convertidor. Único dueño, services oficiales, cuero y cámara según el aviso.",
     "Está en Córdoba (no CABA/GBA): coordinar inspección antes de viajar. 1.8 gasta 10-11 L/100 km; revisar refrigeración, correa y caja."),
    ("2", "Toyota Corolla XEI Pack CVT 2017",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2176378813-toyota-corolla-xei-pack-18-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "83.200 km · <strong>$20M + $750.000 de deuda</strong> (~$20,75M) · Avellaneda · Sorice",
     "7 airbags + ESP",
     "1.8 2ZR-FE + CVT. La seguridad y confiabilidad más completas del lote; cuero y 83.200 km.",
     "La descripción aclara $750.000 de patente e infracciones a cargo del comprador: queda arriba de $20M. Negociar deuda/precio o descartar. Confirmar service de CVT."),
    ("3", "Nissan Versa 1.6 Advance AT 2021",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4173644542-nissan-versa-16-advance-at-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "80.000 km · <strong>$19,75M</strong> · Hurlingham · Diler Automóviles",
     "6 airbags + ESP (si es la generación nueva con CVT)",
     "1.6 HR16 + CVT Jatco. Buen equipamiento y 80.000 km.",
     "El aviso tiene “Anticipo de $10,9M” y financiación: confirmar que $19,75M sea el precio de contado. Exigir historial de fluido CVT. Ojo: el Versa 2020 Sense AT de $18,9M en San Fernando describe caja de 4 velocidades y doble airbag (parece la generación vieja): verificar VIN."),
    ("4", "Chevrolet Onix 1.0 Turbo Premier II AT 2020",
     '<a href="https://auto.mercadolibre.com.ar/MLA-3971897970-chevrolet-onix-10-turbo-premier-ii-at-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "73.000 km · <strong>$18M</strong> · Castelar · Automotores Del Este2",
     "6 airbags + ESP · 5★ Latin NCAP (2019)",
     "1.0 turbo 3 cilindros + AT. Único dueño; la seguridad pasiva es la mejor por la plata.",
     "Tiene etiqueta de “Anticipo de $10M” y financiación: confirmar contado. La correa de distribución va bañada en aceite: exigir aceite Dexos1 Gen2, services cada 10.000 km y compresión/prueba de turbo."),
    ("5", "Fiat Cronos 1.3 Drive GSE CVT 2023",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2431623177-fiat-cronos-drive-13-gse-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "64.932 km · <strong>$19,3M</strong> · CABA · Darc Usados",
     "2 airbags + ESP",
     "1.3 Firefly + CVT. El auto más nuevo y con menos km de las automáticas verificadas en CABA; concesionaria con garantía y facturación.",
     "1.3 CVT es lento y glotón en tránsito pesado (un dueño reportó 15,3 L/100 km en CABA con A/C); 2 airbags y NCAP pobre. No es para ruta cargada. Confirmar que $19,3M sea contado."),
    ("6", "Toyota Yaris 1.5 S CVT 2018",
     '<a href="https://auto.mercadolibre.com.ar/MLA-4318281916-toyota-yaris-15-107cv-s-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "189.000 km · <strong>$18,5M</strong> · CABA · particular",
     "7 airbags + VSC (versión S; verificar VIN)",
     "1.5 2NR-FE + CVT. Primera mano, todos los services en Toyota y uso de ruta según el aviso.",
     "189.000 km: presupuestar tren delantero, suspensión y service de CVT. Es la única automática Yaris realmente cerca de $20M; las 2021+ CVT suelen pedir $22M-$25M."),
    ("7", "Volkswagen Polo 1.6 MSI Comfortline AT 2019",
     '<a href="https://auto.mercadolibre.com.ar/MLA-3977490962-volkswagen-polo-16-msi-comfortline-at-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "63.000 km · <strong>$19,5M</strong> · Corrientes · concesionaria",
     "4 airbags + ESP · 3★ Latin NCAP (2022, con 4 airbags)",
     "1.6 MSI + caja automática de convertidor. 63.000 km, buen estado general.",
     "Está en Corrientes (3 meses publicado) y la seguridad es media: 4 airbags y 3★. Confirmar que sea automática de convertidor y no DSG; revisar correa y caja."),
    ("8", "Fiat Cronos 1.8 Precision AT6 2021",
     '<a href="https://auto.mercadolibre.com.ar/MLA-2392244835-fiat-cronos-18-16v-precision-at6-_JM" target="_blank" rel="noopener">Ver aviso</a>',
     "136.600 km · <strong>$17,5M</strong> · Escobar · Autonorte",
     "4 airbags + ESP (verificar VIN)",
     "1.8 E.torQ + AT6 Aisin: la combinación mecánica más robusta de Fiat, con más empuje que el 1.3.",
     "136.600 km y aviso con “Anticipo de $8M” y financiación: confirmar si $17,5M es el precio de contado. Consume 10-11 L/100 km en ciudad; revisar refrigeración y caja."),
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
  <div class="note-card"><h3>Toyota Corolla 1.8 XLI manual 2017</h3><p><strong>167.000 km · $19,8M · Santa Fe.</strong> 7 airbags + ESP, motor 2ZR-FE y caja manual de 5ª: la misma seguridad del Corolla automático por menos plata. Está lejos (General López, Santa Fe), 3 meses publicado y con km alto; si se negocia y pasa inspección, es un buen manual.</p></div>
  <div class="note-card"><h3>Toyota Yaris 1.5 XS manual 2019</h3><p><strong>105.000 km · $17,99M · Lanús (agencia).</strong> 1.5 2NR-FE cadenero y caja manual de 6ª; buen consumo y confiabilidad. Ojo: al ser XS 2019 (antes de MY2021) no tiene los 7 airbags de las versiones tope; verificar equipamiento y que el precio sea contado.</p></div>
  <div class="note-card"><h3>Ojo con los “manuales baratos”</h3><p>Los Cronos y Argo 2024 con 28.000 km publicados a $15M son <strong>“solo financiado, anticipo + cuotas”</strong>: no son precio de contado. Lo mismo puede pasar con los 208 2022-2024 de $12M-$17,5M. Antes de ilusionarse, confirmar por escrito el total de contado.</p></div>
  <div class="note-card"><h3>Si el automático no es obligatorio</h3><p>Con $20M un <strong>Corolla 2017 manual</strong> o un <strong>Onix/Prisma 2018-2019 manual</strong> ($13M-$16M, 3★ NCAP) dejan margen para transferencia, cubiertas y service. Pero si la prioridad es seguridad, el Corolla 2017 (manual o CVT) y el Yaris/Onix II siguen siendo mejores que un compacto más nuevo con 2 airbags.</p></div>
</div>
"""

trap_cards = """
<div class="market-notes">
  <div class="note-card"><h3>Cronos y Argo 2024 a $15M</h3><p><strong>No es precio final.</strong> La descripción dice: “Solo financiado, anticipo más cuotas fijas. No es precio final”. El Argo muestra anticipo de $6,5M. Son anuncios de financiación, no unidades de $15M.</p></div>
  <div class="note-card"><h3>Corolla XEI Pack CVT “$20M”</h3><p>El precio es $20M, pero el vendedor aclara <strong>$750.000 de patente e infracciones a cargo del comprador</strong>: el costo real es ~$20,75M, arriba del tope. Es una gran unidad (83.200 km) si se negocia esa deuda.</p></div>
  <div class="note-card"><h3>Yaris 2021 XS “$20M”</h3><p>Publicado a $20M, pero la descripción dice: <strong>“valor por compra de contado de $21.800.000”</strong>. Además es caja manual de 6ª, no CVT. El precio publicado es un señuelo.</p></div>
  <div class="note-card"><h3>Etiquetas de “Anticipo de $X”</h3><p>Onix 2020 ($18M, anticipo $10M), Versa 2021 ($19,75M, anticipo $10,9M), Cronos 2021 ($17,5M, anticipo $8M) y Corolla 2017 AT ($19M, anticipo $7,45M). En MercadoLibre suele ser el mínimo para financiar, no el precio total; <strong>pedir por escrito el valor de contado</strong> antes de viajar.</p></div>
  <div class="note-card"><h3>Versa 2020 Sense AT a $18,9M</h3><p>La descripción habla de <strong>caja automática de 4 velocidades y doble airbag</strong>, típico de la generación vieja, no de la Versa nueva con CVT, 6 airbags y ESP. Confirmar VIN/año; si es la vieja, no vale $18,9M.</p></div>
  <div class="note-card"><h3>Onix Plus 2020 a $15M</h3><p>Publicado muy por debajo del mercado, con descripción genérica y 127.000 km. Puede ser un precio de financiación, una unidad castigada o un error. Confirmar contado, deudas y estado antes de considerarlo.</p></div>
  <div class="note-card"><h3>208 2022-2024 “baratos”</h3><p>Aparecen 208 Feline/Active Pack 2022-2024 con 14.000-77.000 km a $12M-$17,5M. Son precios demasiado bajos frente al mercado: antes de viajar, confirmar si el precio es de contado total o si se trata de un anticipo, un plan o un aviso para captar consultas. Si el precio fuera real, revisar deudas, siniestros y el equipamiento real (4 airbags, 2★ NCAP; evitar 1.2 PureTech).</p></div>
  <div class="note-card"><h3>Lo que sigue igual de riesgoso</h3><p>Powershift (Fiesta/Focus/EcoSport), THP (308/408/C4 Lounge), AL4 (PSA), i-Motion/Dualogic (VW/Fiat), CVT sin historial de fluido y correas bañadas en aceite (Onix II 1.0/1.2, Ka/EcoSport Dragon, PureTech) sin services. El presupuesto más alto no elimina esos riesgos.</p></div>
</div>
"""

veinte_html = f"""<section id="veinte" class="section">
  <div class="section-head">
    <div class="eyebrow">Actualización · 23-dic-2026 · Presupuesto ampliado a $20M</div>
    <h2>Con $20 millones: los favoritos ya entran, pero el automático bueno todavía exige elegir bien</h2>
    <p>El salto de $11M a $20M cambia el panorama: aparecen <strong>Corolla 2017+, Yaris 2018-2021, Versa 2020+ (generación nueva), Onix II, Polo 2019-2021 y Cronos 2021-2023 con caja automática</strong>. Pero las unidades realmente buenas y verificables siguen concentradas en <strong>$18M-$20M</strong>, muchas publicaciones bajas son anticipos o financiación, y las joyas con pocos km (Corolla 2018-2020 CVT, Yaris 2021+ CVT, Onix Plus low km) suelen pedir $21M-$25M. Si el automático es obligatorio, este es el ranking real.</p>
  </div>

  <div class="verdict-grid">
    <div class="vg-box vg-good">
      <h3>Mejor automática por mecánica y estado: Fiat Argo 1.8 Precision AT 2020</h3>
      <p><strong>58.000 km · $19,5M · Córdoba · particular.</strong> Es la combinación más robusta: 1.8 E.torQ + caja Aisin AT6 de convertidor, único dueño y services oficiales. 4 airbags + ESP (verificar VIN). La contra: está en Córdoba y el 1.8 consume 10-11 L/100 km en ciudad. <a href="https://auto.mercadolibre.com.ar/MLA-4356110928-fiat-argo-18-precision-at-_JM" target="_blank" rel="noopener">Ver aviso</a>.</p>
    </div>
    <div class="vg-box vg-good">
      <h3>Mejor seguridad y confiabilidad: Toyota Corolla 2017+ XEI/XLI AT o CVT</h3>
      <p><strong>7 airbags + ESP.</strong> La unidad más equilibrada es un <strong>2017 XEI Pack CVT con 83.200 km a $20M</strong>, pero tiene $750.000 de deuda a cargo del comprador (real ~$20,75M). Alternativa: XEI AT 2017 con 220.000 km a $19M (Toyota Federico, CABA). Si podés estirar a $21M-$23M, un Corolla 2018-2020 CVT con menos km es la mejor compra de todas. <a href="https://auto.mercadolibre.com.ar/MLA-2176378813-toyota-corolla-xei-pack-18-cvt-_JM" target="_blank" rel="noopener">Ver XEI Pack CVT</a>.</p>
    </div>
    <div class="vg-box vg-warn">
      <h3>Mejor seguridad por precio: Onix II 1.0T AT o Versa 2020+ CVT</h3>
      <p><strong>Onix 2020 1.0T Premier II AT: 73.000 km, $18M</strong> (6 airbags + ESP, 5★ NCAP), pero correa bañada en aceite y turbo: exigir Dexos1 Gen2 y services. <strong>Versa 2021 Advance AT: 80.000 km, $19,75M</strong> (6 airbags + ESP si es la nueva con CVT); confirmar contado y fluido de caja. <a href="https://auto.mercadolibre.com.ar/MLA-3971897970-chevrolet-onix-10-turbo-premier-ii-at-_JM" target="_blank" rel="noopener">Ver Onix</a> · <a href="https://auto.mercadolibre.com.ar/MLA-4173644542-nissan-versa-16-advance-at-_JM" target="_blank" rel="noopener">Ver Versa</a>.</p>
    </div>
    <div class="vg-box vg-warn">
      <h3>Más nueva y con pocos km, pero con peros: Fiat Cronos 2023 1.3 CVT</h3>
      <p><strong>64.932 km · $19,3M · CABA · Darc Usados.</strong> Es la automática más nueva y con menos km en CABA, de concesionaria con garantía. Pero el 1.3 CVT es lento y glotón en ciudad y tiene <strong>2 airbags</strong> (NCAP pobre): no es para ruta cargada ni para quien prioriza seguridad. <a href="https://auto.mercadolibre.com.ar/MLA-2431623177-fiat-cronos-drive-13-gse-cvt-_JM" target="_blank" rel="noopener">Ver aviso</a>.</p>
    </div>
  </div>

  <div class="section-head" style="margin-top:30px">
    <div class="eyebrow">Ranking de automáticas ≤ $20 millones</div>
    <h2>Las ocho automáticas que vale la pena mirar (con sus letras chicas)</h2>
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
    <div class="note-card"><h3>Lo que ahora sí entra</h3><p>Corolla 2017+ con 7 airbags y ESP, Yaris 2018-2021, Versa 2020+ nueva generación, Onix II con 6 airbags y ESP, Cronos/Argo 2021-2023 y Polo 2019-2021, en muchos casos con caja automática. También aparecen Cruze II 1.4T y 208 II, aunque con más riesgos.</p></div>
    <div class="note-card"><h3>Lo que sigue afuera</h3><p>Corolla 2020+ con pocos km, Yaris 2021+ CVT con pocos km, Onix Plus 2022+ low km, Civic 2016+ sano, Cruze II low km y SUVs modernas (T-Cross, Tracker, Kicks, HR-V, Duster nueva) suelen pedir <strong>$22M-$30M</strong>. Las “gangas” por debajo de $17M casi siempre son anticipos, deudas o unidades castigadas.</p></div>
    <div class="note-card"><h3>La estrategia con $20M</h3><p>No gastar los $20M completos: reservar <strong>$800.000-$1.200.000</strong> para transferencia, cubiertas, service completo y primer imprevisto. Priorizar <strong>seguridad (airbags + ESP)</strong> y caja con historial por sobre el año o el equipamiento de pantalla.</p></div>
    <div class="note-card"><h3>Si podés estirar $2-3M más</h3><p>Un <strong>Corolla 2019-2021 CVT</strong> o un <strong>Yaris 2021+ CVT</strong> con menos de 100.000 km y services oficiales son la compra más lógica a largo plazo: mejor seguridad, mejor reventa y menos riesgo de caja que las unidades justas de $20M.</p></div>
  </div>

  <div class="callout" style="margin-top:16px"><strong>Conclusión:</strong> con $20M, si el automático es obligatorio, la mejor apuesta mecánica es el <strong>Argo 1.8 Precision AT 2020 (58.000 km, $19,5M)</strong> si aceptás revisarlo en Córdoba; la mejor seguridad/confiabilidad es un <strong>Corolla 2017+ CVT/AT</strong> (negociando la deuda del XEI Pack o aceptando km alto); y la mejor relación seguridad/precio es el <strong>Onix 2020 1.0T Premier II AT</strong> o el <strong>Versa 2021 Advance AT</strong>, siempre que se confirme el precio de contado y el mantenimiento. Si podés estirar a <strong>$22M-$25M</strong>, un Corolla 2019-2021 CVT o un Yaris 2021+ CVT con pocos km pasan a ser la compra más lógica.</div>
</section>"""

OUT.write_text(veinte_html, encoding="utf-8")
print(f"OK -> {OUT} ({len(veinte_html):,} chars)")
