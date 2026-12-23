#!/usr/bin/env python3
"""Check the model evaluation protocol folder that this script lives in.

Usage:
    python verify.py              run every check on the folder
    python verify.py --self-test  break copies of the folder and expect each break to be caught
    python verify.py --list       list the checks and what each one looks at

The options --kit and --repo-root name another folder to check and another
repository root. Without them the script checks its own folder and looks for
the repository root above it.

Exit status: 0 when every check passes, 1 when a check fails, 2 when the script
was called with arguments it does not know.

The script needs Python 3.8 or newer and nothing outside the standard library.
It reads files and prints a report. It changes nothing, and the self-test works
on copies in a temporary folder that is removed afterwards.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

MARK_BEGIN = "<!-- model-evaluation:begin -->"
MARK_END = "<!-- model-evaluation:end -->"

MANIFEST = "MANIFEST.json"
REPO_PROFILE = "Repo-profile.md"
INTENT = "Intent.md"
SOURCES = "Sources.md"
REQUIREMENTS = "prd/Model-evaluation.md"
PROFILE_TEMPLATE = "model-profiles/_template.md"
PROFILE_INDEX = "model-profiles/README.md"
RECORD_TEMPLATE = "evaluations/_template.md"
RECORD_INDEX = "evaluations/README.md"

# Files that come from the source repository and must be listed in the manifest.
VENDORED_CORE = (
    "README.md",
    INTENT,
    SOURCES,
    "verify.py",
    REQUIREMENTS,
    PROFILE_INDEX,
    PROFILE_TEMPLATE,
    RECORD_INDEX,
    RECORD_TEMPLATE,
)

ADR_SECTIONS = ("Context", "Decision", "Alternatives considered", "Consequences", "Verification")
ADR_STATUSES = ("proposed", "accepted", "deprecated", "superseded")
INTENT_FIELDS = ("Why", "Holds when", "Decided in", "Required by")
REQUIREMENT_FIELDS = ("Serves", "Decided in", "Evidence")
PROFILE_FIELDS = ("Vendor", "Model id", "Released", "Profile checked", "Evidence", "Terms")
RECORD_FIELDS = ("Date", "Model id", "Compared with", "Run by", "Budget approved", "Decision", "Protocol version")
DECISIONS = ("adopt", "hold", "reject", "roll back")
REPO_PROFILE_FIELDS = ("Repository", "Agent entry file", "Profile written", "Verify commands confirmed")
REPO_PROFILE_SECTIONS = (
    "What this repository is",
    "Agent entry file",
    "Verify commands",
    "Actions that cannot be undone",
    "Existing product documents",
    "Evaluations",
)

# Names of vendors and model families that the model-free documents must not
# contain. The "Terms" line of every model profile adds to this list.
BUILTIN_TERMS = (
    "anthropic", "claude", "opus", "sonnet", "haiku",
    "openai", "chatgpt", "gpt", "codex",
    "google", "deepmind", "gemini",
    "xai", "grok", "llama", "mistral", "deepseek", "qwen",
)

FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`\n]*`")
FIELD = re.compile(r"^- ([A-Za-z][A-Za-z ]*): (.*)$")
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CITATION = re.compile(r"\[(S\d+(?:\s*,\s*S\d+)*)\]")
SOURCE_DEFINITION = re.compile(r"^- \*\*S(\d+)\*\*")
ID_MENTION = re.compile(r"(?<![A-Za-z0-9-])([IR])-(\d+)(?![A-Za-z0-9])")
ADR_NAME = re.compile(r"^(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
ADR_LINK = re.compile(r"adr/(\d{4})-[^)\s]*\.md")
PROFILE_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
RECORD_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9.-]*\.md$")
VERSION = re.compile(r"^\d+\.\d+\.\d+$")


class Context:
    """What a check needs to know: the folder, the repository root, and how strict to be."""

    def __init__(self, kit, root, outside_links=True):
        self.kit = kit
        self.root = root
        self.outside_links = outside_links


# ---------------------------------------------------------------------------
# Reading files
# ---------------------------------------------------------------------------

def normalise(data):
    """Return bytes with every line ending turned into a single line feed."""
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def file_hash(path):
    """Return the SHA-256 of a file after its line endings are normalised."""
    return hashlib.sha256(normalise(path.read_bytes())).hexdigest()


def read(path):
    """Return the text of a file with normalised line endings, or None when it cannot be read."""
    try:
        return normalise(path.read_bytes()).decode("utf-8", errors="replace")
    except OSError:
        return None


def write(path, text):
    """Write text with line feeds, creating the folder when needed. Used by the self-test only."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def kit_files(kit):
    """Return every file in the folder as a path relative to it, leaving out Python caches."""
    found = []
    for path in sorted(kit.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(kit)
        if "__pycache__" in relative.parts or path.suffix == ".pyc":
            continue
        found.append(relative.as_posix())
    return found


def markdown_files(kit):
    return [name for name in kit_files(kit) if name.endswith(".md")]


def is_local(name, vendored):
    """Say whether a file may exist in a repository without being part of the protocol."""
    if name == REPO_PROFILE:
        return True
    if name.startswith("evaluations/") and name not in vendored:
        return True
    if name.startswith("model-profiles/") and name.count("/") == 1 and name.endswith(".md") and name not in vendored:
        return True
    return False


def load_manifest(kit):
    """Return the manifest as a dictionary and a list of problems found while reading it."""
    text = read(kit / MANIFEST)
    if text is None:
        return None, ["%s is missing" % MANIFEST]
    try:
        manifest = json.loads(text)
    except ValueError as error:
        return None, ["%s is not valid JSON: %s" % (MANIFEST, error)]
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), dict):
        return None, ["%s must be an object with a \"files\" object" % MANIFEST]
    return manifest, []


def exists_exact(kit, relative):
    """Say whether a path inside the folder exists with exactly this spelling, upper and lower case included."""
    current = kit
    for part in Path(relative).parts:
        try:
            if part not in os.listdir(str(current)):
                return False
        except OSError:
            return False
        current = current / part
    return True


# ---------------------------------------------------------------------------
# Reading Markdown
# ---------------------------------------------------------------------------

def prose_lines(text):
    """Yield the number and the text of each line outside fenced code, with inline code blanked out."""
    in_fence = False
    for number, line in enumerate(text.split("\n"), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        yield number, INLINE_CODE.sub(lambda match: " " * len(match.group(0)), line)


def sections(text, level):
    """Return the headings of one level in order, and the text below each of them."""
    marker = "#" * level + " "
    boundary = re.compile(r"^#{1,%d} " % level)
    order = []
    bodies = {}
    current = None
    in_fence = False
    for line in text.split("\n"):
        if FENCE.match(line):
            in_fence = not in_fence
        if not in_fence and boundary.match(line):
            if line.startswith(marker):
                current = line[len(marker):].strip()
                order.append(current)
                bodies.setdefault(current, [])
            else:
                current = None
            continue
        if current is not None:
            bodies[current].append(line)
    return order, dict((title, "\n".join(lines).strip()) for title, lines in bodies.items())


def header_fields(text):
    """Return the "- Name: value" lines that stand before the first second-level heading."""
    result = {}
    for line in text.split("\n"):
        if line.startswith("## "):
            break
        match = FIELD.match(line)
        if match:
            result[match.group(1).strip()] = match.group(2).strip()
    return result


def list_fields(body):
    """Return the "- Name: value" lines of one section."""
    result = {}
    for line in body.split("\n"):
        match = FIELD.match(line)
        if match:
            result[match.group(1).strip()] = match.group(2).strip()
    return result


def valid_date(value):
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", value or ""):
        return False
    try:
        datetime.date(int(value[0:4]), int(value[5:7]), int(value[8:10]))
    except ValueError:
        return False
    return True


def is_placeholder(value):
    """Say whether a field still holds the bracketed hint from a template."""
    return value.startswith("(") and value.endswith(")")


def numbered(prefix, text, level):
    """Return the sections whose heading starts with an identifier such as I-1 or R-12."""
    order, bodies = sections(text, level)
    found = []
    for title in order:
        match = re.match(r"^(%s-\d+): \S" % prefix, title)
        if match:
            found.append((match.group(1), bodies.get(title, "")))
    return found


def adr_numbers(kit):
    folder = kit / "adr"
    if not folder.is_dir():
        return []
    numbers = []
    for path in sorted(folder.glob("*.md")):
        match = ADR_NAME.match(path.name)
        if match:
            numbers.append(match.group(1))
    return numbers


# ---------------------------------------------------------------------------
# Checks. Each one returns a list of problems. An empty list means it passed.
# ---------------------------------------------------------------------------

def check_files(ctx):
    problems = []
    for name in VENDORED_CORE + (MANIFEST, REPO_PROFILE):
        if not exists_exact(ctx.kit, name):
            problems.append("%s is missing" % name)
    manifest, _ = load_manifest(ctx.kit)
    if manifest:
        for name in sorted(manifest["files"]):
            if name not in VENDORED_CORE and not exists_exact(ctx.kit, name):
                problems.append("%s is listed in the manifest and is missing" % name)
    if not adr_numbers(ctx.kit):
        problems.append("adr/ holds no decision")
    return problems


def check_manifest(ctx):
    manifest, problems = load_manifest(ctx.kit)
    if manifest is None:
        return problems
    version = manifest.get("protocol_version")
    if not isinstance(version, str) or not VERSION.match(version):
        problems.append("%s: \"protocol_version\" must look like 1.0.0" % MANIFEST)
    listed = manifest["files"]
    for name in VENDORED_CORE:
        if name not in listed:
            problems.append("%s: %s is not listed" % (MANIFEST, name))
    for name in sorted(listed):
        path = ctx.kit / name
        if not path.is_file():
            continue
        if file_hash(path) != listed[name]:
            problems.append("%s differs from the manifest. Vendored files are changed in the source repository" % name)
    for name in kit_files(ctx.kit):
        if name == MANIFEST or name in listed or is_local(name, listed):
            continue
        problems.append(
            "%s is not part of the protocol. Local files are %s, evaluation records and added model profiles"
            % (name, REPO_PROFILE)
        )
    requirements = read(ctx.kit / REQUIREMENTS)
    if requirements is not None and isinstance(version, str):
        stated = header_fields(requirements).get("Protocol version")
        if stated != version:
            problems.append(
                "%s states protocol version %s and the manifest states %s" % (REQUIREMENTS, stated, version)
            )
    return problems


def check_adr(ctx):
    problems = []
    folder = ctx.kit / "adr"
    names = sorted(path.name for path in folder.glob("*.md")) if folder.is_dir() else []
    numbers = []
    for name in names:
        where = "adr/" + name
        match = ADR_NAME.match(name)
        if not match:
            problems.append("%s: the name must be four digits, a hyphen and lower-case words" % where)
            continue
        number = match.group(1)
        numbers.append(number)
        text = read(folder / name) or ""
        title = re.match(r"^# ADR (\d{4}): \S", text.split("\n", 1)[0])
        if not title:
            problems.append("%s: the first line must read \"# ADR %s: title\"" % (where, number))
        elif title.group(1) != number:
            problems.append("%s: the heading says ADR %s" % (where, title.group(1)))
        fields = header_fields(text)
        status = fields.get("Status", "")
        if status.split(" ")[0].lower() not in ADR_STATUSES:
            problems.append("%s: \"Status\" must be one of: %s" % (where, ", ".join(ADR_STATUSES)))
        if not valid_date(fields.get("Date", "")):
            problems.append("%s: \"Date\" must be a date written as YYYY-MM-DD" % where)
        order, bodies = sections(text, 2)
        if tuple(order) != ADR_SECTIONS:
            problems.append(
                "%s: the sections must be, in this order: %s. Found: %s"
                % (where, ", ".join(ADR_SECTIONS), ", ".join(order) or "none")
            )
        for heading in order:
            if not bodies.get(heading):
                problems.append("%s: the section \"%s\" is empty" % (where, heading))
    for number in sorted(set(numbers)):
        if numbers.count(number) > 1:
            problems.append("adr/: the number %s is used by more than one file" % number)
    expected = ["%04d" % index for index in range(1, len(set(numbers)) + 1)]
    if sorted(set(numbers)) != expected:
        problems.append("adr/: the numbers must run from 0001 without a gap. Found: %s" % ", ".join(sorted(set(numbers))))
    return problems


def check_trace(ctx):
    problems = []
    intent_text = read(ctx.kit / INTENT)
    requirement_text = read(ctx.kit / REQUIREMENTS)
    if intent_text is None or requirement_text is None:
        return ["%s or %s cannot be read" % (INTENT, REQUIREMENTS)]
    decisions = set(adr_numbers(ctx.kit))

    intents = {}
    for identifier, body in numbered("I", intent_text, 2):
        if identifier in intents:
            problems.append("%s: %s is defined twice" % (INTENT, identifier))
        fields = list_fields(body)
        for name in INTENT_FIELDS:
            if not fields.get(name):
                problems.append("%s: %s has no line \"- %s:\"" % (INTENT, identifier, name))
        intents[identifier] = {
            "requirements": set(re.findall(r"R-\d+", fields.get("Required by", ""))),
            "decisions": set(ADR_LINK.findall(fields.get("Decided in", ""))),
        }
    requirements = {}
    for identifier, body in numbered("R", requirement_text, 3):
        if identifier in requirements:
            problems.append("%s: %s is defined twice" % (REQUIREMENTS, identifier))
        fields = list_fields(body)
        for name in REQUIREMENT_FIELDS:
            if not fields.get(name):
                problems.append("%s: %s has no line \"- %s:\"" % (REQUIREMENTS, identifier, name))
        requirements[identifier] = {
            "intents": set(re.findall(r"I-\d+", fields.get("Serves", ""))),
            "decisions": set(ADR_LINK.findall(fields.get("Decided in", ""))),
        }
    if not intents:
        problems.append("%s defines no intent" % INTENT)
    if not requirements:
        problems.append("%s defines no requirement" % REQUIREMENTS)

    for prefix, defined, where in (("I", intents, INTENT), ("R", requirements, REQUIREMENTS)):
        expected = ["%s-%d" % (prefix, index) for index in range(1, len(defined) + 1)]
        if sorted(defined, key=lambda item: int(item.split("-")[1])) != expected:
            problems.append("%s: the identifiers must run from %s-1 without a gap" % (where, prefix))

    for identifier in sorted(requirements):
        entry = requirements[identifier]
        for intent in sorted(entry["intents"]):
            if intent not in intents:
                problems.append("%s: %s serves %s, which %s does not define" % (REQUIREMENTS, identifier, intent, INTENT))
            elif identifier not in intents[intent]["requirements"]:
                problems.append("%s serves %s, and %s does not list %s under \"Required by\"" % (identifier, intent, intent, identifier))
        if not entry["decisions"]:
            problems.append("%s: %s links to no decision under \"Decided in\"" % (REQUIREMENTS, identifier))
        for number in sorted(entry["decisions"] - decisions):
            problems.append("%s: %s names ADR %s, which adr/ does not hold" % (REQUIREMENTS, identifier, number))
    for identifier in sorted(intents):
        entry = intents[identifier]
        serving = set()
        for requirement in sorted(entry["requirements"]):
            if requirement not in requirements:
                problems.append("%s: %s is required by %s, which %s does not define" % (INTENT, identifier, requirement, REQUIREMENTS))
                continue
            serving |= requirements[requirement]["decisions"]
            if identifier not in requirements[requirement]["intents"]:
                problems.append("%s lists %s under \"Required by\", and %s does not serve %s" % (identifier, requirement, requirement, identifier))
        if not entry["requirements"]:
            problems.append("%s: no requirement serves %s" % (INTENT, identifier))
        for number in sorted(entry["decisions"] - decisions):
            problems.append("%s: %s names ADR %s, which adr/ does not hold" % (INTENT, identifier, number))
        for number in sorted((entry["decisions"] & decisions) - serving):
            problems.append("%s: %s names ADR %s, and no requirement that serves %s is decided there" % (INTENT, identifier, number, identifier))
    used = set()
    for entry in requirements.values():
        used |= entry["decisions"]
    for number in sorted(decisions - used):
        problems.append("ADR %s is not named by any requirement" % number)

    defined = set(intents) | set(requirements)
    for name in markdown_files(ctx.kit):
        text = read(ctx.kit / name) or ""
        for number, line in prose_lines(text):
            for match in ID_MENTION.finditer(line):
                identifier = "%s-%s" % (match.group(1), match.group(2))
                if identifier not in defined:
                    problems.append("%s:%d: %s is not defined" % (name, number, identifier))
    return problems


def check_links(ctx):
    problems = []
    for name in markdown_files(ctx.kit):
        text = read(ctx.kit / name) or ""
        folder = (ctx.kit / name).parent
        for number, line in prose_lines(text):
            for match in LINK.finditer(line):
                target = match.group(1)
                if target.startswith("#") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                    continue
                target = unquote(target.split("#", 1)[0])
                if not target:
                    continue
                resolved = Path(os.path.normpath(str(folder / target)))
                try:
                    inside = resolved.relative_to(ctx.kit).as_posix()
                except ValueError:
                    inside = None
                if inside is None:
                    if ctx.outside_links and not resolved.exists():
                        problems.append("%s:%d: the link target %s does not exist" % (name, number, target))
                elif not exists_exact(ctx.kit, inside):
                    problems.append("%s:%d: the link target %s does not exist with this spelling" % (name, number, target))
    return problems


def check_sources(ctx):
    problems = []
    text = read(ctx.kit / SOURCES)
    if text is None:
        return ["%s cannot be read" % SOURCES]
    defined = []
    for line in text.split("\n"):
        match = SOURCE_DEFINITION.match(line)
        if match:
            defined.append(int(match.group(1)))
    for number in sorted(set(defined)):
        if defined.count(number) > 1:
            problems.append("%s: S%d is defined more than once" % (SOURCES, number))
    if sorted(set(defined)) != list(range(1, len(set(defined)) + 1)):
        problems.append("%s: the numbers must run from S1 without a gap" % SOURCES)
    cited = set()
    for name in markdown_files(ctx.kit):
        if name == SOURCES:
            continue
        body = read(ctx.kit / name) or ""
        for number, line in prose_lines(body):
            for match in CITATION.finditer(line):
                for item in re.findall(r"S(\d+)", match.group(1)):
                    cited.add(int(item))
                    if int(item) not in defined:
                        problems.append("%s:%d: S%s is not defined in %s" % (name, number, item, SOURCES))
    for number in sorted(set(defined) - cited):
        problems.append("%s: S%d is defined and never cited" % (SOURCES, number))
    return problems


def profile_names(kit):
    folder = kit / "model-profiles"
    if not folder.is_dir():
        return []
    return sorted(path.name for path in folder.glob("*.md") if path.name not in ("README.md", "_template.md"))


def check_profiles(ctx):
    problems = []
    template = read(ctx.kit / PROFILE_TEMPLATE)
    if template is None:
        return ["%s cannot be read" % PROFILE_TEMPLATE]
    expected, _ = sections(template, 2)
    for name in PROFILE_FIELDS:
        if name not in header_fields(template):
            problems.append("%s: the line \"- %s:\" is missing" % (PROFILE_TEMPLATE, name))
    for name in profile_names(ctx.kit):
        where = "model-profiles/" + name
        if not PROFILE_NAME.match(name):
            problems.append("%s: the name must be lower-case words joined by hyphens" % where)
        text = read(ctx.kit / where) or ""
        if not text.startswith("# Model profile: "):
            problems.append("%s: the first line must start with \"# Model profile: \"" % where)
        fields = header_fields(text)
        for field in PROFILE_FIELDS:
            value = fields.get(field, "")
            if not value or is_placeholder(value):
                problems.append("%s: the line \"- %s:\" is missing or still holds the hint from the template" % (where, field))
        if fields.get("Profile checked") and not valid_date(fields["Profile checked"]):
            problems.append("%s: \"Profile checked\" must be a date written as YYYY-MM-DD" % where)
        order, bodies = sections(text, 2)
        if order != expected:
            missing = [title for title in expected if title not in order]
            extra = [title for title in order if title not in expected]
            detail = []
            if missing:
                detail.append("missing: " + ", ".join(missing))
            if extra:
                detail.append("not in the template: " + ", ".join(extra))
            if not detail:
                detail.append("the order differs")
            problems.append("%s: the sections differ from the template (%s)" % (where, "; ".join(detail)))
        for title in order:
            if not bodies.get(title):
                problems.append("%s: the section \"%s\" is empty" % (where, title))
    return problems


def model_terms(kit):
    """Return the built-in terms together with the "Terms" line of every model profile."""
    terms = set(BUILTIN_TERMS)
    for name in profile_names(kit):
        text = read(kit / "model-profiles" / name) or ""
        value = header_fields(text).get("Terms", "")
        if is_placeholder(value):
            continue
        for term in value.split(","):
            term = term.strip().strip("`").lower()
            if term:
                terms.add(term)
    return sorted(terms)


def model_free_files(kit):
    names = ["README.md", INTENT, PROFILE_TEMPLATE, RECORD_INDEX, RECORD_TEMPLATE]
    for name in kit_files(kit):
        if name.endswith(".md") and (name.startswith("prd/") or name.startswith("adr/")):
            names.append(name)
    return names


def check_model_free(ctx):
    problems = []
    terms = model_terms(ctx.kit)
    pattern = re.compile(
        r"(?<![A-Za-z0-9])(%s)(?![A-Za-z0-9])" % "|".join(re.escape(term) for term in terms), re.IGNORECASE
    )
    for name in model_free_files(ctx.kit):
        text = read(ctx.kit / name)
        if text is None:
            continue
        for number, line in enumerate(text.split("\n"), 1):
            if name == INTENT and line.startswith(">"):
                continue
            for match in pattern.finditer(line):
                problems.append(
                    "%s:%d: names \"%s\". Knowledge about one model belongs in model-profiles/" % (name, number, match.group(1))
                )
    return problems


def check_evaluations(ctx):
    problems = []
    template = read(ctx.kit / RECORD_TEMPLATE)
    if template is None:
        return ["%s cannot be read" % RECORD_TEMPLATE]
    expected, _ = sections(template, 2)
    for name in RECORD_FIELDS:
        if name not in header_fields(template):
            problems.append("%s: the line \"- %s:\" is missing" % (RECORD_TEMPLATE, name))
    folder = ctx.kit / "evaluations"
    for path in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        if path.name in ("README.md", "_template.md"):
            continue
        where = "evaluations/" + path.name
        if not RECORD_NAME.match(path.name):
            problems.append("%s: the name must be a date and the model identifier, such as 2027-01-15-some-model-id.md" % where)
        text = read(path) or ""
        fields = header_fields(text)
        for field in RECORD_FIELDS:
            value = fields.get(field, "")
            if not value or is_placeholder(value):
                problems.append("%s: the line \"- %s:\" is missing or still holds the hint from the template" % (where, field))
        if fields.get("Date") and not is_placeholder(fields["Date"]) and not valid_date(fields["Date"]):
            problems.append("%s: \"Date\" must be a date written as YYYY-MM-DD" % where)
        if fields.get("Decision", "").lower() not in DECISIONS:
            problems.append("%s: \"Decision\" must be one of: %s" % (where, ", ".join(DECISIONS)))
        order, bodies = sections(text, 2)
        if order != expected:
            problems.append("%s: the sections must be those of the template, in the same order" % where)
        for title in order:
            if not bodies.get(title):
                problems.append("%s: the section \"%s\" is empty" % (where, title))
    return problems


def agent_entry(kit):
    """Return the agent entry file named by the repository profile, or None when it says "none"."""
    text = read(kit / REPO_PROFILE) or ""
    value = header_fields(text).get("Agent entry file", "").strip().strip("`")
    if not value or value.lower() == "none":
        return None
    return value


def check_repo_profile(ctx):
    problems = []
    text = read(ctx.kit / REPO_PROFILE)
    if text is None:
        return ["%s cannot be read" % REPO_PROFILE]
    if not text.startswith("# Repository profile"):
        problems.append("%s: the first line must start with \"# Repository profile\"" % REPO_PROFILE)
    fields = header_fields(text)
    for field in REPO_PROFILE_FIELDS:
        if not fields.get(field) or is_placeholder(fields.get(field, "")):
            problems.append("%s: the line \"- %s:\" is missing" % (REPO_PROFILE, field))
    if fields.get("Profile written") and not valid_date(fields["Profile written"]):
        problems.append("%s: \"Profile written\" must be a date written as YYYY-MM-DD" % REPO_PROFILE)
    confirmed = fields.get("Verify commands confirmed", "")
    if confirmed and confirmed.lower() != "not yet" and not valid_date(confirmed):
        problems.append("%s: \"Verify commands confirmed\" must be a date written as YYYY-MM-DD, or \"not yet\"" % REPO_PROFILE)
    order, bodies = sections(text, 2)
    for title in REPO_PROFILE_SECTIONS:
        if title not in order:
            problems.append("%s: the section \"%s\" is missing" % (REPO_PROFILE, title))
        elif not bodies.get(title):
            problems.append("%s: the section \"%s\" is empty" % (REPO_PROFILE, title))

    value = fields.get("Agent entry file", "").strip().strip("`")
    if value.lower() == "none":
        if len(bodies.get("Agent entry file", "")) < 20:
            problems.append("%s: the section \"Agent entry file\" must say why no agent entry file points to this folder" % REPO_PROFILE)
        return problems
    if not value:
        return problems
    try:
        kit_path = ctx.kit.relative_to(ctx.root).as_posix()
    except ValueError:
        problems.append("the folder is not inside the repository root, so the agent entry file cannot be checked")
        return problems
    entry = read(ctx.root / value)
    if entry is None:
        problems.append("%s names the agent entry file %s, which does not exist" % (REPO_PROFILE, value))
        return problems
    begin = entry.find(MARK_BEGIN)
    end = entry.find(MARK_END)
    if begin < 0 or end < 0 or end < begin:
        problems.append("%s holds no pointer between %s and %s" % (value, MARK_BEGIN, MARK_END))
        return problems
    block = entry[begin:end]
    for needed in (kit_path + "/README.md", kit_path + "/verify.py"):
        if needed not in block:
            problems.append("%s: the pointer does not name %s" % (value, needed))
    return problems


CHECKS = (
    ("files", "the required files exist, spelled as expected", check_files),
    ("manifest", "vendored files match the manifest, and nothing else was added", check_manifest),
    ("adr", "decisions are numbered without gaps and have the required parts", check_adr),
    ("trace", "intents, requirements and decisions point to each other consistently", check_trace),
    ("links", "relative links lead to files that exist", check_links),
    ("sources", "every citation names a defined source, and every source is cited", check_sources),
    ("profiles", "model profiles have the sections of the template, none of them empty", check_profiles),
    ("model-free", "only model profiles and the source list name a model or a vendor", check_model_free),
    ("evaluations", "evaluation records follow the template and state a valid decision", check_evaluations),
    ("repo-profile", "the repository profile is complete, and the agent entry file points here", check_repo_profile),
)


def run_checks(ctx):
    """Run every check and return a list of (name, problems)."""
    results = []
    for name, _, function in CHECKS:
        try:
            problems = function(ctx)
        except Exception as error:  # A crash must show up as a failure and not as a pass.
            problems = ["the check stopped with an error: %s: %s" % (type(error).__name__, error)]
        results.append((name, problems))
    return results


# ---------------------------------------------------------------------------
# Self-test: break a copy in one way at a time and expect the named check to fail.
# ---------------------------------------------------------------------------

class CannotApply(Exception):
    """Raised when a break cannot be applied to the copy, which is itself a failure of the self-test."""


def replace_once(path, old, new):
    text = read(path)
    if text is None or old not in text:
        raise CannotApply("%s does not contain %r" % (path.name, old))
    write(path, text.replace(old, new, 1))


def append(path, addition):
    text = read(path)
    if text is None:
        raise CannotApply("%s cannot be read" % path.name)
    write(path, text + addition)


def drop_heading(path, heading):
    text = read(path)
    line = "## " + heading
    if text is None or line not in text.split("\n"):
        raise CannotApply("%s has no heading %r" % (path.name, heading))
    write(path, "\n".join(item for item in text.split("\n") if item != line))


def first_adr(kit):
    names = sorted(path.name for path in (kit / "adr").glob("*.md"))
    if not names:
        raise CannotApply("adr/ holds no decision")
    return kit / "adr" / names[0]


def break_delete_file(kit, root):
    first_adr(kit).unlink()


def break_model_name(kit, root):
    append(kit / REQUIREMENTS, "\nThis sentence names %s.\n" % BUILTIN_TERMS[0])


def break_link(kit, root):
    replace_once(kit / "README.md", "(Intent.md)", "(Intent-that-is-not-there.md)")


def break_vendored_file(kit, root):
    append(first_adr(kit), "\nOne more sentence.\n")


def break_duplicate_number(kit, root):
    source = first_adr(kit)
    shutil.copyfile(str(source), str(source.parent / (source.name[:4] + "-a-second-file-with-the-same-number.md")))


def break_trace(kit, root):
    text = read(kit / REQUIREMENTS) or ""
    match = re.search(r"^- Serves: .*$", text, re.MULTILINE)
    if not match:
        raise CannotApply("the requirements have no \"Serves\" line")
    write(kit / REQUIREMENTS, text[:match.start()] + "- Serves: I-999" + text[match.end():])


def break_citation(kit, root):
    append(first_adr(kit), "\nA claim without a source that exists [S999].\n")


def break_profile(kit, root):
    names = profile_names(kit)
    template_sections, _ = sections(read(kit / PROFILE_TEMPLATE) or "", 2)
    if not names or not template_sections:
        raise CannotApply("there is no model profile or no template section to remove")
    drop_heading(kit / "model-profiles" / names[0], template_sections[-1])


def break_record(kit, root):
    template = read(kit / RECORD_TEMPLATE)
    if template is None:
        raise CannotApply("the record template cannot be read")
    write(kit / "evaluations" / "2000-01-01-self-test.md", template)


def break_repo_profile(kit, root):
    drop_heading(kit / REPO_PROFILE, "Actions that cannot be undone")


def break_pointer(kit, root):
    entry = agent_entry(kit)
    if entry is None:
        order, bodies = sections(read(kit / REPO_PROFILE) or "", 2)
        body = bodies.get("Agent entry file", "")
        if not body:
            raise CannotApply("the repository profile has no text under \"Agent entry file\"")
        replace_once(kit / REPO_PROFILE, body, "None.")
    else:
        replace_once(root / entry, MARK_BEGIN, "")


BREAKS = (
    ("a decision file is deleted", "files", break_delete_file),
    ("a vendored file is edited", "manifest", break_vendored_file),
    ("two decisions share one number", "adr", break_duplicate_number),
    ("a requirement serves an intent that does not exist", "trace", break_trace),
    ("a link leads to a file that does not exist", "links", break_link),
    ("a citation names a source that is not defined", "sources", break_citation),
    ("a model profile loses a section", "profiles", break_profile),
    ("the requirements name a model", "model-free", break_model_name),
    ("an evaluation record states no valid decision", "evaluations", break_record),
    ("the repository profile loses a required section", "repo-profile", break_repo_profile),
    ("the pointer from the agent entry file is removed", "repo-profile", break_pointer),
)


def copy_for_test(ctx, destination):
    """Copy the folder, and the agent entry file if there is one, into an empty repository root."""
    try:
        kit_path = ctx.kit.relative_to(ctx.root)
    except ValueError:
        kit_path = Path(ctx.kit.name)
    kit_copy = destination / kit_path
    shutil.copytree(str(ctx.kit), str(kit_copy), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    entry = agent_entry(ctx.kit)
    if entry is not None and (ctx.root / entry).is_file():
        target = destination / entry
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(str(ctx.root / entry), str(target))
    return Context(kit_copy, destination, outside_links=False)


def self_test(ctx):
    """Return 0 when the unbroken copy passes and every break is caught by the check that should catch it."""
    with tempfile.TemporaryDirectory() as temporary:
        base = Path(temporary).resolve()
        control = copy_for_test(ctx, base / "control")
        failing = [(name, problems) for name, problems in run_checks(control) if problems]
        if failing:
            print("SELF-TEST FAIL: the unbroken copy does not pass, so the breaks would prove nothing.")
            for name, problems in failing:
                print("  %s: %s" % (name, problems[0]))
            return 1
        print("pass    the unbroken copy passes every check")
        missed = 0
        for index, (label, expected, function) in enumerate(BREAKS, 1):
            copy = copy_for_test(ctx, base / ("break-%02d" % index))
            try:
                function(copy.kit, copy.root)
            except CannotApply as error:
                missed += 1
                print("MISSED  %s (the break could not be applied: %s)" % (label, error))
                continue
            failed = [name for name, problems in run_checks(copy) if problems]
            if expected in failed:
                print("caught  %s (check: %s)" % (label, expected))
            else:
                missed += 1
                print("MISSED  %s (expected the check \"%s\" to fail; failing checks: %s)" % (label, expected, ", ".join(failed) or "none"))
    if missed:
        print("SELF-TEST FAIL: %d of %d breaks were not caught" % (missed, len(BREAKS)))
        return 1
    print("SELF-TEST PASS: %d of %d breaks were caught" % (len(BREAKS), len(BREAKS)))
    return 0


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------

def find_root(kit):
    """Return the nearest folder above the kit that holds a .git entry, or the folder two levels up."""
    for candidate in kit.parents:
        if (candidate / ".git").exists():
            return candidate
    return kit.parent.parent


def report(ctx):
    manifest, _ = load_manifest(ctx.kit)
    version = manifest.get("protocol_version") if manifest else "unknown"
    try:
        shown = ctx.kit.relative_to(ctx.root).as_posix()
    except ValueError:
        shown = ctx.kit.name
    print("Model evaluation protocol, version %s, in %s" % (version, shown))
    results = run_checks(ctx)
    failed = 0
    for name, problems in results:
        if problems:
            failed += 1
            print("FAIL  %s" % name)
            for problem in problems[:40]:
                print("      %s" % problem)
            if len(problems) > 40:
                print("      and %d more" % (len(problems) - 40))
        else:
            print("PASS  %s" % name)
    if failed:
        print("RESULT: FAIL, %d of %d checks failed" % (failed, len(results)))
        return 1
    print("RESULT: PASS, %d of %d checks passed" % (len(results), len(results)))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the model evaluation protocol folder.")
    parser.add_argument("--kit", help="the folder to check. Default: the folder of this script")
    parser.add_argument("--repo-root", help="the repository root. Default: the nearest folder above that holds .git")
    parser.add_argument("--self-test", action="store_true", help="break copies of the folder and expect each break to be caught")
    parser.add_argument("--list", action="store_true", help="list the checks")
    arguments = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if arguments.list:
        for name, description, _ in CHECKS:
            print("%-13s %s" % (name, description))
        return 0
    kit = Path(arguments.kit).resolve() if arguments.kit else Path(__file__).resolve().parent
    if not kit.is_dir():
        parser.error("%s is not a folder" % arguments.kit)
    root = Path(arguments.repo_root).resolve() if arguments.repo_root else find_root(kit)
    ctx = Context(kit, root)
    if arguments.self_test:
        return self_test(ctx)
    return report(ctx)


if __name__ == "__main__":
    sys.exit(main())
