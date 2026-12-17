# 🌲 Forest Guide — ara1006

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Forest Guide demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Forest Guide logo">

**A step-by-step trail for forest decisions** — management, planting, pruning
and restoration, guided like a digital field notebook.

## What it does

You describe the land (goal, area, soil, water, climate, slope, canopy) and
Forest Guide walks an ordered **decision trail**: survey, soil test, species
choice, permits, field work and monitoring — each step with an effort
estimate in days. It also computes:

- **Seedling estimate and spacing** (wider on dry/sandy ground, with a
  survival buffer; pruning/management only fill canopy gaps);
- a **readiness score** (0–100) for the site;
- a **seasonal calendar** with workload intensity per season;
- a **checklist** and **risk alerts** (erosion, drought, waterlogging,
  nesting season…) with practical recommendations.

The web interface is complete in **English, Portuguese and Spanish**
(selector in the corner, preference saved in your browser, English by
default). The CLI accepts `--lang en|pt|es`.

## Example

```console
$ ./bin/ara1006 demo
Readiness: 80/100
Seedlings (estimate): 4401 (1667/ha, 3.0x2.0 m)
Trail steps: 9 (24.7 days)
Risk alerts: routine_watch [low]

$ ./bin/ara1006 guide exemplo/restauracao.json --lang pt
Prontidão: 80/100
Mudas (estimativa): 4401 (1667/ha, 3.0x2.0 m)
```

The example restores 2.4 ha of tropical loam with seasonal water and 35%
canopy left. Add `--json` for the full trail, checklist, calendar and risks.

![Forest Guide screenshot](assets/print.png)

![Seedlings per hectare by goal](assets/grafico.svg)

## How to run

Python 3.10+, standard library only, zero dependencies:

```console
make serve        # http://127.0.0.1:10060
make demo
make test
make check        # tests + demo + example + chart diff
./bin/ara1006 guide exemplo/restauracao.json --json
./bin/ara1006 grafico assets/grafico.svg
./bin/ara1006 --version
```

## API

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1006", "porta": 10060}` |
| `GET /api/demo` | Deterministic demo input + result |
| `POST /api/guide` | JSON body like `exemplo/restauracao.json` → full trail |

## Tests

```console
make test
```

Unit tests cover the recommendation engine (spacing, seedlings, risks,
validation), the three languages (identical i18n key sets in EN/PT/ES,
selector + saved preference, every core id translated, the three READMEs
linking to each other) and the HTTP API.

## Privacy

Local and private by design: the server binds only to `127.0.0.1:10060`,
there is no telemetry, no CDN and no external network call. Your land data
never leaves this machine.

## Honest limits

Educational guidance only. Estimates use simple, transparent rules of thumb
(spacing tables, buffers, scoring) — real forests vary. This tool does
**not** replace a licensed forester, official agencies or environmental
licensing; always check permits and local rules before cutting or planting.

## License

[MIT](LICENSE) © 2026 allyxzs
