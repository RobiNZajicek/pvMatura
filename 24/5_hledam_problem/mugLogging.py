"""
Stejna ukazka jako v Python docs Tutorial 11.5 — config z log_setup.py
Spust: python 24/5_hledam_problem/mugLogging.py
"""

import logging
from log_setup import nastav_logging

nastav_logging("INFO")

logging.debug("Debugging information")   # neuvidis (level INFO)
logging.info("Informational message")
logging.warning("Warning:config file %s not found", "server.conf")
logging.error("Error occurred")
logging.critical("Critical error -- shutting down")

print("\n--- scitani ---")
a, b = 3, 5
logging.info("Scitam %s + %s", a, b)
logging.info("Vysledek = %s", a + b)
