# SP_Bench (v1.5 · Evaluated Affinity Scope)

**SP_Bench** (**S**pearman–**P**earson **Bench**mark) is an offline-reproducible benchmark for evaluating how accurately molecular docking engines, physics-based scoring functions, and machine-learning affinity models rank small molecules within the same experimental binding assay.

**This release (`v1.5`) represents the completed three-engine paired evaluation scope** narrowed at the exact `(series_id, inchi_key)` pair level from the frozen ChEMBL 37 `v1.4` catalogue (`8eff38af37efafd3a983b1daa5315e95f6028dd9`). Every active `(series_id, inchi_key)` pair has verified, completed paired results across all three docking engines (**Apex**, **KITE3**, and **QuickVina 2**) using a shared prepared receptor and docking pocket where at least one engine passed the crystal-ligand redocking gate (`Top1 heavy-atom RMSD < 3.0 Å`). Series were **not** filtered by correlation performance.

[Explore the offline catalogue](docs/index.html) · [Catalogue table (`series-catalog.csv.gz`)](docs/series-catalog.csv.gz) · [Active pair manifest](provenance/active-scope-pairs.csv.gz) · [X-ray witness inventory](structures/README.md) · [Experimental 3D ligand complexes](provenance/experimental-complexes/README.md) · [Laboratory & institution provenance](provenance/laboratories/README.md) · [Completed external benchmarks](provenance/external-benchmarks/README.md)

## Benchmark Summary (Active Evaluated Scope)

| Subset | Series | Unique Ligands | Ligand–Series Medians | UniProt Accessions |
| --- | ---: | ---: | ---: | ---: |
| Full evaluated (`Ki` / `Kd`) | 419 (`326` / `93`) | 5,959 | 6,796 (`5,609` / `1,187`) | 158 |
| Hit-to-lead (`congeneric`) | 242 | 4,869 | 5,376 | 105 |
| 100-fold affinity span (`ΔpK ≥ 2`) | 268 | 4,574 | 5,046 | 122 |
| Hit-to-lead & `ΔpK ≥ 2` | 181 | 3,947 | 4,269 | 86 |
| Small descriptive (`n = 5–9`) | 153 | 870 | 1,009 | 94 |
| `n ≥ 10` paired ligands | 266 | 5,186 | 5,787 | 111 |
| Experimental 3D ligand contact (`≤ 5 Å`) | 419 | 5,959 | 6,796 | 158 |
| Direct measurement evidence (`Tier 1`) | 14 | 193 | 253 | 6 |

Series are source-defined `document × assay × single-protein target × species × endpoint` groups over mammalian UniProt accessions (`400` *Homo sapiens* and `19` other mammalian series), keyed by stereo-aware full 27-character standard InChIKeys and backed by `6,907` raw ChEMBL 37 measurements (`419` assays, `351` source documents). Source publication/patent years span **1988–2025** across `408` series (`397` publications, `11` patents), while `11` dataset-source series (IMI K4DD) carry no publication year. The verified **BMS–Tampere** panel (`81/81` pairs across `3` series: BMS `2P16` `67`, Tampere `8BXC` `9` and `5`) is retained in full.

## Scope Definition, Curation & Filtering

- **Base catalogue & exact pair-level narrowing:** Derived from frozen ChEMBL 37 `v1.4.0` (`8eff38af37efafd3a983b1daa5315e95f6028dd9`: `7,089` series, `73,607` ligands, `123,587` ligand–series pairs) and narrowed at the exact `(series_id, inchi_key)` pair level using [provenance/active-scope-pairs.csv.gz](provenance/active-scope-pairs.csv.gz) and [tools/prune_scope.py](tools/prune_scope.py). Retaining a series does not include un-evaluated ligands from that series.
- **Three-engine completion & crystal-control gate:** Every active pair has verified outputs from **Apex**, **KITE3**, and **QuickVina 2** (`seed = 20261201`), and its series passed a crystal-ligand redocking gate (`Top1 heavy-atom RMSD < 3.0 Å` by at least one engine in the same receptor and pocket across `338` docking PDB entries). No series was selected or excluded based on affinity correlation.
- **Assay & endpoint criteria (ChEMBL 37 `B/D/9`):** Direct binding (`assay_type = 'B'`), direct target relationship (`relationship_type = 'D'`), single-protein target confidence score `9`, strictly exact (`relation = '='`), positive, finite `Ki` or `Kd` values standardized to nanomolar (`nM`). `Ki` and `Kd` are never pooled.
- **Series inclusion thresholds & re-derived tags:** At least `5` distinct paired ligands (`n ≥ 5`) and at least `3` distinct experimental `pK` levels (`levels ≥ 3`) after replicate collapse (`median_pK = median(9 - log10(nM))`). All series sizes (`n`), `pK` level counts, `log_sd`, `pK_span`, RDKit Morgan `mean_morgan_tanimoto`, `congeneric` (`hit_to_lead`), `spans_100_fold`, and `small_descriptive` tags were recomputed directly on the `6,796` active pairs while preserving original chemical identities and experimental `pK` values.
- **Explicit exclusions & historical archives:**
  - **Excluded measurement groups / panels:** Kuster Lab Kinobeads (`184` series, `CHEMBL3991601`), Ambit Biosciences (`287`), Matulis/Linkuvienė Vilnius (`72`), Danielson/Talibov Uppsala (`19`), Klebe Marburg (`16`), and Ciulli Dundee/Cambridge (`4`).
  - **Sub-5 three-engine archive:** `59` three-engine paired series containing `163` records that fell below the `n ≥ 5` ligand threshold are excluded from active scoring and preserved in [provenance/historical-sub5-paired-records.csv.gz](provenance/historical-sub5-paired-records.csv.gz) (full 3-engine results retained in the historical delivery archive).
  - **Incomplete / unfinished records excluded:** `22` missing-engine records, `281` incomplete crystal checks, `112` pending crystal gates, `1,017` failed crystal gates, `8,157` unfinished preparations, `1,602` records outside frozen inputs, and `101,341` catalog entries without indexed same-series crystal contact. Full audit recorded in [provenance/active-scope-source.json](provenance/active-scope-source.json) and [provenance/source-policy.json](provenance/source-policy.json).

## Structures, Ligands & Scientific Caveats

- **2D chemical library:** `data/ligands-2d.sdf.gz` contains all **5,959** active measured molecules exported directly from ChEMBL 37 molfiles; its full InChIKey set matches `data/ligands.csv.gz` 1:1.
- **Target-level X-ray witnesses (`structures/`):** Contains **157** deposited X-ray mmCIF structures covering all **158** active mammalian UniProt chains (median resolution `2.05 Å`; `56` series link to target-level witnesses with resolution `> 3.0 Å`). See [structures/README.md](structures/README.md).
- **Experimental 3D crystal references & contacts (`provenance/experimental-complexes/`):** Filtered at the **series level** across all **419** active series so that all crystal reference ligands and receptors (`338/338` docking PDBs, `1,253` PDB entries, `760` target–ligand pairs, `707` distinct crystal ligands, `2,130` target-chain–ligand instances; `753` pairs / `701` distinct ligands RDKit full-InChIKey verified) remain preserved as structural evidence even when a redocking crystal-reference ligand is excluded from the docked affinity series. See [provenance/experimental-complexes/README.md](provenance/experimental-complexes/README.md).
- **100% Laboratory & source-institution provenance (`provenance/laboratories/`):** All **419** active series (`5,959` ligands) are attributed across **148** unique institutions, providers, and research groups (`0` unassigned): **14** series (`193` ligands) carry **direct measurement evidence** (`Bristol Myers Squibb · Princeton`, `IMI K4DD Consortium`, `Eurofins DiscoverX (KINOMEscan)`), and **405** series (`5,771` ligands) carry **primary study institution or original patent assignee** provenance (`11/11` patents attributed). See [provenance/laboratories/README.md](provenance/laboratories/README.md).
- **Completed external benchmarks (`provenance/external-benchmarks/`):** Companion external panels outside ChEMBL 37 are restricted to completed evaluations only: **GOLD** (`88/88` paired ChemPLP), **Schrödinger FEP+ 21-4** (`698` matched paired records; `62` unmatched excluded; includes the `144` `jacs_set-*` records once without double-counting as MOE), **D3R GC4 BACE1** (`154/154`), **Roche PDE10A `5SFS`** (`1,161/1,161`), and **CASF-2016** (`189` completed; `2` open stereochemistry entries excluded). **Glide (`d3r-cats`)**, **MOE (`jacs`)**, and **BoltzMol-1** were removed from the active catalogue with prior KITE output archive paths documented in [provenance/external-benchmarks/README.md](provenance/external-benchmarks/README.md).

## Repository Layout

- `data/series.csv.gz` — Series-level metadata, re-derived counts and subset tags (`n`, `levels`, `log_sd`, `pK_span`, `congeneric`, `spans_100_fold`, `small_descriptive`, `experimental_3d_ligand_count`), tiered laboratory provenance, target/witness descriptors, and source URLs (`419` rows, `47` columns).
- `data/ligands.csv.gz` — Canonical `inchi_key`, verified `smiles`, and updated `in_hit_to_lead` flag (`5,959` rows).
- `data/ligands-2d.sdf.gz` — ChEMBL 37 2D chemical graphs and depictions for all `5,959` active ligands.
- `data/affinities.csv.gz` — Frozen active reference `(series_id, inchi_key, endpoint, median_pK, hit_to_lead)` table (`6,796` rows).
- `data/measurements.csv.gz` — All `6,907` accepted raw ChEMBL 37 measurements covering every active pair (`13` columns).
- `prediction-template.csv` — Blank `(series_id, inchi_key, score)` submission template matching `data/affinities.csv.gz` 1:1 (`6,796` rows).
- `structures/` — 157 target-level witness mmCIF files, SHA-256 receipts, and target-witness index (`158` chains).
- `docs/` — Self-contained offline HTML catalogue (`docs/index.html`) and joined catalogue CSV (`docs/series-catalog.csv.gz`).
- `tools/` — Offline stdlib-only scorer (`score.py`), checksum verifier (`checksums.py`), pair- and series-level scope pruner (`prune_scope.py`), staging builder (`build.py`), SDF exporter (`export_sdf.py`), and catalogue generator (`build_site_catalog.py`).
- `provenance/` — Policy (`source-policy.json`), active pair manifest (`active-scope-pairs.csv.gz`), source snapshot audit (`active-scope-source.json`), sub-5 historical archive (`historical-sub5-paired-records.csv.gz`), excluded-series manifest (`active-scope-excluded-series.txt`), build & verification audits, external benchmark scope (`external-benchmarks/`), experimental 3D complexes (`experimental-complexes/`), and laboratory provenance (`laboratories/`).
- `SHA256SUMS` — Deterministic byte-level manifest for all tracked benchmark files.

## Offline Evaluation, Reproducibility & Integrity Verification

All evaluation, pruning, and verification scripts run on **Python ≥ 3.9 standard library** (RDKit is required only when recomputing `mean_morgan_tanimoto` on newly altered series memberships via `tools/prune_scope.py`).

1. **Verify benchmark file integrity:**

```bash
python tools/checksums.py --root . --check
```

2. **Re-apply pair-level scope idempotently (never restores the broad catalogue):**

```bash
python tools/prune_scope.py --pairs provenance/active-scope-pairs.csv.gz
python tools/build_site_catalog.py
```

3. **Score predictions:** Fill a **copy** of `prediction-template.csv` (keeping header `series_id,inchi_key,score`) and write results to an external output directory. Use `--direction higher` when larger scores mean stronger binding (e.g., `pK`, CNN affinity), or `--direction lower` when more negative scores mean stronger binding (e.g., docking kcal/mol).

```bash
python tools/score.py /path/to/my-predictions.csv --direction higher --out /path/to/my-scores
```

The scorer writes `series_metrics.csv` and `summary.json` reporting:
- **Primary metric:** Equal-series median within-series tie-adjusted **Spearman $\rho$** over complete evaluable series (`419` series).
- **Target-balanced metrics:** **Per-target (UniProt accession) equal-weight median** Spearman $\rho$, Kendall $\tau_b$, and Pearson $r$ across `158` targets.
- **Secondary metrics:** Equal-series median and $n$-weighted mean **Kendall $\tau_b$** (tie-adjusted), **Pearson $r$**, and $n$-weighted Spearman $\rho$, with explicit handling of missing, blank, partial-coverage, and constant-prediction series.
- **Stratified groups:** `all`, `Ki`, `Kd`, `hit_to_lead`, `spans_100_fold`, `hit_to_lead_and_100_fold`, `small_descriptive`, `n_ge_10`, `experimental_3d_contact`, and `direct_measurement_evidence`.

## Licensing & Attribution

- **Code, scripts, and original documentation:** Released under the [MIT License](LICENSE).
- **Curated ChEMBL 37 data (`data/`, `docs/series-catalog.csv.gz`, `docs/series-data.js`, `provenance/laboratories/`):** Derived from **ChEMBL v37** under **CC BY-SA 3.0 Unported** ([license](provenance/licenses/ChEMBL37-LICENSE.txt), [required attribution](provenance/licenses/ChEMBL37-REQUIRED.ATTRIBUTION.txt)). Cite Mendez et al., *Nucleic Acids Research* 2019 ([10.1093/nar/gky1075](https://doi.org/10.1093/nar/gky1075)) and original primary studies linked per series.
- **Structural coordinates (`structures/`, `provenance/experimental-complexes/`):** Deposited PDBx/mmCIF and SDF records follow **wwPDB / RCSB CC0** usage policies ([RCSB](https://www.rcsb.org/pages/usage-policy), [wwPDB](https://www.wwpdb.org/about/usage-policies)), mapped via **PDBe SIFTS** ([10.1093/nar/gky1114](https://doi.org/10.1093/nar/gky1114)) with **UniProt** attribution ([UniProt license](https://www.uniprot.org/help/license)).
- **Optional local caches:** `structures/ccd/components.cif.gz`, `/external/`, and `/boltz/` are git-ignored as optional local workspaces; completed external benchmark metadata and active ligand tables are tracked under [provenance/external-benchmarks/](provenance/external-benchmarks/README.md).

## Citation

If you use SP_Bench in academic work, please cite the dataset using [CITATION.cff](CITATION.cff) alongside the underlying ChEMBL 37, wwPDB, SIFTS, and primary experimental publications.


---

## License, Commercial Use, Citation & Trademark

### License

SP_Bench is prepared for release under the [Apache License, Version 2.0](LICENSE) (`SPDX-License-Identifier: Apache-2.0`). The license permits academic and commercial use, modification, and redistribution subject to its terms.

Third-party software, model weights, datasets, and other materials retain their respective upstream licenses. See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for component-level details.

> **Repository access and licensing.** [SP_Bench](https://github.com/zduzgun/SP_Bench) is public. This branch describes a proposed update to [main](https://github.com/zduzgun/SP_Bench/tree/main). First-party benchmark tools use `Apache-2.0`. ChEMBL 37 bioactivity tables retain `CC BY-SA 3.0` and wwPDB coordinates retain `CC0 1.0`.

### Citation

If you use SP_Bench in scientific research, please cite the software release ([`CITATION.cff`](CITATION.cff)) and associated publication as good scientific practice.

### Commercial use

Commercial use of the Apache-2.0-licensed software does not require a separate commercial agreement.

Optional enterprise support, custom integrations, and managed deployment services may be offered separately under independent agreements.

### Trademark

The Apache-2.0 software license does not grant rights to use `KITE`, `KITE Studio`, `KITE Apex`, `KITE Affinity`, or `AssayHub` names, logos, or branding beyond reasonable nominative attribution permitted by applicable law and Section 6 of the license. See [`TRADEMARK_POLICY.md`](TRADEMARK_POLICY.md).
