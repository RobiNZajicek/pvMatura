"""
mylib.py — vzor Z DOKUMENTACE

Kazdy modul ma svuj logger = logging.getLogger(__name__)
"""

import logging

logger = logging.getLogger(__name__)


def do_something():
    logger.info("Doing something")

    # navazani na scitani (pro ukazku uciteli)
    a, b = 3, 5
    logger.info("Scitam %s + %s", a, b)
    logger.info("Vysledek = %s", a + b)
