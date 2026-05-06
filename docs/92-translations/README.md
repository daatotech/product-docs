# Translations

This folder stores exported UI translations for use during feature documentation.

Current file:

- `en.json`: English translation export, formatted as a flat JSON object: `{ "[key: string]": "[value: string]" }`.

The file is intentionally large and should not be loaded into model context directly. Use the lookup helper instead:

```bash
python3 tools/lookup_translation.py about
python3 tools/lookup_translation.py accepted abbreviation.forExample --format json
python3 tools/lookup_translation.py --prefix actionConfirmationModal --limit 10
python3 tools/lookup_translation.py --contains datapoint --value-contains required --limit 20
```

Notes for future documentation work:

- Treat translation values as the source for user-facing UI labels and messages.
- Use code references to find translation keys, then resolve the English copy through the lookup helper.
- Do not infer feature behaviour from UI copy alone; combine translations with frontend, API, Core config, and model analysis.
