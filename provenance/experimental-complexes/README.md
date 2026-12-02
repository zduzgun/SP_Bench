# Experimental X-ray Coordinates of Measured & Crystal-Reference Ligands

## Offline 3D SDF Archive (Series-Level Structural Evidence)

To preserve crystal reference ligands and receptors as structural evidence for every active series (even when a redocking crystal-reference ligand is excluded from the docked affinity pair set), this directory is filtered at the **series level** across all **419** active evaluated series.

Experimental 3D ligand coordinates were retrieved from the RCSB ModelServer for **760** target–ligand pairs (`707` distinct ligands) with confirmed `≤ 5 Å` contact to a SIFTS-observed residue of the corresponding target. When multiple crystal instances existed for the same `(UniProt accession, InChIKey)` pair, the instance with the greatest number of observed contacting target residues was selected (ties broken lexicographically by PDB ID and ligand chain ID).

Independent RDKit bond-graph reconstruction from the downloaded 3D coordinates reproduced the exact full 27-character standard CCD InChIKey for **753 target–ligand pairs** (**701 distinct ligands**). Six instances differed in connectivity block and one could not be parsed; all 7 non-matching instances are retained in the full archive with per-row audit flags.

- [Identity-verified 3D crystal poses (SDF.gz)](experimental-ligand-instances-identity-verified.sdf.gz)
- [All 760 retrieved crystal poses (SDF.gz)](experimental-ligand-instances.sdf.gz)
- [Per-instance identity audit (CSV.gz)](pose-identity-check.csv.gz)
- [Identity audit summary (JSON)](observed-identity-summary.json)

## Entry Discovery & 5 Å Contact Filtering

Across the **158** active mammalian UniProt targets in SP_Bench (`v1.5`), **30,614** deposited X-ray PDB entries in the frozen PDBe SIFTS archive were scanned. For all **1,254** candidate PDB entries matching the active 419 series, residue neighborhoods were verified against SIFTS-observed polymer segments (`label_seq_id` and chain mapping). Requiring at least one observed target residue within `≤ 5 Å` retained:

- **707** distinct crystal-reference / measured ligands
- **158** UniProt targets
- **760** target–ligand pairs
- **1,253** X-ray PDB entries (covering **338/338** per-series crystal-gated docking PDBs)
- **2,130** target-chain–ligand instances
- **419 / 419** active SP_Bench affinity series (`100%` structural contact coverage)

## Usage Caveats

Matching UniProt accession and exact ligand InChIKey does **not** guarantee that the crystallized construct, buffer, or biochemical assay conditions are identical to those of the affinity measurement. Before using any 3D pose as a docking reference or pocket template, inspect missing heavy atoms, alternate conformations, crystallographic resolution, and binding-site occupancy. Complete 2D chemical graphs for all **5,959** active affinity-evaluated compounds reside in [data/ligands-2d.sdf.gz](../../data/ligands-2d.sdf.gz).

- [Verified ≤ 5 Å target contacts (CSV.gz)](target-contacts.csv.gz)
- [Same-entry candidate matches (CSV.gz)](entry-matches.csv.gz)
- [Contact summary (JSON)](contact-summary.json) · [Entry scan summary (JSON)](summary.json)
