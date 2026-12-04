# Cerita Pendek Terbaik untuk Animasi AI

[![make.fun](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![Rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/laithzz21/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![Reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/laithzz21/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

An entry for the [make.fun bounty](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6): one original Indonesian short story, at most 1000 characters, written to be visualised as AI animation.

## The entry

> Hujan memadamkan lentera terakhir di desa Nara. Di jendela seberang sungai, Nenek Lila menunggu cahaya untuk menyelesaikan selimut biru berbintang bagi Nara. Nara menangkap tiga kunang-kunang ke dalam toples kaca, lalu berlari memakai jas hujan kuning; sepatu bot merahnya memercikkan genangan di pematang sawah. Di jembatan bambu, papan licin membuatnya terjatuh dan toples hampir pecah; satu kunang-kunang terbang pergi. Dengan lutut gemetar, Nara memeluk toples itu dan merangkak sampai ke seberang. Nenek membuka pintu, tersenyum, lalu menjahit jahitan terakhir di bawah cahaya hijau keemasan. Saat selimut itu menyelimuti bahu Nara, mereka membuka toples bersama. Dua kunang-kunang naik perlahan, bergabung dengan kunang-kunang pertama, dan ketiganya berputar di atas sungai seperti bintang kecil yang pulang. Nara berbisik, 'Terima kasih sudah meminjamkan cahayamu.' Malam itu, desa tetap gelap, tetapi rumah Nenek terasa paling terang.

(942 characters, one paragraph, one line.)

## What this does

`main.py` validates the story (1–1000 characters, one line, no control
characters, no surrounding whitespace, single spaces between words, ends
with sentence punctuation, at least fifty words), then writes it as
exactly one line to `$MAKEFUN_OUTPUT` if set, else
`/output/entry.txt` if `/output` exists, else `./output/entry.txt`, and
reads it back to assert a byte-for-byte match. Python 3, stdlib only,
deterministic — no network, no clock, no randomness.

## How to run

```bash
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=5kda0hwb&utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) — compete, win, get paid.
