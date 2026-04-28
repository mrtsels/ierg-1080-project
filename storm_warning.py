'''
IERG 1080B Introduction to Python for Engineering Applications

I declare that the assignment here submitted is original
except for source material explicitly acknowledged,
and that the same or closely related material has not been
previously submitted for another course.
I also acknowledge that I am aware of University policy and
regulations on honesty in academic work, and of the disciplinary
guidelines and procedures applicable to breaches of such
policy and regulations, as contained in the website.

University Guideline on Academic Honesty:
  http://www.cuhk.edu.hk/policy/academichonesty/

Student Name : XIE LICHENG
Student ID   : 1155246441
Class/Section: IERG 1080 B
Date         : APR 15 2026
'''

import requests
from bs4 import BeautifulSoup
import time
import warnings
warnings.filterwarnings('ignore')


# stations to check
STATIONS = {
    'HKO': 'Hong Kong Observatory',
    'CWB': 'Clear Water Bay',
    'HKA': 'Hong Kong Airport'
}


def get_rainfall(date):
    url = "https://i-lens.hk/hkweather/daily_extract.php"
    result = {}

    for stn in STATIONS.keys():
        params = {'date': date, 'station': 'HKO'}

        try:
            resp = requests.get(url, params=params,
                              headers={'User-Agent': 'Mozilla/5.0'},
                              timeout=10, verify=False)
            resp.raise_for_status()

            soup = BeautifulSoup(resp.text, 'html.parser')

            found = False
            for table_id in ['rainfall_hki', 'rainfall_kl', 'rainfall_nte', 'rainfall_ntw', 'rainfall_isl']:
                table = soup.find('table', {'id': table_id})
                if table:
                    rows = table.find_all('tr')[1:]
                    for row in rows:
                        cols = row.find_all('td')
                        if len(cols) >= 2:
                            name = cols[0].get_text(strip=True)
                            if stn in name or name.startswith(stn):
                                val = cols[1].get_text(strip=True)
                                if '微' in val or 'trace' in val.lower():
                                    result[stn] = 0.0
                                else:
                                    try:
                                        result[stn] = float(val)
                                    except ValueError:
                                        result[stn] = 0.0
                                print(f"  {name}: {result[stn]} mm")
                                found = True
                                break
                    if found:
                        break

            if not found:
                print(f"  {stn} not found")

        except Exception as e:
            print(f"  Error {stn}: {e}")

        time.sleep(0.3)

    return result


def check_warning(rf_dict):
    if len(rf_dict) < 2:
        return 'Insufficient Data'

    vals = list(rf_dict.values())
    n_yellow = sum(1 for v in vals if v > 30)
    n_red = sum(1 for v in vals if v > 50)
    n_black = sum(1 for v in vals if v > 70)

    if n_black >= 2:
        return 'Black'
    elif n_red >= 2:
        return 'Red'
    elif n_yellow >= 2:
        return 'Yellow'
    else:
        return 'No Warning'


def storm_warning(date):
    print(f"\n{'='*50}")
    print(f"{date}")
    print(f"{'='*50}")

    rf = get_rainfall(date)

    if len(rf) < 2:
        return 'Unavailable'

    print(f"\nData: {rf}")
    warn = check_warning(rf)
    print(f"\n>>> {warn} <<<\n")
    return warn


if __name__ == "__main__":
    dates = ["2025-01-05", "2025-08-02", "2025-08-03"]
    for d in dates:
        storm_warning(d)