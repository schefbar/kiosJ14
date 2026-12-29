# Korfbalplanner

1. Maak een GitHub-repository en upload `index.html`, `update.py` en `.github/workflows/update.yml` met behoud van de mapstructuur.
2. Ga naar **Settings > Secrets and variables > Actions > New repository secret**.
3. Naam: `SPORTLINK_ICAL_URL`. Waarde: de volledige Sportlink-URL inclusief token. Deel deze token niet publiek.
4. Ga naar **Actions > Sportlink agenda verversen > Run workflow**. Controleer dat `wedstrijden.json` in de repository verschijnt en dat het aantal afspraken klopt.
5. Ga naar **Settings > Pages > Build and deployment > Deploy from a branch** en kies `main` en `/(root)`.
6. Open de gepubliceerde GitHub Pages-site. De workflow probeert dagelijks om 05:17 UTC te verversen; GitHub kan geplande workflows vertragen.

## Grenzen
- De Sportlink-URL kon niet vanuit de ontwikkelomgeving worden getest; een HTTP-blokkade is mogelijk. Controleer de workflow-log.
- Thuis = de locatie bevat expliciet 'Nieuw-Vennep' of 'Nieuw Vennep'. Controleer dit na de eerste synchronisatie; zo nodig aanpassen aan Sportlink-velden.
- Tijden zonder tijdzone worden voorlopig als UTC+01 geïnterpreteerd. Controleer zomertijd bij de eerste synchronisatie.
- Antwoorden worden per browser opgeslagen met localStorage, niet tussen apparaten gedeeld.
- De workflow publiceert agenda-informatie in een openbare JSON als de repository/Pages openbaar is. Gebruik dit alleen als de kalendergegevens openbaar gedeeld mogen worden.
- De agenda-URL/token hoort uitsluitend in een GitHub Secret, niet in openbare broncode.

## Nieuwe functies
- Instellingen: spelers en trainers toevoegen en verwijderen.
- Wedstrijden: kies een persoon; bij uitwedstrijden rij-ouder in plaats van zaaldienst.
- Antwoorden worden per persoon en wedstrijd lokaal opgeslagen, niet gedeeld tussen apparaten.

- Spelers en trainers kunnen nu ook worden hernoemd met **Bewerken**. Bestaande antwoorden blijven aan dezelfde persoon gekoppeld.
