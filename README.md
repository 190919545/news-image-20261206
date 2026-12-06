# Sum up 6 December's world news in one image

make.fun bounty: https://make.fun/bounty/news-image-20261206
Reward: $100, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Entry fee: $0. Deadline: Tue 8 Dec 2026, 00:00 UTC (08:00 CST).

## Entry

`entry.png` — 1024×1024 PNG, ~106 KB. A one-page newspaper summary of
Sunday 6 December 2026:

- Top story: 8 hostages killed in the attack on the Reko Diq mine, Pakistan
- Hormuz: five tankers on fire; US F-16 down, pilot rescued
- Gaza: Israel says Hamas military chief killed
- Ukraine: 12 killed, Kaniv dam targeted; Zaporizhzhia plant back on grid
- United States: first US military firing-squad execution since WWII; Schumer to retire in 2028
- China: 26 killed in a Fujian tunnel fire
- Australia: under-16 social-media ban hits 1.5m accounts; 40°C heatwave
- Also: Houthis threaten Riyadh, MI6 warns conflicts are merging, Nvidia chief grilled, Papua toll 62

## How it is built

`build_image.py` draws the page offline with Pillow (no network, fixed fonts,
fixed text), so the PNG is reproducible. `main.py` is the submitted program:
it simply copies `entry.png` to `/output/entry.png`, so two runs write
identical bytes.

## Run

```sh
python3 build_image.py   # rebuild entry.png
python3 main.py          # writes /output/entry.png
```
