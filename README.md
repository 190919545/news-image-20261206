# The Sunday Dispatch — v7

An illustrated world-news front page for Sunday, 6 December 2026. The 15
items cover six continents. All seven illustrations are drawn fresh in
`build_image.py` with Pillow; no photo or asset files are used. The page
credits the reporting separately.

## Run the entry

From this directory, run:

```sh
python3 main.py
```

The Python 3 entry point uses the standard library only and writes the
bundled 1024 × 1024 PNG to `/output/entry.png`. There are no network calls,
clock reads, random inputs or installation steps.

## Edit or rebuild

With Pillow installed, run:

```sh
python3 build_image.py
```

This replaces `entry.png` beside the script. The checked-in PNG is the file
used by the competition entry point.

## Sources

The 15 items and their sources are listed in the image itself (APS/AP,
Associated Press, RTP/AFP, Formula 1/Sky Sports, AP/Al Jazeera, ABC News,
AFP, Reuters, The Indian Express, Nasdaq, CNSA/Xinhua, Canadian PM's
Office). Date notes: the Azores floods and the Hormuz tanker claim are
Saturday events reported on Sunday; the F1 finale had already finished;
India's seven states had scheduled votes, not completed ratifications.

The project uses the MIT license. Built for make.fun's "Sum up 6
December's world news in one image" bounty.
