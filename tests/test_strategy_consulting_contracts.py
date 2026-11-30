"""Structural and reliability-contract checks for pm-strategy-consulting.

These tests do not evaluate model output quality. They protect the plugin's
inventory, the inline reliability contract in every skill, delegation paths,
command portability rules, packaging and the evaluation definitions from
silently drifting.
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "pm-strategy-consulting"
SKILLS_DIR = PLUGIN / "skills"
COMMANDS_DIR = PLUGIN / "commands"

EXPECTED_SKILLS = {
    # 20 skills from the original brief
    "problem-framer", "situation-assessor", "hypothesis-builder", "issue-tree-architect",
    "market-sizer", "profit-pool-mapper", "competitor-war-gamer", "customer-segmenter",
    "strategic-options-grid", "pricing-strategist", "business-case-builder", "portfolio-reviewer",
    "operating-model-designer", "initiative-prioritizer", "transformation-roadmapper", "kpi-architect",
    "pyramid-story-builder", "decision-memo-writer", "hostile-qa-simulator", "executive-deck-packager",
    # 16 approved extensions
    "engagement-scoper", "fact-base-builder", "expert-call-guide", "benchmark-analyzer",
    "market-entry-strategist", "scenario-planner", "value-chain-analyzer", "commercial-due-diligence",
    "synergy-modeler", "pmi-planner", "cost-transformation-planner", "org-design-architect",
    "steerco-pack-builder", "exhibit-designer", "change-adoption-planner", "operational-diagnostic",
}

EXPECTED_COMMANDS = {
    "scope-engagement", "diagnose-business", "strategy-sprint", "deal-diligence",
    "plan-transformation", "build-storyline", "prep-steerco",
}

WRAPPERS = {
    "market-sizer", "pricing-strategist", "business-case-builder", "customer-segmenter",
    "kpi-architect", "initiative-prioritizer", "competitor-war-gamer", "hostile-qa-simulator",
    "transformation-roadmapper", "situation-assessor", "strategic-options-grid", "decision-memo-writer",
}

REQUIRED_SECTIONS = (
    "## When to use",
    "## Inputs to resolve first",
    "## Reliability contract",
    "## Method",
    "## Output template",
    "## Worked example (ILLUSTRATIVE)",
    "## Failure modes and hard gates",
    "## Pre-release checklist",
    "## Reliability Handoff",
    "## Related skills",
)

INLINE_GUARDS = (
    "Answer-first never upgrades evidence",
    "ILLUSTRATIVE and must never be reused as evidence",
    "coverage incomplete / UNKNOWN",
    "The client's or sponsor's preferred answer is a hypothesis with a kill test",
    "A named human owns the decision",
)

DELEGATE_PATH_RE = re.compile(r"pm-[a-z-]+/(?:skills/[a-z0-9-]+(?:/SKILL\.md)?|commands/[a-z0-9-]+\.md)")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("---", 3)
    result = {}
    for line in text[3:end].strip().splitlines():
        m = re.match(r"^(\S+):\s*(.+)$", line.strip())
        if m:
            result[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return result


def body_words(text: str) -> int:
    if text.startswith("---"):
        end = text.find("---", 3)
        text = text[end + 3:]
    return len(text.split())


def skill_text(name: str) -> str:
    return read(SKILLS_DIR / name / "SKILL.md")


class TestInventory(unittest.TestCase):
    def test_exact_skill_set(self):
        on_disk = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        self.assertEqual(on_disk, EXPECTED_SKILLS)
        self.assertEqual(len(on_disk), 36)

    def test_exact_command_set(self):
        on_disk = {p.stem for p in COMMANDS_DIR.glob("*.md")}
        self.assertEqual(on_disk, EXPECTED_COMMANDS)

    def test_new_commands_do_not_collide_with_other_plugins(self):
        others = {
            p.stem for p in ROOT.glob("pm-*/commands/*.md")
            if not str(p).startswith(str(PLUGIN))
        }
        self.assertEqual(EXPECTED_COMMANDS & others, set())


class TestSkillContracts(unittest.TestCase):
    def test_frontmatter_and_trigger_phrases(self):
        for name in EXPECTED_SKILLS:
            fm = frontmatter(skill_text(name))
            self.assertEqual(fm.get("name"), name, name)
            desc = fm.get("description", "").lower()
            self.assertGreaterEqual(len(desc), 120, name)
            self.assertTrue(any(k in desc for k in ("use when", "use for", "use at", "use before", "use from")), name)

    def test_required_sections_in_order(self):
        for name in EXPECTED_SKILLS:
            text = skill_text(name)
            positions = []
            for section in REQUIRED_SECTIONS:
                self.assertIn(section, text, f"{name}: missing {section}")
                positions.append(text.index(section))
            self.assertEqual(positions, sorted(positions), f"{name}: sections out of order")

    def test_inline_reliability_guards(self):
        for name in EXPECTED_SKILLS:
            text = skill_text(name)
            for guard in INLINE_GUARDS:
                self.assertIn(guard, text, f"{name}: missing guard {guard!r}")
            self.assertTrue(re.search(r"(?i)what would change", text), f"{name}: no 'what would change' prompt")
            self.assertIn("references/consulting-reliability-contract.md", text, name)

    def test_deep_skill_length(self):
        for name in EXPECTED_SKILLS:
            words = body_words(skill_text(name))
            self.assertGreaterEqual(words, 1500, f"{name}: only {words} words")
            self.assertLessEqual(words, 3000, f"{name}: {words} words exceeds validator guidance")

    def test_claim_prefixes_unique_and_documented(self):
        chain = read(PLUGIN / "references" / "skill-chain-and-handoffs.md")
        prefixes = {}
        for name in EXPECTED_SKILLS:
            m = re.search(r"Claim prefix: `([A-Z]{2,4})`", skill_text(name))
            self.assertIsNotNone(m, f"{name}: no claim prefix")
            prefixes[name] = m.group(1)
            self.assertTrue(re.search(rf"\| {re.escape(name)} \| {m.group(1)} \|", chain), f"{name}: prefix not in chain table")
        self.assertEqual(len(set(prefixes.values())), len(prefixes), "duplicate claim prefixes")

    def test_worked_examples_are_labelled_fictional(self):
        for name in EXPECTED_SKILLS:
            text = skill_text(name)
            section = text.split("## Worked example (ILLUSTRATIVE)", 1)[1].split("## Failure modes", 1)[0]
            self.assertTrue(re.search(r"(?i)fictional|invented", section), f"{name}: worked example not marked fictional")


class TestDelegation(unittest.TestCase):
    def test_wrappers_have_delegation_with_existing_paths(self):
        for name in WRAPPERS:
            text = skill_text(name)
            self.assertIn("## Delegation", text, name)
            section = text.split("## Delegation", 1)[1].split("\n## ", 1)[0]
            paths = DELEGATE_PATH_RE.findall(section)
            self.assertTrue(paths, f"{name}: delegation names no repository path")
            for rel in paths:
                self.assertTrue((ROOT / rel).exists(), f"{name}: delegate path missing: {rel}")
            self.assertTrue(re.search(r"(?i)not available|unavailable", section), f"{name}: no standalone fallback stated")
            self.assertTrue(re.search(r"(?i)do not claim|never claim", section), f"{name}: no honesty statement about delegation")

    def test_non_wrappers_do_not_claim_delegation(self):
        for name in EXPECTED_SKILLS - WRAPPERS:
            self.assertNotIn("## Delegation", skill_text(name), name)

    def test_chain_reference_paths_exist(self):
        chain = read(PLUGIN / "references" / "skill-chain-and-handoffs.md")
        for rel in DELEGATE_PATH_RE.findall(chain):
            self.assertTrue((ROOT / rel).exists(), f"chain reference missing: {rel}")


class TestCommands(unittest.TestCase):
    def test_command_frontmatter_and_portability(self):
        for name in EXPECTED_COMMANDS:
            text = read(COMMANDS_DIR / f"{name}.md")
            fm = frontmatter(text)
            self.assertTrue(fm.get("description"), name)
            self.assertTrue(fm.get("argument-hint"), name)
            self.assertEqual(text.count("$ARGUMENTS"), 1, f"{name}: needs exactly one $ARGUMENTS")
            self.assertIn("Plain-language equivalent", text, name)
            self.assertIn("## Reliability Contract", text, name)
            self.assertIn("## Hard Failures", text, name)
            self.assertIn("Reliability Handoff", text, name)

    def test_commands_reference_only_intra_plugin_skills(self):
        for name in EXPECTED_COMMANDS:
            text = read(COMMANDS_DIR / f"{name}.md")
            refs = re.findall(r"\*\*(\w[\w-]+)\*\*\s+skill", text)
            self.assertTrue(refs, f"{name}: chains no skills")
            for ref in refs:
                self.assertIn(ref, EXPECTED_SKILLS, f"{name}: unknown skill {ref}")
            hard_cross = re.findall(r"pm-(?!strategy-consulting)[a-z-]+/(?:skills|commands)/", text)
            self.assertEqual(hard_cross, [], f"{name}: hard cross-plugin reference {hard_cross}")


class TestPackaging(unittest.TestCase):
    def test_claude_manifest(self):
        data = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json"))
        self.assertEqual(data["name"], "pm-strategy-consulting")
        self.assertEqual(data["license"], "MIT")
        self.assertEqual(data["author"]["name"], "Sandeep Kumar M")
        self.assertIn("Claude (Anthropic) as contributor", data["description"])
        # claude.ai / desktop / Cowork installability: same field set as the other plugins
        self.assertEqual(set(data), {"name", "version", "description", "author", "homepage", "license", "keywords"})

    def test_codex_manifest(self):
        data = json.loads(read(PLUGIN / ".codex-plugin" / "plugin.json"))
        self.assertEqual(data["skills"], "./skills/")
        self.assertIn("Claude", data["interface"]["developerName"])
        self.assertEqual(data["license"], "MIT")

    def test_connector_is_opt_in(self):
        self.assertFalse((PLUGIN / ".mcp.json").exists(), "an auto-loaded .mcp.json must not ship with this plugin")
        example = json.loads(read(PLUGIN / "connectors" / "mcp-servers.example.json"))
        server = example["mcpServers"]["consulting-public-data"]
        self.assertEqual(server["command"], "python3")
        self.assertTrue(server["args"][0].endswith("public_data_mcp.py"))
        self.assertTrue((PLUGIN / "connectors" / "public_data_mcp.py").is_file())
        guide = read(PLUGIN / "connectors" / "README.md")
        self.assertIn("claude mcp add", guide)
        self.assertNotIn("user_config", guide)

    def test_supporting_files_exist(self):
        for rel in (
            "references/consulting-reliability-contract.md",
            "references/skill-chain-and-handoffs.md",
            "connectors/README.md",
            "connectors/data-source-playbook.md",
            "connectors/mcp-servers.example.json",
            "prompts/consulting-master.md",
            "README.md",
        ):
            self.assertTrue((PLUGIN / rel).is_file(), rel)

    def test_readme_lists_every_skill_and_command(self):
        text = read(PLUGIN / "README.md")
        for name in EXPECTED_SKILLS:
            self.assertIn(f"`{name}`", text, name)
        for name in EXPECTED_COMMANDS:
            self.assertIn(f"/pm-strategy-consulting:{name}", text, name)

    def test_master_prompt_routes_to_real_skills_and_commands(self):
        text = read(PLUGIN / "prompts" / "consulting-master.md")
        routed = set()
        for line in text.splitlines():
            if line.startswith("|") and "`" in line and not line.startswith("|---"):
                routed.update(re.findall(r"`([a-z][a-z0-9-]+)`", line.split("|")[2] if line.count("|") >= 3 else ""))
        self.assertTrue(routed)
        self.assertEqual(routed - EXPECTED_SKILLS, set(), f"unknown routed skills: {routed - EXPECTED_SKILLS}")
        self.assertEqual(EXPECTED_SKILLS - routed, set(), f"skills missing from routing: {EXPECTED_SKILLS - routed}")
        for name in EXPECTED_COMMANDS:
            self.assertIn(f"`{name}.md`", text, name)


class TestReliabilityArtifacts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matrix = json.loads(read(ROOT / "reliability" / "scenario_matrix.json"))
        cls.families = cls.matrix["plugin_scenarios"]["pm-strategy-consulting"]

    def test_twelve_scenario_families_documented(self):
        self.assertEqual(len(self.families), 12)
        doc = read(ROOT / "reliability" / "STRATEGY_CONSULTING_SCENARIOS.md")
        for family in self.families:
            short = family.split("_", 1)[0]
            self.assertIn(f"## {short}.", doc, family)

    def test_guard_contracts_cover_plugin(self):
        contracts = [k for k in self.matrix["high_risk_contracts"] if k.startswith("pm-strategy-consulting/")]
        self.assertEqual(len(contracts), 18)

    def test_behavioural_case_definitions(self):
        data = json.loads(read(ROOT / "evaluation" / "strategy_consulting" / "scenarios.json"))
        cases = data["cases"]
        self.assertEqual(data["count"], len(cases))
        self.assertEqual(len(cases), 30)
        self.assertEqual(len({c["id"] for c in cases}), 30)
        short_families = {f.split("_", 1)[0] for f in self.families}
        covered = set()
        for case in cases:
            self.assertEqual(case["status"], "NOT_RUN", case["id"])
            self.assertIn(case["skill"], EXPECTED_SKILLS, case["id"])
            self.assertIn(case["scenario_family"], short_families, case["id"])
            for key in ("prompt", "expected_behavior", "hard_failure"):
                self.assertGreater(len(case[key]), 20, f"{case['id']}: {key}")
            covered.add(case["scenario_family"])
        self.assertEqual(covered, short_families, "every scenario family needs at least one case")


if __name__ == "__main__":
    unittest.main()
