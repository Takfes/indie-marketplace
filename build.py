#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["pyyaml"]
# ///
"""
build.py — Builds Claude Code plugins from bundles.yaml.

Usage:
  ./build.py              # build all plugins (community skills use cached content)
  ./build.py --fetch      # re-fetch all community skills from upstream, then build
  ./build.py --fetch-only # re-fetch community skills only, skip build
  ./build.py --plugin skillcraft  # build a single named plugin only

How it works:
  source: local     → copies skills/<name>/ into the plugin (full directory)
  source: community → git clone repo into a tmpdir, copy skill subdir into plugin
                      Uses cached plugin content if already built, unless --fetch.
  plugin `hooks:`   → same community fetch, but copies a hooks/ directory
                      verbatim into the plugin instead of a skill.
  plugin `vendor:`  → whole-plugin vendoring: clones a third-party repo
                      and copies one of its plugin directories verbatim
                      into this plugin's root (manifest, LICENSE, NOTICE
                      and all), optionally pinned to a ref. Skips the
                      usual skill/hooks dispatch and
                      plugin.json owner-stamping.
  plugin `link:`    → nothing is built; marketplace.json points at a pinned
                      commit of the author's repo.
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import yaml

# ---------------------------------------------------------------------------
ROOT = Path(__file__).parent
SKILLS_DIR = ROOT / "skills"
PLUGINS_DIR = ROOT / "plugins"
BUNDLES_FILE = ROOT / "bundles.yaml"
MARKETPLACE_FILE = ROOT / ".claude-plugin" / "marketplace.json"

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"


def ok(msg: str) -> None:
    print(f"  {GREEN}✓{RESET} {msg}")


def warn(msg: str) -> None:
    print(f"  {YELLOW}⚠{RESET} {msg}")


def err(msg: str) -> None:
    print(f"  {RED}✗{RESET} {msg}")


def load_config() -> dict:
    with open(BUNDLES_FILE) as f:
        return yaml.safe_load(f)


# ---------------------------------------------------------------------------
# Skill builders
# ---------------------------------------------------------------------------

def build_local_skill(skill: dict, plugin_dir: Path) -> None:
    """Copy a local skill directory (full contents) into the plugin."""
    name = skill["name"]
    src = SKILLS_DIR / name
    dst = plugin_dir / name

    if not src.exists():
        err(f"{name} — local source not found: {src}")
        sys.exit(1)

    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
        dirs_exist_ok=True,
    )
    ok(f"{name}  (local)")


def _find_skill_in_clone(tmpdir: Path, name: str, path: str) -> Path | None:
    """
    Locate a skill directory inside a git clone.

    Tries in order:
      1. Exact path match: tmpdir / path
      2. Fuzzy match: any directory containing SKILL.md whose normalized name
         (lowercase, spaces/underscores → hyphens) equals the skill name.
    """
    exact = tmpdir / path
    if (exact / "SKILL.md").exists():
        return exact

    normalized_name = name.lower().replace(" ", "-").replace("_", "-")
    for skill_md in tmpdir.rglob("SKILL.md"):
        dir_name = skill_md.parent.name.lower().replace(" ", "-").replace("_", "-")
        if dir_name == normalized_name:
            return skill_md.parent

    return None


def fetch_community_skill_group(skill: dict, plugin_dir: Path) -> None:
    """
    Fetch every skill directory found directly under a wildcard `path`.

    Triggered when bundles.yaml's `path` ends in `/*` (or is just `*` for
    the repo root). Every immediate subdirectory under that path containing
    a SKILL.md is copied into the plugin as its own skill, named after its
    folder — one clone covers the whole group.

    Unlike single-skill entries, group entries always re-clone: there is no
    way to know what's inside the folder (and thus decide what's "cached")
    without cloning first.
    """
    label = skill["name"]
    repo = skill.get("repo", "").strip()
    raw_path = skill.get("path", "").strip()
    parent = raw_path.rstrip("/")[:-1].rstrip("/")  # strip trailing "*"

    if not repo:
        err(f"{label} — community skill missing `repo:` in bundles.yaml")
        sys.exit(1)

    print(f"  Cloning {repo} (group: {parent or '.'}) ...")
    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = Path(tmpdir_str)
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo, str(tmpdir)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            err(f"{label} — git clone failed")
            if result.stderr.strip():
                err(f"  {result.stderr.strip()}")
            sys.exit(1)

        base = tmpdir / parent if parent else tmpdir
        if not base.is_dir():
            err(f"{label} — group path '{parent}' not found in {repo}")
            sys.exit(1)

        found = sorted(
            d for d in base.iterdir() if d.is_dir() and (d / "SKILL.md").exists()
        )
        if not found:
            err(f"{label} — no SKILL.md found directly under '{parent}' in {repo}")
            sys.exit(1)

        for src in found:
            skill_name = src.name
            dest = plugin_dir / skill_name
            shutil.copytree(
                src,
                dest,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".git"),
                dirs_exist_ok=True,
            )
            (dest / "SOURCE.md").write_text(
                f"# Source\n\n"
                f"- **Repo:** {repo}\n"
                f"- **Path:** `{parent}/{skill_name}`\n"
                f"- **Fetched:** {date.today()}\n",
                encoding="utf-8",
            )
            ok(f"{skill_name}  (community, fetched via group '{label}')")


def fetch_community_skill(skill: dict, plugin_dir: Path, fetch: bool) -> None:
    """
    Fetch a community skill by git-cloning its repo and copying the skill
    subdirectory directly into the plugin.

    bundles.yaml fields:
      repo  — GitHub (or any git) URL to clone
      path  — subdirectory inside the repo (defaults to skill name).
              End path in "/*" (or use "*" alone) to fetch every skill
              directory found directly under it instead of a single skill —
              see fetch_community_skill_group.
      notices — licence/notice files, relative to the repo root, to copy into
              the skill folder (for upstreams that keep them outside `path`)

    No CLI tool dependency. No intermediate cache location. Files land exactly
    at plugins/<plugin>/<skill>/ — nothing in between.
    """
    name = skill["name"]
    raw_path = skill.get("path", name).strip()
    if raw_path.rstrip("/") == "*" or raw_path.rstrip("/").endswith("/*"):
        fetch_community_skill_group(skill, plugin_dir)
        return

    dest = plugin_dir / name
    already_cached = (dest / "SKILL.md").exists()

    if already_cached and not fetch:
        ok(f"{name}  (community, cached — run --fetch to update)")
        return

    repo = skill.get("repo", "").strip()
    path = raw_path

    if not repo:
        err(f"{name} — community skill missing `repo:` in bundles.yaml")
        sys.exit(1)

    print(f"  Cloning {repo} ...")
    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = Path(tmpdir_str)
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo, str(tmpdir)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            if already_cached:
                warn(f"{name} — clone failed, using cached copy")
                if result.stderr.strip():
                    warn(f"  {result.stderr.strip()}")
                return
            err(f"{name} — git clone failed")

            if result.stderr.strip():
                err(f"  {result.stderr.strip()}")
            sys.exit(1)

        src = _find_skill_in_clone(tmpdir, name, path)
        if src is None:
            top_level = [d.name for d in tmpdir.iterdir() if d.is_dir() and not d.name.startswith(".")]
            err(f"{name} — path '{path}' not found in {repo}")
            err(f"  Top-level dirs: {top_level}")
            sys.exit(1)

        shutil.copytree(
            src,
            dest,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".git"),
            dirs_exist_ok=True,
        )

        for notice in skill.get("notices", []):
            if not (tmpdir / notice).is_file():
                err(f"{name} — notice file '{notice}' not found in {repo}")
                sys.exit(1)
            shutil.copy2(tmpdir / notice, dest / Path(notice).name)

    (dest / "SOURCE.md").write_text(
        f"# Source\n\n"
        f"- **Repo:** {repo}\n"
        f"- **Path:** `{path}`\n"
        f"- **Fetched:** {date.today()}\n",
        encoding="utf-8",
    )
    ok(f"{name}  (community, fetched)")


def fetch_community_hooks(hooks_cfg: dict, plugin_dir: Path, fetch: bool) -> None:
    """
    Fetch a plugin's hooks/ directory by git-cloning its repo and copying
    the hooks subdirectory verbatim into the plugin.

    bundles.yaml fields (under a plugin's `hooks:` block):
      repo  — git URL to clone
      path  — subdirectory inside the repo (defaults to "hooks")

    Cache-aware like a single community skill: skips re-cloning if the
    plugin already has a populated hooks/ directory, unless fetch=True.
    """
    repo = hooks_cfg.get("repo", "").strip()
    path = hooks_cfg.get("path", "hooks").strip()
    dest = plugin_dir / "hooks"
    already_cached = dest.is_dir() and any(dest.iterdir())

    if already_cached and not fetch:
        ok("hooks  (community, cached — run --fetch to update)")
        return

    if not repo:
        err("hooks — plugin's `hooks:` block missing `repo:` in bundles.yaml")
        sys.exit(1)

    print(f"  Cloning {repo} (hooks) ...")
    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = Path(tmpdir_str)
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo, str(tmpdir)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            if already_cached:
                warn("hooks — clone failed, using cached copy")
                if result.stderr.strip():
                    warn(f"  {result.stderr.strip()}")
                return
            err("hooks — git clone failed")
            if result.stderr.strip():
                err(f"  {result.stderr.strip()}")
            sys.exit(1)

        src = tmpdir / path
        if not src.is_dir():
            err(f"hooks — path '{path}' not found in {repo}")
            sys.exit(1)

        shutil.copytree(
            src,
            dest,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".git"),
            dirs_exist_ok=True,
        )

    (dest / "SOURCE.md").write_text(
        f"# Source\n\n"
        f"- **Repo:** {repo}\n"
        f"- **Path:** `{path}`\n"
        f"- **Fetched:** {date.today()}\n",
        encoding="utf-8",
    )
    ok("hooks  (community, fetched)")


def fetch_vendor_plugin(vendor_cfg: dict, plugin_dir: Path, fetch: bool) -> None:
    """
    Vendor an entire third-party plugin: git-clone its repo and copy one of
    its plugin directories verbatim into this plugin's root — manifest,
    LICENSE, NOTICE, and all — unlike fetch_community_skill/
    fetch_community_hooks, which fetch at skill/hooks granularity into a
    fixed subfolder.

    bundles.yaml fields (under a plugin's `vendor:` block):
      repo — git URL to clone
      path — subdirectory inside the repo containing the plugin
      ref  — optional git tag/branch/sha to pin to (omit to track the
             default branch)

    Cache-aware like the other fetchers: skips re-cloning if the plugin's
    own .claude-plugin/plugin.json is already present, unless fetch=True.
    """
    repo = vendor_cfg.get("repo", "").strip()
    path = vendor_cfg.get("path", "").strip()
    ref = vendor_cfg.get("ref", "").strip()
    ref_label = f" @ {ref}" if ref else ""

    source_file = plugin_dir / "SOURCE.md"
    already_cached = (plugin_dir / ".claude-plugin" / "plugin.json").exists()
    # A changed pin in bundles.yaml re-fetches without needing --fetch.
    pin_changed = bool(ref) and source_file.exists() and (
        f"- **Ref:** {ref}\n" not in source_file.read_text(encoding="utf-8")
    )
    if already_cached and not fetch and not pin_changed:
        ok("vendored plugin  (cached — run --fetch to update)")
        return

    if not repo or not path:
        err("vendor — plugin's `vendor:` block missing `repo:` or `path:` in bundles.yaml")
        sys.exit(1)

    print(f"  Cloning {repo}{ref_label} (vendor: {path}) ...")
    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = Path(tmpdir_str)
        clone_cmd = ["git", "clone", "--depth", "1"]
        if ref:
            clone_cmd += ["--branch", ref]
        clone_cmd += [repo, str(tmpdir)]
        result = subprocess.run(clone_cmd, capture_output=True, text=True)

        if result.returncode != 0 and ref:
            # `ref` may be a bare sha, which a shallow --branch clone can't
            # resolve — fall back to a full clone and an explicit checkout.
            result = subprocess.run(
                ["git", "clone", repo, str(tmpdir)], capture_output=True, text=True
            )
            if result.returncode == 0:
                result = subprocess.run(
                    ["git", "-C", str(tmpdir), "checkout", ref],
                    capture_output=True,
                    text=True,
                )

        if result.returncode != 0:
            if already_cached:
                warn("vendor — clone failed, using cached copy")
                if result.stderr.strip():
                    warn(f"  {result.stderr.strip()}")
                return
            err("vendor — git clone failed")
            if result.stderr.strip():
                err(f"  {result.stderr.strip()}")
            sys.exit(1)

        src = tmpdir / path
        if not src.is_dir():
            err(f"vendor — path '{path}' not found in {repo}")
            sys.exit(1)

        include = vendor_cfg.get("include") or ["."]
        notices = vendor_cfg.get("notices", [])
        for item in [src / i for i in include] + [tmpdir / n for n in notices]:
            if not item.exists():
                err(f"vendor — '{item.relative_to(tmpdir)}' not found in {repo}")
                sys.exit(1)

        # Start empty, so a file upstream renamed or removed doesn't linger.
        shutil.rmtree(plugin_dir, ignore_errors=True)
        plugin_dir.mkdir(parents=True)

        ignore = shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".git")
        for item in include:
            if (src / item).is_dir():
                shutil.copytree(src / item, plugin_dir / item, ignore=ignore, dirs_exist_ok=True)
            else:
                (plugin_dir / item).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src / item, plugin_dir / item)
        for notice in notices:
            shutil.copy2(tmpdir / notice, plugin_dir / Path(notice).name)

    changes = _adjust_vendored_manifest(vendor_cfg, plugin_dir)

    source_file.write_text(
        f"# Source\n\n"
        f"- **Repo:** {repo}\n"
        f"- **Path:** `{path}`\n"
        f"- **Ref:** {ref or '(default branch)'}\n"
        f"- **Fetched:** {date.today()}\n"
        + "".join(f"- **Changed here:** {c}\n" for c in changes),
        encoding="utf-8",
    )
    ok(f"vendored plugin  (fetched from {repo}{ref_label})")


def _adjust_vendored_manifest(vendor_cfg: dict, plugin_dir: Path) -> list[str]:
    """
    The only edits made to a vendored plugin, both in its plugin.json:

      unversioned: true  — drop the author's version, so Claude Code versions
                           the plugin by git commit and every change we merge
                           reaches installed copies.
      defaults: {k: v}   — override a userConfig option's default.

    Returns one line per change, recorded in SOURCE.md.
    """
    unversioned = vendor_cfg.get("unversioned", False)
    defaults = vendor_cfg.get("defaults", {})
    if not unversioned and not defaults:
        return []

    manifest_file = plugin_dir / ".claude-plugin" / "plugin.json"
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    changes = []
    if unversioned and manifest.pop("version", None):
        changes.append("removed `version` from plugin.json")
    for key, value in defaults.items():
        option = manifest.get("userConfig", {}).get(key)
        if option is None:
            err(f"vendor — no userConfig option '{key}' to set a default for")
            sys.exit(1)
        option["default"] = value
        changes.append(f"userConfig `{key}` defaults to `{value}`")
    manifest_file.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return changes


# ---------------------------------------------------------------------------
# Plugin builder
# ---------------------------------------------------------------------------

def build_plugin(plugin: dict, owner: dict, fetch: bool, fetch_only: bool = False) -> None:
    """
    Build a plugin directory from its skill (and optional hooks) definitions.

    fetch_only=True  → only re-fetch community content; skip local copy and manifests.
    fetch=True       → re-fetch community content from upstream before copying.
    """
    name = plugin["name"]
    if plugin.get("link"):
        return  # only a marketplace entry; see _plugin_manifest_entry
    plugin_dir = PLUGINS_DIR / plugin.get("dir", name)
    claude_plugin_dir = plugin_dir / ".claude-plugin"

    action = "Fetching community skills in" if fetch_only else "Building plugin"
    print(f"\n{BOLD}{action}: {name}{RESET}")

    plugin_dir.mkdir(parents=True, exist_ok=True)

    vendor_cfg = plugin.get("vendor")
    if vendor_cfg:
        # Vendored plugins own their entire tree (including plugin.json,
        # LICENSE, NOTICE) — skip skill/hooks dispatch and
        # this repo's usual owner-stamping of plugin.json.
        fetch_vendor_plugin(vendor_cfg, plugin_dir, fetch=fetch or fetch_only)
        return

    skills_dir = plugin_dir / "skills"
    claude_plugin_dir.mkdir(exist_ok=True)
    skills_dir.mkdir(exist_ok=True)

    for skill in plugin.get("skills", []):
        source = skill.get("source", "local")
        if source == "local":
            if not fetch_only:
                build_local_skill(skill, skills_dir)
        elif source == "community":
            fetch_community_skill(skill, skills_dir, fetch=fetch or fetch_only)
        else:
            err(f"{skill['name']} — unknown source type: {source}")
            sys.exit(1)

    hooks_cfg = plugin.get("hooks")
    if hooks_cfg:
        source = hooks_cfg.get("source", "community")
        if source == "community":
            fetch_community_hooks(hooks_cfg, plugin_dir, fetch=fetch or fetch_only)
        else:
            err(f"{name} — unknown hooks source type: {source}")
            sys.exit(1)

    if fetch_only:
        return

    # No default version: without one, Claude Code versions the plugin by git
    # commit, so installed copies pick up every change.
    plugin_json = {
        "name": name,
        "description": plugin.get("description", ""),
        **_version_field(plugin),
        "author": owner,
    }
    if plugin.get("dependencies"):
        plugin_json["dependencies"] = plugin["dependencies"]
    (claude_plugin_dir / "plugin.json").write_text(
        json.dumps(plugin_json, indent=2) + "\n", encoding="utf-8"
    )
    ok("plugin.json")


# ---------------------------------------------------------------------------
# Marketplace manifest
# ---------------------------------------------------------------------------

def _version_field(p: dict) -> dict:
    return {"version": p["version"]} if p.get("version") else {}


def _plugin_manifest_entry(p: dict, bundle: str | None = None) -> dict:
    """Build a single plugin entry for marketplace.json."""
    link = p.get("link")
    if link:
        source = {"source": "git-subdir", **{k: link[k] for k in ("url", "path", "sha")}}
    else:
        source = f"./plugins/{p.get('dir', p['name'])}"
    description = p.get("description", "")
    if bundle:  # say so in the /plugin list, where bundles aren't grouped
        description = f"Part of {bundle}: {description[:1].lower()}{description[1:]}"
    return {
        "name": p["name"],
        "description": description,
        **_version_field(p),
        "source": source,
    }


def write_marketplace(config: dict) -> None:
    MARKETPLACE_FILE.parent.mkdir(exist_ok=True)
    mp = config["marketplace"]
    plugins = config.get("plugins", [])

    bundle_of = {
        d: p["name"]
        for p in plugins
        if not any(p.get(k) for k in ("skills", "hooks", "vendor"))
        for d in p.get("dependencies", [])
    }
    manifest = {
        "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
        "name": mp["name"],
        "description": mp.get("description", ""),
        "owner": mp["owner"],
        "plugins": [_plugin_manifest_entry(p, bundle_of.get(p["name"])) for p in plugins],
        **({"renames": mp["renames"]} if mp.get("renames") else {}),
    }

    MARKETPLACE_FILE.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    ok("marketplace.json")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build Claude Code plugins from bundles.yaml",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  ./build.py                          build all, use cached community skills\n"
            "  ./build.py --fetch                  re-fetch community, then build all\n"
            "  ./build.py --fetch-only             re-fetch community only, skip build\n"
            "  ./build.py --plugin skillcraft       build one plugin, use cache\n"
            "  ./build.py --plugin skillcraft --fetch       fetch + build one plugin\n"
            "  ./build.py --plugin skillcraft --fetch-only  fetch community for one plugin\n"
        ),
    )
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="Re-fetch community skills from upstream, then build",
    )
    parser.add_argument(
        "--fetch-only",
        action="store_true",
        dest="fetch_only",
        help="Re-fetch community skills only — skip local skill copy and manifest generation",
    )
    parser.add_argument(
        "--plugin",
        metavar="NAME",
        help="Operate on one named plugin only",
    )
    args = parser.parse_args()

    config = load_config()
    plugins = config.get("plugins", [])

    if args.plugin:
        plugins = [p for p in plugins if p["name"] == args.plugin]
        if not plugins:
            err(f"No plugin named '{args.plugin}' in bundles.yaml")
            sys.exit(1)

    PLUGINS_DIR.mkdir(exist_ok=True)

    owner = config["marketplace"].get("owner", {})
    for plugin in plugins:
        build_plugin(plugin, owner=owner, fetch=args.fetch, fetch_only=args.fetch_only)

    if not args.fetch_only:
        print(f"\n{BOLD}Writing marketplace manifest{RESET}")
        write_marketplace(config)
        print(f"\n{GREEN}{BOLD}✓ Build complete.{RESET}")
    else:
        print(f"\n{GREEN}{BOLD}✓ Community skills fetched.{RESET}")


if __name__ == "__main__":
    main()
