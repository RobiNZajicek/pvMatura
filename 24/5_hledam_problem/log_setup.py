"""
log_setup.py — CONFIG NA JEDNOM MISTE (Python docs)

Tutorial 11.5:
  https://docs.python.org/3/howto/logging.html

Tady "ukradnes" nastaveni — v ostatnich souborech jen:
  from log_setup import nastav_logging
  nastav_logging()
"""

import logging
import logging.config
from pathlib import Path

# cesta ke konfigu (pro fileConfig z docs)
CONF_SOUBOR = Path(__file__).parent / "logging.conf"


def nastav_logging(level: str = "DEBUG") -> None:
    """
    Varianta A — basicConfig (Tutorial 11.5, nejjednodussi).

    level: "DEBUG" | "INFO" | "WARNING" | "ERROR"
    """
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(levelname)s: %(message)s",
    )


def nastav_z_conf() -> None:
    """
    Varianta B — fileConfig (logging.config z docs).

    Nastaveni je v souboru logging.conf — nemusis psat format/level v kodu.
    """
    logging.config.fileConfig(CONF_SOUBOR, disable_existing_loggers=False)
