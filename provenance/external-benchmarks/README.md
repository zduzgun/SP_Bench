# External Affinity Benchmarks (Completed Scope)

External benchmark panels outside the ChEMBL 37 within-assay tables are restricted to **completed, verified evaluations** only. Panels lacking ligand-level competitor scores or complete experimental tables have been removed from the active catalogue, with their prior KITE output archives recorded below.

## Active External Benchmarks

| Benchmark | Active Records | Competitor / Engine Scope | Excluded from Active Scope | Notes |
| --- | ---: | --- | ---: | --- |
| **GOLD · Hamburg–Roche** | **88 / 88** | Paired GOLD ChemPLP (`broad` & `focused`) + 3 engines (`Apex`, `KITE3`, `QuickVina 2`) | 0 | `FABP4` (16), `PDE10A` fixed `5SEP` (58), `ADCY10` (14). |
| **Schrödinger FEP+ 21-4** | **698** | Paired published FEP+ + 3 engines (`52` evaluable series / `683` in median) | 62 unmatched | 62 completed records lacking matched published FEP+ scores removed from active comparison. Includes the `144` `jacs_set-*` records **once**; not double-counted as MOE. |
| **D3R GC4 · BACE1** | **154 / 154** | 3 completed engines (`5YGX`, 24 Å cube) | 0 | Novartis BACE1 activity panel (`154/154`). |
| **Roche · PDE10A (`5SFS`)** | **1,161 / 1,161** | 3 completed engines on crystal-qualified `5SFS` receptor | 0 | Qualified `5SFS` panel (`1,161/1,161`); disqualified `5SEP` control archived. |
| **CASF-2016** | **189** | 3 completed engines (fixed representative receptor per group) | 2 open stereo | Two entries (`t02_1bcu` `ZMLLJXBDPZIMIZ-FANIMSOJSA-O` and `t12_1ps3` `ZJFKRRRXLLAUHQ-DMRLTRFVSA-P`) with explicit-H-bound double-bond stereochemistry loss removed from active scope. |

## Removed Panels & Archived KITE Output Paths

No previously produced outputs were discarded. All removed external panels are preserved at the following archive paths:

| Removed Panel | Reason for Removal | Prior KITE Outputs | Archive Paths (Local & TRUBA) |
| --- | --- | --- | --- |
| **Glide SP/XP · D3R GC4 Cathepsin S** | Original ligand-level Glide competitor scores unavailable (published paper reports aggregate correlation only). | `459/459` three-engine paired records (`5QC4`, 32 Å cube) | Local: `SP_Bench/external/archive/d3r-cats/` and `SP_Bench/external/archive/commercial-comparison-20261201-preprune/truba-scores.json`<br>TRUBA: `/arf/scratch/zduzgun/Studies/KITE3/SP_BENCH_EXTERNAL_20261201/d3r-cats` |
| **MOE · JACS subset** | Original ligand-level MOE competitor scores unavailable; the `144` completed `jacs_set-*` records are already counted once inside Schrödinger FEP+ (`698`) and are not double-counted as MOE. | `144/159` three-engine paired records across `6` `jacs_set-*` series (subset of FEP+) | Local: `SP_Bench/external/archive/commercial-comparison-20261201-preprune/truba-scores.json` (`schrodinger-fep`, `jacs_set-*`)<br>TRUBA: `/arf/scratch/zduzgun/Studies/KITE3/SP_BENCH_EXTERNAL_20261201/schrodinger-fep` |
| **BoltzMol-1 (ROR1)** | Complete compound-to-measurement experimental table unavailable; only the `6TU9` ROR1 ponatinib crystal redocking control was completed. | `1/1` ROR1 `6TU9` crystal redocking control | Local: `SP_Bench/external/archive/boltz-ror1-control/` and `SP_Bench/external/archive/boltz/README.md`<br>TRUBA: `/arf/scratch/zduzgun/Studies/KITE3/SP_BENCH_EXTERNAL_20261201/boltz-ror1-control` |
| **FEP+ unmatched subset (`62`)** | Completed three-engine records without matched published FEP+ scores. | `62` three-engine paired records | Local: `SP_Bench/external/archive/commercial-comparison-20261201-preprune/ligand-skorlari.csv`<br>TRUBA: `/arf/scratch/zduzgun/Studies/KITE3/SP_BENCH_EXTERNAL_20261201/schrodinger-fep` |
| **CASF-2016 open stereochemistry (`2`)** | Forced explicit-H stripping altered double-bond stereochemistry tags on `t02_1bcu` and `t12_1ps3`. | Audit record only | Local: `SP_Bench/external/commercial-comparison-20261201/casf-stereo-audit.json` |

## Tracked Files

- [Active external scope metadata (JSON)](external-scope.json)
- [Active external panel summary (CSV)](active-external-summary.csv)
- [Active ligand-level external labels & competitor scores (`1,129` rows, CSV.gz)](active-external-ligands.csv.gz)
