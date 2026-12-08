#!/usr/bin/env python3
"""Prediksi harga terendah Solana (SOL) dalam 24 jam ke depan.

Entri bounty make.fun: "Prediction: Solana's Lowest Price in the Next
24 Hours". Program ini deterministik dan tanpa network: ia menulis satu
baris prediksi ke <MAKEFUN_OUTPUT_DIR>/entry.txt.

Baris terpilih: "$56.42: SOL already lost $60 and is down 18% in a week;
the Dec 6 low at $56.49 gives way next."

Riset harga (2026-12-08, sekitar 16:02 UTC): SOL diperdagangkan di
kisaran $58.71-$60.13; low 24 jam $58.58, high $61.42, turun 4,33%
hari itu. Low harian sebelumnya: 7 Des $58.94, 6 Des $56.49, 5 Des
$53.02. Penurunan 7 hari sekitar 17-19%, 30 hari sekitar 30-33%.
SOL sudah menembus ke bawah $60 dan trennya turun tajam.

Alasan angka $56.42: menembus low 6 Des ($56.49) dengan selisih kecil
tapi tegas, sejalan dengan momentum turun dan penurunan 18% seminggu.
"""

import os


ENTRY = (
    "$56.42: SOL already lost $60 and is down 18% in a week; "
    "the Dec 6 low at $56.49 gives way next."
)


def main() -> None:
    # Validasi gate kit: satu baris, 1-180 karakter UTF-8, bukan spasi saja.
    assert 1 <= len(ENTRY) <= 180, "entry length outside 1-180 chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
