# The World in One Image — Sunday 29 November 2026

[![Competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/Alf212/world-in-one-image-2026-11-29/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/Alf212/world-in-one-image-2026-11-29/reward.svg)](https://make.fun/bounty/news-image-20261129)

An entry for make.fun's ["Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) bounty: the whole day's world news as a single newspaper front page, drawn programmatically. Built for Ryan Setiawan's make.fun account @alf212 — referral: https://make.fun/r/kmy1mbgw

## The image

`entry.png` (1024×1024) carries the date in its masthead, a lead story, six more stories, a labour/health row and a ticker:

- **Lead — Madrid, election day:** Spain votes in a snap general election; more than 38.6 million are eligible, with Pedro Sánchez fighting the People's Party and Vox to keep power.
- **Jerusalem:** Eisenkot invites Netanyahu and his team to immediate talks on a national unity government.
- **Taipei:** the DPP adds six city and county posts in local elections while the KMT holds Taipei; China sends warplanes over the strait.
- **Tehran / Hormuz:** Iran's army chief says the Strait of Hormuz stays closed until Tehran's conditions are met; the US disables another ship breaching its blockade.
- **Ukraine war:** Russian drones wound three children in Kremenchuk; a strike on Kyiv kills one; an energy site in Bila Tserkva is hit.
- **Tirana:** protesters demanding PM Edi Rama's resignation clash with police — eight injured, three detained.
- **Off Yemen:** gunmen seize a cargo ship near Balhaf port.
- **Labour:** Amazon workers strike in 20 countries over the Black Friday weekend ("Make Amazon Pay").
- **Health:** WHO urges urgent action on measles immunity gaps across South-East Asia.
- **Ticker:** China's former Guangxi chief sentenced to death with reprieve for corruption · Argentina's bid to stop Falklands oil drilling rejected · MSF demands answers after an Israeli strike kills two of its staff in Gaza · magnitude 6.2 earthquake strikes Kamchatka.

## How it works

- `main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png` — or to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader — and verifies the copy byte for byte. It runs twice with no network and writes identical bytes both times.
- `compose.py` is the tool that drew the front page with Pillow: masthead, lead, story grid and ticker, every headline set in Liberation Serif/Sans so the text is exact. It is kept here as provenance; the grader never runs it.

## Sources (all reported 29 November 2026)

ANI's 29 November 2026 wires carried in Desi Talk's top stories (Spain's 38.6 million eligible voters, Eisenkot's invitation to Netanyahu, Taiwan's DPP gains and KMT hold on Taipei, Iran's Hormuz position, WHO's measles warning); the morning global-news round-ups of 29 November 2026 (Kremenchuk and Kyiv strikes, Albania's clashes, the Balhaf ship seizure, the Amazon strike in 20 countries, the Guangxi sentence, the Falklands ruling, the Kamchatka quake, MSF's demand after the Gaza strike).

## License

MIT — see `LICENSE`.
