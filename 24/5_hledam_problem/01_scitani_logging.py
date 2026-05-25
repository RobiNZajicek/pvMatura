"""
SCITANI + LOGGING — config NEPISES, importujes z log_setup.py
==============================================================
Spust:  python 24/5_hledam_problem/01_scitani_logging.py

Co rict uciteli:
  1) log_setup.py = nastaveni JEDNOU (basicConfig z docs Tutorial 11.5)
  2) tady jen import + logging.info(...)
  3) alternativa: logging.conf + fileConfig (viz 02_scitani_z_conf.py)
"""

import logging

# CONFIG "UKRADENY" — nepis basicConfig tady, je v log_setup.py
from log_setup import nastav_logging

nastav_logging("DEBUG")   # nebo "INFO" — schova DEBUG zpravy

# --- od tady normalni kod, jen logging.info/debug ---

a = 7
b = 3

logging.debug("START: a=%s, b=%s", a, b)
logging.info("Scitam %s + %s", a, b)

vysledek = a + b

logging.info("Vysledek = %s", vysledek)
logging.warning("Ukazka WARNING (program bezi dal)")

print("\nTip: zmen v nastav_logging('INFO') a DEBUG zpravy zmizi.")
