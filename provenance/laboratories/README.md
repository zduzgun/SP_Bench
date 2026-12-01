# Measurement-Group Provenance

All **7,487** SP_Bench series are linked directly to their native ChEMBL 37 assay (`7,482` assays) and source document (`3,972` documents) identifiers. In bioactivity databases, the measuring laboratory, data depositor, first-author affiliation, and crystallographic facility are distinct concepts. Accordingly, SP_Bench assigns a named provider, research team, or screening program only where explicit primary-source evidence supports it; physical facility addresses for individual experiments require separate verification against the original publication.

| Attribution Class | Series | Distinct Ligands |
| --- | ---: | ---: |
| Named provider in primary study (`Ambit Biosciences`) | 285 | 39 |
| Named research team & method (`Kuster Lab`, Kinobeads) | 184 | 221 |
| Named screening program in source (`NIMH PDSP`) | 23 | 134 |
| Exact ligand & label match to independently reviewed series | 9 | 158 |
| Source document & assay preserved; measuring group unassigned | 6,986 | 73,709 |

The union of the first four attributed classes covers **501 series** and **525 distinct ligands** (a single ligand may appear in multiple series). Notes on attributed sources:

- **Kuster Lab (`10.1126/science.aan4368`):** Cell-lysate Kinobeads competition mass spectrometry yielding apparent `Kd` values ([DOI](https://doi.org/10.1126/science.aan4368)).
- **Ambit Biosciences (`10.1038/nbt1358`, `10.1038/nbt1068`):** Competitive kinase binding panels ([Karaman et al.](https://doi.org/10.1038/nbt1358) · [Fabian et al.](https://doi.org/10.1038/nbt1068)).
- **NIMH Psychoactive Drug Screening Program (`10.6019/CHEMBL5442175`):** PDSP secondary binding collection ([DOI](https://doi.org/10.6019/CHEMBL5442175)).

## Intersection with Experimental 3D Ligand Contacts

Intersecting the 501 attributed series with the 3D crystal contact scan (`≤ 5 Å` to a SIFTS-observed target residue) yields **181 series**, **105 targets**, **132 distinct ligands**, **243 target–ligand pairs**, and **384 PDB entries** ([assigned-group-and-crystal.csv.gz](assigned-group-and-crystal.csv.gz) · [joint-summary.json](joint-summary.json)). Having one crystallized ligand in a series does not imply crystal structures exist for every ligand in that series.

## Files

- [Per-series measurement-group evidence (CSV.gz)](assay-laboratory-evidence.csv.gz)
- [Native ChEMBL 37 assay & document metadata (CSV.gz)](native-chembl-assay-documents.csv.gz)
- [Attribution summary (JSON)](summary.json)
- [ChEMBL metadata extraction script](extract_chembl_metadata.py) · [Provenance linking script](link_sources.py)
