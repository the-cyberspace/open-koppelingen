# Supermarkten en winkels

## Welke data

| Gegevens | Soort | Wat mensen ermee kunnen |
|---|---|---|
| Boodschappenlijst lezen en aanvullen | Persoonlijk (toestemming) | Een lijst die vanzelf aanvult als een slimme weegschaal of voorraadsensor iets ziet; spraakassistent zonder cloud |
| Bestelhistorie en kassabonnen | Persoonlijk (toestemming) | Uitgaven bijhouden, voorraad beheren, voedselverspilling verminderen |
| Productinformatie: voedingswaarden, allergenen, ingrediënten | Open | Mensen met een dieet of allergie gericht helpen; zout, suiker of calorieën bijhouden |
| Aanbiedingen van deze week | Open | Een melding als je vaste product in de aanbieding is |
| Terugroepacties voor gekochte producten | Persoonlijk (toestemming) | Direct een melding als iets wat je kocht wordt teruggeroepen |

## Voorbeeld-endpoints

```text
GET  /lists/default/items             boodschappenlijst
POST /lists/default/items             iets toevoegen
GET  /products/{gtin}                 productinfo per barcode (GTIN)
GET  /promotions?week=2026-W50        aanbiedingen
GET  /recalls?purchased=true          terugroepacties voor gekochte producten
```

## Privacy

Aankoopgegevens zeggen veel over iemand (gezondheid, geloof, gezin). Daarom:

- alleen met expliciete toestemming per scope (lijst ≠ bestelhistorie);
- een overzicht in de app van gekoppelde diensten, met één knop om te ontkoppelen;
- geen gebruik van gedeelde data voor andere doelen.

## Bijdragen aan open data

Productinformatie is geen persoonsgegeven. Supermarkten en fabrikanten zouden die als open data
kunnen publiceren of bijdragen aan [Open Food Facts](../goede-voorbeelden.md#open-food-facts).
Voor terugroepacties van non-foodproducten bestaat al [EU Safety Gate](../goede-voorbeelden.md#eu-safety-gate).
