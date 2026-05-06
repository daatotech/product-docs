---
title: "Language Settings"
module: "Platform"
flow: "Access And Identity"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/account-settings/103000083977-how-to-change-your-language-settings.md"
---

# Language Settings

## Purpose

Language handling controls which translation file, interface language, table labels, date labels, and number formatting conventions are used for a user.

## Who Can Use It

Every signed-in user can change their own interface language from the global navigation. If no value is saved, Daato uses English.

## Where To Find It

Use the language flag button in the top global navigation, next to the notifications button and profile avatar. The menu shows the available languages. English and German are always available; additional languages appear when the other-languages feature flag is enabled.

## How It Works

When the app loads, it reads the user's saved language from the authenticated user object. It then asks the translation system to switch to that language and also changes the UI library locale used by tables and other controls.

When a user chooses a language from the top navigation menu, the frontend saves the new language on the user profile, refreshes the authentication token, updates the active translation language, and shows a success notification.

Translation JSON files are fetched from the configured translation location. Depending on the environment, this can be a local `/translations/{language}.json` file, EQS-specific translation files, or hosted storage.

Some module help links are adjusted to the user's language by replacing `/en/` in the URL with the active language code.

## Cases And Rules

- Missing user language means English.
- The app language follows the saved user language, not the browser language, for the main authenticated product.
- The visible language switcher is in the global navigation, not in the profile form.
- English and German are available by default.
- French, Spanish, Italian, Hungarian, Swedish, Norwegian, and Finnish are controlled by the other-languages feature flag.
- Public grievance pages use a separate browser-country helper and can choose German when the browser reports Germany; otherwise they default to English.
- If a translation key is missing, the interface may show the key or the configured fallback instead of a polished label.
- Some export/import helpers also use the current language for translated headers and option labels.
- The API accepts a language value when updating a user profile, and the global language menu uses that profile update endpoint.

## Information Saved

The language is stored as a user attribute. It is read by the frontend through the authenticated user object and can be written through the profile update API if a client sends it.

## Limits And Exceptions

The older Freshdesk article describes changing language through the user profile. Current product behavior uses the top navigation language button instead.

## Implementation References

- Translation setup and runtime language switch: `apps/frontend/src/main.tsx`
- Supported language metadata: `apps/frontend/translations/languages`
- Global navigation language menu: `apps/frontend/src/components/ModuleNavigation/index.tsx`
- Profile screen: `apps/frontend/src/app/routes/Profile/Profile.tsx`
- Profile update API: `apps/api/src/app/users/users.controller.ts`, `apps/api/src/app/users/users.service.ts`, `apps/api/src/app/users/dto/update-user.dto.ts`
- Public grievance language helper: `apps/frontend/src/hooks/useDetermineLanguage.js`
- Translation lookup helper for docs: `tools/lookup_translation.py`

## Source Evidence

- [How to change your language settings?](../../99-source-freshdesk/content/general-settings-and-configuation/account-settings/103000083977-how-to-change-your-language-settings.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older profile-based guidance. Current product behavior uses the global navigation language button.

### How to change your language settings?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000083977-how-to-change-your-language-settings-](https://daato.freshdesk.com/en/support/solutions/articles/103000083977-how-to-change-your-language-settings-)

Changing languages, if needed, is usually one of the first actions taken. To do so, use the language flag button in the top global navigation.

![Image](../../99-source-freshdesk/assets/articles/103000083977/image-001.png)

Choose the language from the menu. English and German are available by default; other languages can appear when enabled for the instance.

The setting is saved when you choose the language.

![Image](../../99-source-freshdesk/assets/articles/103000083977/image-002.png)
