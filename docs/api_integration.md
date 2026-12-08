# API-integration – Silverpris

## Översikt
Silverguiden hämtar aktuellt spotpris för silver automatiskt via modulen `silverpris_api.py` från Guldpriser.se:s publika API (`https://guldpriser.se/api/v2/spot`).

## Funktion och dataflöde
1. `hamta_silverpris()` skickar en HTTP GET-förfrågan till API:et med en timeout på 5 sekunder.
2. JSON-svaret läses av och fältet `silver.per_gram` valideras med `validera_silverpris()`.
3. Valuta (`SEK`) och viktenhet (`gram`) anges explicit i returdata tillsammans med tidsstämpeln (`source_time`) och aktualitetsflaggan (`freshness.stale`).
4. Det hämtade priset skickas vidare till `jamfor_myntvarde()` i `app.py` för att beräkna metallvärde och samlarvärde.

## Säkerhet och API-nyckel
Guldpriser.se:s endpoint är publik och kräver ingen API-nyckel. Inga hemliga nycklar lagras därför i koden. Om en datakälla som kräver nyckel införs i framtiden ska nyckeln hanteras via miljövariabler (`.env` som ligger i `.gitignore`).

## Cachning och felhantering
- Svaret cachas lokalt i minnet i 60 sekunder för att respektera API:ets cache och anropsgräns (120 anrop/minut).
- Om API:et inte svarar används senast kända cachade pris. Saknas cache helt används ett reservpris (`16.86 kr/g`) så att applikationen inte kraschar.

## Beroenden
Kräver Python-paketet `requests`, som finns listat i `requirements.txt`. Installera samtliga beroenden med:

```bash
pip install -r requirements.txt