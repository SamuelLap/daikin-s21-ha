# Résultats des essais (FTXM12WVJU9, firmware Wi-Fi Daikin 3.1.0, pv 3.40)

Montage : S21 → convertisseur de niveau BSS138 → ESP32-C6-Zero, alimenté par un Mini360 réglé à 5 V depuis la broche 4 (14,5 V). Firmware ESPHome (Wi-Fi) avec le fork asund/esphome-daikin-s21. API chiffrée.

## Étapes validées
| Essai | Résultat |
|---|---|
| Flash USB par navigateur (web.esphome.io), puis mises à jour OTA | OK |
| UART 2400 8E2 en bouclage GPIO16 ↔ GPIO17 (sans thermopompe) | OK (octets reçus, plus de timeout) |
| Lecture du mode depuis la télécommande (dry, cool, auto) | OK, suivi par HA en quelques secondes |
| Lecture de la consigne et de la température | OK |
| Commande du ventilateur depuis HA (auto, 5) | OK, effet constaté |
| Commande du volet : horizontal, vertical, both | OK, volet observé |
| Commande de mode et de consigne depuis HA (fan_only, off, cool) | OK |

## Notes
- La télécommande infrarouge n'affiche jamais ce que HA change : seules les lectures de l'unité et un effet physique (volet, bruit, compresseur) valident une commande.
- Après une coupure d'alimentation, l'unité revient à ses réglages par défaut (auto, consigne 23 °C, ventilateur auto).
- Le composant joshbenner/esphome-daikin-s21 ne se charge plus avec ESPHome 2026.11 (`climate.CLIMATE_SCHEMA` retiré) : utiliser le fork asund.
- La DEL RGB de la carte n'est pas pilotée par le firmware actuel.
- Pas encore mesuré : tension du Mini360 en charge prolongée, température du montage, comportement sur plusieurs jours.
