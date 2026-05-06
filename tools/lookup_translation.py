#!/usr/bin/env python3
"""Look up translation values without loading the full file into chat context."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


DEFAULT_TRANSLATIONS_FILE = (
	Path(__file__).resolve().parents[1] / "docs" / "92-translations" / "en.json"
)


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(
		description="Look up keys in a flat Tolgee/i18next JSON export."
	)
	parser.add_argument(
		"keys",
		nargs="*",
		help="Exact translation key(s) to fetch. If omitted, use search filters.",
	)
	parser.add_argument(
		"--file",
		type=Path,
		default=DEFAULT_TRANSLATIONS_FILE,
		help=f"Translation JSON file. Defaults to {DEFAULT_TRANSLATIONS_FILE}.",
	)
	parser.add_argument("--prefix", help="Only return keys with this prefix.")
	parser.add_argument("--contains", help="Only return keys containing this text.")
	parser.add_argument(
		"--value-contains",
		help="Only return values containing this text.",
	)
	parser.add_argument("--regex", help="Only return keys matching this regex.")
	parser.add_argument(
		"--value-regex",
		help="Only return values matching this regex.",
	)
	parser.add_argument(
		"--ignore-case",
		action="store_true",
		help="Use case-insensitive matching for filters.",
	)
	parser.add_argument(
		"--limit",
		type=int,
		default=25,
		help="Maximum search results to print. Exact key lookup is not limited.",
	)
	parser.add_argument(
		"--max-value-chars",
		type=int,
		default=300,
		help="Maximum value length in text/TSV output.",
	)
	parser.add_argument(
		"--format",
		choices=("text", "json", "tsv"),
		default="text",
		help="Output format.",
	)
	return parser.parse_args()


def load_translations(path: Path) -> dict[str, str]:
	try:
		with path.open(encoding="utf-8") as file:
			data: Any = json.load(file)
	except FileNotFoundError:
		raise SystemExit(f"Translation file not found: {path}")
	except json.JSONDecodeError as error:
		raise SystemExit(f"Invalid JSON in {path}: {error}")

	if not isinstance(data, dict):
		raise SystemExit(f"Expected a flat object in {path}, got {type(data).__name__}")

	normalized: dict[str, str] = {}
	for key, value in data.items():
		if not isinstance(key, str):
			raise SystemExit(f"Expected string keys in {path}, got {type(key).__name__}")
		normalized[key] = value if isinstance(value, str) else json.dumps(value)
	return normalized


def contains(haystack: str, needle: str, ignore_case: bool) -> bool:
	if ignore_case:
		return needle.casefold() in haystack.casefold()
	return needle in haystack


def compile_pattern(pattern: str | None, ignore_case: bool) -> re.Pattern[str] | None:
	if not pattern:
		return None
	flags = re.IGNORECASE if ignore_case else 0
	try:
		return re.compile(pattern, flags)
	except re.error as error:
		raise SystemExit(f"Invalid regex {pattern!r}: {error}")


def search(data: dict[str, str], args: argparse.Namespace) -> dict[str, str]:
	key_regex = compile_pattern(args.regex, args.ignore_case)
	value_regex = compile_pattern(args.value_regex, args.ignore_case)
	results: dict[str, str] = {}

	for key, value in data.items():
		if args.prefix and not (
			key.casefold().startswith(args.prefix.casefold())
			if args.ignore_case
			else key.startswith(args.prefix)
		):
			continue
		if args.contains and not contains(key, args.contains, args.ignore_case):
			continue
		if args.value_contains and not contains(
			value, args.value_contains, args.ignore_case
		):
			continue
		if key_regex and not key_regex.search(key):
			continue
		if value_regex and not value_regex.search(value):
			continue

		results[key] = value
		if len(results) >= args.limit:
			break

	return results


def truncate(value: str, max_chars: int) -> str:
	one_line = " ".join(value.splitlines())
	if max_chars <= 0 or len(one_line) <= max_chars:
		return one_line
	if max_chars <= 3:
		return one_line[:max_chars]
	return one_line[: max_chars - 3] + "..."


def print_results(
	results: dict[str, str],
	output_format: str,
	max_value_chars: int,
) -> None:
	if output_format == "json":
		print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
		return

	if output_format == "tsv":
		for key, value in results.items():
			print(f"{key}\t{truncate(value, max_value_chars)}")
		return

	for key, value in results.items():
		print(f"{key}: {truncate(value, max_value_chars)}")


def main() -> int:
	args = parse_args()
	data = load_translations(args.file)

	if args.keys:
		results = {key: data[key] for key in args.keys if key in data}
		missing = [key for key in args.keys if key not in data]
		print_results(results, args.format, args.max_value_chars)
		for key in missing:
			print(f"Missing translation key: {key}", file=sys.stderr)
		return 1 if missing else 0

	if not any(
		[args.prefix, args.contains, args.value_contains, args.regex, args.value_regex]
	):
		raise SystemExit(
			"Provide exact key(s) or at least one search filter. Use --help for examples."
		)

	results = search(data, args)
	print_results(results, args.format, args.max_value_chars)
	return 0 if results else 1


if __name__ == "__main__":
	raise SystemExit(main())
