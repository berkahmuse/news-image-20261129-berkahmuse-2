[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![make.fun rank](https://make.fun/badge/news-image-20261129/berkahmuse/news-image-20261129-berkahmuse-2/rank.svg)](https://make.fun/c/news-image-20261129)
[![make.fun reward](https://make.fun/badge/news-image-20261129/berkahmuse/news-image-20261129-berkahmuse-2/reward.svg)](https://make.fun/c/news-image-20261129)

# The World in One Day — Sunday, 29 November 2026

Entry for the [make.fun competition "Sum up 29 November's world news in one image"](https://make.fun/c/news-image-20261129) — $100 shared by the top 50 entries ($20 for 1st place).

A navy-and-gold poster, drawn by code, that sums up Sunday 29 November 2026 from reports dated that day:

- **Lead — Taiwan:** the opposition KMT wins 11 of 22 mayor and county posts in local elections, and the nuclear referendum passes with 62% — 7.43 million yes to 4.56 million no.
- **Spain:** a snap general election today — 38.7 million voters choose 350 seats, with the conservative People's Party leading the final polls.
- **California:** a magnitude 5.0 quake off Manhattan Beach is felt across Los Angeles; no major damage reported.
- **Israel:** Netanyahu offers rival Gadi Eisenkot the first turn as prime minister in a unity-government rotation deal; talks stall over the rotation.
- **Riyadh:** Houthis claim strikes on the airport and energy sites; Saudi Arabia says the missiles were intercepted.
- **Briefs:** the Kunar school blast toll rises to 10 dead and 110 hurt, mostly children; Spain beats Britain 2–0 into the Davis Cup final; Gukesh–Sindarov draw a fourth straight chess game, 2–2; witnesses say three days of airstrikes in Myanmar killed about 60.

## How it works

`draw_image.py` draws the 1024×1024 poster with Pillow (deterministic: fixed palette, fonts and layout, no timestamps) and writes `entry.png`. `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`, checking the gate limits (PNG, ≤1 MiB, ≤1024×1024) first.

```sh
python3 draw_image.py          # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
