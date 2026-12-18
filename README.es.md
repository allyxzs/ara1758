# ARA 1758 — Registro de Entrenamiento de Artes Marciales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1758 logo">

> Técnicas, rounds y progresión de cinturón en un tatami de dojo.

## Qué hace

Registra y planifica entrenamiento de artes marciales por estilo (karate, taekwondo, kung fu, capoeira, aikido), sesiones por semana, minutos por sesión, nivel de cinturón (1–5) y proporción de sparring. Cada sesión se divide en calentamiento, fundamentos, formas, combinaciones, trabajo de pies, acondicionamiento, flexibilidad y respiración sumando exactamente la duración, más tres focos técnicos del estilo; el sparring se limita por cinturón (principiantes 10%). Informa minutos semanales, rounds, carga y estimación de preparación de cinturón. El héroe dispone los bloques como cuadrícula de tatami de dojo.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (sin conexión, determinista)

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

## Cómo ejecutarlo

```console
./bin/ara1758 serve        # http://127.0.0.1:17580
./bin/ara1758 log exemplo/training.json
./bin/ara1758 grafico assets/grafico.svg
make check
```

Solo local: el servidor escucha en `127.0.0.1:17580`. Sin red, sin telemetría, sin dependencias — solo la biblioteca estándar de Python. La interfaz web es trilingüe completa (selector EN/PT/ES, preferencia guardada en el navegador, inglés por defecto).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1758","porta":17580}` · `GET /api/demo` · `POST /api/log` con el JSON de ejemplo.

## Pruebas

`make check` ejecuta la suite de pruebas (incluida la cobertura trilingüe de UI/README), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el comando principal con el ejemplo incluido.

## Privacidad

Todo corre en tu máquina. Tus datos nunca salen de `127.0.0.1`; la única preferencia guardada es el idioma de la interfaz en localStorage.

## Límites honestos

Carga y preparación son heurísticas simples, no fisiología, y el examen de cinturón pertenece a tu escuela e instructor. Sparring solo supervisado y con protección, respeta a los compañeros y detente con dolor — es ayuda de planificación, no consejo médico ni de entrenador.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
