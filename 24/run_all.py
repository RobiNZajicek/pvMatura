"""Spusti vsechny skupiny v poradi."""
import importlib.util
from pathlib import Path

SOUBORY = [
    "1_chyba_muze_nastat/01_try_except.py",
    "1_chyba_muze_nastat/02_finally_with.py",
    "2_rikam_ze_je_chyba/01_raise.py",
    "2_rikam_ze_je_chyba/02_raise_a_try_spolu.py",
    "3_bug_v_kodu/01_assert.py",
    "3_bug_v_kodu/02_assert_vs_raise.py",
    "4_v_praxi/hra.py",
    "5_hledam_problem/debugovani.py",
]


def main() -> None:
    root = Path(__file__).parent
    for rel in SOUBORY:
        path = root / rel
        print("\n" + "#" * 60 + f"\n# {rel}\n" + "#" * 60 + "\n")
        spec = importlib.util.spec_from_file_location("m", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if hasattr(mod, "main"):
            mod.main()


if __name__ == "__main__":
    main()
