import os
import requests
import logging
from datetime import date
from config import ROOT_DIR

# Bank of Canada's official daily USD/CAD rate: free, no API key.
EXCHANGE_API_URL = 'https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=1'

logger = logging.getLogger(__name__)
def get_exchange_rate(backup_filepath= 'data/exchange_rate.txt')->float:
    """
    Fetches the latest USD to CAD rate from the Bank of Canada.
    If the call fails, it retrieves the exchange rate from a backup file.

    Args:
        backup_filepath (str): The relative path to the backup file containing the exchange rate.

    Returns:
        float: The exchange rate from USD to CAD.
    """
    abs_backup_filepath = os.path.join(ROOT_DIR, backup_filepath)
    # The rate is published once per business day: reuse it if the file was written today.
    if os.path.exists(abs_backup_filepath) and \
            date.fromtimestamp(os.path.getmtime(abs_backup_filepath)) == date.today():
        with open(abs_backup_filepath, 'r', encoding='utf-8') as f:
            return float(f.read())
    try:
        api_result = requests.get(EXCHANGE_API_URL, timeout=20)
        exchange_cad = float(api_result.json()['observations'][0]['FXUSDCAD']['v'])
        with open(abs_backup_filepath,'w', encoding='utf-8') as f:
            f.write(str(exchange_cad))
        return exchange_cad
    # requests raises its own exceptions (not TimeoutError); bad JSON raises ValueError.
    except (requests.RequestException, KeyError, IndexError, ValueError) as e:
        logger.error("Error on exchange rate check. Using backup. Error: %s",e)
        with open(abs_backup_filepath,'r', encoding='utf-8') as f:
            exchange_cad = float(f.read())
        os.utime(abs_backup_filepath)  # mark as checked today so a failing API isn't retried on every page
        return exchange_cad
