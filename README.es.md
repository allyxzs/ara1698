# ARA 1698 · Glosario Científico Trilingüe

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Términos científicos lado a lado en inglés, portugués y español.

## Qué hace

Glosario científico trilingüe en pt es — tarjetas-frasco del glosario, dark premium glass UI with its own palette (`#fbbf24`), built in Python with the standard library only, zero dependencies. Abre la página local, cambia EN/PT/ES (la elección se guarda), busca/filtra las tarjetas, edita el JSON y ejecuta el análisis. Todo funciona sin conexión.

## Salida de la demo (sin conexión, datos fijos)

```json
{
  "total": 5,
  "average_score": 100.0,
  "top": "algorithm · algoritmo · algoritmo",
  "categories": {
    "Computing": 1,
    "Chemistry": 1,
    "Physics": 1,
    "Biology": 1,
    "Earth": 1
  },
  "items": [
    {
      "name": "algorithm · algoritmo · algoritmo",
      "category": "Computing",
      "score": 100,
      "detail": "EN: Finite step-by-step procedure | PT: Procedimento finito passo a passo | ES: Procedimiento finito paso a paso",
      "en": "algorithm",
      "pt": "algoritmo",
      "es": "algoritmo",
      "languages_present": 3,
      "definitions_present": 3
    },
    {
      "name": "catalyst · catalisador · catalizador",
      "category": "Chemistry",
      "score": 100,
      "detail": "EN: Speeds a reaction without being consumed | PT: Acelera uma reação sem ser consumido | ES: Acelera una reacción sin consumirse",
      "en": "catalyst",
      "pt": "catalisador",
      "es": "catalizador",
      "languages_present": 3,
      "definitions_present": 3
    }
  ],
  "complete_terms": 5
}
```

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1698 demo
./bin/ara1698 lookup exemplo/terms.json
./bin/ara1698 grafico assets/grafico.svg
./bin/ara1698 serve   # http://127.0.0.1:16980
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1698","porta":16980}`
- `GET /api/demo` → deterministic offline demo summary
- `POST /api/lookup` → JSON body like `exemplo/terms.json`

## Pruebas

`make test` / `make check` — core logic, API handler, trilingual dictionaries with identical EN/PT/ES keys, README links, and a byte-for-byte chart diff.

## Privacidad

Local-first: binds only `127.0.0.1:16980`, no cloud, no CDN, no telemetry, no external calls. Your data never leaves your machine.

## Límites honestos

Las definiciones son ayudas breves de estudio, no sustituyen un diccionario técnico ni revisión especializada.

MIT © 2026 allyxzs
