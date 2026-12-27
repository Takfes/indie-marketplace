import json
import subprocess
from pathlib import Path


def write_bundles(project: Path, yaml_text: str) -> None:
    (project / "bundles.yaml").write_text(yaml_text)


def run_build(project: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(project / "build.py"), *args],
        cwd=project,
        capture_output=True,
        text=True,
    )


def test_local_skill_is_copied_and_nothing_else_is_generated(project):
    skill = project / "skills" / "hello"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("hi")
    write_bundles(
        project,
        """
marketplace:
  name: test
  owner: { name: tester }
plugins:
  - name: alpha
    skills:
      - name: hello
        source: local
""",
    )
    result = run_build(project)
    assert result.returncode == 0, result.stderr
    built = sorted(
        str(f.relative_to(project / "plugins/alpha"))
        for f in (project / "plugins/alpha").rglob("*")
        if f.is_file()
    )
    assert built == [".claude-plugin/plugin.json", "skills/hello/SKILL.md"]


def test_version_is_written_only_when_bundles_yaml_sets_one(project):
    # A version Claude Code can't see changing means installed plugins never
    # update, so build.py must not invent one.
    write_bundles(
        project,
        """
marketplace:
  name: test
  owner: { name: tester }
plugins:
  - name: unpinned
  - name: pinned
    version: "1.2.3"
""",
    )
    result = run_build(project)
    assert result.returncode == 0, result.stderr
    market = json.loads((project / ".claude-plugin/marketplace.json").read_text())
    entries = {p["name"]: p for p in market["plugins"]}
    assert "version" not in entries["unpinned"]
    assert entries["pinned"]["version"] == "1.2.3"
    for name, entry in entries.items():
        manifest = json.loads((project / f"plugins/{name}/.claude-plugin/plugin.json").read_text())
        assert manifest.get("version") == entry.get("version")


def test_community_notices_are_copied_from_the_repo_root(project):
    upstream = project / "upstream"
    skill = upstream / "skills" / "hello"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("hi")
    (upstream / "LICENSE").write_text("terms")
    git = ["git", "-C", str(upstream), "-c", "user.name=t", "-c", "user.email=t@t"]
    for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "x"]):
        subprocess.run(git + args, check=True)
    write_bundles(
        project,
        f"""
marketplace:
  name: test
  owner: {{ name: tester }}
plugins:
  - name: alpha
    skills:
      - name: hello
        source: community
        repo: "{upstream}"
        path: "skills/hello"
        notices: ["LICENSE"]
""",
    )
    result = run_build(project)
    assert result.returncode == 0, result.stdout
    assert (project / "plugins/alpha/skills/hello/LICENSE").read_text() == "terms"


def test_vendor_copies_the_included_files_and_adjusts_the_manifest(project):
    upstream = project / "upstream"
    (upstream / "mod/.claude-plugin").mkdir(parents=True)
    (upstream / "mod/.claude-plugin/plugin.json").write_text(
        json.dumps(
            {"name": "m", "version": "9.0.0", "userConfig": {"work": {"default": "on"}}}
        )
    )
    (upstream / "mod/hooks.ts").write_text("code")
    (upstream / "mod/demo.gif").write_text("big")
    (upstream / "LICENSE").write_text("terms")
    git = ["git", "-C", str(upstream), "-c", "user.name=t", "-c", "user.email=t@t"]
    for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "x"]):
        subprocess.run(git + args, check=True)
    sha = subprocess.run(
        git + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()

    write_bundles(
        project,
        f"""
marketplace:
  name: test
  owner: {{ name: tester }}
plugins:
  - name: m
    dir: mods/m
    vendor:
      repo: "{upstream}"
      path: "mod"
      ref: "{sha}"
      include: [.claude-plugin/plugin.json, hooks.ts]
      notices: [LICENSE]
      unversioned: true
      defaults: {{ work: "off" }}
""",
    )
    result = run_build(project)
    assert result.returncode == 0, result.stdout + result.stderr
    built = project / "plugins/mods/m"
    assert sorted(f.name for f in built.rglob("*") if f.is_file()) == [
        "LICENSE",
        "SOURCE.md",
        "hooks.ts",
        "plugin.json",
    ]
    manifest = json.loads((built / ".claude-plugin/plugin.json").read_text())
    assert "version" not in manifest
    assert manifest["userConfig"]["work"]["default"] == "off"
    market = json.loads((project / ".claude-plugin/marketplace.json").read_text())
    assert market["plugins"][0]["source"] == "./plugins/mods/m"


def test_link_and_bundle_entries(project):
    write_bundles(
        project,
        """
marketplace:
  name: test
  owner: { name: tester }
  renames: { old-pack: pack }
plugins:
  - name: pack
    dependencies: [far]
  - name: far
    link: { url: "https://example.com/r", path: "plugins/far", sha: "abc" }
""",
    )
    result = run_build(project)
    assert result.returncode == 0, result.stdout + result.stderr
    manifest = json.loads((project / "plugins/pack/.claude-plugin/plugin.json").read_text())
    assert manifest["dependencies"] == ["far"]
    assert not (project / "plugins/far").exists()
    market = json.loads((project / ".claude-plugin/marketplace.json").read_text())
    assert market["renames"] == {"old-pack": "pack"}
    assert market["plugins"][1]["description"].startswith("Part of pack: ")
    assert market["plugins"][1]["source"] == {
        "source": "git-subdir",
        "url": "https://example.com/r",
        "path": "plugins/far",
        "sha": "abc",
    }
