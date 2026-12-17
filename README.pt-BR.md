# 🌲 Guia de Florestas — ara1006

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demonstração do Guia de Florestas](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do Guia de Florestas">

**Uma trilha passo a passo para decisões sobre florestas** — manejo, plantio,
poda e restauração, guiados como um caderno de campo digital.

## O que faz

Você descreve a terra (objetivo, área, solo, água, clima, declividade,
cobertura de copa) e o Guia de Florestas percorre uma **trilha de decisão**
ordenada: levantamento, análise de solo, escolha de espécies, licenças,
trabalho de campo e monitoramento — cada passo com estimativa de esforço em
dias. Também calcula:

- **Estimativa de mudas e espaçamento** (mais largo em solo seco/arenoso,
  com margem de sobrevivência; poda/manejo só preenchem clareiras);
- uma **pontuação de prontidão** (0–100) do local;
- um **calendário sazonal** com intensidade de trabalho por estação;
- uma **lista de conferência** e **alertas de risco** (erosão, seca,
  encharcamento, época de ninhos…) com recomendações práticas.

A interface web é completa em **inglês, português e espanhol** (seletor no
canto, preferência salva no navegador, inglês como padrão). A CLI aceita
`--lang en|pt|es`.

## Exemplo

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

O exemplo restaura 2,4 ha de solo franco tropical, água sazonal e 35% de
copa restante. Use `--json` para a trilha completa, lista, calendário e
riscos.

![Captura de tela do Guia de Florestas](assets/print.png)

![Mudas por hectare por objetivo](assets/grafico.svg)

## Como rodar

Python 3.10+, só biblioteca padrão, zero dependências:

```console
make serve        # http://127.0.0.1:10060
make demo
make test
make check        # testes + demo + exemplo + diff do gráfico
./bin/ara1006 guide exemplo/restauracao.json --json
./bin/ara1006 grafico assets/grafico.svg
./bin/ara1006 --version
```

## API

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1006", "porta": 10060}` |
| `GET /api/demo` | Entrada e resultado determinísticos da demonstração |
| `POST /api/guide` | Corpo JSON como `exemplo/restauracao.json` → trilha completa |

## Testes

```console
make test
```

Os testes cobrem o motor de recomendação (espaçamento, mudas, riscos,
validação), os três idiomas (conjuntos de chaves i18n idênticos em
EN/PT/ES, seletor + preferência salva, todo id do núcleo traduzido, os três
READMEs se linkando) e a API HTTP.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:10060`, sem
telemetria, sem CDN e sem chamadas de rede externas. Os dados da sua terra
nunca saem desta máquina.

## Limites honestos

Orientação apenas educacional. As estimativas usam regras simples e
transparentes (tabelas de espaçamento, margens, pontuação) — florestas
reais variam. Esta ferramenta **não** substitui engenheiro florestal,
órgãos oficiais ou licenciamento ambiental; confira sempre licenças e
regras locais antes de cortar ou plantar.

## Licença

[MIT](LICENSE) © 2026 allyxzs
