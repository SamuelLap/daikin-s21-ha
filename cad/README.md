# Boîtier imprimable 3D (rev B — NON TESTÉ)

Boîtier compact pour le montage S21 : Mini360, convertisseur de niveau 4 voies, ESP32-C6-Zero.

- Extérieur : **82 × 38 × 16 mm** (base) + couvercle de 2 mm (18 mm assemblé). Intérieur : 78 × 34 × 14 mm.
- Pas d'oreilles de fixation : à coller (ruban double face, bande velcro) ou à retenir avec un collier autour du boîtier.
- Trois modules en ligne, sur des plots de 3 mm (soudures dessous), retenus par des équerres aux coins. Fils entre modules : couper à environ 2 à 3 po (50 à 75 mm) pour qu'ils tiennent ; seul le câble du S21 reste long.
- Fentes d'aération verticales (2 mm) : 9 sur chaque mur long, et 9 fentes dans le couvercle.
- Fente USB‑C sur le côté du C6 (reprogrammation de secours). Ne jamais brancher l'USB avec le Mini360 alimenté.
- Entrée du câble S21 à gauche, avec 2 fentes dans le plancher pour un collier de serrage (décharge de traction).
- Couvercle : languette à friction + 4 vis M2 autotaraudeuses de 8 mm (optionnelles).

## Impression sans support
Base ouverture vers le haut, couvercle à l'envers (languette vers le haut). Les seuls ponts sont des ouvertures de 2 mm (fentes) et de 12 mm (entrée du câble et USB) ; aucun autre surplomb au-delà de 45°. PETG conseillé (proche d'une thermopompe), PLA acceptable. Couches 0,2 mm, 3 murs.

## Dimensions à valider au pied à coulisse
Mini360 23,5 × 17,5 · convertisseur 16 × 14 · C6‑Zero 24 × 18,5 (jeu de 0,3 mm ajouté). Les modules sont espacés de seulement 3 à 4 mm : si un module est plus gros, il faudra agrandir le boîtier. Modifier les constantes en tête de `boitier.py` puis relancer : `python3 boitier.py sortie/` (numpy, trimesh, manifold3d).
