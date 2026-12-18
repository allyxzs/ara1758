# ARA 1758 — Registro de Treino de Artes Marciais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1758 logo">

> Técnicas, rounds e progressão de faixa num tatame de dojo.

## O que faz

Registra e planeja treino de artes marciais por estilo (karatê, taekwondo, kung fu, capoeira, aikido), sessões por semana, minutos por sessão, nível de faixa (1–5) e parcela de sparring. Cada sessão é dividida em aquecimento, fundamentos, formas, combinações, trabalho de pés, condicionamento, flexibilidade e respiração somando exatamente a duração, mais três focos técnicos do estilo; o sparring é limitado pela faixa (iniciantes 10%). Reporta minutos semanais, rounds, carga de treino e estimativa de prontidão de faixa. O herói dispõe os blocos como grade de tatame de dojo.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, determinística)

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

## Como rodar

```console
./bin/ara1758 serve        # http://127.0.0.1:17580
./bin/ara1758 log exemplo/training.json
./bin/ara1758 grafico assets/grafico.svg
make check
```

Só local: o servidor escuta em `127.0.0.1:17580`. Sem rede, sem telemetria, sem dependências — só a biblioteca padrão de Python. A interface web é trilíngue completa (seletor EN/PT/ES, preferência salva no navegador, inglês padrão).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1758","porta":17580}` · `GET /api/demo` · `POST /api/log` com o JSON de exemplo.

## Testes

`make check` roda a suíte de testes (incluindo cobertura trilíngue de UI/READMEs), regenera o gráfico e confere byte a byte, e roda a demo e o comando principal no exemplo incluído.

## Privacidade

Tudo roda na sua máquina. Seus dados nunca saem de `127.0.0.1`; a única preferência guardada é o idioma da interface no localStorage.

## Limites honestos

Carga e prontidão são heurísticas simples, não fisiologia, e exame de faixa pertence à sua escola e instrutor. Sparring só supervisionado e com proteção, respeite parceiros e pare com dor — é ajuda de planejamento, não orientação médica nem de treinador.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
