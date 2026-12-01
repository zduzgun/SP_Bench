# SP_Bench (v1.2)

**SP_Bench** (**S**pearman–**P**earson **Bench**mark) is an engine-independent, offline-reproducible benchmark for evaluating how accurately molecular docking engines, physics-based scoring functions, and machine-learning affinity models rank small molecules within the same experimental binding assay. All affinity labels are curated from **ChEMBL 37** without using any model predictions during selection.

[Explore the offline catalogue](docs/index.html) · [Catalogue table (`series-catalog.csv.gz`)](docs/series-catalog.csv.gz) · [X-ray witness inventory](structures/README.md) · [Experimental 3D ligand complexes](provenance/experimental-complexes/README.md) · [Laboratory & institution provenance](provenance/laboratories/README.md)

## Benchmark Summary

| Subset | Series | Unique Ligands | Ligand–Series Medians | UniProt Accessions |
| --- | ---: | ---: | ---: | ---: |
| Full (`Ki` / `Kd`) | 7,303 (`6,453` / `850`) | 73,957 | 124,411 (`113,980` / `10,431`) | 783 |
| Hit-to-lead (`congeneric`) | 4,079 | 63,039 | 97,412 | 473 |
| 100-fold affinity span (`ΔpK ≥ 2`) | 4,037 | 58,222 | 85,303 | 613 |
| Hit-to-lead & `ΔpK ≥ 2` | 2,771 | 52,768 | 73,503 | 395 |
| Small descriptive (`n = 5–9`) | 2,635 | 10,728 | 17,805 | 581 |
| Experimental 3D ligand contact (`≤ 5 Å`) | 1,252 | 14,818 | 20,423 | 337 |
| Direct measurement evidence (`Tier 1`) | 403 | 749 | 4,557 | 233 |

Series are source-defined `document × assay × single-protein target × species × endpoint` groups over mammalian UniProt accessions (`6,797` *Homo sapiens* and `506` other mammalian series), keyed by stereo-aware full 27-character standard InChIKeys. Source publication/patent years span **1976–2025** across 7,251 series (`6,936` publications, `315` patents), while `52` dataset-source series carry no publication year.

## Curation & Filtering

- **Assay filter (ChEMBL 37 `B/D/9`):** Binding (`assay_type = 'B'`), direct target assignment (`relationship_type = 'D'`), single-protein target confidence score `9`.
- **Exact affinity endpoints & scope exclusions:** Strictly exact (`relation = '='`), positive, finite `Ki` or `Kd` values standardized to nanomolar (`nM`). `Ki` and `Kd` are never pooled into the same series. Cell-lysate chemoproteomics Kinobeads competition apparent `Kd` assays (`Kuster Lab`, Klaeger et al. 2017, `10.1126/science.aan4368`, `CHEMBL3991601`, 184 series) are excluded so all retained endpoints reflect direct single-protein binding assays.
- **Chemical identity verification:** Every accepted measurement's source SMILES was independently verified with RDKit to reproduce its full stereo-aware standard InChIKey. No heavy-atom cap or upper series-size cap is imposed.
- **Replicate aggregation:** Within each `(series_id, inchi_key)` pair, replicate measurements are collapsed to `median_pK = median(9 - log10(nM))` (higher values indicate stronger binding).
- **Series inclusion thresholds:** At least `5` distinct ligands and at least `3` distinct `pK` levels after replicate collapse. Series with `5–9` ligands are flagged `small_descriptive = 1`.
- **Hit-to-lead (`congeneric`) tag:** Requires `n ≥ 10`, `levels ≥ 10`, `levels / n ≥ 0.2`, population `SD(pK) ≥ 0.25`, and mean all-unordered-distinct-pairs Tanimoto similarity `≥ 0.25` (RDKit 2048-bit Morgan fingerprints, radius 2, no chirality).
- **100-fold span tag (`spans_100_fold`):** Series with observed `pK_span ≥ 2.0`.

## Structures, Ligands & Scientific Caveats

- **2D chemical library:** `data/ligands-2d.sdf.gz` contains all **73,957** measured molecules exported directly from ChEMBL 37 molfiles; every record's full standard InChIKey was independently reproduced with RDKit.
- **Target-level X-ray witnesses (`structures/`):** Contains **780** deposited X-ray mmCIF structures covering all **783** target UniProt chains (median resolution `2.50 Å`; `1,615` series are linked to witnesses with resolution `> 3.0 Å`). These coordinates serve as structural discovery evidence and are **not** automatically pocket-verified docking receptors; inspect construct, isoform, mutations, cofactors, and pocket geometry before receptor preparation. See [structures/README.md](structures/README.md).
- **Experimental 3D ligand contacts (`provenance/experimental-complexes/`):** A separate scan of SIFTS-mapped X-ray entries identified **1,563** distinct benchmark ligands within `5 Å` of an observed target residue across **2,880** PDB entries and **1,252** series (`1,549` distinct ligands / `1,826` target–ligand pairs with RDKit full-InChIKey verified 3D SDF coordinates). See [provenance/experimental-complexes/README.md](provenance/experimental-complexes/README.md).
- **100% Laboratory & source-institution provenance (`provenance/laboratories/`):** All **7,303** series (`73,957` ligands) are attributed across **778** unique institutions, providers, and research groups (`0` unassigned) with explicit two-tier evidence separation: **403** series (`749` ligands, `145` with 3D crystal contact) have **direct measurement evidence** (named providers, teams, platforms such as Ambit, NIMH PDSP, KINOMEscan, Cerep, or consortium datasets like IMI K4DD), while **6,900** series carry **primary study institution or original patent assignee** provenance resolved via OpenAlex, PubMed, Google Patents, and primary publisher records (with verbatim `raw_affiliation` preserved). See [provenance/laboratories/README.md](provenance/laboratories/README.md).
- **Target-family concentration & overlap caveats:** Some targets contribute large numbers of series (e.g., carbonic anhydrases CA1/CA2/CA9/CA12 account for `902` series and major aminergic/adenosine GPCRs account for over `1,100` series). Accordingly, the scorer reports **per-target (UniProt accession) equal-weight medians** alongside equal-series medians. SP_Bench makes no universal held-out claim for external machine-learning models; users evaluating learned predictors should report protein, pocket, ligand, and temporal overlap separately.

## Repository Layout

- `data/series.csv.gz` — Series-level metadata, subset tags (`congeneric`, `spans_100_fold`, `small_descriptive`, `experimental_3d_ligand_count`), tiered laboratory/institution provenance (`attribution_tier`, `laboratory`, `laboratory_evidence`, `institution_country`), target/witness descriptors, and source URLs (`7,303` rows, `47` columns).
- `data/ligands.csv.gz` — Canonical `inchi_key`, verified `smiles`, and `in_hit_to_lead` flag (`73,957` rows).
- `data/ligands-2d.sdf.gz` — ChEMBL 37 2D chemical graphs and depictions for all `73,957` ligands.
- `data/affinities.csv.gz` — Frozen reference `(series_id, inchi_key, endpoint, median_pK, hit_to_lead)` table (`124,411` rows).
- `data/measurements.csv.gz` — All `127,644` accepted raw ChEMBL 37 measurements (`13` columns).
- `prediction-template.csv` — Blank `(series_id, inchi_key, score)` submission template (`124,411` rows).
- `structures/` — 780 witness mmCIF files, SHA-256 receipts, and target-witness index (`783` chains).
- `docs/` — Self-contained offline HTML catalogue (`docs/index.html`) and joined catalogue CSV (`docs/series-catalog.csv.gz`).
- `tools/` — Offline stdlib-only scorer (`score.py`), checksum verifier (`checksums.py`), builder (`build.py`), SDF exporter (`export_sdf.py`), and catalogue generator (`build_site_catalog.py`).
- `provenance/` — Policy (`source-policy.json`), build provenance (`build.json`), verification audit (`verification-audit.json`), licenses, experimental 3D complexes, and laboratory attribution evidence.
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
