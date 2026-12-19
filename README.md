# Un auto para Juani

Investigación de mercado para elegir un auto usado confiable por **menos de $11.000.000** en Argentina (diciembre 2026), pensada para un conductor de 26 años que busca su primer auto.

**Sitio publicado:** https://lucahttp.github.io/un-auto-para-juani/

## Qué responde

- **¿Entran sus favoritos?** Fiat Argo, Fiat Cronos, Toyota Yaris, Toyota Corolla y Nissan Versa bajo el tope de $11M.
- **Radar ampliado:** 63 modelos de 25 marcas escaneados en MercadoLibre, con las joyas ocultas (Fiesta Kinetic manual full, Peugeot 408 2.0 manual, Renault Fluence 2.0 Privilege manual, Chevrolet Cruze 1.8, Ford Focus manual, Nissan Tiida, VW Suran/Voyage, Mégane III, Honda Civic 8ª gen y más).
- **SUV, familiares, pickups y chinas:** qué hay realmente ≤ $11M (EcoSport 2.0 manual, Duster 1.6 manual, Spin, Suran) y qué conviene evitar (Chery Tiggo, Tucson CRDi, Kia Sportage vieja, Lancer CVT, furgones y pickups como primer auto).
- **Confiabilidad:** fallas comunes y versiones a evitar según Reddit, grupos públicos de Facebook y fuentes técnicas (Powershift, THP, AL4, i-Motion, Dualogic, correa bañada en aceite, caja 6T40 del Cruze, etc.).
- **Seguridad:** resultados de Latin NCAP y equipamiento real (airbags, ESP) por versión y año en Argentina.
- **Automático o manual:** opciones automáticas reales ≤ $11M (Cruze 1.8 LTZ AT 2013, Prisma LTZ AT6 2014, Corolla 4AT, Versa 4AT, Sonic AT) y qué evitar. El Cruze LTZ gana en seguridad y confort, pero exige revisar la caja 6T40, la refrigeración y el recall de Takata; el Prisma es más simple y barato de mantener.
- **Costos:** seguro, patente, VTV, transferencia, service, combustible y caja automática.
- **Avisos reales:** 81 publicaciones relevadas con navegador el 19/12/2026 en MercadoLibre, Facebook Marketplace, Autocosmos, Kavak y deRuedas, incluyendo alertas por anticipos, deudas, caja rota o kilometraje extremo.

## Hallazgo principal

Con $11M no se consigue una unidad reciente y segura de los cinco favoritos. En MercadoLibre no había Yaris ni Cronos ≤ $11M, solo un Argo con daño de granizo; en Facebook aparecieron un Argo 2019 con 44.000 km a $10,5M y un Corolla 2015 XLI a $9,8M como excepciones a revisar. Las versiones deseables (Cronos MY2020+, Corolla 2017+, Yaris 2021+, Versa 2020+) arrancan entre $15M y $18M.

Al ampliar la búsqueda, las mejores relaciones seguridad/precio/confiabilidad aparecen en usados 2011-2015: **Ford Fiesta Kinetic 1.6 manual full** (7 airbags + ESP), **Peugeot 408 2.0 manual**, **Renault Fluence 2.0 Privilege manual**, **Chevrolet Cruze 1.8 manual / LTZ AT**, **Ford Focus manual**, **Nissan Tiida 1.8 manual** y **VW Suran/Voyage manual**. La mayoría de las oportunidades en dólares estaban publicadas en USD (referencia oficial $1.650; en la práctica se pagan a otro tipo de cambio).

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `index.html` | Sitio estático autocontenido (HTML + CSS, sin dependencias externas) publicado con GitHub Pages. |
| `informe-autos.html` | Copia del informe para enlaces locales. |
| `avisos-relevados.csv` | Los 81 avisos relevados: fuente, modelo, versión, año, km, precio, ubicación, vendedor, alerta y URL. |
| `datos/informe.json` | Contenido estructurado del informe principal. |
| `datos/avisos_extra.json`, `datos/fuentes_extra.json`, `datos/costos_extra.json` | Avisos, fuentes y costos del informe principal. |
| `datos/radar_ml.json` | Escaneo de 63 modelos de 25 marcas en MercadoLibre (avisos ≤ $11M, automáticos, piso y ejemplo). |
| `datos/avisos_ampliados.json` | Avisos verificados del radar ampliado (se incluyen en el CSV). |
| `datos/radar_html.txt` | Bloque HTML generado del radar ampliado. |
| `datos/cca_dic2026_extraido.json` | Tabulación propia de la guía CCA de diciembre 2026. |
| `notas/contexto-mercado-seguridad.md` | Notas de respaldo (precios CCA, Latin NCAP, equipamiento y mecánica). |
| `scripts/build_radar.py` | Generador del bloque del radar ampliado. |
| `scripts/build_informe.py` | Generador del HTML final y del CSV. |

## Cómo regenerar el sitio

Requiere Python 3.10+ (sin dependencias externas para el build; la extracción original de CCA usó `pdfplumber`).

```bash
python scripts/build_radar.py
python scripts/build_informe.py
cp informe-autos.html index.html
```

`build_informe.py` lee `datos/informe.json`, los archivos `*_extra.json`, `datos/avisos_ampliados.json` y `datos/radar_html.txt` si existen.

## Metodología y alcance

- Relevamiento con navegador real el **19 de diciembre de 2026**, en ocho frentes paralelos: MercadoLibre, Facebook Marketplace y grupos, Reddit (55 hilos), otros portales (Autocosmos, Kavak, deRuedas, CarOne, autos.com.ar, DeMotores y OLX), costos/alternativas y una ampliación a 63 modelos de 25 marcas (hatchbacks, sedanes, SUV, familiares, pickups livianas y marcas chinas).
- Zona: Argentina con foco en **CABA/GBA**; Facebook Marketplace con radio de 64-65 km sobre Buenos Aires. La ubicación del comprador no fue confirmada.
- Los precios son de **publicación**, no de cierre, y pueden cambiar. No se contactaron vendedores ni se verificó documentación o estado mecánico de las unidades.
- El radar ampliado se basa principalmente en MercadoLibre y en una muestra de avisos abiertos: no es un censo. Los pisos observados pueden incluir avisos en USD, anticipos o unidades con problemas; cada caso relevante está aclarado en el informe.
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
