import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import requests

# defining a function that returns the cloudcoverage on a given date
def cloudy(date):
    """Return the cloud-area-fraction observation for station SN90450 (meterological station in Tromsø).

    Missing dates return ``numpy.nan`` without making an API request.

    Args:
        date: A date-like value accepted by ``pandas.Timestamp``.

    Returns:
        The first matching cloud-area-fraction value, or ``numpy.nan`` if the
        date is missing.

    Raises:
        requests.RequestException: If the Frost API request fails.
    """
    if pd.isna(date):
        return np.nan

    client_ID = "abf78dcd-08a7-4c68-81ba-e2518a52852d"
    url = "https://frost.met.no/observations/v0.jsonld"
    params = {
        "sources" : "SN90450",
        "elements" : "cloud_area_fraction",
        "referencetime" : pd.Timestamp(date).isoformat(),
    }
    # definig parameters for the API
    response = requests.get(url, params=params, auth = (client_ID, ''))
    response.raise_for_status() #raises an error if there is anything wrong with the API request
    data = response.json()
    clouds = data['data'][0]['observations'][0]['value']
    return clouds #returns how many octants of the sky is covered in clouds. 0=none, 8=all, -3=foggy/view is othervise hindered
