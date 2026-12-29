#!/usr/bin/env python3
"""Manage a VIP superproject without duplicating the pinned flow or its gates."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "common_env" / "catalog.json"
DEFAULT_FLOW = ROOT.parent / "VLSIT_ASIC_VIP_DESIGN_AI_FLOW"
LAYOUT = ("spec", "hdl", "uvm/seq", "base", "selftest/tests",
          "examples/quickstart", "examples/passive", "sim")


def git(repo, *args):
    return subprocess.check_output(
        ["git", "--no-optional-locks", "-C", str(repo), *args], text=True
    ).strip()


def catalog(path=CONFIG):
    config = json.loads(path.read_text(encoding="utf-8"))
    tags = {}
    ids = set()
    for row in config["vips"]:
        tag, code = row["tag"], row["id"]
        if not re.fullmatch(r"[a-z][a-z0-9]{1,7}", tag) or tag in tags:
            raise ValueError(f"Invalid or duplicate VIP tag: {tag}")
        if not re.fullmatch(r"[0-9]{3}", code) or code in ids or not row["protocol"].strip():
            raise ValueError(f"Invalid catalog entry: {row}")
        ids.add(code)
        tags[tag] = row
    if not tags or not re.fullmatch(r"[0-9a-f]{40}", config["flow"]["commit"]):
        raise ValueError("Missing catalog or invalid flow pin")
    return config["flow"], tags


def links(tags):
    pins = {}
    for line in git(ROOT, "ls-files", "--stage").splitlines():
        if line.startswith("160000 "):
            meta, path = line.split("\t", 1)
            if not path.endswith("_vip") or path[:-4] not in tags:
                raise ValueError(f"Unregistered submodule: {path}")
            pins[path[:-4]] = meta.split()[1]
    return pins


def scaffold(path):
    # Empty directories are local conveniences. Never modify a populated VIP.
    if path.is_symlink() or (path.exists() and any(
            p.is_symlink() or not p.is_dir() for p in path.rglob("*"))):
        raise ValueError(f"Refusing to modify populated or linked directory: {path}")
    for name in LAYOUT:
        (path / name).mkdir(parents=True, exist_ok=True)


def check_module(path, tag, commit):
    if not (path / ".git").exists() or git(path, "rev-parse", "HEAD") != commit:
        raise ValueError(f"{path.name}: missing checkout or wrong commit")
    if git(path, "status", "--porcelain"):
        raise ValueError(f"{path.name}: checkout has local changes")
    files = [
        "README.md", "CHANGELOG.md", f"spec/{tag}_vip_spec.md",
        "spec/requirements.csv", "spec/decisions.md", "spec/vip_config.json",
        f"hdl/{tag}_defines.svh", f"hdl/{tag}_chk_pkg.sv", f"hdl/{tag}_checker.sv",
        f"hdl/{tag}_if.sv", f"uvm/{tag}_vip_pkg.sv", f"uvm/{tag}_cfg.svh",
        f"uvm/{tag}_item.svh", f"uvm/{tag}_monitor.svh", f"uvm/{tag}_coverage.svh",
        f"uvm/{tag}_agent.svh", f"selftest/{tag}_st_pkg.sv", f"selftest/{tag}_st_tb_top.sv",
        f"selftest/{tag}_counterpart.svh", f"selftest/{tag}_st_test_base.svh",
        "selftest/regression.list", f"sim/{tag}_vip.f", f"sim/{tag}_vip_lint.f",
        "sim/quickstart.f", "sim/passive.f", "sim/selftest.f", "sim/run.py",
    ]
    missing = [f for f in files if not (path / f).is_file() or not (path / f).stat().st_size]
    # Sequences, drivers, transaction checker and profiles depend on the locked spec.
    for folder in ("base", "selftest/tests", "examples/quickstart", "examples/passive"):
        if not any(p.is_file() and p.stat().st_size for p in (path / folder).rglob("*")):
            missing.append(folder)
    if missing:
        raise ValueError(f"{path.name}: missing or empty: {', '.join(missing)}")


def flow_cli(pin):
    flow = Path(os.environ.get("VLSIT_VIP_FLOW", DEFAULT_FLOW)).resolve()
    cli = flow / "shared/scripts/vip.py"
    if not cli.is_file() or git(flow, "rev-parse", "HEAD") != pin["commit"]:
        raise ValueError(f"Expected {pin['repository']} at {pin['commit']} in {flow}")
    if git(flow, "status", "--porcelain"):
        raise ValueError("Review changes in the flow checkout before use")
    return cli


def outside_sources(location, flow):
    work = Path(location).expanduser().resolve()
    if work.is_relative_to(ROOT) or work.is_relative_to(flow):
        raise ValueError("Use an output directory outside both source trees (VFIL-03)")
    return work


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "bootstrap", "check", "checkout"):
        commands.add_parser(name)
    init = commands.add_parser("init", help="create a numbered R0 run with the pinned flow")
    init.add_argument("tag")
    init.add_argument("--root", required=True)
    status = commands.add_parser("next", help="show the next action for an external run")
    status.add_argument("--run", required=True)
    sim = commands.add_parser("sim", help="dispatch a pinned VIP's simulator runner")
    sim.add_argument("tag")
    sim.add_argument("--out", required=True)
    sim.add_argument("args", nargs="*")
    a = parser.parse_args()
    pin, tags = catalog()
    pins = links(tags)
    if hasattr(a, "tag") and a.tag not in tags:
        parser.error(f"Unknown tag {a.tag}. Use list to see the catalog.")
    if a.command == "list":
        for tag, row in tags.items():
            print(f"{row['id']}  {tag + '_vip':16} {row['protocol']:22} {pins.get(tag, 'PLANNED')}")
    elif a.command == "bootstrap":
        for tag in tags.keys() - pins.keys():
            scaffold(ROOT / f"{tag}_vip")
        print(f"Prepared {len(tags) - len(pins)} empty layouts. No design or gate changes.")
    elif a.command == "checkout":
        if not pins:
            print("No pinned VIPs to check out.")
            return 0
        subprocess.run(["git", "-C", str(ROOT), "submodule", "update", "--init",
                        "--checkout", "--", *(f"{tag}_vip" for tag in pins)], check=True)
    elif a.command == "check":
        flow_cli(pin)
        for tag, sha in pins.items():
            check_module(ROOT / f"{tag}_vip", tag, sha)
        for tag in tags.keys() - pins.keys():
            path = ROOT / f"{tag}_vip"
            if path.is_symlink() or any(p.is_file() or p.is_symlink() for p in path.rglob("*")):
                raise ValueError(f"{path.name}: unpinned source in planned slot")
        print(f"Flow {pin['commit'][:12]}, {len(tags)} entries, {len(pins)} pinned. "
              "Structure only. No qualification result.")
    elif a.command in ("init", "next"):
        cli = flow_cli(pin)
        work = outside_sources(a.root if a.command == "init" else a.run, cli.parents[2])
        if a.command == "init":
            args = ["init", str(work), a.tag]
        else:
            if not (work / "vip_state.json").is_file():
                raise ValueError(f"Missing run state in {work}")
            args = ["--run", str(work), "next"]
        return subprocess.run([sys.executable, "-B", str(cli), *args]).returncode
    elif a.command == "sim":
        if a.tag not in pins:
            raise ValueError(f"{a.tag}_vip is PLANNED. No simulator or qualification evidence.")
        path = ROOT / f"{a.tag}_vip"
        check_module(path, a.tag, pins[a.tag])
        work = outside_sources(a.out, flow_cli(pin).parents[2])
        work.mkdir(parents=True, exist_ok=True)
        return subprocess.run([sys.executable, "-B", str(path / "sim/run.py"), *a.args],
                              cwd=work).returncode
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Error: {error}")
