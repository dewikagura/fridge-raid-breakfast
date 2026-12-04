"""Fridge Raid Breakfast -- oat-and-egg fritter recipe writer.

Writes one complete recipe entry (catchy name, ingredients with
amounts, numbered steps in order, protein per serving) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = """Fritter Oat-Telur Keju: Sarapan 10 Menit dari Sisa Kulkas

Oat dan telur jadi satu kue keemasan: renyah di luar, lembut di dalam, sayur beku dan keju leleh di tengahnya. Satu wajan, sepuluh menit, kenyang sampai kelas selesai.

Bahan (1 porsi):
- 40 g oat instan (sekitar 4 sdm)
- 2 butir telur
- 50 g sayur beku campur
- 30 g keju cheddar parut
- 1 sdm minyak goreng
- 1/2 sdt garam, 1/4 sdt lada hitam, 1/4 sdt paprika

Cara:
1. Kocok telur, garam, lada, dan paprika. Masukkan oat, aduk, diamkan 2 menit sampai oat menyerap telur.
2. Panaskan minyak di wajan dengan api sedang.
3. Masukkan sayur beku, tumis 1 menit sampai airnya menguap.
4. Tuang adonan, ratakan, taburi keju di atasnya.
5. Masak 3 menit sampai bawahnya keemasan dan pinggirnya mengeras.
6. Balik dengan bantuan piring, masak 2 menit lagi sampai kejunya meleleh.
7. Angkat, potong dua, makan selagi panas.

Protein: sekitar 24 g per porsi. Biaya: sekitar Rp10.000, kurang dari $1 per porsi."""


def build_entry() -> str:
    """Return the recipe entry text exactly as it will be written."""
    return ENTRY


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
