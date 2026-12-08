---
name: audit-entropia-cross-links
description: Audit and add or repair Markdown cross-links throughout Entropia chronicle records. Use when the user asks to link, cross-reference, review or fix links in an NPC profile, world record, timeline, campaign thread, or other chronicle document. Always audit every relevant occurrence in the full target document, not only examples reported by the user.
---

# Audit Entropia cross-links

Workflow only. Repository rules and document formats remain authoritative in `00-project/rules.md`, `00-project/format-*.md`, `00-project/glossary.md` and `AGENTS.md`.

## Core standard

The goal is complete, accurate navigation between existing chronicle records. This is a document-wide audit, not a patch limited to names or lines mentioned in the request.

- Find and link **every relevant occurrence** of an entity in the target document, including repeated mentions, aliases, inflected Slovak forms and references in lists or prose.
- Do not add links to the NPC profile header/metadata block. In an NPC profile this is the block between the title and the first section heading (for example `## Súhrn`). Keep all header fields plain text, including `Skupina`, `Rola` and entity names. Links belong in the body only.
- Do not create self-links to the document being edited (for example, do not link every mention of Tasha/Iggwilv to Tasha's own profile).
- Link only to an existing, canonical repository record and an existing heading/anchor. Never invent a file, anchor, alias, relationship or destination.
- If no suitable record exists, leave the term unlinked. Do not link it to a merely related or approximate record.
- Preserve the document's wording, facts, structure and formatting. A cross-link task is not permission for editorial or lore changes.
- Keep claims, uncertainty and attribution unchanged. Do not use outside D&D lore or web sources to decide what an entity means.

## Load and establish source of truth

1. Read `AGENTS.md` and `00-project/rules.md`. Read the relevant format file(s): `format-npc.md`, `format-world.md` and/or `format-timeline.md`.
2. Check canonical spellings in `00-project/glossary.md`.
3. Inspect the current repository tree and indexes. Use `03-characters/README.md` for NPC/party records, `04-world/INDEX.md` for world records, `05-timeline/SESSIONS.md` and date files for timeline links, and `06-campaign/INDEX.md` for campaign threads. Open only relevant records and blocks; do not read the entire repository.
4. The current repository state is authoritative. Re-read the target document and every destination record needed to confirm its path and anchor before editing. Do not rely on previous conversation copies.
5. For a change that will be written to Git, follow `00-project/git-workflow.md`: use a documentation branch from the latest `main`, never write directly to `main`, and do not rewrite shared branch history without explicit approval.

## Audit procedure

1. Read the **entire target document** and identify its scope and document type.
2. Build an entity checklist from the text and repository records. Consider, where applicable:
   - NPCs, aliases, titles and known alternate names;
   - player characters and their dedicated anchors in `03-characters/party.md`;
   - items, artefacts and named objects;
   - locations, regions, planes, factions and groups;
   - named lore concepts and deities;
   - in-world dates and their date documents;
   - campaign threads and other explicitly maintained records.
3. For each candidate entity, resolve the canonical destination from repository indexes/registers and verify the actual filename and heading anchor. Check Slovak inflections and aliases, but link only when the referent is unambiguous in context.
4. Search or inspect the **whole target file** for every occurrence of each resolved entity. Do not stop after linking the first mention or after fixing the examples named by the user.
5. Add a relative Markdown link at every relevant body occurrence that is not already correctly linked. Preserve the grammatical form in the visible link text. Do not create nested Markdown links or link text that already belongs to a different valid link.
6. Review existing links as well as missing links: confirm that destinations and anchors exist, paths are correct relative to the target file, and the link points to the right entity.
7. For NPC profiles, separately inspect the header block and ensure it contains **no Markdown links**. This exception applies even when a header field names an entity that has a canonical record.
8. Do not link generic words, ambiguous references, unsupported entities, or names with no matching canonical record. Record these exclusions in the audit report when they are material.
9. Do not change indexes or generated files manually. Follow the repository's existing index-generation and validation rules.

## Verification checklist

Before reporting completion, verify all of the following:

- Every relevant occurrence of every resolved entity in the target document is linked, not just the first occurrence or user-highlighted examples.
- All existing relevant links were checked for correct target, relative path and anchor.
- No nested Markdown links were introduced.
- No self-links were introduced.
- NPC profile header/metadata block contains no links.
- No prose, facts, dates, source references or document structure changed beyond the requested link corrections.
- Terms without a valid canonical destination remain unlinked rather than receiving guessed links.
- Run `python scripts/validate.py` when the repository environment permits. Do not simulate its output. If it cannot be run, state that and rely on CI when available.
- Inspect the final diff and confirm only files within the requested scope changed.

## Report

State the target file(s), categories of entities audited, whether all occurrences were checked, notable terms intentionally left unlinked because no canonical record exists, validation performed or unavailable, branch and commit, and PR URL/state when applicable. Never claim that the audit is complete unless the full target document and its repeated occurrences were checked. Never claim a write, commit, branch or PR exists unless it succeeded and was verified.
