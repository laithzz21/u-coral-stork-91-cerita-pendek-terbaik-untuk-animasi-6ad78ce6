#!/usr/bin/env python3
"""Write one original Indonesian short story to the output file.

Deterministic, stdlib only: no network, no clock, no randomness.
"""

import os
import sys
from pathlib import Path

STORY = (
    "Hujan memadamkan lentera terakhir di desa Nara. "
    "Di jendela seberang sungai, Nenek Lila menunggu cahaya untuk "
    "menyelesaikan selimut biru berbintang bagi Nara. "
    "Nara menangkap tiga kunang-kunang ke dalam toples kaca, lalu berlari "
    "memakai jas hujan kuning; sepatu bot merahnya memercikkan genangan "
    "di pematang sawah. "
    "Di jembatan bambu, papan licin membuatnya terjatuh dan toples hampir "
    "pecah; satu kunang-kunang terbang pergi. "
    "Dengan lutut gemetar, Nara memeluk toples itu dan merangkak sampai "
    "ke seberang. "
    "Nenek membuka pintu, tersenyum, lalu menjahit jahitan terakhir di "
    "bawah cahaya hijau keemasan. "
    "Saat selimut itu menyelimuti bahu Nara, mereka membuka toples bersama. "
    "Dua kunang-kunang naik perlahan, bergabung dengan kunang-kunang "
    "pertama, dan ketiganya berputar di atas sungai seperti bintang kecil "
    "yang pulang. "
    "Nara berbisik, 'Terima kasih sudah meminjamkan cahayamu.' "
    "Malam itu, desa tetap gelap, tetapi rumah Nenek terasa paling terang."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError("story must be 1-1000 characters")
    if text != text.strip():
        raise ValueError("story must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("story must be one paragraph on one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("story must not contain control characters")
    if "  " in text or "\t" in text:
        raise ValueError("story must use single spaces between words")
    if not text.endswith((".", "!", "?")):
        raise ValueError("story must end with sentence punctuation")
    if len(text.split()) < 50:
        raise ValueError("story must contain at least fifty words")


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(STORY)
    payload = (STORY + "\n").encode("utf-8")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    written = path.read_bytes()
    if written != payload:
        raise AssertionError("read-back does not match written bytes")
    if written.decode("utf-8").splitlines() != [STORY]:
        raise AssertionError("output must contain exactly one line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
