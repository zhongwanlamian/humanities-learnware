# Film Shot Analysis Workflow (for creative statement reports)

> Applies to: creative statement reports in film and television within the arts, where the finished film must be turned into recomputable editing data. Not applicable to purely textual or literature-based research.

## 0. Prerequisites

- Finished film (mp4/mov); storyboard and screenplay (preferable if available); ffmpeg (if not on PATH, locate the locally installed ffmpeg.exe).
- Confirm first: **whether every episode has a shared opening/ending**. Shared opening credits must be listed separately and removed; otherwise ASL is inflated.

## 1. Shot detection

```
ffmpeg -i ep.mp4 -vf "select='gt(scene,0.30)',showinfo" -an -f null -
```

Parse `pts_time:` from stderr to obtain cut points; timeline = [0, cut points…, duration].

## 2. Subtracting opening and ending

- Opening: if the first shot's duration is highly consistent across episodes (e.g., 10.8 s) and the image is identical, classify it as shared opening credits and remove the whole segment;
- If the first shot is slightly longer than the opening credits, keep the "remainder after the opening" as the first shot of the main content; do not delete the entire shot;
- End credits are likewise listed separately.

## 3. Metrics

| Metric | Formula |
|---|---|
| ASL | Total main-content duration ÷ number of main-content shots |
| Cutting rate | Number of shots ÷ (main-content minutes) |
| Duration distribution | <1s / 1–3s / 3–6s / 6–10s / ≥10s |
| Per-episode pacing | ASL per episode |
| Design-side comparison | Number of storyboard shots, average duration, shot-scale composition, share of dialogue shots |

## 4. Mandatory missed-cut verification

Automated detection recognizes hard cuts only. The following three types **will definitely be missed** and must be checked by sampling frames:

1. **Shot/reverse-shot at the same shot scale/lighting position** (most common in dialogue scenes);
2. **Opening → main-content transition** (black frame/dissolve);
3. **Dissolves, flash-to-white, time jumps**.

Method: for shots >9 s, sample 6–8 frames proportionally and stitch them into a contact sheet; for shots <0.8 s, sample the first and last frames to confirm whether there is a false detection. Lowering the threshold (e.g., 0.30→0.20) catches same-scale reverse shots, but may misclassify flicker within generated images as cuts; merge consecutive segments under 0.25 s, and report a **threshold range** rather than a single value in the text.

**Editing-software project files**: `draft_content.json` and `draft_meta_info.json` inside Jianying `.jypack` files are encrypted and the timeline cannot be read; they serve only as corroborating evidence that "a project exists", while data still rely on finished-film detection. If an unencrypted project (XML/JSON from other software) is available, prefer the project.

## 5. Comparison with the storyboard

- First confirm whether the storyboard and the finished film cover the same batch of episodes; for different batches, write only "design tendency vs. realized tendency" and do not align shot by shot.
- Write differences as tendencies (e.g., "the realized version is about 26% faster than the design") and note the cross-batch limitation.

## 6. Deliverables

1. Shot table CSV (episode / shot number / start–end / duration);
2. Metrics summary (including definitions and missed-cut notes);
3. Viewing notes (second-by-second observation of key passages, marked "frame-sampling observation, not shot-by-shot verification").

## 7. Three prohibitions

- Writing the "detection ceiling" as exact ASL (must write "ceiling; shorter after manual verification");
- Inferring "patterns of a genre" from a single work;
- Describing the method as "the original design" without a creation log (only retrospective reconstruction is allowed; intention must be corroborated).
