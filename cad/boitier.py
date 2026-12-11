"""Boîtier compact pour le montage S21 (Mini360 + convertisseur de niveau + ESP32-C6-Zero).
Rev B : sans oreilles, 10 mm de moins en L/l/H, fentes d'aération. Génère boitier_base.stl et boitier_couvercle.stl. Dimensions en mm. NON TESTÉ : vérifier au pied à coulisse.
Usage : python3 boitier.py <dossier_sortie>
Dépend de : numpy, trimesh, manifold3d
"""
import sys, os
import numpy as np
import trimesh
from trimesh.creation import box, cylinder

# ---------- Dimensions des modules (nominales, À VÉRIFIER) ----------
MINI360 = (23.5, 17.5)      # x, y  (module typique 22,9 x 16,9)
SHIFTER = (16.0, 14.0)      # convertisseur 4 voies BSS138 (typique 15 x 13)
C6      = (24.0, 18.5)      # Waveshare ESP32-C6-Zero (23,5 x 18)
JEU = 0.3                   # jeu d'impression autour de chaque module

# ---------- Boîtier ----------
WALL, FLOOR, LID = 2.0, 2.0, 2.0
IN_X, IN_Y, IN_Z = 78.0, 34.0, 14.0   # volume intérieur (rev B : 10 mm de moins partout)
STANDOFF = 3.0              # hauteur de la carte au-dessus du plancher (soudures dessous)
GAP = 3.5                   # espace entre modules
X0 = 5.0                    # marge gauche (côté câble S21)
POST_D, POST_HOLE = 6.0, 1.7          # colonnes de vis M2 autotaraudeuses
LID_HOLE = 2.4
VENT_W, VENT_N, VENT_PITCH, VENT_X0 = 2.0, 9, 6.0, 13.0   # fentes d'aération
VENT_Z0, VENT_Z1 = 3.0, 10.0                              # hauteur des fentes dans les murs
LIP, LIP_T, LIP_CL = 3.0, 1.6, 0.25   # languette du couvercle

def B(x0, x1, y0, y1, z0, z1):
    return box(extents=(x1-x0, y1-y0, z1-z0),
               transform=trimesh.transformations.translation_matrix(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)))

def Cz(x, y, z0, z1, d, sections=48):
    c = cylinder(radius=d/2, height=z1-z0, sections=sections)
    c.apply_translation((x, y, (z0+z1)/2))
    return c

def union(ms):
    r = ms[0]
    for m in ms[1:]:
        r = trimesh.boolean.union([r, m], engine="manifold")
    return r

def diff(a, bs):
    for b in bs:
        a = trimesh.boolean.difference([a, b], engine="manifold")
    return a

def bracket_set(px0, py0, pw, pd):
    """4 coins : plot de support (STANDOFF) + équerre de retenue."""
    parts = []
    t, arm, pad = 1.2, 6.0, 3.0
    h = STANDOFF + 1.6 + 2.5
    for sx in (0, 1):
        for sy in (0, 1):
            cx = px0 if sx == 0 else px0 + pw
            cy = py0 if sy == 0 else py0 + pd
            dx = 1 if sx == 0 else -1
            dy = 1 if sy == 0 else -1
            def rx(a, b):  # intervalle ordonné
                return (min(a, b), max(a, b))
            xs = rx(cx, cx + dx*pad); ys = rx(cy, cy + dy*pad)
            parts.append(B(xs[0], xs[1], ys[0], ys[1], 0, STANDOFF))
            xs = rx(cx - dx*t, cx + dx*arm); ys = rx(cy - dy*t, cy)
            parts.append(B(xs[0], xs[1], ys[0], ys[1], 0, h))
            xs = rx(cx - dx*t, cx); ys = rx(cy - dy*t, cy + dy*arm)
            parts.append(B(xs[0], xs[1], ys[0], ys[1], 0, h))
    return parts

def build():
    ox0, ox1 = -WALL, IN_X + WALL
    oy0, oy1 = -WALL, IN_Y + WALL
    oz0, oz1 = -FLOOR, IN_Z
    shell = B(ox0, ox1, oy0, oy1, oz0, oz1)
    cavity = B(0, IN_X, 0, IN_Y, 0, IN_Z + 1)

    body = shell
    cuts = [cavity]

    # positions des modules (centrés en Y)
    cy = IN_Y/2
    x = X0
    mods = []
    for dims in (MINI360, SHIFTER, C6):
        pw, pd = dims[0] + 2*JEU, dims[1] + 2*JEU
        mods.append((x, cy - pd/2, pw, pd))
        x += pw + GAP
    # le C6 est collé à droite (USB à travers le mur X max)
    cx0, cy0, cw, cd = mods[2]
    shift = IN_X - 1.0 - (cx0 + cw)
    mods[2] = (cx0 + shift, cy0, cw, cd)
    ends = [m[0] + m[2] for m in mods]
    assert mods[1][0] >= mods[0][0] + mods[0][2] + 3, "modules trop serrés"
    assert mods[2][0] >= mods[1][0] + mods[1][2] + 3, "modules trop serrés"

    adds = []
    for m in mods:
        adds += bracket_set(*m)
    # colonnes de vis aux 4 coins
    for px in (POST_D/2, IN_X - POST_D/2):
        for py in (POST_D/2, IN_Y - POST_D/2):
            adds.append(Cz(px, py, 0, IN_Z, POST_D))
            cuts.append(Cz(px, py, IN_Z - 9, IN_Z + 1, POST_HOLE))
    body = union([body] + adds) if False else body
    body = diff(body, cuts)          # d'abord les creux
    body = union([body] + adds)      # puis les supports et colonnes
    cuts2 = []
    for px in (POST_D/2, IN_X - POST_D/2):
        for py in (POST_D/2, IN_Y - POST_D/2):
            cuts2.append(Cz(px, py, IN_Z - 9, IN_Z + 1, POST_HOLE))

    # fente USB-C (mur X max), centrée sur le C6
    c6cy = mods[2][1] + mods[2][3]/2
    zc = STANDOFF + 1.6 + 1.6
    cuts2.append(B(IN_X - 0.5, IN_X + WALL + 1, c6cy - 6, c6cy + 6, zc - 3.75, zc + 3.75))
    # entrée câble S21 (mur X min)
    cuts2.append(B(-WALL - 1, 0.5, cy - 6, cy + 6, 1.0, 7.5))
    # fentes d'attache (collier) dans le plancher, près de l'entrée
    for yy in (cy - 6, cy + 6):
        cuts2.append(B(0.4, 3.4, yy - 2.0, yy + 2.0, oz0 - 1, 0.5))
    # fentes d'aération verticales dans les deux murs longs (sans support : 2 mm de large)
    for i in range(VENT_N):
        xx = VENT_X0 + VENT_PITCH * i
        for (ya, yb) in ((oy0 - 1, 0.5), (IN_Y - 0.5, oy1 + 1)):
            cuts2.append(B(xx - VENT_W/2, xx + VENT_W/2, ya, yb, VENT_Z0, VENT_Z1))
    body = diff(body, cuts2)

    # ---------- couvercle (imprimé à l'envers : plaque posée sur le lit) ----------
    plate = B(ox0, ox1, oy0, oy1, 0, LID)
    lx0, lx1 = LIP_CL, IN_X - LIP_CL
    ly0, ly1 = LIP_CL, IN_Y - LIP_CL
    ring = diff(B(lx0, lx1, ly0, ly1, LID, LID + LIP),
                [B(lx0 + LIP_T, lx1 - LIP_T, ly0 + LIP_T, ly1 - LIP_T, LID - 1, LID + LIP + 1)])
    # encoches aux coins pour les colonnes de vis
    notch = []
    for px in (0, IN_X):
        for py in (0, IN_Y):
            notch.append(B(px - 7 if px else px - 1, px + 1 if px else px + 7, py - 7 if py else py - 1, py + 1 if py else py + 7, LID - 1, LID + LIP + 1))
    ring = diff(ring, notch)
    lid = union([plate, ring])
    lcuts = []
    for px in (POST_D/2, IN_X - POST_D/2):
        for py in (POST_D/2, IN_Y - POST_D/2):
            lcuts.append(Cz(px, py, -1, LID + 1, LID_HOLE))
            cone = trimesh.creation.cone(radius=2.2, height=1.4, sections=32)  # fraisure
            cone.apply_transform(trimesh.transformations.rotation_matrix(np.pi, (1, 0, 0)))
            cone.apply_translation((px, py, LID + 0.0))
            lcuts.append(cone)
    for i in range(VENT_N):
        xx = VENT_X0 + 1 + VENT_PITCH * i
        lcuts.append(B(xx - VENT_W/2, xx + VENT_W/2, IN_Y/2 - 7, IN_Y/2 + 7, -1, LID + 1))
    lid = diff(lid, lcuts)
    return body, lid, mods

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    body, lid, mods = build()
    for name, m in (("boitier_base", body), ("boitier_couvercle", lid)):
        m.export(os.path.join(out, name + ".stl"))
        print(name, "étanche:", m.is_watertight, "volume cm3: %.1f" % (m.volume/1000), "bbox:", np.round(m.bounds[1]-m.bounds[0], 1))
    for n, m in zip(("Mini360", "Convertisseur", "ESP32-C6"), mods):
        print(f"{n}: x={m[0]:.1f}..{m[0]+m[2]:.1f} y={m[1]:.1f}..{m[1]+m[3]:.1f}")
