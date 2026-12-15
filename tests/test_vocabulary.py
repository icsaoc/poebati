"""Parity and hygiene checks for the Poebati vocabulary surfaces.

Domain notes (V3): the orthography scan proves absence only of the
enumerated old-spelling families in SCAN_FILES. ALLOWED_GRAI is the
editorial registry of project spellings (D1); its check verifies that
the registered spellings are the ones actually used in the project,
it is not a general rule about the letter î.
"""

import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "poebati" / "SKILL.md"
VORBULAR = ROOT / "skills" / "poebati" / "references" / "vorbular.md"
SCENARII = ROOT / "skills" / "poebati" / "references" / "scenariuri.md"
CLAUDE_STYLE = ROOT / "output-styles" / "poebati.md"
CODEX_STYLE = ROOT / "codex" / "AGENTS-poebati.md"

SCAN_FILES = [
    ROOT / "README.md",
    ROOT / "CIFRE-ONESTE.md",
    SKILL,
    VORBULAR,
    SCENARII,
    ROOT / "skills" / "poebati" / "references" / "ontologie.md",
    CLAUDE_STYLE,
    CODEX_STYLE,
    ROOT / "commands" / "poebati.md",
    ROOT / "evals" / "evals.json",
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
]

# D1 editorial registry: spellings kept as project usage (see vorbular
# entries for bez pizdî, ebanîi, ebanutîi, hitroviebanîi).
ALLOWED_GRAI = ('ebanîi', 'hitroviebanîi', 'pizdî', 'ebanutîi')

# Old-spelling families (whole word, case-insensitive, with flexions).
OLD_ORTHOGRAPHY_PATTERNS = [
    r"\bcînd\b",
    r"\bcuvînt\w*\b",
    r"\bsînt\b",
    r"\brămîn\w*\b",
    r"\btîmp\w*\b",
    r"\bcaraghioslîc\w*\b",
    r"\bcîmp\w*\b",
    r"\bmîntuială\w*\b",
    r"\brîde\b",
    r"\brîd\b",
]

CORE_KEYS = frozenset({
    'a bate pula prin sat / a bate huie / a freca huie', 'a fi belea', 'a fi bâlci', 'a fi circ',
    'a fi harababură', 'a fi jale', 'a fi prăpăd',
    'a fi tămbălău', 'a fi varză', 'a hupuli', 'a merge ca uns', 'a merge cu scârțâit',
    'a perhui', 'a pizdani / a huiacni', 'a prihuiti', 'a rashui', 'a rihtui', 'a se paiebi',
    'a se pizdi', 'a te conoibi', 'a te câca îmbrăcat', 'a te naiebi',
    'a te praiebi', 'a te proiebi / proieb', 'a o sibi din gară',
    'a te snimi / a o șterge', 'a te vrubi', 'a te zaibi',
    'a te învârti ca curu-n căldare / a te fofoi', 'a te învârti în cerc', 'a ușidi vaprosuri',
    'a zaibi narodu', 'a zamuti', 'a zapizdi', 'a-ți băga pula în',
    'acolo încă nici pula nu-i făcut', 'ahuencik', 'bez pizdî', 'bla-bla', 'brici',
    'ciotka', 'circ cu cai', 'cât casa',
    'cât să nu zici că n-avem', 'căcat', 'de ce pula mea', 'de te caci pe tine',
    'de toată rușinea', 'din ochi', 'dohuia', 'drăcie', 'drăcovenie', 'ebanîi', 'ebanutîi',
    'futai / ebleală', 'hitroviebanîi / hitroviebană / hitroviebano', 'hui s nim', 'huiac',
    'huiac-huiac', 'huine', 'huinea', 'huineaua șeia', 'huiniușcă', 'pulavina',
    'iaca pula', 'idiotenie', 'ebliși', 'ebs', 'ebucii / ebuceaia',
    'jeg', 'klasna', 'la dracu', 'm-o zaibit', 'maladeț', 'mizerie', 'măgărie',
    'nah / nahuia', 'naibalăvă', 'nehuiova', 'ni-i da lampaciki',
    'nici dracu nu s-o atins de ea', 'nici o pulă / nici pula', 'nici pomeneală',
    'nu mă vâră în tupic', 'nu-mi fute mosorica', 'o huinea oareși', 'o intrat în pământ',
    'ohuenno', 'paebati', 'perezagruzcă', 'pizdeș', 'pizdeț', 'pizdeț total', 'pizdiucică',
    'pizdiulină', 'pizdos', 'pizdric', 'poebeni / huetă', 'pohui',
    'porcărie', 'prin cur', 'prostie', 'pula știe', 'puteovii', 'putoare', 'păcăleală',
    'păsărească', 'rahat', 'raspizdeaistvo', 's-a dus pe pizdă',
    's-a iebit / s-a naibit / s-o naibit', 's-a naebnit', 's-a naebnit tot', 's-a pizdit',
    's-o dus dracului', 'tot o pulă / totuna', 'tâmpenie', 'uiboște', 'vrăjeală',
    'zaebisi', 'înțelegi o pulă', 'și de-amu ține-te', 'țeapă',
})

# Short-gloss equivalences declared point by point (D8):
# key -> (SKILL gloss-core, compact gloss-core).
SHORT_GLOSS_EQUIVALENCES = {
    'a fi belea': ('a fi necaz', 'necaz'),
    'a fi bâlci': ('a fi târg', 'târg'),
    'a fi circ': ('a fi o scenă ridicolă, cu martori', 'scenă ridicolă'),
    'a fi harababură': ('a fi dezordine', 'dezordine'),
    'a fi jale': ('a fi vai de capul nostru', 'vai de capul nostru'),
    'a fi prăpăd': ('a fi dezastru', 'dezastru'),
    'a fi tămbălău': ('a fi confuzie', 'confuzie'),
    'a fi varză': ('a fi un haos', 'haos'),
    'a hupuli': ('a lovi / a aplica fără ceremonie', 'a aplica fără ceremonie'),
    'a merge ca uns': ('a merge perfect', 'perfect'),
    'a merge cu scârțâit': ('a merge, dar cu probleme', 'cu probleme'),
    'a se paiebi': ('a se opri, a se calma', 'a se opri'),
    'a zamuti': ('a face, a construi', 'a face'),
    'bez pizdî': ('cinstit, fără exagerare', 'cinstit'),
    'brici': ('fără nicio poticneală', 'impecabil'),
    'ciotka': ('bun, fain', 'fain'),
    'huiac-huiac': ('repede și fără teste', 'fără teste'),
    'nici pomeneală': ('lipsește cu desăvârșire', 'lipsește'),
    'înțelegi o pulă': ('nu mai poți desluși nimic', 'neclar total'),
    'huine': ('mărunțiș, nu merită atenție', 'mărunțiș'),
    'iaca pula': ('nu, n-o ieșit', 'n-o ieșit'),
    'la dracu': ('de șters, de aruncat', 'de șters'),
    'a-ți băga pula în': ('a ignora conștient', 'a ignora'),
    'naibalăvă': ('doca minte, api-ul nu face ce promite', 'doca minte'),
    'nici dracu nu s-o atins de ea': ('proaspăt, neatins', 'proaspăt'),
    'ohuenno': ('merge mai bine decât te așteptai', 'mai bine decât te așteptai'),
    'pizdric': ('bug mic, aproape drăguț', 'bug mic'),
    'pula știe': ('nu se știe, trebuie de săpat', 'nu se știe'),
    's-o dus dracului': ('e ruinat definitiv', 'ruinat'),
    'și de-amu ține-te': ('a început cascada', 'cascadă'),
    'tot o pulă / totuna': ('oricum, fără diferență', 'oricum'),
}

# SKILL minim entries outside the shared core (admitted difference).
ADMITTED_SKILL_ONLY = frozenset({
    'a fi talmeș-balmeș', 'a merge strună', 'a perezagruzi',
    'a se prăji', 'a se stinge', 'a zakalibi',
    'tăt o să șie clasna / tăt îi băț',
})

# Compact entries outside the shared core (admitted differences:
# grouped heads and style-only interjections).
ADMITTED_COMPACT_ONLY = frozenset({
    'blea', 'bă / măi / bre',
    'tăt o să șie clasna',
})

# Vorbular repetitions kept only as cross-references to the first entry.
INTENTIONAL_REPEATS = frozenset({
    "hui s nim",
    "nu mă vâră în tupic",
    "ni-i da lampaciki",
})

# Approved illustrative extensions per scale step (F08, auditor decision).
APPROVED_SCENARIO_EXTENSIONS = {
    5: {"a te câca îmbrăcat"},
    7: {"s-a naibit"},
    8: {"s-a stins"},
    9: {"ebleală"},
}


def _key(head):
    return re.sub(r"\s+", " ", head.replace("*", "").strip().lower())


def _gloss_core(gloss):
    gloss = gloss.strip()
    if ". «" in gloss:
        gloss = gloss.split(". «", 1)[0]
    if " (" in gloss:
        gloss = gloss.split(" (", 1)[0]
    return gloss.strip().rstrip(" .;").lower()


def parse_list_entries(text, source, required_markers=(), section=None):
    """Parse '- cap — glosă' bullets. Returns (entries, uninterpretable).

    entries: list of (key, gloss_core, lineno). Raises AssertionError
    naming the missing expected section, if any marker is absent.
    """
    body = text
    if section is not None:
        start, end = section
        if start not in body:
            raise AssertionError(f"{source}: missing expected section {start!r}")
        body = body.split(start, 1)[1]
        if end is not None:
            if end not in body:
                raise AssertionError(f"{source}: missing expected section {end!r}")
            body = body.split(end, 1)[0]
    for marker in required_markers:
        if marker not in text:
            raise AssertionError(f"{source}: missing expected section {marker!r}")
    entries = []
    uninterpretable = []
    for lineno, line in enumerate(body.splitlines(), 1):
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        match = re.match(r"^- (.+?) — (.+)$", stripped)
        if not match:
            uninterpretable.append((lineno, stripped))
            continue
        entries.append((_key(match.group(1)), _gloss_core(match.group(2)), lineno))
    return entries, uninterpretable


def parse_compact_entries(text, source):
    """Parse ';'-separated compact paragraphs starting with labels."""
    entries = []
    uninterpretable = []
    for label in ("Stare:", "Acțiuni:", "Legături:", "Entități:", "Imagini:"):
        idx = text.find("\n" + label + " ")
        if idx < 0:
            raise AssertionError(f"{source}: missing expected section {label!r}")
        block = text[idx + 1:].split("\n\n", 1)[0]
        flat = " ".join(block.split())
        flat = flat[len(label):].strip()
        for chunk in flat.split(";"):
            chunk = chunk.strip().rstrip(".")
            if not chunk:
                continue
            if " — " not in chunk:
                uninterpretable.append(chunk)
                continue
            head, gloss = chunk.split(" — ", 1)
            entries.append((_key(head), _gloss_core(gloss), 0))
    return entries, uninterpretable


def _fold_variant(value):
    return value.replace("î", "â")


def find_tautologies(entries):
    exact, variant = [], []
    for key, gloss, lineno in entries:
        if key == gloss:
            exact.append((key, lineno))
        elif _fold_variant(key) == _fold_variant(gloss):
            variant.append((key, gloss, lineno))
    return exact, variant


def find_duplicates(entries):
    counts = Counter(key for key, _, _ in entries)
    return sorted(key for key, count in counts.items() if count > 1)


def entries_to_dict(entries):
    result = {}
    for key, gloss, _ in entries:
        result[key] = gloss
    return result


def parse_scale_table(text):
    rows = {}
    for line in text.splitlines():
        match = re.match(r"\|\s*(\d+)\s*\|([^|]+)\|([^|]+)\|", line.strip())
        if match:
            lexicon = {item.strip().lower() for item in match.group(3).split(",")}
            rows[int(match.group(1))] = (match.group(2).strip(), lexicon)
    return rows


def parse_scenario_scale(text):
    headings = {}
    matches = list(re.finditer(r"^### (\d+)\. (.+)$", text, re.M))
    if len(matches) != 10:
        raise AssertionError(
            f"scenariuri.md: expected 10 scale headings, found {len(matches)}"
        )
    for i, match in enumerate(matches):
        number = int(match.group(1))
        section = text[match.end(): matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        lex_match = re.search(r"^Lexic: (.+)$", section, re.M)
        if not lex_match:
            raise AssertionError(f"scenariuri.md step {number}: missing Lexic line")
        lexicon = {item.strip().lower().rstrip(".") for item in lex_match.group(1).split(",")}
        headings[number] = (match.group(2).strip(), lexicon)
    return headings


class ParserProbeTests(unittest.TestCase):
    """Controlled probes: the parser must catch the defect classes."""

    def test_probe_catches_mirror_gloss(self):
        entries, bad = parse_list_entries("- prostie — prostie\n", "probe")
        exact, _ = find_tautologies(entries)
        self.assertEqual([key for key, _ in exact], ["prostie"])
        self.assertEqual(bad, [])

    def test_probe_catches_duplicate_entry(self):
        sample = "- ebleală — muncă chinuitoare\n- ebleală — muncă chinuitoare\n"
        entries, _ = parse_list_entries(sample, "probe")
        self.assertEqual(find_duplicates(entries), ["ebleală"])

    def test_probe_catches_removed_core_entry(self):
        entries, _ = parse_list_entries("- zaebisi — minunat\n", "probe")
        present = entries_to_dict(entries)
        missing = sorted(CORE_KEYS - set(present))
        self.assertIn("pizdeț", missing)

    def test_probe_missing_section_is_explicit(self):
        with self.assertRaises(AssertionError) as ctx:
            parse_compact_entries("Stare: zaebisi — bine\n", "probe")
        self.assertIn("missing expected section", str(ctx.exception))

    def test_probe_uninterpretable_compact_chunk(self):
        sample = "\nStare: zaebisi — bine; fără glosă\n\nAcțiuni: a zamuti — a face\n\nLegături: pula știe — nu se știe\n\nEntități: jeg — jeg\n\nImagini: huiac — repede\n"
        entries, bad = parse_compact_entries(sample, "probe")
        self.assertEqual(bad, ["fără glosă"])


class VocabularySurfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL.read_text(encoding="utf-8")
        cls.vorbular_text = VORBULAR.read_text(encoding="utf-8")
        cls.scenarii_text = SCENARII.read_text(encoding="utf-8")
        cls.claude_text = CLAUDE_STYLE.read_text(encoding="utf-8")
        cls.codex_text = CODEX_STYLE.read_text(encoding="utf-8")
        cls.skill_entries, cls.skill_bad = parse_list_entries(
            cls.skill_text, "SKILL.md",
            required_markers=("Stare:", "Acțiuni:", "Legături:", "Entități:", "Imagini:"),
            section=("## Vorbular (minim de lucru)", "## Niveluri"),
        )
        cls.vorbular_entries, cls.vorbular_bad = parse_list_entries(
            cls.vorbular_text, "vorbular.md",
            required_markers=(
                "## Stări și statusuri", "## Acțiuni",
                "## Evaluări și cantități", "## Entități", "## Imagini",
            ),
        )
        cls.claude_entries, cls.claude_bad = parse_compact_entries(cls.claude_text, "output-styles/poebati.md")
        cls.codex_entries, cls.codex_bad = parse_compact_entries(cls.codex_text, "codex/AGENTS-poebati.md")
        cls.skill_map = entries_to_dict(cls.skill_entries)
        cls.claude_map = entries_to_dict(cls.claude_entries)
        cls.codex_map = entries_to_dict(cls.codex_entries)

    def test_no_uninterpretable_entries(self):
        self.assertEqual(self.skill_bad, [], f"SKILL.md: {self.skill_bad}")
        self.assertEqual(self.vorbular_bad, [], f"vorbular.md: {self.vorbular_bad}")
        self.assertEqual(self.claude_bad, [], f"output-styles: {self.claude_bad}")
        self.assertEqual(self.codex_bad, [], f"codex: {self.codex_bad}")

    def test_no_mirror_glosses_in_lists(self):
        for name, entries in (("SKILL.md", self.skill_entries), ("vorbular.md", self.vorbular_entries)):
            exact, variant = find_tautologies(entries)
            self.assertEqual(exact, [], f"{name} exact mirror glosses: {exact}")
            self.assertEqual(variant, [], f"{name} variant mirror glosses: {variant}")

    def test_no_mirror_glosses_in_compact_paragraphs(self):
        for name, entries in (("output-styles", self.claude_entries), ("codex", self.codex_entries)):
            exact, variant = find_tautologies(entries)
            self.assertEqual(exact, [], f"{name} exact mirror glosses: {exact}")
            self.assertEqual(variant, [], f"{name} variant mirror glosses: {variant}")

    def test_no_exact_duplicates(self):
        self.assertEqual(find_duplicates(self.skill_entries), [], "SKILL.md duplicates")
        self.assertEqual(find_duplicates(self.claude_entries), [], "output-styles duplicates")
        self.assertEqual(find_duplicates(self.codex_entries), [], "codex duplicates")

    def test_vorbular_repeats_are_cross_references_only(self):
        dups = find_duplicates(self.vorbular_entries)
        self.assertEqual(dups, sorted(INTENTIONAL_REPEATS), f"vorbular.md duplicates: {dups}")
        for key in INTENTIONAL_REPEATS:
            occurrences = [gloss for k, gloss, _ in self.vorbular_entries if k == key]
            for gloss in occurrences[1:]:
                self.assertTrue(gloss.startswith("vezi "), f"{key}: repeat is not a cross-reference: {gloss!r}")

    def test_core_presence_and_recorded_sense(self):
        for key in sorted(CORE_KEYS):
            self.assertIn(key, self.skill_map, f"core entry missing in SKILL.md: {key}")
            self.assertIn(key, self.claude_map, f"core entry missing in output-styles: {key}")
            self.assertIn(key, self.codex_map, f"core entry missing in codex: {key}")
            if key in SHORT_GLOSS_EQUIVALENCES:
                skill_gloss, compact_gloss = SHORT_GLOSS_EQUIVALENCES[key]
                self.assertEqual(self.skill_map[key], skill_gloss, f"{key} SKILL gloss")
                self.assertEqual(self.claude_map[key], compact_gloss, f"{key} output-styles gloss")
                self.assertEqual(self.codex_map[key], compact_gloss, f"{key} codex gloss")
            else:
                self.assertEqual(self.skill_map[key], self.claude_map[key], f"{key} SKILL vs output-styles gloss")
                self.assertEqual(self.skill_map[key], self.codex_map[key], f"{key} SKILL vs codex gloss")

    def test_admitted_only_registers_are_exact(self):
        self.assertEqual(set(self.skill_map), CORE_KEYS | ADMITTED_SKILL_ONLY, "SKILL.md entry set drift")
        self.assertEqual(set(self.claude_map), CORE_KEYS | ADMITTED_COMPACT_ONLY, "output-styles entry set drift")
        self.assertEqual(set(self.codex_map), CORE_KEYS | ADMITTED_COMPACT_ONLY, "codex entry set drift")
        self.assertEqual(self.claude_map, self.codex_map, "compact surfaces diverge")

    def test_size_complexity_and_bug_disappearance_stay_distinct(self):
        senses = {
            "cât casa": "enorm",
            "ebanutîi": "absurd de complicat",
            "s-a iebit / s-a naibit / s-o naibit": "a cedat dintr-odată",
            "o intrat în pământ": "bugul nu se mai reproduce",
        }
        for entries in (self.skill_entries, self.vorbular_entries,
                        self.claude_entries, self.codex_entries):
            glossary = entries_to_dict(entries)
            for key, sense in senses.items():
                self.assertEqual(glossary[key], sense, key)

    def test_core_in_extended_vocabulary(self):
        self.assertFalse(CORE_KEYS - set(entries_to_dict(self.vorbular_entries)))

    def test_cifre_uses_current_glosses(self):
        text = (ROOT / "CIFRE-ONESTE.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (a [^|]+) \| ([^|]+) \|$", text, re.M)
        self.assertEqual(len(rows), 4)
        for key, gloss in rows:
            self.assertEqual(self.skill_map[key], gloss)

    def test_local_senses_across_all_surfaces(self):
        senses = {
            "pizdeț total": "pierdere de date confirmată",
            "pizdos": "super, tare, exclusiv pozitiv",
            "a rihtui": "a îndrepta, a regla",
            "a perhui": "a rescrie, a reface tot de la zero",
            "a te praiebi": "a greși în calcul sau în estimare",
            "a te proiebi / proieb": "a rata, a pierde sau a scăpa ceva din vedere",
            "a te naiebi": "a te chinui până la epuizare",
            "s-a naebnit": "s-a stricat un serviciu sau un lucru anume",
            "s-a naebnit tot": "a căzut tot sistemul",
            "futai / ebleală": "muncă lungă și chinuitoare, chiar dacă o duci la capăt",
        }
        for entries in (self.skill_entries, self.vorbular_entries,
                        self.claude_entries, self.codex_entries):
            glossary = entries_to_dict(entries)
            for key, sense in senses.items():
                self.assertEqual(glossary[key], sense, key)

    def test_retired_forms_absent_from_runtime(self):
        retired = re.compile(
            r"\b(?:iebucios|iebucoasă|iebucioși|iebucoase|iebleală|ebeală|ieblan|iebanîi|"
            r"iebs|iebliși?|proeb(?:-?ul)?|oebi|oebească|a te naibi|m-am naibit|a te sibi|"
            r"uiobișe|pizdulină|ahuiencik|huiovin[ăa]|chinezării|găgăuță|nătărău|nărod)\b",
            re.I,
        )
        for path in SCAN_FILES:
            with self.subTest(path=path):
                self.assertNotRegex(path.read_text(encoding="utf-8"), retired)

    def test_spoken_examples_keep_senses_and_number(self):
        for example in (
            "Un timeout ebucii, o eroare ebuceaia", "Workeri ebucii și alerte ebuceaia",
            "M-am naiebit cu certificatele", "S-o naibit joba", "Proiebul îi al meu",
            "O să se paiebească", "perhuiești tot modulul", "rashuiești tot layout-ul",
        ):
            self.assertIn(example, self.vorbular_text)

    def test_old_orthography_families_absent(self):
        pattern = re.compile("|".join(OLD_ORTHOGRAPHY_PATTERNS), re.I)
        findings = []
        for path in SCAN_FILES:
            self.assertTrue(path.is_file(), f"scan file missing: {path}")
            text = path.read_text(encoding="utf-8")
            for token in ALLOWED_GRAI:
                text = re.sub(r"(?<!\w)" + re.escape(token) + r"(?!\w)", " ", text, flags=re.I)
            for match in pattern.finditer(text):
                findings.append(f"{path.relative_to(ROOT)}: {match.group(0)}")
        self.assertEqual(findings, [], "old-spelling families found:\n" + "\n".join(findings))

    def test_allowed_grai_spellings_are_the_registered_ones(self):
        corpus = self.skill_text + self.vorbular_text + self.scenarii_text
        for token in ALLOWED_GRAI:
            self.assertIn(token, corpus, f"registered spelling not used in project: {token}")


class ScaleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL.read_text(encoding="utf-8")
        cls.claude_text = CLAUDE_STYLE.read_text(encoding="utf-8")
        cls.codex_text = CODEX_STYLE.read_text(encoding="utf-8")
        cls.scenarii_text = SCENARII.read_text(encoding="utf-8")
        cls.skill_scale = parse_scale_table(cls.skill_text)
        cls.claude_scale = parse_scale_table(cls.claude_text)
        cls.codex_scale = parse_scale_table(cls.codex_text)
        cls.scenario_scale = parse_scenario_scale(cls.scenarii_text)

    def test_skill_scale_has_ten_steps_and_delimits_9_10(self):
        self.assertEqual(sorted(self.skill_scale), list(range(1, 11)))
        self.assertIn("cu risc de pierdere a datelor", self.skill_scale[9][0])
        self.assertIn("pierdere de date confirmată", self.skill_scale[10][0])

    def test_compact_scales_match_canonical_lexicon(self):
        for name, scale in (("output-styles", self.claude_scale), ("codex", self.codex_scale)):
            self.assertEqual(sorted(scale), list(range(1, 11)), name)
            for step in range(1, 11):
                self.assertEqual(
                    scale[step][1], self.skill_scale[step][1],
                    f"{name} step {step} lexicon differs from SKILL.md",
                )

    def test_compact_styles_delimit_9_10_next_to_table(self):
        for name, text in (("output-styles", self.claude_text), ("codex", self.codex_text)):
            self.assertIn("risc de pierdere", text, f"{name}: step 9 risk delimitation missing near the table")
            self.assertIn("pierderea e confirmată", text, f"{name}: step 10 confirmed-loss delimitation missing near the table")

    def test_scenarii_require_canonical_entries_plus_approved_extensions(self):
        for step in range(1, 11):
            expected = set(self.skill_scale[step][1]) | APPROVED_SCENARIO_EXTENSIONS.get(step, set())
            self.assertEqual(
                self.scenario_scale[step][1], expected,
                f"scenariuri.md step {step} lexicon is not canonical + approved extensions",
            )

    def test_incident_guidance_matches_across_styles(self):
        def incident_rule(text):
            return re.search(r"^- La incident, .*?(?:\n  .*)*$", text, re.M)[0]

        rule = incident_rule(self.skill_text)
        self.assertIn("se umple discul", rule)
        for style in (self.claude_text, self.codex_text):
            self.assertEqual(incident_rule(style), rule)

    def test_examples_do_not_stack_praise_or_describe_capacity_as_a_crash(self):
        praise = r"\b(?:zaebisi|brici|pizdos|ohuenno|ahuencik|nehuiova)\b"
        for source in (self.scenarii_text, VORBULAR.read_text(encoding="utf-8")):
            for example in re.findall("«([^»]+)»", source):
                self.assertLessEqual(len(re.findall(praise, example, re.I)), 1, example)
                self.assertNotRegex(example, r"(?i)\bspațiul(?: liber)? s-[ao] (?:naibit|naebnit|pizdit)\b")

    def test_manual_evaluation_cases_are_distinct_and_complete(self):
        cases = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))["evals"]
        for key in ("id", "name", "prompt"):
            self.assertEqual(len({case[key] for case in cases}), len(cases))
        names = {case["name"] for case in cases}
        self.assertTrue({"disk-capacity", "one-observation", "error-volume"} <= names)
        for case in cases:
            self.assertTrue(case["expected_output"].strip())
            self.assertGreaterEqual(len(case["expectations"]), 2)

    def test_scenarii_delimit_9_10(self):
        self.assertIn("cu risc de pierdere a datelor", self.scenario_scale[9][0])
        self.assertIn("pierdere de date confirmată", self.scenario_scale[10][0])


if __name__ == "__main__":
    unittest.main()
