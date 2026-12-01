"""Apply the retired-series manifest to bundled tables, structures and audit counts."""

import csv
import gzip
from collections import Counter, defaultdict
from hashlib import sha256
import io
import json
from pathlib import Path
import re

from score import load_scope_exclusions


ROOT = Path(__file__).resolve().parents[1]
LAB = "provenance/laboratories"
EXP = "provenance/experimental-complexes"
SERIES = "data/series.csv.gz"
AFFINITIES = "data/affinities.csv.gz"


def csv_rows(name):
    path = ROOT / name
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)


def write_csv(name, fields, rows):
    path = ROOT / name
    part = path.with_name(path.name + ".tmp")
    with part.open("wb") as raw:
        if path.suffix == ".gz":
            data = gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0)
        else:
            data = raw
        with io.TextIOWrapper(data, encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    part.replace(path)


def filtered(name, predicate):
    fields, old = csv_rows(name)
    rows = [r for r in old if predicate(r)]
    if len(rows) != len(old):
        write_csv(name, fields, rows)
    return rows


def filter_series_links(name, column, active):
    fields, old = csv_rows(name)
    out = []
    for r in old:
        links = re.split(r"[|;,]", r[column])
        retained = [x for x in links if x in active]
        if retained:
            if len(retained) != len(links):
                separator = next((x for x in r[column] if x in "|;,"), "|")
                r = {**r, column: separator.join(retained)}
            out.append(r)
    write_csv(name, fields, out)
    return out


def filter_sdf(name, fields, allowed):
    path = ROOT / name
    part = path.with_name(path.name + ".tmp")
    count = 0
    with gzip.open(path, "rb") as source, part.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0) as output:
            structure = bytearray()
            for line in source:
                structure.extend(line)
                if line.rstrip() != b"$$$$":
                    continue
                identity = tuple(
                    re.search(rb"(?m)^> *<" + field + rb">[^\r\n]*\r?\n([^\r\n]+)", structure)
                    .group(1).decode("ascii")
                    for field in fields
                )
                if identity in allowed:
                    output.write(structure)
                    count += 1
                structure.clear()
            if structure.strip():
                raise ValueError(f"Unterminated SDF record in {name}")
    part.replace(path)
    return count


def read_json(name):
    return json.loads((ROOT / name).read_bytes())


def write_json(name, value):
    p = ROOT / name
    part = p.with_name(p.name + ".tmp")
    part.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    part.replace(p)


def coverage(rows):
    return dict(
        series=len({r["series_id"] for r in rows}), accessions=len({r["uniprot"] for r in rows}),
        different_ligands=len({r["inchi_key"] for r in rows}), pdb_entries=len({r["pdb_id"] for r in rows}),
        target_ligand_pairs=len({(r["uniprot"], r["inchi_key"]) for r in rows}),
    )


def main():
    excluded = load_scope_exclusions(ROOT)
    fields, original = csv_rows(SERIES)
    retired = [r for r in original if r["series_id"] in excluded]
    if not retired:
        print("Current tables already exclude all requested series.")
        return
    series = [r for r in original if r["series_id"] not in excluded]
    active = {r["series_id"] for r in series}
    accessions = Counter(r["accession"] for r in series)
    affinity = filtered(AFFINITIES, lambda r: r["series_id"] in active)
    measures = filtered("data/measurements.csv.gz", lambda r: r["series_id"] in active)
    pairs = {(r["series_id"], r["inchi_key"]) for r in affinity}
    keys = {key for _, key in pairs}
    assert len(pairs) == len(affinity)
    assert pairs == {(r["series_id"], r["inchi_key"]) for r in measures}
    htl = {r["inchi_key"] for r in affinity if r["hit_to_lead"] == "1"}
    lig_fields, old_ligands = csv_rows("data/ligands.csv.gz")
    ligands = [{**r, "in_hit_to_lead": str(int(r["inchi_key"] in htl))}
               for r in old_ligands if r["inchi_key"] in keys]
    assert {r["inchi_key"] for r in ligands} == keys
    write_csv("data/ligands.csv.gz", lig_fields, ligands)
    count = filter_sdf("data/ligands-2d.sdf.gz", (b"INCHI_KEY",), {(key,) for key in keys})
    assert count == len(keys)
    write_csv("prediction-template.csv", ["series_id", "inchi_key", "score"],
              [{**{k: r[k] for k in ("series_id", "inchi_key")}, "score": ""} for r in affinity])
    metadata = filtered(f"{LAB}/native-chembl-assay-documents.csv.gz", lambda r: r["series_id"] in active)
    labs = filtered(f"{LAB}/assay-laboratory-evidence.csv.gz", lambda r: r["series_id"] in active)
    joint = filtered(f"{LAB}/assigned-group-and-crystal.csv.gz", lambda r: r["series_id"] in active)
    assert len(metadata) == len(labs) == len(series)
    joint_direct = [r for r in joint if r["attribution_tier"] == "direct_measurement_evidence"]
    write_json(f"{LAB}/joint-summary.json", {
        "all_attributed_with_crystal_contact": {
            **coverage(joint), "distinct_institutions_or_groups": len({r["lab_or_institution"] for r in joint}),
        },
        "direct_measurement_evidence_with_crystal_contact": {
            **coverage(joint_direct), "named_groups": sorted({r["lab_or_institution"] for r in joint_direct}),
        },
    })

    contact = filter_series_links(f"{EXP}/target-contacts.csv.gz", "series_ids", active)
    entry = filter_series_links(f"{EXP}/entry-matches.csv.gz", "matching_series_ids", active)
    contacts = {(r["uniprot_accession"], r["full_inchi_key"]) for r in contact}
    witness_keys = defaultdict(set)
    observed_by_series = defaultdict(set)
    for r in contact:
        witness_keys[(r["uniprot_accession"], r["pdb_id"], r["target_author_chain"])].add(r["full_inchi_key"])
        for sid in re.split(r"[|;,]", r["series_ids"]):
            observed_by_series[sid].add(r["full_inchi_key"])
    for r in series:
        r["experimental_3d_ligand_count"] = str(len(observed_by_series[r["series_id"]]))
    write_csv(SERIES, fields, series)
    filtered(f"{EXP}/experimental-ligand-instances.csv", lambda r: (r["accession"], r["full_inchi_key"]) in contacts)
    identity = filtered(f"{EXP}/pose-identity-check.csv.gz",
                        lambda r: (r["accession"], r["declared_ccd_key"]) in contacts)
    observed = [r for r in identity if r["identity_status"] == "full_key_match"]
    for path, subset in (("experimental-ligand-instances.sdf.gz", identity),
                         ("experimental-ligand-instances-identity-verified.sdf.gz", observed)):
        allowed = {(r["accession"], r["declared_ccd_key"], r["pdb_id"], r["label_asym"]) for r in subset}
        n_poses = filter_sdf(f"{EXP}/{path}",
                            (b"SP_BENCH_UNIPROT_ACCESSION", b"SP_BENCH_FULL_INCHI_KEY",
                             b"SP_BENCH_PDB_ID", b"SP_BENCH_LIGAND_LABEL_ASYM"), allowed)
        assert len(allowed) == n_poses
    summary = read_json(f"{EXP}/observed-identity-summary.json")
    summary.update(downloaded_pairs=len(identity), unique_compounds=len({r["declared_ccd_key"] for r in identity}),
                   identity_classes=dict(Counter(r["identity_status"] for r in identity)),
                   verified_distinct_compounds=len({r["declared_ccd_key"] for r in observed}))
    write_json(f"{EXP}/observed-identity-summary.json", summary)
    entry_summary = read_json(f"{EXP}/summary.json")
    entry_summary.update(candidate_accessions=len(accessions), matching_accessions=len({r["uniprot_accession"] for r in entry}),
                         matching_full_inchi_keys=len({r["full_inchi_key"] for r in entry}),
                         matching_accession_ligand_pairs=len({(r["uniprot_accession"], r["full_inchi_key"]) for r in entry}),
                         matching_xray_entries=len({r["pdb_id"] for r in entry}), rows=len(entry),
                         matching_experimental_series=sum(bool(observed_by_series[r["series_id"]]) for r in series))
    write_json(f"{EXP}/summary.json", entry_summary)
    contact_summary = read_json(f"{EXP}/contact-summary.json")
    contact_summary.update(
        entry_candidates_checked=entry_summary["matching_xray_entries"],
        within_5A_matching_accessions=len({acc for acc, _ in contacts}),
        within_5A_matching_full_keys=len({key for _, key in contacts}),
        within_5A_matching_target_ligand_pairs=len(contacts),
        within_5A_matching_pdb_entries=len({r["pdb_id"] for r in contact}),
        target_chain_ligand_instances=len(contact),
        matched_series=entry_summary["matching_experimental_series"],
    )
    write_json(f"{EXP}/contact-summary.json", contact_summary)

    witness_name = "structures/target-witnesses.csv"
    w_fields, all_witnesses = csv_rows(witness_name)
    witnesses = [r for r in all_witnesses if r["accession"] in accessions]
    witness_pdb = {r["pdb_id"] for r in witnesses}
    for r in witnesses:
        key = r["accession"], r["pdb_id"], r["target_author_chain"]
        r["n_experimental_series"] = str(accessions[r["accession"]])
        r["matching_measured_keys_within_5A_of_witness_chain"] = "|".join(sorted(witness_keys[key]))
    write_csv(witness_name, w_fields, witnesses)
    filtered("structures/coordinate-sha256.csv", lambda r: r["id"] in witness_pdb)
    for pdb in {r["pdb_id"] for r in all_witnesses} - witness_pdb:
        if not re.fullmatch(r"[0-9A-Z]{4}", pdb):
            raise ValueError(f"Unexpected PDB identifier {pdb!r}")
        for target in (ROOT / "structures/mmcif" / (pdb + ".cif.gz"),
                       ROOT / "structures/download-receipts" / (pdb + ".json")):
            target.unlink(missing_ok=True)

    per_series = defaultdict(set)
    for sid, key in pairs:
        per_series[sid].add(key)
    tier = defaultdict(set)
    evidence = defaultdict(set)
    for r in labs:
        tier[r["attribution_tier"]].update(per_series[r["series_id"]])
        evidence[r["evidence"]].update(per_series[r["series_id"]])
    tiers = Counter(r["attribution_tier"] for r in labs)
    groups = Counter(r["laboratory"] for r in labs)
    write_json(f"{LAB}/summary.json", {
        "series": len(series), "series_attributed": len(labs), "series_unassigned": groups.get("", 0),
        "unique_institutions_or_groups": len(groups), "unique_ligands_attributed": len(keys),
        "tiers": {name: {"series": n, "distinct_ligands": len(tier[name])} for name, n in tiers.items()},
        "evidence_classes": {name: {"series": n, "distinct_ligands": len(evidence[name])}
                             for name, n in Counter(r["evidence"] for r in labs).most_common()},
        "top_25_institutions_or_groups": [{"name": name, "series": n} for name, n in groups.most_common(25)],
    })

    build = read_json("provenance/build.json")
    metrics = dict(series=len(series), ligands=len(keys), pairs=len(pairs), measurements=len(measures),
                   accessions=len(accessions), prediction_template_rows=len(pairs))
    direct = tiers["direct_measurement_evidence"]
    congeneric = [r for r in series if r["congeneric"] == "1"]
    congener = dict(series=len(congeneric), pairs=sum(int(r["n"]) for r in congeneric), ligands=len(htl))
    build["counts"].update(
        metrics, congeneric=congener, hit_to_lead=congener, direct_measurement_evidence_series=direct,
        experimental_3d_contact_series=contact_summary["matched_series"],
        doi_blanks=sum(not r["doi"] for r in series), doi_present=sum(bool(r["doi"]) for r in series),
        endpoints={name: dict(Counter(r["endpoint"] for r in table))
                   for name, table in (("series", series), ("pairs", affinity))},
        small_descriptive_series=sum(r["small_descriptive"] == "1" for r in series),
        spans_100_fold_series=sum(r["spans_100_fold"] == "1" for r in series),
        url_populated={k: sum(bool(r[k]) for r in series) for k in build["counts"]["url_populated"]},
        excluded_measurement_teams=dict(series_removed=len(retired), pairs_removed=sum(int(r["n"]) for r in retired)),
    )
    for path, key in ((SERIES, "series"), (AFFINITIES, "pairs"), ("data/measurements.csv.gz", "measurements"),
                      ("data/ligands.csv.gz", "ligands"), ("prediction-template.csv", "pairs")):
        build["outputs"][path]["rows"] = metrics[key]
    build["xray_witness"].update(
        unique_pdb_chains=len({(r["pdb_id"], r["target_author_chain"]) for r in witnesses}),
        unique_pdbs=len(witness_pdb),
        condition_status_counts={k: dict(Counter(r[k] for r in series))
                                 for k in ("binding_site_domain_status", "physical_measurement_site_status")},
    )
    write_json("provenance/build.json", build)
    audit = read_json("provenance/verification-audit.json")
    audit["chemical_identity_audit"].update(
        unique_ligands=len(keys), series=len(series), uniprot_accessions=len(accessions),
        ligand_series_medians=len(pairs), accepted_chembl_measurements=len(measures),
        assay_ids=len({r["source_assay"] for r in series}), source_documents=len({r["document"] for r in series}),
        published_2d_molfiles_matching_source_inchikey=len(keys),
        ligand_source_smiles_sha256=sha256((ROOT / "data/ligands.csv.gz").read_bytes()).hexdigest(),
        observation_keys_values_sha256=sha256((ROOT / AFFINITIES).read_bytes()).hexdigest(),
        hash_basis="SHA-256 of current compressed ligand and reference CSV files",
    )
    audit["structural_audit"].update(
        checked_witness_xray_mmcif_files=len(witness_pdb),
        witness_target_chains=build["xray_witness"]["unique_pdb_chains"],
        series_with_experimental_3d_ligand_contact=contact_summary["matched_series"],
        distinct_ligands_within_5A_of_target=contact_summary["within_5A_matching_full_keys"],
        verified_experimental_3d_ligand_pairs=len(observed),
        verified_experimental_3d_distinct_ligands=summary["verified_distinct_compounds"],
    )
    audit["laboratory_attribution_audit"].update(
        series_attributed=len(labs), series_unassigned=groups.get("", 0),
        unique_institutions_or_groups=len(groups), direct_measurement_evidence_series=direct,
        source_institution_evidence_series=tiers["source_institution_evidence"],
        excluded_measurement_team_series=len(retired),
    )
    audit["scorer_audit"]["template_rows"] = len(pairs)
    write_json("provenance/verification-audit.json", audit)
    print(json.dumps({**metrics, "retired": len(retired), "witnesses": len(witness_pdb)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
