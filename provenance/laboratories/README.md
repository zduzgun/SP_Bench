# Laboratory & Source-Institution Provenance

All **7,089** SP_Bench series (`7,084` native ChEMBL 37 assays, `3,942` documents, **73,607** unique ligands) have **100% source-backed institutional or measurement-group provenance** spanning **774** distinct institutions, research teams, providers, and screening programs (`0` unassigned series). Excluded source groups (`398` series total: Ambit Biosciences `287`, Matulis/Linkuvienė Vilnius `72`, Danielson/Talibov Uppsala `19`, Klebe Marburg `16`, and Ciulli Dundee/Cambridge `4`) are documented in [source-policy.json](../source-policy.json) and [active-scope-excluded-series.txt](../active-scope-excluded-series.txt).

Because bioactivity literature distinguishes between an explicitly documented testing facility/CRO and the primary study authors' home institution (which may run assays in-house or contract external screening), SP_Bench preserves a strict two-tier provenance classification alongside the verbatim raw affiliation string (`raw_affiliation`) and country code (`institution_country`).

## Tiered Attribution Summary

| Tier | Evidence Class | Series | Distinct Ligands |
| --- | --- | ---: | ---: |
| **Direct measurement** (`300` series · `896` ligands) | Named team & experimental method (`Kuster Lab` Kinobeads) | 184 | 221 |
| | Named provider in assay description (`PDSP`, `KINOMEscan`, `Cerep`) | 57 | 215 |
| | Named consortium dataset (`IMI K4DD`, `QBI / UCSF SARS-CoV-2`) | 29 | 210 |
| | Named screening program in source (`NIMH PDSP`) | 23 | 134 |
| | Exact match to independently reviewed series | 7 | 135 |
| **Source institution / patent** (`6,789` series · `72,886` ligands) | Corresponding/senior author institution (`OpenAlex`) | 6,079 | 57,035 |
| | Author affiliation parsed from `PubMed / MEDLINE` | 382 | 4,944 |
| | Original patent assignee (`Google Patents`) | 306 | 11,393 |
| | Primary publisher bibliographic record (`1976–2006`) | 17 | 108 |
| | Current patent assignee (where original was `Individual`) | 5 | 74 |
| **Total** | **All attributed (0 unassigned)** | **7,089** | **73,607** |

## Largest Contributing Institutions & Measurement Groups

| Institution / Group | Series | Primary Attribution Tier |
| --- | ---: | --- |
| University of Florence | 673 | Source institution (academic) |
| Merck Sharp & Dohme | 231 | Source institution / patent assignee |
| Kuster Lab | 184 | Direct measurement evidence (Kinobeads) |
| Bristol Myers Squibb | 176 | Source institution / patent assignee |
| Pfizer | 172 | Source institution / patent assignee |
| Friedrich-Alexander-Universität Erlangen-Nürnberg | 164 | Source institution (academic) |
| National Institutes of Health | 156 | Source institution (government) |
| GlaxoSmithKline | 127 | Source institution / patent assignee |
| Janssen / Johnson & Johnson | 107 | Source institution / patent assignee |
| Genentech | 102 | Source institution / patent assignee |

## Intersection with Experimental 3D Ligand Contacts

- **All attributed series with `≤ 5 Å` crystal contact:** **1,155 series**, `336` targets, `1,522` distinct ligands, `2,806` PDB entries, `1,784` target–ligand pairs across `310` distinct institutions/groups.
- **Direct measurement evidence tier with `≤ 5 Å` crystal contact:** **105 series**, `81` targets, `164` distinct ligands, `343` PDB entries, `220` target–ligand pairs across `6` named groups/platforms (`Bristol Myers Squibb · Princeton`, `Eurofins DiscoverX (KINOMEscan)`, `IMI K4DD Consortium`, `Kuster Lab`, `NIMH Psychoactive Drug Screening Program`, `QBI Coronavirus Research Group (UCSF)`).

## Attribution Caveats

- **Direct tier (`direct_measurement_evidence`):** Supported by explicit primary-source naming of the measurement provider, team, screening program, consortium, or reviewed assay series (e.g., Kuster Lab Kinobeads [DOI](https://doi.org/10.1126/science.aan4368), NIMH Psychoactive Drug Screening Program [DOI](https://doi.org/10.6019/CHEMBL5442175), IMI K4DD, Eurofins DiscoverX/Cerep).
- **Source institution / patent tier (`source_institution_evidence`):** Records the corresponding or senior author's institution (or original patent assignee) from OpenAlex, PubMed, Google Patents, or primary publisher records. While most academic and industrial medicinal chemistry studies measure binding in-house or at a consistent core facility within a series, the physical laboratory address of an individual assay is not independently certified from author affiliation alone. Verbatim department/laboratory text is preserved in `raw_affiliation`.

## Files

- [Per-series laboratory & institution evidence (CSV.gz)](assay-laboratory-evidence.csv.gz)
- [Attributed series intersecting experimental 3D crystal contacts (CSV.gz)](assigned-group-and-crystal.csv.gz)
- [Native ChEMBL 37 assay & document metadata (CSV.gz)](native-chembl-assay-documents.csv.gz)
- [Attribution summary (JSON)](summary.json) · [Crystal intersection summary (JSON)](joint-summary.json)
- [Attribution builder script](build_laboratory_evidence.py) · [ChEMBL metadata extraction script](extract_chembl_metadata.py) · [Legacy provenance linker](link_sources.py)
