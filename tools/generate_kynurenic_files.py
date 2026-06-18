#!/usr/bin/env python3
# generate_kynurenic_files.py
# Generates MOL, SDF, SVG and PNG for kynurenic acid from SMILES using RDKit.

import os
from rdkit import Chem
from rdkit.Chem import AllChem, Draw
from rdkit.Chem.Draw import rdMolDraw2D

SMILES = "O=C(O)c1cc2ccccc2n1=O"
OUTDIR = "kynurenic_outputs"
os.makedirs(OUTDIR, exist_ok=True)

mol = Chem.MolFromSmiles(SMILES)
if mol is None:
    raise SystemExit("Invalid SMILES.")
# compute 2D coords
molH = Chem.AddHs(mol)
AllChem.Compute2DCoords(molH)
mol = Chem.RemoveHs(molH)

# write molfile
molfile_path = os.path.join(OUTDIR, "kynurenic_acid.mol")
Chem.MolToMolFile(mol, molfile_path)

# write sdf
sdf_path = os.path.join(OUTDIR, "kynurenic_acid.sdf")
w = Chem.SDWriter(sdf_path)
mol.SetProp("_Name", "Kynurenic acid")
w.write(mol)
w.close()

# write SVG (vector)
svg_path = os.path.join(OUTDIR, "kynurenic_acid.svg")
drawer = rdMolDraw2D.MolDraw2DSVG(400, 300)
opts = drawer.drawOptions()
opts.addAtomIndices = False
rdMolDraw2D.PrepareAndDrawMolecule(drawer, mol)
drawer.FinishDrawing()
svg = drawer.GetDrawingText()
with open(svg_path, "w", encoding="utf-8") as fh:
    fh.write(svg)

# write PNG (raster) using RDKit's Draw.MolToImage
png_path = os.path.join(OUTDIR, "kynurenic_acid.png")
img = Draw.MolToImage(mol, size=(800,600))
img.save(png_path)

# optional high-res PNG (scale)
hi_png_path = os.path.join(OUTDIR, "kynurenic_acid_2x.png")
img2 = Draw.MolToImage(mol, size=(1600,1200))
img2.save(hi_png_path)

print("Generated files in:", OUTDIR)
print(" -", molfile_path)
print(" -", sdf_path)
print(" -", svg_path)
print(" -", png_path)
print(" -", hi_png_path)
