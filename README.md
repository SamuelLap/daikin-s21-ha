# daikin-s21-ha

Intégration **locale** de thermopompes Daikin (série FTXM-W) dans Home Assistant via le port série **S21**. Aucun nuage, aucune API Daikin. Deux variantes :

- **Wi‑Fi (ESPHome)** : un ESP32-C6 lit et commande l'unité par le port S21. Variante de départ, en test.
- **Zigbee (routeur sans Wi‑Fi)** : même matériel, mais le C6/H2 se comporte comme un thermostat et un routeur Zigbee (Zigbee2MQTT), pour ne pas charger le réseau Wi‑Fi. N'existe pas encore ailleurs : à développer.

> **Statut : variante Wi‑Fi fonctionnelle sur FTXM12WVJU9 (pv 3.40).** Lecture et commandes validées depuis Home Assistant (mode, consigne, ventilateur, volet). Résultats : [docs/test-results.md](docs/test-results.md). Variante Zigbee : pas commencée.

## Pourquoi

L'adaptateur Wi-Fi intégré des FTXM-W récents (firmware 3.1.0, `pv=3.40`) n'expose plus l'API locale `aircon/*` (404 sur tous les points d'accès; seul `/common/basic_info` répond). L'intégration native « Daikin AC » de Home Assistant ne peut donc pas fonctionner. Voir [docs/findings.md](docs/findings.md).

## Idée

```
Thermopompe (carte intérieure, port S21)
   │  UART 2400 bauds 8E2, logique 5 V (convertisseur de niveau)
ESP32-C6
   ├─ Wi-Fi + ESPHome ─────────────── Home Assistant (entité climate)
   └─ Zigbee (à venir) ── Zigbee2MQTT ── MQTT ── Home Assistant
```

## Plan

1. **Banc d'essai Wi‑Fi** : ESP32-C6 + ESPHome ([`esphome/`](esphome/)) pour valider la lecture/commande S21 sur FTXM12WVJU9. Boîtier imprimable : [`cad/`](cad/).
2. **Variante Zigbee, option A** : ESPHome (`daikin_s21` + composant Zigbee).
3. **Variante Zigbee, option B** : firmware natif ESP-IDF ([`zigbee-h2/`](zigbee-h2/)), vrai thermostat Zigbee.
4. **Z2M** : convertisseur externe ([`z2m/`](z2m/)).
5. **HA** : carte thermostat ([`homeassistant/`](homeassistant/)).

## Matériel visé

- Intérieur FTXM12WVJU9 (fabriqué 2024-09, 208/230 V, R32), télécommande ARC466A70
- Connecteur blanc **S21** à 5 broches sur la carte intérieure (non câblé)
- ESP32-C6 (Waveshare C6-Zero), convertisseur de niveau 4 voies, régulateur abaisseur 14,5 V → 5 V (voir [docs/parts-list.md](docs/parts-list.md))

## Sécurité

La carte intérieure est reliée au secteur. **Coupez le disjoncteur** avant d'ouvrir l'unité. Ouvrir l'appareil peut affecter la garantie. Le projet est fourni sans garantie.

## Remerciements et projets apparentés

- [revk/ESP32-Faikout](https://github.com/revk/ESP32-Faikout) (Faikin) et son wiki sur le protocole S21
- [joshbenner/esphome-daikin-s21](https://github.com/joshbenner/esphome-daikin-s21)
- [asund/esphome-daikin-s21](https://github.com/asund/esphome-daikin-s21) (fork maintenu, GPL-3.0, utilisé comme composant externe, aucun code copié)
- [luar123/zigbee_esphome](https://github.com/luar123/zigbee_esphome)
- [Espressif esp-zigbee-sdk](https://github.com/espressif/esp-zigbee-sdk)

Aucun code de ces projets n'est copié ici; vérifier les licences avant toute reprise.

## Licence

MIT pour ce que nous écrivons ici. Voir [LICENSE](LICENSE).
