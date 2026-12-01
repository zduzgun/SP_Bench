# Laboratory & Source-Institution Provenance

All **6,977** SP_Bench series (`6,972` native ChEMBL 37 assays, `3,951` documents, **73,606** unique ligands) have **100% source-backed institutional or measurement-group provenance** spanning **775** distinct institutions, research teams, providers, and screening programs (`0` unassigned series). Excluded source groups (`510` series total: Kuster Lab `184`, Ambit Biosciences `287`, Danielson/Talibov Uppsala `19`, Klebe Marburg `16`, and Ciulli Dundee/Cambridge `4`) are documented in [source-policy.json](../source-policy.json) and [active-scope-excluded-series.txt](../active-scope-excluded-series.txt).

Because bioactivity literature distinguishes between an explicitly documented testing facility/CRO and the primary study authors' home institution (which may run assays in-house or contract external screening), SP_Bench preserves a strict two-tier provenance classification alongside the verbatim raw affiliation string (`raw_affiliation`) and country code (`institution_country`).

## Tiered Attribution Summary

| Tier | Evidence Class | Series | Distinct Ligands |
| --- | --- | ---: | ---: |
| **Direct measurement** (`116` series · `694` ligands) | Named provider in assay description (`PDSP`, `KINOMEscan`, `Cerep`) | 57 | 215 |
| | Named consortium dataset (`IMI K4DD`, `QBI / UCSF SARS-CoV-2`) | 29 | 210 |
| | Named screening program in source (`NIMH PDSP`) | 23 | 134 |
| | Exact match to independently reviewed series | 7 | 135 |
| **Source institution / patent** (`6,861` series · `73,029` ligands) | Corresponding/senior author institution (`OpenAlex`) | 6,149 | 57,171 |
| | Author affiliation parsed from `PubMed / MEDLINE` | 384 | 4,951 |
| | Original patent assignee (`Google Patents`) | 306 | 11,393 |
| | Primary publisher bibliographic record (`1976–2006`) | 17 | 108 |
| | Current patent assignee (where original was `Individual`) | 5 | 74 |
| **Total** | **All attributed (0 unassigned)** | **6,977** | **73,606** |

## Largest Contributing Institutions & Measurement Groups

| Institution / Group | Series | Primary Attribution Tier |
| --- | ---: | --- |
| University of Florence | 673 | Source institution (academic) |
| Merck Sharp & Dohme | 231 | Source institution / patent assignee |
| Bristol Myers Squibb | 176 | Source institution / patent assignee |
| Pfizer | 172 | Source institution / patent assignee |
| Friedrich-Alexander-Universität Erlangen-Nürnberg | 164 | Source institution (academic) |
| National Institutes of Health | 156 | Source institution (government) |
| GlaxoSmithKline | 127 | Source institution / patent assignee |
| Janssen / Johnson & Johnson | 107 | Source institution / patent assignee |
| Genentech | 102 | Source institution / patent assignee |
| Abbott Laboratories | 101 | Source institution / patent assignee |

## Intersection with Experimental 3D Ligand Contacts

- **All attributed series with `≤ 5 Å` crystal contact:** **1,123 series**, `291` targets, `1,502` distinct ligands, `2,690` PDB entries, `1,715` target–ligand pairs across `310` distinct institutions/groups.
- **Direct measurement evidence tier with `≤ 5 Å` crystal contact:** **36 series**, `15` targets, `71` distinct ligands, `120` PDB entries, `73` target–ligand pairs across `5` named groups/platforms (`Bristol Myers Squibb · Princeton`, `Eurofins DiscoverX (KINOMEscan)`, `IMI K4DD Consortium`, `NIMH Psychoactive Drug Screening Program`, `QBI Coronavirus Research Group (UCSF)`).

## Attribution Caveats

- **Direct tier (`direct_measurement_evidence`):** Supported by explicit primary-source naming of the measurement provider, screening program, consortium, or reviewed assay series (e.g., NIMH Psychoactive Drug Screening Program [DOI](https://doi.org/10.6019/CHEMBL5442175), IMI K4DD, Eurofins DiscoverX/Cerep).
- **Source institution / patent tier (`source_institution_evidence`):** Records the corresponding or senior author's institution (or original patent assignee) from OpenAlex, PubMed, Google Patents, or primary publisher records. While most academic and industrial medicinal chemistry studies measure binding in-house or at a consistent core facility within a series, the physical laboratory address of an individual assay is not independently certified from author affiliation alone. Verbatim department/laboratory text is preserved in `raw_affiliation`.

## Files

- [Per-series laboratory & institution evidence (CSV.gz)](assay-laboratory-evidence.csv.gz)
- [Attributed series intersecting experimental 3D crystal contacts (CSV.gz)](assigned-group-and-crystal.csv.gz)
- [Native ChEMBL 37 assay & document metadata (CSV.gz)](native-chembl-assay-documents.csv.gz)
- [Attribution summary (JSON)](summary.json) · [Crystal intersection summary (JSON)](joint-summary.json)
- [Attribution builder script](build_laboratory_evidence.py) · [ChEMBL metadata extraction script](extract_chembl_metadata.py) · [Legacy provenance linker](link_sources.py)
