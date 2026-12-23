# Un auto para Juani

Investigación de mercado para elegir un auto usado confiable para Juani (26 años, primer auto) en Argentina.

**Sitio publicado:** https://lucahttp.github.io/un-auto-para-juani/

> **Actualización 23-dic-2026:** el presupuesto se amplió de **$11.000.000 a $20.000.000**. El sitio ahora abre con el escenario **$20M** (nuevo ranking de automáticas, avisos reales, trampas y qué cambia respecto de $11M) y conserva el análisis original de **$11M** más abajo como referencia.

## Qué responde el escenario $20M (vigente)

- **¿Qué automáticas entran?** Fiat Argo 1.8 Precision AT 2018 (Kavak, 31.387 km, $18,68M), Toyota Corolla 2017+ XEI/XEI Pack CVT/AT, VW Virtus 1.6 MSI AT 2019 (72.000 km por $19,04M o 50.000 km por $20M), Chevrolet Onix Plus 1.0T Premier AT 2020-21, Onix 1.4 LTZ AT 2019 (35.300 km, $18M), Fiat Cronos 1.8 Precision AT6 2021 (Kavak, 88.027 km, $18,78M), Cruze 1.4T LTZ AT 2019, Cronos 2023 1.3 CVT y Nissan Versa 2020+ CVT.
- **Ranking real:** las unidades buenas y verificables se concentran en **$18M-$20M**. **No hay Corolla 2018+ de contado ≤ $20M** (piso ~$21,1M) ni **Yaris 2021+ CVT** (solo una Yaris 2018 S CVT con 189.000 km a $18,5M); los autos 2022-2024 baratos son casi todos anticipos o planes.
- **Joyas y trampas:** Argo 2018 Precision AT de Kavak (31.387 km, $18,68M), Corolla 2017 XEI Pack CVT (83.200 km, $20M + $750.000 de deuda), Virtus 1.6 AT (50.000-72.000 km), Onix Plus 1.0T AT ($19,3M-$19,5M, correa bañada), Onix 1.4 LTZ AT 2019 (35.300 km, $18M, seguridad vieja). Los 208 “baratos” de Nexo son solo financiación y el 208 2024 de $13,5M es un plan de ahorro; los Cronos/Argo 2024 a $15M son **solo financiado**; el Yaris 2021 XS publicado a $20M tiene contado **$21,8M**; el Cruze 2020 Premier de $19M tiene **$2M de deuda** (real ~$21M).
- **Manuales:** Nissan Versa 2020 1.6 MT (Sense 55.000 km por $19M en CABA; Advance 63.500 km por $18,99M en Córdoba), Corolla 2017 XLI manual 167.000 km ($19,8M), Duster 2019 Expression MT 62.000 km ($16,9M), 208 Active 2018 ($13,4M) y Yaris 2019 XS ($17,99M).

## Qué responde el análisis original ($11M, se conserva como referencia)

- **¿Entran sus favoritos?** Fiat Argo, Fiat Cronos, Toyota Yaris, Toyota Corolla y Nissan Versa bajo el tope de $11M.
- **Radar ampliado:** 63 modelos de 25 marcas escaneados en MercadoLibre, con las joyas ocultas (Fiesta Kinetic manual full, Peugeot 408 2.0 manual, Renault Fluence 2.0 Privilege manual, Chevrolet Cruze 1.8, Ford Focus manual, Nissan Tiida, VW Suran/Voyage, Mégane III, Honda Civic 8ª gen y más).
- **SUV, familiares, pickups y chinas:** qué hay realmente ≤ $11M (EcoSport 2.0 manual, Duster 1.6 manual, Spin, Suran) y qué conviene evitar.
- **Confiabilidad, seguridad y costos:** Latin NCAP, fallas comunes, versiones a evitar, seguro, patente, VTV, transferencia y caja automática.
- **Automático ≤ $11M:** Cruze 1.8 LTZ AT 2013, Prisma 1.4 LTZ AT6 2014, Corolla 4AT, Versa 4AT/Sonic AT.
- **Avisos reales:** 119 publicaciones relevadas con navegador (19 y 23 de diciembre de 2026) en MercadoLibre, Facebook Marketplace, Autocosmos, Kavak y deRuedas, incluyendo alertas por anticipos, deudas, caja rota o kilometraje extremo.

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `index.html` | Sitio estático autocontenido (HTML + CSS) publicado con GitHub Pages. |
| `informe-autos.html` | Copia del informe para enlaces locales. |
| `avisos-relevados.csv` | Los 119 avisos relevados: fuente, modelo, versión, año, km, precio, ubicación, vendedor, alerta y URL. |
| `datos/informe.json` | Contenido estructurado del informe principal. |
| `datos/avisos_extra.json`, `datos/fuentes_extra.json`, `datos/costos_extra.json` | Avisos, fuentes y costos del informe principal. |
| `datos/radar_ml.json` | Escaneo de 63 modelos de 25 marcas en MercadoLibre (≤ $11M). |
| `datos/avisos_ampliados.json` | Avisos verificados del radar ampliado. |
| `datos/radar_html.txt` | Bloque HTML generado del radar ampliado. |
| `datos/avisos_veinte.json` | Avisos verificados del escenario $20M (se incluyen en el CSV). |
| `datos/veinte_html.txt` | Bloque HTML generado del escenario $20M. |
| `datos/cca_dic2026_extraido.json` | Tabulación propia de la guía CCA de diciembre 2026. |
| `notas/contexto-mercado-seguridad.md` | Notas de respaldo (precios CCA, Latin NCAP, equipamiento y mecánica). |
| `scripts/build_veinte.py` | Generador del bloque del escenario $20M. |
| `scripts/build_radar.py` | Generador del bloque del radar ampliado. |
| `scripts/build_informe.py` | Generador del HTML final y del CSV. |

## Cómo regenerar el sitio

Requiere Python 3.10+ (sin dependencias externas para el build; la extracción original de CCA usó `pdfplumber`).

```bash
python scripts/build_veinte.py
python scripts/build_radar.py
python scripts/build_informe.py
cp informe-autos.html index.html
```

`build_informe.py` lee `datos/informe.json`, los archivos `*_extra.json`, `datos/avisos_ampliados.json`, `datos/avisos_veinte.json`, `datos/radar_html.txt` y `datos/veinte_html.txt` si existen.

## Metodología y alcance

- Relevamiento con navegador real el **19 y 23 de diciembre de 2026**, con frentes paralelos: MercadoLibre, Facebook Marketplace y grupos, Reddit, otros portales (Autocosmos, Kavak, deRuedas, CarOne, autos.com.ar, DeMotores y OLX), costos/alternativas, radar ampliado a 63 modelos de 25 marcas y actualización de presupuesto a $20M.
- Zona: Argentina con foco en **CABA/GBA**; algunos avisos del escenario $20M están en Córdoba, Corrientes o Santa Fe y se indica en cada caso. La ubicación del comprador no fue confirmada.
- Los precios son de **publicación**, no de cierre, y pueden cambiar. No se contactaron vendedores ni se verificó documentación o estado mecánico de las unidades.
- Las etiquetas de “Anticipo de $X” o “solo financiado” de MercadoLibre pueden significar que el precio publicado no es el total de contado; cada aviso relevante lo aclara.
- Las opiniones de Reddit y grupos de Facebook son anécdotas, no estadísticas de fallas. Los resultados de Latin NCAP corresponden a configuraciones y protocolos concretos y pueden diferir del equipamiento argentino.
- No constituye asesoramiento financiero, legal ni mecánico. Antes de comprar: informe de dominio, libre deuda, verificación policial, inspección mecánica y escaneo OBD.

## Fuentes principales

- [Guía CCA de precios de autos usados · diciembre 2026](https://www.cca.org.ar/descargas/precios/Autos.pdf)
- [Latin NCAP · Resultados oficiales](https://www.latinncap.com/es/resultados)
- [La Nación · 10 usados "irrompibles" por menos de $16M (mayo 2026)](https://www.lanacion.com.ar/autos/10-autos-usados-irrompibles-por-menos-de-16-millones-para-tu-primer-vehiculo-nid29042026/)
- [DeAutos · Usados más confiables según los dueños (septiembre 2026)](https://deautos.com/guias/autos-usados-mas-confiables-argentina-segun-duenos)
- [iProfesional · Qué auto podés comprar con $10M en 2026](https://www.iprofesional.com/autos/462460-que-auto-podes-comprar-con-10-millones-en-2026)
- [Autocosmos · Motores con correa bañada en aceite](https://noticias.autocosmos.com.ar/2025/03/11/todo-lo-que-tenes-que-saber-sobre-los-motores-con-correa-banada-en-aceite)
- [Reddit r/ArAutos](https://www.reddit.com/r/ArAutos/) y grupos públicos de Facebook enlazados en el informe.

El listado completo de fuentes está al final del informe.
