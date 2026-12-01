# Experimental X-ray Coordinates of Measured Ligands

## Offline 3D SDF Archive

Experimental 3D ligand coordinates were retrieved from the RCSB ModelServer for **1,784** target–ligand pairs (`1,522` distinct measured ligands) with confirmed `≤ 5 Å` contact to a SIFTS-observed residue of the corresponding target. When multiple crystal instances existed for the same `(UniProt accession, InChIKey)` pair, the instance with the greatest number of observed contacting target residues was selected (ties broken lexicographically by PDB ID and ligand chain ID).

Independent RDKit bond-graph reconstruction from the downloaded 3D coordinates reproduced the exact full 27-character standard CCD InChIKey for **1,762 target–ligand pairs** (**1,507 distinct ligands**). Eight instances matched the connectivity block but differed in stereochemistry/protonation suffix, thirteen differed in connectivity block, and one could not be parsed; all 22 non-matching instances are retained in the full archive with per-row audit flags.

- [Identity-verified 3D crystal poses (SDF.gz)](experimental-ligand-instances-identity-verified.sdf.gz)
- [All 1,784 retrieved crystal poses (SDF.gz)](experimental-ligand-instances.sdf.gz)
- [Per-instance identity audit (CSV.gz)](pose-identity-check.csv.gz)
- [Identity audit summary (JSON)](observed-identity-summary.json)

## Entry Discovery & 5 Å Contact Filtering

Across the 770 mammalian UniProt targets in SP_Bench, **30,614** deposited X-ray PDB entries in the frozen PDBe SIFTS archive matched the same UniProt accession, species, and at least one observed residue interval. Nonpolymer chemical components for every entry were queried via the [RCSB Data API](https://data.rcsb.org/) and matched by exact full standard InChIKey (`2` CCD components lacked computable keys). Close analogs, alternate salt forms, fragmented ligands, or differing stereoisomers are intentionally excluded from exact matching.

For all **2,807** candidate PDB entries containing a matching nonpolymer component, residue neighborhoods were verified against SIFTS-observed polymer segments (`label_seq_id` and chain mapping). Requiring at least one observed target residue within `≤ 5 Å` retained:

- **1,522** distinct measured ligands
- **336** UniProt targets
- **1,784** target–ligand pairs
- **2,806** X-ray PDB entries
- **5,180** target-chain–ligand instances
- **1,155** SP_Bench affinity series containing at least one ligand with experimental 3D target contact

## Usage Caveats

Matching UniProt accession and exact ligand InChIKey does **not** guarantee that the crystallized construct, buffer, or biochemical assay conditions are identical to those of the affinity measurement; many crystal structures originate from independent studies. Before using any 3D pose as a docking reference or pocket template, inspect missing heavy atoms, alternate conformations, crystallographic resolution, and binding-site occupancy. Complete 2D chemical graphs for all 73,607 benchmark compounds reside in [data/ligands-2d.sdf.gz](../../data/ligands-2d.sdf.gz).

- [Verified ≤ 5 Å target contacts (CSV.gz)](target-contacts.csv.gz)
- [Same-entry candidate matches (CSV.gz)](entry-matches.csv.gz)
- [Contact summary (JSON)](contact-summary.json) · [Entry scan summary (JSON)](summary.json)
