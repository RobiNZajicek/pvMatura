"""
SCITANI — config z logging.conf (fileConfig z docs)
====================================================
Spust:  python 24/5_hledam_problem/02_scitani_z_conf.py

Docs: logging.config.fileConfig()
  https://docs.python.org/3/library/logging.config.html

Config je v souboru logging.conf — v kodu jen 2 radky setupu.
"""

import logging
from log_setup import nastav_z_conf

nastav_z_conf()   # nacte logging.conf — nemusis psat format ani level

a = 3
b = 5
logging.info("Scitam %s + %s", a, b)
logging.info("Vysledek = %s", a + b)
