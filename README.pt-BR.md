# ARA 1698 · Glossário Científico Trilíngue

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Termos científicos lado a lado em inglês, português e espanhol.

## O que faz

Glossário científico trilíngue en pt es — cartões-frasco do glossário, dark premium glass UI with its own palette (`#fbbf24`), built in Python with the standard library only, zero dependencies. Abra a página local, alterne EN/PT/ES (a escolha fica salva), busque/filtre os cartões, edite o JSON e execute a análise. Tudo funciona offline.

## Saída da demo (offline, dados fixos)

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

`make test` / `make check` — core logic, API handler, trilingual dictionaries with identical EN/PT/ES keys, README links, and a byte-for-byte chart diff.

## Privacidade

Local-first: binds only `127.0.0.1:16980`, no cloud, no CDN, no telemetry, no external calls. Your data never leaves your machine.

## Limites honestos

As definições são auxílios curtos de estudo, não substituem dicionário técnico nem revisão de especialista.

MIT © 2026 allyxzs
