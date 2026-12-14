# Delivery Specification (Formal Content = Word + PDF; Citation Markers = Superscript Cross-References)

> Rule source: SKILL.md hard constraint 13. This file provides default parameters and a checklist; once the target school/journal template is available, change only the parameters, not the rules.

## 1. Format Rules

| Content type | Delivery form |
|---|---|
| Skeleton, main text, abstract, references, appendices, revised manuscript, and other **formal content** | **Two files: Word (.docx) + PDF**, same name and same directory; the PDF is converted from the docx, and the two must match |
| **Question list** (the formal confirmation document under hard constraint 20) | **Two files: Word + PDF**; this applies to both the fill-in version and the full version; a chat-only version is not acceptable |
| Conversation, inquiries, judgements, diagnoses, risk warnings, and progress notes (excluding the question list) | Plain text; no file |
| Intermediate working files (data tables, extracted frames, diffs, reports, checklists) | Native format is fine; conversion is not required |

Markdown serves only as the working draft (for chapter-by-chapter revision and comparison); **all deliveries must be converted to docx + pdf**; do not deliver md alone or only a plain-text main text.

## 2. Default Layout Settings (Until the School Template Is Available)

| Item | Setting |
|---|---|
| Paper and margins | A4; top 2.54 / bottom 2.54 / left 3.0 / right 2.5 cm |
| Main text | SimSun, 12pt; line spacing 1.5; first-line indent 2 characters |
| Paper title | SimHei, 18pt, centered |
| Level-1 heading | SimHei, 16pt, centered, 12pt before and after |
| Level-2 heading | SimHei, 14pt, left-aligned, 12pt before / 6pt after |
| Level-3 heading | SimHei, 12pt, bold |
| Tables | 10.5pt; bold header row; solid borders |
| Page numbers | Centered in the footer |

## 3. Citation Markers: Superscript + Cross-Reference (Hard Requirement)

The `[1]`–`[n]` markers in the main text **must not be typed manually**; they must be Word's "References → Cross-reference → Numbered item":

1. **Use numbered items for references**: apply `List Number` to each reference paragraph (Word auto-numbers 1–n), and attach a bookmark `_Ref01`…`_Refnn` to each entry;
2. **Main-text citation markers are fields**: superscript `[` + `REF _Ref0n \r \h` + superscript `]`; `\r` takes the numbered-item sequence, `\h` makes it a hyperlink;
3. **Refresh and it follows**: in Word, Ctrl+A → F9; after adding, deleting, or reordering references, main-text citation markers update automatically;
4. Working-draft convention: write `<sup>[1]</sup>` in Markdown and let the generation script convert it into a field; **do not** paste a manually typed `[1]` from Word back into the working draft.

To check whether a citation marker is a true cross-reference: select the marker and press Shift+F9 (or Alt+F9 to show field codes); you should see `REF _Ref… \r \h`; if it is only plain text, it is non-compliant.

## 4. How to Generate

- Working draft `*.md` → docx: write a Markdown-subset conversion script (heading levels, tables, superscript fields, page numbers);
- docx → pdf: use `office_convert`; after conversion, verify the `%PDF-` header and the non-empty page count;
- Keep working drafts and final deliverables in separate directories: leave working drafts in the original directory and put final deliverables in `delivery/`, with matching filenames and a discernible version number or date.

## 5. Pre-Delivery Checklist

- [ ] Formal content exists as both docx and pdf, and the two match
- [ ] If a question list is issued: both docx + pdf exist (same for fill-in and full versions); a chat-only version has not been given on the grounds that "inquiries do not produce files"
- [ ] The PDF opens, has a normal page count, and its first bytes are `%PDF-`
- [ ] Every citation marker is superscript and a REF field, and no field result shows "Error! Reference source not found"
- [ ] Reference entries are numbered items, and their numbers correspond one-to-one with main-text citation markers
- [ ] Pure conversation/judgement content has not been turned into files
