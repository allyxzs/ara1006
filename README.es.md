# 🌲 Guía de Bosques — ara1006

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demostración de la Guía de Bosques](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo de la Guía de Bosques">

**Un sendero paso a paso para decisiones sobre bosques** — manejo,
plantación, poda y restauración, guiados como un cuaderno de campo digital.

## Qué hace

Describes la tierra (objetivo, área, suelo, agua, clima, pendiente,
cobertura de copa) y la Guía de Bosques recorre un **sendero de decisión**
ordenado: relevamiento, análisis de suelo, elección de especies, permisos,
trabajo de campo y monitoreo — cada paso con estimación de esfuerzo en
días. También calcula:

- **Estimación de plantones y espaciamiento** (más amplio en suelo
  seco/arenoso, con margen de supervivencia; poda/manejo solo llenan
  claros de copa);
- una **puntuación de preparación** (0–100) del sitio;
- un **calendario estacional** con intensidad de trabajo por estación;
- una **lista de verificación** y **alertas de riesgo** (erosión, sequía,
  encharcamiento, época de nidos…) con recomendaciones prácticas.

La interfaz web es completa en **inglés, portugués y español** (selector en
la esquina, preferencia guardada en el navegador, inglés por defecto). La
CLI acepta `--lang en|pt|es`.

## Ejemplo

```console
$ ./bin/ara1006 demo
Readiness: 80/100
Seedlings (estimate): 4401 (1667/ha, 3.0x2.0 m)
Trail steps: 9 (24.7 days)
Risk alerts: routine_watch [low]

$ ./bin/ara1006 guide exemplo/restauracao.json --lang es
Preparación: 80/100
Plantones (estimación): 4401 (1667/ha, 3.0x2.0 m)
```

El ejemplo restaura 2,4 ha de suelo franco tropical, agua estacional y 35%
de copa restante. Usa `--json` para el sendero completo, lista, calendario
y riesgos.

![Captura de la Guía de Bosques](assets/print.png)

![Plantones por hectárea por objetivo](assets/grafico.svg)

## Cómo ejecutar

Python 3.10+, solo biblioteca estándar, cero dependencias:

```console
make serve        # http://127.0.0.1:10060
make demo
make test
make check        # pruebas + demo + ejemplo + diff del gráfico
./bin/ara1006 guide exemplo/restauracao.json --json
./bin/ara1006 grafico assets/grafico.svg
./bin/ara1006 --version
```

## API

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1006", "porta": 10060}` |
| `GET /api/demo` | Entrada y resultado determinísticos de la demostración |
| `POST /api/guide` | Cuerpo JSON como `exemplo/restauracao.json` → sendero completo |

## Pruebas

```console
make test
```

Las pruebas cubren el motor de recomendación (espaciamiento, plantones,
riesgos, validación), los tres idiomas (conjuntos de claves i18n idénticos
en EN/PT/ES, selector + preferencia guardada, cada id del núcleo traducido,
los tres README enlazándose) y la API HTTP.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:10060`,
sin telemetría, sin CDN y sin llamadas de red externas. Los datos de tu
tierra nunca salen de esta máquina.

## Límites honestos

Orientación solo educativa. Las estimaciones usan reglas simples y
transparentes (tablas de espaciamiento, márgenes, puntuación) — los bosques
reales varían. Esta herramienta **no** reemplaza a un ingeniero forestal,
organismos oficiales ni licencias ambientales; verifica siempre permisos y
normas locales antes de cortar o plantar.

## Licencia

[MIT](LICENSE) © 2026 allyxzs
