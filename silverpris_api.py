# Import time for local caching
import time

# Import requests for HTTP API calls
import requests

# Import existing silver price validation function
from validering import validera_silverpris

# Define the external API endpoint (public, no API key required)
API_URL = "https://guldpriser.se/api/v2/spot"

# Set cache duration in seconds to respect the API cache
CACHE_SECONDS = 60

# Set a fallback silver price in SEK per gram if the API is unreachable
FALLBACK_PRICE = 16.86

# Store the latest fetched price data and timestamp in memory
_cache = {
    "data": None,
    "fetched_at": 0
}

# Fetch the current silver price in SEK per gram from Guldpriser.se
def hamta_silverpris():

    # Get the current Unix timestamp
    now = time.time()

    # Return cached data if it is still within the cache window
    if _cache["data"] is not None and (now - _cache["fetched_at"]) < CACHE_SECONDS:
        return _cache["data"]

    try:
        # Send a GET request to the external API with a timeout
        response = requests.get(API_URL, timeout=5)

        # Raise an error if the HTTP request returned a failure status
        response.raise_for_status()

        # Parse the JSON response body
        payload = response.json()

        # Extract and validate the silver price per gram
        pris_per_gram = validera_silverpris(payload["silver"]["per_gram"])

        # Get the price timestamp from the response
        source_time = payload.get("source_time") or payload.get("generated_at")

        # Check whether the API marks the price data as stale
        is_stale = payload.get("freshness", {}).get("stale", False)

        # Build a dictionary with price, currency, weight unit, and metadata
        prisdata = {
            "pris_per_gram": pris_per_gram,
            "valuta": "SEK",
            "viktenhet": "gram",
            "source_time": source_time,
            "stale": is_stale,
            "from_cache": False
        }

        # Save the fetched data and timestamp to the local cache
        _cache["data"] = prisdata
        _cache["fetched_at"] = now

        # Return the fresh silver price data
        return prisdata

    #handle connection errors
    except requests.exceptions.ConnectionError:
        print("Varning: Kunde inte ansluta till API. Använder fallback eller cache.") 

    #handle timeout errors
    except requests.exceptions.Timeout:
        print("API-servern svarade inte i tid. Använder fallback eller cache.")

    #handle HTTP errors
    except requests.exceptions.HTTPError as error:
        print(f"HTTP-fel: {error}") 

    # Handle network errors not already specified, missing JSON fields, or invalid price values
    except (requests.RequestException, KeyError, ValueError) as error:
        print(f"API-fel: {error}. Använder fallback eller cache.")
    

    # Return the last known cached price if available
    if _cache["data"] is not None:
        cached = dict(_cache["data"])
        cached["from_cache"] = True
        return cached

    # Return the fallback price if no cached data exists
    return {
            "pris_per_gram": FALLBACK_PRICE,
            "valuta": "SEK",
            "viktenhet": "gram",
            "source_time": None,
            "stale": True,
            "from_cache": True
        }


# Run API tests when executing this file directly
if __name__ == "__main__":

    # Fetch live silver price data from the API
    data = hamta_silverpris()

    # Print the silver price with currency and weight unit
    print(f"Silverpris: {data['pris_per_gram']} {data['valuta']}/{data['viktenhet']}")

    # Print the timestamp for the price data
    print(f"Tidsstämpel: {data['source_time']}")

    # Print whether the price data is marked as stale
    print(f"Inaktuell (stale): {data['stale']}")