# Laboratory & Source-Institution Provenance

All **419** active SP_Bench evaluated series (`419` native ChEMBL 37 assays, `351` documents, **5,959** unique ligands, **6,796** ligand–series pairs) have **100% source-backed institutional or measurement-group provenance** spanning **148** distinct institutions, research teams, providers, and screening programs (`0` unassigned series). The verified **BMS–Tampere** measurement panel (`81/81` pairs across `3` series) is retained in full; excluded groups (including Kuster Lab `184`, Ambit Biosciences `287`, Matulis/Linkuvienė Vilnius `72`, Danielson/Talibov Uppsala `19`, Klebe Marburg `16`, and Ciulli Dundee/Cambridge `4`) and the remaining non-evaluated ChEMBL 37 series (`7,068` total retired from the `7,487`-series base) are documented in [source-policy.json](../source-policy.json), [active-scope-source.json](../active-scope-source.json), and [active-scope-excluded-series.txt](../active-scope-excluded-series.txt).

Because bioactivity literature distinguishes between an explicitly documented testing facility/CRO and the primary study authors' home institution (which may run assays in-house or contract external screening), SP_Bench preserves a strict two-tier provenance classification alongside the verbatim raw affiliation string (`raw_affiliation`) and country code (`institution_country`).

## Tiered Attribution Summary

| Tier | Evidence Class | Series | Distinct Ligands |
| --- | --- | ---: | ---: |
| **Direct measurement** (`14` series · `193` ligands) | Named consortium dataset (`IMI K4DD`) | 11 | 113 |
| | Named provider in assay description (`Eurofins DiscoverX KINOMEscan`) | 2 | 13 |
| | Exact match to independently reviewed series (`Bristol Myers Squibb · Princeton`) | 1 | 67 |
| **Source institution / patent** (`405` series · `5,771` ligands) | Corresponding/senior author institution (`OpenAlex`) | 376 | 5,102 |
| | Author affiliation parsed from `PubMed / MEDLINE` | 18 | 306 |
| | Original patent assignee (`Google Patents`, `11/11` patents) | 11 | 382 |
| **Total** | **All attributed (0 unassigned)** | **419** | **5,959** |

## Largest Contributing Institutions & Measurement Groups

| Institution / Group | Series | Primary Attribution Tier |
| --- | ---: | --- |
| University of Florence | 40 | Source institution (academic) |
| Genentech | 22 | Source institution / patent assignee |
| Bristol Myers Squibb | 21 | Source institution / patent assignee |
| GlaxoSmithKline | 14 | Source institution / patent assignee |
| AbbVie | 13 | Source institution / patent assignee |
| Merck Sharp & Dohme | 12 | Source institution / patent assignee |
| Vanderbilt University | 12 | Source institution (academic) |
| IMI K4DD Consortium | 11 | Direct measurement evidence |
| Pfizer | 10 | Source institution / patent assignee |
| Amgen | 9 | Source institution / patent assignee |

## Intersection with Experimental 3D Ligand Contacts

- **All attributed active series with `≤ 5 Å` crystal contact:** **419 / 419 series**, `158` targets, `707` distinct crystal-reference/measured ligands, `1,253` PDB entries, `760` target–ligand pairs across `148` distinct institutions/groups.
- **Direct measurement evidence tier with `≤ 5 Å` crystal contact:** **14 / 14 series**, `6` targets, `41` distinct ligands, `56` PDB entries, `41` target–ligand pairs across `3` named groups/platforms (`Bristol Myers Squibb · Princeton`, `Eurofins DiscoverX (KINOMEscan)`, `IMI K4DD Consortium`).

## Attribution Caveats

- **Direct tier (`direct_measurement_evidence`):** Supported by explicit primary-source naming of the measurement provider, team, screening program, consortium, or reviewed assay series (e.g., BMS Princeton, IMI K4DD, Eurofins DiscoverX).
- **Source institution / patent tier (`source_institution_evidence`):** Records the corresponding or senior author's institution (or original patent assignee) from OpenAlex, PubMed, or Google Patents. Author affiliation alone does not independently certify whether an assay was executed in-house or at a contracted CRO; verbatim department/laboratory text is preserved in `raw_affiliation`.

## Files

- [Per-series laboratory & institution evidence (CSV.gz)](assay-laboratory-evidence.csv.gz)
- [Attributed series intersecting experimental 3D crystal contacts (CSV.gz)](assigned-group-and-crystal.csv.gz)
- [Native ChEMBL 37 assay & document metadata (CSV.gz)](native-chembl-assay-documents.csv.gz)
- [Attribution summary (JSON)](summary.json) · [Crystal intersection summary (JSON)](joint-summary.json)
- [Attribution builder script](build_laboratory_evidence.py) · [ChEMBL metadata extraction script](extract_chembl_metadata.py) · [Legacy provenance linker](link_sources.py)
