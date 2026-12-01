# Laboratory & Source-Institution Provenance

All **7,487** SP_Bench series (`7,482` native ChEMBL 37 assays, `3,972` documents, **74,094** unique ligands) have **100% source-backed institutional or measurement-group provenance** spanning **779** distinct institutions, research teams, providers, and screening programs (`0` unassigned series).

Because bioactivity literature distinguishes between an explicitly documented testing facility/CRO and the primary study authors' home institution (which may run assays in-house or contract external screening), SP_Bench preserves a strict two-tier provenance classification alongside the verbatim raw affiliation string (`raw_affiliation`) and country code (`institution_country`).

## Tiered Attribution Summary

| Tier | Evidence Class | Series | Distinct Ligands |
| --- | --- | ---: | ---: |
| **Direct measurement** (`587` series · `930` ligands) | Named provider in primary study (`Ambit Biosciences`) | 285 | 39 |
| | Named team & assay method (`Kuster Lab`, Kinobeads) | 184 | 221 |
| | Named provider in assay description (`PDSP`, `KINOMEscan`, `Cerep`) | 57 | 215 |
| | Named consortium dataset (`IMI K4DD`, `QBI / UCSF SARS-CoV-2`) | 29 | 210 |
| | Named screening program in source (`NIMH PDSP`) | 23 | 134 |
| | Exact match to independently reviewed series | 9 | 158 |
| **Source institution / patent** (`6,900` series · `73,352` ligands) | Corresponding/senior author institution (`OpenAlex`) | 6,186 | 57,436 |
| | Author affiliation parsed from `PubMed / MEDLINE` | 386 | 5,012 |
| | Original patent assignee (`Google Patents`) | 306 | 11,393 |
| | Primary publisher bibliographic record (`1976–2006`) | 17 | 108 |
| | Current patent assignee (where original was `Individual`) | 5 | 74 |
| **Total** | **All attributed (0 unassigned)** | **7,487** | **74,094** |

## Largest Contributing Institutions & Measurement Groups

| Institution / Group | Series | Primary Attribution Tier |
| --- | ---: | --- |
| University of Florence | 673 | Source institution (academic) |
| Ambit Biosciences | 287 | Direct measurement provider |
| Merck Sharp & Dohme | 231 | Source institution / patent assignee |
| Kuster Lab | 184 | Direct measurement team (Kinobeads) |
| Bristol Myers Squibb | 176 | Source institution / patent assignee |
| Pfizer | 172 | Source institution / patent assignee |
| Friedrich-Alexander-Universität Erlangen-Nürnberg | 164 | Source institution (academic) |
| National Institutes of Health | 156 | Source institution (government) |
| GlaxoSmithKline | 127 | Source institution / patent assignee |
| Janssen / Johnson & Johnson | 107 | Source institution / patent assignee |
| Genentech | 102 | Source institution / patent assignee |
| Abbott Laboratories | 101 | Source institution / patent assignee |

## Intersection with Experimental 3D Ligand Contacts

- **All attributed series with `≤ 5 Å` crystal contact:** **1,321 series**, `362` targets, `1,620` distinct ligands, `3,036` PDB entries, `1,956` target–ligand pairs across `314` distinct institutions/groups.
- **Direct measurement evidence tier with `≤ 5 Å` crystal contact:** **214 series**, `113` targets, `189` distinct ligands, `479` PDB entries, `302` target–ligand pairs across `9` named groups/platforms (`Ambit Biosciences`, `Bristol Myers Squibb · Princeton`, `Ciulli group · Dundee / Cambridge`, `Eurofins DiscoverX (KINOMEscan)`, `IMI K4DD Consortium`, `Kuster Lab`, `NIMH Psychoactive Drug Screening Program`, `Philipps-Universität Marburg · Klebe group`, `QBI Coronavirus Research Group (UCSF)`).

## Attribution Caveats

- **Direct tier (`direct_measurement_evidence`):** Supported by explicit primary-source naming of the measurement provider, screening program, consortium, or reviewed assay series. Note that Kuster Lab entries represent cell-lysate Kinobeads competition apparent `Kd` values ([DOI](https://doi.org/10.1126/science.aan4368)); Ambit entries represent competitive kinase binding panels ([Karaman et al.](https://doi.org/10.1038/nbt1358), [Fabian et al.](https://doi.org/10.1038/nbt1068)); PDSP entries reflect the NIMH Psychoactive Drug Screening Program ([DOI](https://doi.org/10.6019/CHEMBL5442175)).
- **Source institution / patent tier (`source_institution_evidence`):** Records the corresponding or senior author's institution (or original patent assignee) from OpenAlex, PubMed, Google Patents, or primary publisher records. While most academic and industrial medicinal chemistry studies measure binding in-house or at a consistent core facility within a series, the physical laboratory address of an individual assay is not independently certified from author affiliation alone. Verbatim department/laboratory text is preserved in `raw_affiliation`.

## Files

- [Per-series laboratory & institution evidence (CSV.gz)](assay-laboratory-evidence.csv.gz)
- [Attributed series intersecting experimental 3D crystal contacts (CSV.gz)](assigned-group-and-crystal.csv.gz)
- [Native ChEMBL 37 assay & document metadata (CSV.gz)](native-chembl-assay-documents.csv.gz)
- [Attribution summary (JSON)](summary.json) · [Crystal intersection summary (JSON)](joint-summary.json)
- [Attribution builder script](build_laboratory_evidence.py) · [ChEMBL metadata extraction script](extract_chembl_metadata.py) · [Legacy provenance linker](link_sources.py)
