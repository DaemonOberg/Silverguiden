 # Extern datakälla för silverpris

## Vald datakälla

Guldpriser.se har valts som extern datakälla för Silverguiden
eftersom tjänsten erbjuder ett publikt API med aktuellt
spotpris för silver utan krav på API-nyckel.

## API-information

- Datakälla: Guldpriser.se
- API-version: V2
- Endpoint: https://guldpriser.se/api/v2/spot
- HTTP-metod: GET
- Dataformat: JSON
- API-nyckel: Krävs inte
- Valuta: SEK
- Viktenhet: Gram och troy ounce
- Cache: 60 sekunder
- Anropsgräns: 120 anrop per minut och IP-adress

## Relevanta datafält

| Fält | Beskrivning |
| --- | --- |
| silver.per_gram | Silverpris i SEK per gram |
| silver.per_oz | Silverpris i SEK per troy ounce |
| source_time | Prisdatans tidsstämpel |
| generated_at | Tidpunkt då API-svaret genererades |
| freshness.stale | Anger om prisdata är inaktuell |

## Uppdateringsfrekvens

API-svaren cachas i 60 sekunder.
Prisdata markeras som inaktuell när källans tidsstämpel
är äldre än 30 minuter.

Den exakta uppdateringsfrekvensen för det underliggande
spotpriset framgår inte av den undersökta dokumentationen.

## Verifiering

API:et testades manuellt i webbläsaren den 8 december 2026.

Testet bekräftade att:

- API:et är tillgängligt utan API-nyckel.
- Silverpriset returneras i SEK per gram.
- API-svaret innehåller tidsstämplar.
- API-svaret innehåller information om prisets aktualitet.

Silverpriset vid testtillfället var 15,2037 SEK per gram.

## Motivering

Datakällan uppfyller Silverguidens behov av automatiskt
inhämtat silverpris.

Eftersom silverpriset redan anges i SEK per gram behövs
ingen valuta- eller viktomvandling.

Vid framtida integration ska senaste kända silverpris
cachas lokalt för att hantera tillfälliga anslutningsfel.
Prisdatans tidsstämpel ska visas för användaren.

## Källor

- Datakälla: https://guldpriser.se
- API-dokumentation: https://guldpriser.se/api
- OpenAPI-specifikation: https://guldpriser.se/api/v2/openapi.json

Prisdata tillhandahålls av Guldpriser.se.