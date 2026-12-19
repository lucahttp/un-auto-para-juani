# Un auto para Juani

Investigación de mercado para elegir un auto usado confiable por **menos de $11.000.000** en Argentina (diciembre 2026), pensada para un conductor de 26 años que busca su primer auto.

**Sitio publicado:** https://lucahttp.github.io/un-auto-para-juani/

## Qué responde

- **¿Entran sus favoritos?** Fiat Argo, Fiat Cronos, Toyota Yaris, Toyota Corolla y Nissan Versa bajo el tope de $11M.
- **¿Qué dicen los dueños?** Confiabilidad, fallas comunes y versiones a evitar según Reddit (55 hilos), grupos públicos de Facebook y fuentes especializadas.
- **¿Qué tan seguros son?** Resultados de Latin NCAP y equipamiento real (airbags, ESP) por versión y año en Argentina.
- **¿Qué alternativas convienen?** Gol Trend, Onix/Prisma 1.4, Logan/Sandero, Peugeot 208, Etios y Classic, con precios reales relevados.
- **¿Cuánto cuesta tenerlo?** Seguro, patente, VTV, transferencia, service, combustible y caja automática.
- **¿Automático o manual?** Opciones automáticas reales ≤ $11M (Prisma AT6, Corolla 4AT, Versa 4AT, Sonic AT) y qué evitar.
- **Avisos reales:** 46 publicaciones relevadas con navegador el 19/12/2026 en MercadoLibre, Facebook Marketplace, Autocosmos, Kavak y deRuedas, incluyendo alertas por anticipos, deudas, caja rota o kilometraje extremo.

## Hallazgo principal

Con $11M no se consigue una unidad reciente y segura de los cinco favoritos. En MercadoLibre no había Yaris ni Cronos ≤ $11M, solo un Argo con daño de granizo; en Facebook aparecieron un Argo 2019 con 44.000 km a $10,5M y un Corolla 2015 XLI a $9,8M como excepciones a revisar. Las versiones deseables (Cronos MY2020+, Corolla 2017+, Yaris 2021+, Versa 2020+) arrancan entre $15M y $18M. Si el tope es rígido, la recomendación es un usado 2013-2018 simple y bien mantenido, con seguridad de otra época.

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `index.html` | Sitio estático autocontenido (HTML + CSS, sin dependencias externas) publicado con GitHub Pages. |
| `informe-autos.html` | Copia del informe para enlaces locales. |
| `avisos-relevados.csv` | Los 46 avisos relevados: fuente, modelo, versión, año, km, precio, ubicación, vendedor, alerta y URL. |
| `datos/informe.json` | Contenido estructurado del informe. |
| `datos/avisos_extra.json`, `datos/fuentes_extra.json`, `datos/costos_extra.json` | Avisos, fuentes y costos que complementan el informe. |
| `datos/cca_dic2026_extraido.json` | Tabulación propia de la guía CCA de diciembre 2026. |
| `notas/contexto-mercado-seguridad.md` | Notas de respaldo (precios CCA, Latin NCAP, equipamiento y mecánica). |
| `scripts/build_informe.py` | Generador del HTML y del CSV a partir de `datos/`. |

## Cómo regenerar el sitio

Requiere Python 3.10+ (sin dependencias externas para el build; la extracción original de CCA usó `pdfplumber`).

```bash
python scripts/build_informe.py
cp informe-autos.html index.html
```

El generador lee `datos/informe.json` y, si existen, `datos/avisos_extra.json`, `datos/fuentes_extra.json` y `datos/costos_extra.json`.

## Metodología y alcance

- Relevamiento con navegador real el **19 de diciembre de 2026**, en cinco frentes paralelos: MercadoLibre, Facebook Marketplace y grupos, Reddit, otros portales (Autocosmos, Kavak, deRuedas, CarOne, autos.com.ar, DeMotores y OLX) y costos/alternativas.
- Zona: Argentina con foco en **CABA/GBA**; Facebook Marketplace con radio de 64-65 km sobre Buenos Aires. La ubicación del comprador no fue confirmada.
- Los precios son de **publicación**, no de cierre, y pueden cambiar. No se contactaron vendedores ni se verificó documentación o estado mecánico de las unidades.
- Las opiniones de Reddit y grupos de Facebook son anécdotas, no estadísticas de fallas. Los resultados de Latin NCAP corresponden a las configuraciones testeadas y pueden diferir del equipamiento argentino.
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
