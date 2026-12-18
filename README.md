# ARA 1758 — Martial Arts Training Log

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1758 logo">

> Techniques, rounds and belt progression on one dojo mat.

## What it does

Logs and plans martial-arts training by style (karate, taekwondo, kung fu, capoeira, aikido), sessions per week, minutes per session, belt level (1–5) and sparring share. Each session is split into warm-up, basics, forms, combinations, footwork, conditioning, flexibility and breathing blocks that sum exactly to the session length, plus three style-specific technique focuses; sparring share is capped by belt (beginners 10%). It reports weekly minutes, rounds, a load score and a belt-readiness estimate. The hero lays the blocks out as a dojo mat grid.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, deterministic)

```console
$ ./bin/ara1758 demo
ARA 1758 Martial Arts Training Log | weekly_minutes=225 | rounds=21 | load_score=41/100 | readiness=62%
 1. blk_warmup                   8 min
 2. blk_basics                   14 min
 3. blk_forms                    10 min
 4. blk_combinations             12 min
 5. blk_footwork                 6 min
 6. blk_conditioning             6 min
 7. blk_sparring                 11 min
 8. blk_flexibility              5 min
 9. blk_breathing                3 min
10. tech_front_kick              4 min
11. tech_punch_combo             4 min
12. tech_block_counter           4 min
note: note_instructor
note: note_rest
note: note_gear
```

## Run it

```console
./bin/ara1758 serve        # http://127.0.0.1:17580
./bin/ara1758 log exemplo/training.json
./bin/ara1758 grafico assets/grafico.svg
make check
```

Local only: the server binds to `127.0.0.1:17580`. No network calls, no telemetry, no dependencies — Python standard library only. The web UI is fully trilingual (EN/PT/ES selector, preference saved in your browser, English by default).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1758","porta":17580}` · `GET /api/demo` · `POST /api/log` with the example JSON.

## Tests

`make check` runs the test suite (including trilingual UI/README coverage), regenerates the chart and diffs it byte-for-byte, and runs the demo plus the main command on the bundled example.

## Privacy

Everything runs on your machine. Your data never leaves `127.0.0.1`; the only stored preference is the UI language in localStorage.

## Honest limits

Load and readiness are simple heuristics, not physiology, and belt grading belongs to your school and instructor. Spar only supervised with protective gear, respect partners, and stop with pain — this is a planning aid, not medical or coaching advice.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
