# SP_Bench (v1.4)

**SP_Bench** (**S**pearman–**P**earson **Bench**mark) is an engine-independent, offline-reproducible benchmark for evaluating how accurately molecular docking engines, physics-based scoring functions, and machine-learning affinity models rank small molecules within the same experimental binding assay. All affinity labels are curated from **ChEMBL 37** without using any model predictions during selection.

[Explore the offline catalogue](docs/index.html) · [Catalogue table (`series-catalog.csv.gz`)](docs/series-catalog.csv.gz) · [X-ray witness inventory](structures/README.md) · [Experimental 3D ligand complexes](provenance/experimental-complexes/README.md) · [Laboratory & institution provenance](provenance/laboratories/README.md)

## Benchmark Summary

| Subset | Series | Unique Ligands | Ligand–Series Medians | UniProt Accessions |
| --- | ---: | ---: | ---: | ---: |
| Full (`Ki` / `Kd`) | 7,089 (`6,436` / `653`) | 73,607 | 123,587 (`113,597` / `9,990`) | 770 |
| Hit-to-lead (`congeneric`) | 3,996 | 62,589 | 95,578 | 471 |
| 100-fold affinity span (`ΔpK ≥ 2`) | 3,909 | 57,926 | 85,241 | 614 |
| Hit-to-lead & `ΔpK ≥ 2` | 2,705 | 52,345 | 72,011 | 390 |
| Small descriptive (`n = 5–9`) | 2,472 | 10,703 | 16,685 | 492 |
| Experimental 3D ligand contact (`≤ 5 Å`) | 1,155 | 14,596 | 20,044 | 336 |
| Direct measurement evidence (`Tier 1`) | 300 | 896 | 5,743 | 227 |

Series are source-defined `document × assay × single-protein target × species × endpoint` groups over mammalian UniProt accessions (`6,587` *Homo sapiens* and `502` other mammalian series), keyed by stereo-aware full 27-character standard InChIKeys. Source publication/patent years span **1976–2025** across 7,037 series (`6,722` publications, `315` patents), while `52` dataset-source series carry no publication year.

## Curation & Filtering

- **Assay filter (ChEMBL 37 `B/D/9`):** Binding (`assay_type = 'B'`), direct target assignment (`relationship_type = 'D'`), single-protein target confidence score `9`.
- **Exact affinity endpoints & scope exclusions:** Strictly exact (`relation = '='`), positive, finite `Ki` or `Kd` values standardized to nanomolar (`nM`). `Ki` and `Kd` are never pooled into the same series. Five documented source panels/groups (`398` series total: Ambit Biosciences `287`, Matulis/Linkuvienė Vilnius `72`, Danielson/Talibov Uppsala `19`, Klebe Marburg `16`, and Ciulli Dundee/Cambridge `4`) are excluded; Kuster Lab Kinobeads (`184` series, `CHEMBL3991601`) is retained in the active scope. All excluded series IDs and criteria are recorded in [provenance/source-policy.json](provenance/source-policy.json) and [provenance/active-scope-excluded-series.txt](provenance/active-scope-excluded-series.txt).
- **Chemical identity verification:** Every accepted measurement's source SMILES was independently verified with RDKit to reproduce its full stereo-aware standard InChIKey. No heavy-atom cap or upper series-size cap is imposed.
- **Replicate aggregation:** Within each `(series_id, inchi_key)` pair, replicate measurements are collapsed to `median_pK = median(9 - log10(nM))` (higher values indicate stronger binding).
- **Series inclusion thresholds:** At least `5` distinct ligands and at least `3` distinct `pK` levels after replicate collapse. Series with `5–9` ligands are flagged `small_descriptive = 1`.
- **Hit-to-lead (`congeneric`) tag:** Requires `n ≥ 10`, `levels ≥ 10`, `levels / n ≥ 0.2`, population `SD(pK) ≥ 0.25`, and mean all-unordered-distinct-pairs Tanimoto similarity `≥ 0.25` (RDKit 2048-bit Morgan fingerprints, radius 2, no chirality).
- **100-fold span tag (`spans_100_fold`):** Series with observed `pK_span ≥ 2.0`.

## Structures, Ligands & Scientific Caveats

- **2D chemical library:** `data/ligands-2d.sdf.gz` contains all **73,607** measured molecules exported directly from ChEMBL 37 molfiles; every record's full standard InChIKey was independently reproduced with RDKit.
- **Target-level X-ray witnesses (`structures/`):** Contains **765** deposited X-ray mmCIF structures covering all **770** target UniProt chains (median resolution `2.50 Å`; `1,578` series are linked to witnesses with resolution `> 3.0 Å`). These coordinates serve as structural discovery evidence and are **not** automatically pocket-verified docking receptors; inspect construct, isoform, mutations, cofactors, and pocket geometry before receptor preparation. See [structures/README.md](structures/README.md).
- **Experimental 3D ligand contacts (`provenance/experimental-complexes/`):** A separate scan of SIFTS-mapped X-ray entries identified **1,522** distinct benchmark ligands within `5 Å` of an observed target residue across **2,806** PDB entries and **1,155** series (`1,507` distinct ligands / `1,762` target–ligand pairs with RDKit full-InChIKey verified 3D SDF coordinates). See [provenance/experimental-complexes/README.md](provenance/experimental-complexes/README.md).
- **100% Laboratory & source-institution provenance (`provenance/laboratories/`):** All **7,089** series (`73,607` ligands) are attributed across **774** unique institutions, providers, and research groups (`0` unassigned) with explicit two-tier evidence separation: **300** series (`896` ligands, `105` with 3D crystal contact) have **direct measurement evidence** (named providers, teams, platforms, or consortium datasets such as Kuster Lab Kinobeads, NIMH PDSP, KINOMEscan, Cerep, IMI K4DD, QBI/UCSF), while **6,789** series carry **primary study institution or original patent assignee** provenance resolved via OpenAlex, PubMed, Google Patents, and primary publisher records (with verbatim `raw_affiliation` preserved). See [provenance/laboratories/README.md](provenance/laboratories/README.md).
- **Target-family concentration & overlap caveats:** Some targets contribute large numbers of series (e.g., carbonic anhydrases CA1/CA2/CA9/CA12 and major aminergic/adenosine GPCRs). Accordingly, the scorer reports **per-target (UniProt accession) equal-weight medians** alongside equal-series medians. SP_Bench makes no universal held-out claim for external machine-learning models; users evaluating learned predictors should report protein, pocket, ligand, and temporal overlap separately.

## Repository Layout

- `data/series.csv.gz` — Series-level metadata, subset tags (`congeneric`, `spans_100_fold`, `small_descriptive`, `experimental_3d_ligand_count`), tiered laboratory/institution provenance (`attribution_tier`, `laboratory`, `laboratory_evidence`, `institution_country`), target/witness descriptors, and source URLs (`7,089` rows, `47` columns).
- `data/ligands.csv.gz` — Canonical `inchi_key`, verified `smiles`, and `in_hit_to_lead` flag (`73,607` rows).
- `data/ligands-2d.sdf.gz` — ChEMBL 37 2D chemical graphs and depictions for all `73,607` ligands.
- `data/affinities.csv.gz` — Frozen reference `(series_id, inchi_key, endpoint, median_pK, hit_to_lead)` table (`123,587` rows).
- `data/measurements.csv.gz` — All `126,820` accepted raw ChEMBL 37 measurements (`13` columns).
- `prediction-template.csv` — Blank `(series_id, inchi_key, score)` submission template (`123,587` rows).
- `structures/` — 765 witness mmCIF files, SHA-256 receipts, and target-witness index (`770` chains).
- `docs/` — Self-contained offline HTML catalogue (`docs/index.html`) and joined catalogue CSV (`docs/series-catalog.csv.gz`).
- `tools/` — Offline stdlib-only scorer (`score.py`), checksum verifier (`checksums.py`), builder (`build.py`), SDF exporter (`export_sdf.py`), and catalogue generator (`build_site_catalog.py`).
- `provenance/` — Policy (`source-policy.json`), excluded-series audit (`active-scope-excluded-series.txt`), build provenance (`build.json`), verification audit (`verification-audit.json`), licenses, experimental 3D complexes, and laboratory attribution evidence.
- `SHA256SUMS` — Deterministic byte-level manifest for all tracked benchmark files.

## Offline Evaluation & Integrity Verification

All evaluation and verification scripts use **Python ≥ 3.9 standard library only** (no third-party dependencies, no network calls).

1. **Verify benchmark file integrity:**

```bash
python tools/checksums.py --root . --check
```

2. **Score predictions:** Fill a **copy** of `prediction-template.csv` (keeping header `series_id,inchi_key,score`) and write results to an external output directory. Use `--direction higher` when larger scores mean stronger binding (e.g., `pK`, CNN affinity), or `--direction lower` when more negative scores mean stronger binding (e.g., docking kcal/mol).

```bash
python tools/score.py /path/to/my-predictions.csv --direction lower --out /path/to/my-scores
```

The scorer writes `series_metrics.csv` and `summary.json` reporting:
- **Primary metric:** Equal-series median within-series tie-adjusted **Spearman $\rho$** over complete evaluable series.
- **Target-balanced metrics:** **Per-target (UniProt accession) equal-weight median** Spearman $\rho$, Kendall $\tau_b$, and Pearson $r$ (first taking the within-target median across series, then the median across targets) to control for target-family concentration.
- **Secondary metrics:** Equal-series median and $n$-weighted mean **Kendall $\tau_b$** (tie-adjusted), **Pearson $r$**, and $n$-weighted Spearman $\rho$, with explicit handling of missing, blank, partial-coverage, and constant-prediction series.
- **Stratified groups:** `all`, `Ki`, `Kd`, `hit_to_lead`, `spans_100_fold`, `hit_to_lead_and_100_fold`, `small_descriptive`, `n_ge_10`, `experimental_3d_contact`, and `direct_measurement_evidence` (automatically populated from `data/series.csv.gz`, or configurable via `--series-metadata`).

Scoring the unmodified `prediction-template.csv` acts as a dry run producing zero coverage. To rebuild `data/ligands-2d.sdf.gz` from the original ChEMBL 37 SQLite release, run:

```bash
python tools/export_sdf.py /path/to/chembl_37.db data/ligands.csv.gz data/ligands-2d.sdf.gz
```

## Licensing & Attribution

- **Code, scripts, and original documentation:** Released under the [MIT License](LICENSE).
- **Curated ChEMBL 37 data (`data/`, `docs/series-catalog.csv.gz`, `docs/series-data.js`, `provenance/laboratories/`):** Derived from **ChEMBL v37** under **CC BY-SA 3.0 Unported** ([license](provenance/licenses/ChEMBL37-LICENSE.txt), [required attribution](provenance/licenses/ChEMBL37-REQUIRED.ATTRIBUTION.txt)). Cite Mendez et al., *Nucleic Acids Research* 2019 ([10.1093/nar/gky1075](https://doi.org/10.1093/nar/gky1075)) and original primary studies linked per series.
- **Structural coordinates (`structures/`, `provenance/experimental-complexes/`):** Deposited PDBx/mmCIF and SDF records follow **wwPDB / RCSB CC0** usage policies ([RCSB](https://www.rcsb.org/pages/usage-policy), [wwPDB](https://www.wwpdb.org/about/usage-policies)), mapped via **PDBe SIFTS** ([10.1093/nar/gky1114](https://doi.org/10.1093/nar/gky1114)) with **UniProt** attribution ([UniProt license](https://www.uniprot.org/help/license)).
- **Optional CCD cache:** The full wwPDB Chemical Component Dictionary (`structures/ccd/components.cif.gz`) is git-ignored as an optional local cache; its upstream URL and SHA-256 digest are recorded in [structures/ccd/dictionary-sha256.csv](structures/ccd/dictionary-sha256.csv).

## Citation

If you use SP_Bench in academic work, please cite the dataset using [CITATION.cff](CITATION.cff) alongside the underlying ChEMBL 37, wwPDB, SIFTS, and primary experimental publications.


---

## License, Commercial Use, Citation & Trademark

### License

SP_Bench is prepared for release under the [Apache License, Version 2.0](LICENSE) (`SPDX-License-Identifier: Apache-2.0`). The license permits academic and commercial use, modification, and redistribution subject to its terms.

Third-party software, model weights, datasets, and other materials retain their respective upstream licenses. See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for component-level details.

> **Repository & Data Licensing Status:** Currently private (`zduzgun/SP_Bench`, `PENDING_RIGHTS_CONFIRMATION`). First-party benchmark tooling is `Apache-2.0`; ChEMBL 37 bioactivity tables remain `CC BY-SA 3.0` and wwPDB coordinates remain `CC0 1.0`.

### Citation

If you use SP_Bench in scientific research, please cite the software release ([`CITATION.cff`](CITATION.cff)) and associated publication as good scientific practice.

### Commercial use

Commercial use of the Apache-2.0-licensed software does not require a separate commercial agreement.

Optional enterprise support, custom integrations, and managed deployment services may be offered separately under independent agreements.

### Trademark

The Apache-2.0 software license does not grant rights to use `KITE`, `KITE Studio`, `KITE Apex`, `KITE Affinity`, or `AssayHub` names, logos, or branding beyond reasonable nominative attribution permitted by applicable law and Section 6 of the license. See [`TRADEMARK_POLICY.md`](TRADEMARK_POLICY.md).
