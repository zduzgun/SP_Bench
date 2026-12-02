# Target Protein X-ray Coordinates

All **157** deposited experimental X-ray crystal structures selected as target-level structural witnesses for the **158** active mammalian UniProt chains ([target-witnesses.csv](target-witnesses.csv)) are stored under `mmcif/` as gzip-compressed PDBx/mmCIF files. Multiple UniProt accessions can map to different polymer chains within the same PDB entry.

SHA-256 digests of both the compressed and decompressed contents of every file have been independently verified ([coordinate-sha256.csv](coordinate-sha256.csv)). Every entry records `X-RAY DIFFRACTION` as its experimental method, matches its expected PDB identifier, and contains polymer coordinates for the listed author chain in Model 1.

`target-witnesses.csv` also records the nonpolymer CCD identifiers deposited in the asymmetric unit (which may include buffers, ions, or cofactors). Within these 157 witness entries alone, **21 distinct benchmark/crystal ligands** have confirmed contacts within `5 Å` of SIFTS-mapped residues on the witness chain. Expanding across all SIFTS-mapped X-ray entries for the 158 active targets (preserving crystal reference ligands and all `338` series docking PDBs at the series level) yields **707 distinct ligands** across **1,253 PDB entries** and all **419 active series** ([experimental-complexes/README.md](../provenance/experimental-complexes/README.md)).

## Docking Caveats

Before using any witness mmCIF file as a docking receptor for a given affinity series, verify the measured protein construct, binding pocket, isoform/mutations, cofactors, crystallographic symmetry mates, and resolution (`56` active series are linked to target-level witnesses with resolution `> 3.0 Å`; median witness resolution `2.05 Å`). The per-series crystal-gated docking PDB reference used in the three-engine evaluation (`338` distinct PDB entries across `419` series) is recorded in [provenance/active-scope-pairs.csv.gz](../provenance/active-scope-pairs.csv.gz) and [provenance/experimental-complexes/target-contacts.csv.gz](../provenance/experimental-complexes/target-contacts.csv.gz).

Sources: [wwPDB](https://www.wwpdb.org/) · [RCSB PDB](https://www.rcsb.org/) · [PDBe SIFTS](https://www.ebi.ac.uk/pdbe/docs/sifts/quick.html)
