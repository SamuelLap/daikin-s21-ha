# Boîtier imprimable 3D (rev A — NON TESTÉ)

Boîtier compact pour le montage S21 : Mini360, convertisseur de niveau 4 voies, ESP32-C6-Zero.

- Extérieur : 92 × 48 × 26 mm (base) + couvercle 2 mm. Intérieur : 88 × 44 × 24 mm.
- 3 modules en ligne, plots de 3 mm sous les cartes (soudures dessous) et équerres de retenue aux coins ; le reste du volume sert à ranger les ~4 po (100 mm) de fil entre modules.
- Fente USB‑C sur le côté droit (reprogrammation / secours). Ne jamais brancher l'USB avec le Mini360 alimenté.
- Entrée du câble S21 à gauche, avec 2 fentes dans le plancher pour un collier de serrage (décharge de traction).
- 2 oreilles de fixation (vis Ø4 ou colliers) au milieu des côtés longs.
- Couvercle : languette à friction + 4 vis M2 autotaraudeuses de 8 mm (optionnelles).

## Impression
Base ouverture vers le haut, couvercle à l'envers (languette vers le haut), sans supports. PETG conseillé (proche d'une thermopompe), PLA acceptable. Couches 0,2 mm, 3 murs.

## Dimensions à valider au pied à coulisse
Mini360 23,5 × 17,5 · convertisseur 16 × 14 · C6‑Zero 24 × 18,5 (jeu de 0,3 mm ajouté). Modifier les constantes en tête de `boitier.py` puis relancer : `python3 boitier.py sortie/` (numpy, trimesh, manifold3d).
