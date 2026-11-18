# Reproducing data in "Study on the transverse hardness distribution in strip-induced vibration of the Stand S4 cold rolling mill" with a random number generator

**Summary**

- All 1,200 values of column `value` in the six supplementary workbooks (200 per sheet; `41598_2025_31129_MOESM1_ESM.xlsx` to `..._MOESM6_ESM.xlsx`, sheets A1-A6) are reproduced to the printed decimal by one MATLAB recipe: `rng('default'); round(a + b*randn, 1)`, with one pair (a, b) per sheet and the six sheets taking consecutive blocks of the `randn` stream (draws 1-1200).
- The paper presents these values as "Measured Vickers hardness of strips in the attached Excel files." It does not say they were generated.
- Table 1 (mean and SD of the hardness) equals the mean and SD of the sheet values for five of its six rows, so the table is built on these values. The sixth row (Strip 1# operating side, 175.1 / 22.9) does not equal its sheet's mean and SD (169.12 / 17.72); this is not explained.
- For every sheet exactly one (a, b) pair with one decimal reproduces all 200 values, and no pair with whole numbers does (`checks.py`).

## Paper

Weiquan Sun, Xiaoqiang Yan, Lirong Sun, Shen Wang, Zongqing Yan, Yuchen Chen, Weijing Yun. "Study on the transverse hardness distribution in strip-induced vibration of the Stand S4 cold rolling mill". *Scientific Reports* 16, article 1392 (2025/2026). DOI: [10.1038/s41598-025-31129-4](https://doi.org/10.1038/s41598-025-31129-4). Europe PMC: [PMC12796278](https://europepmc.org/article/MED/41339736).

## Table or Dataset

Six supplementary workbooks, one per strip and section, each with one sheet whose first cell reads, for example, Table of Strip 2# operating side Vickers hardness (workbook MOESM1), and columns `Name` (1-200) and `value`:

| workbook | sheet | strip and section |
|---|---|---|
| MOESM1 | A4 | Strip 2# operating side |
| MOESM2 | A2 | Strip 1# central |
| MOESM3 | A3 | Strip 1# drive side |
| MOESM4 | A1 | Strip 1# operating side |
| MOESM5 | A5 | Strip 2# central |
| MOESM6 | A6 | Strip 2# drive side |

What the paper says they are (section "The first step"): "In this paper, we present a Vickers hardness measurement scheme for strips, designed to assess hardness along the width direction". "Within each region, hardness measurements are taken at intervals of 1 mm, resulting in 200 measurement points per section (N=200). A total of two pieces of strip steel are evaluated; the first is referred to as Strip 1#, and the second as Strip 2#. Measured Vickers hardness of strips in the attached Excel files." "The Vickers hardness values were analyzed using Gaussian statistical methods, and the corresponding mean values and standard deviations were calculated, as presented in Table 1." The Conclusion says the Vickers hardness of two steel strips "was measured and integrated with an established vertical structural dynamic model of the Stand S4".

Table 1 ("Vickers hardness mean and standard deviation") lists an average and an SD for each of the six strip sections. The paper uses the hardness distribution as the excitation in its finite element model of the mill (sections "Model simulation analysis", "Condition I", "Condition II").

Data availability: "All data presented in this study have been archived with the corresponding author. For data access or collaboration, interested parties are encouraged to contact the corresponding author directly." The text does not use the words simulated, random or generated for the hardness values. (It speaks of "the random spatial distribution of strip hardness along the width direction" in "Condition I", in the sense of the variation of hardness across the strip.)

## Finding

The recipe, in MATLAB (the language the stream belongs to):

```matlab
rng('default');                     % Mersenne Twister, seed 5489 (also rng(0))
Z = randn(200, 6);                  % 1200 draws, column by column
strip2_operating = round(181.5 + 17.9*Z(:,1), 1);   % MOESM1, sheet A4, draws    1-200
strip2_central   = round(176.8 + 17.4*Z(:,2), 1);   % MOESM5, sheet A5, draws  201-400
strip2_drive     = round(180.4 + 18.5*Z(:,3), 1);   % MOESM6, sheet A6, draws  401-600
strip1_operating = round(170.3 + 17.7*Z(:,4), 1);   % MOESM4, sheet A1, draws  601-800
strip1_central   = round(168.6 + 17.2*Z(:,5), 1);   % MOESM2, sheet A2, draws  801-1000
strip1_drive     = round(170.5 + 18.1*Z(:,6), 1);   % MOESM3, sheet A3, draws 1001-1200
```

- Each value is a normal (Gaussian) draw with a mean a and SD b that are both given to one decimal, rounded to one decimal. Name n of a sheet is draw n of the sheet's block. The values lie between 113.1 and 245.6 HV (`checks.py` and `compare.csv`).
- The six blocks follow one another without gaps or overlap: draws 1-1200, in the order Strip 2# (operating side, central, drive side), then Strip 1# (operating side, central, drive side). That is the order of a single program drawing the six sections in turn (or `randn(200,6)`).
- Whole numbers in the sheets (134 of 1,200, stored as integers or as x.0) are generated values that round to .0, not a separate set of values.
- The a and b of a sheet are not Table 1's numbers: Table 1's average and SD match the mean and SD of the 200 generated values, which differ from a and b because the 200 draws of a block do not have mean 0 and SD 1 (observations 1 and 4 below).
- The paper does not state that the values were simulated, drawn from a generator or taken from a distribution with a seed.

`python replay.py` reads the transcribed values and the exported `randn` stream, writes `compare.csv` and ends with:

```
1200 of 1200 published cells (column 'value', six sheets) reproduced exactly at one decimal.
```

`octave --no-gui --quiet replay.m` prints the same last line, with `1200 of 1200 published cells (column 'value', six sheets) reproduced exactly at one decimal.` Under MATLAB the script computes `randn` and checks it against the exported stream.

## Published vs generated values

First three and last two Names of each sheet; the 200 rows of each sheet are in `compare.csv` (columns `published`, `generated`, `diff`). "Stream draw" counts from 1 over all 1,200 draws.

<table>
<tr><th>workbook</th><th>sheet</th><th>Name</th><th>stream draw</th><th>published <code>value</code></th><th>generated (rounded as printed)</th><th>generated (exact)</th></tr>
<tr><td>MOESM1</td><td>A4-Strip 2# operating side</td><td>1</td><td>1</td><td>191.1</td><td>191.1</td><td>191.1242417978752</td></tr>
<tr><td>MOESM1</td><td>A4-Strip 2# operating side</td><td>2</td><td>2</td><td>214.3</td><td>214.3</td><td>214.32654176125203</td></tr>
<tr><td>MOESM1</td><td>A4-Strip 2# operating side</td><td>3</td><td>3</td><td>141.1</td><td>141.1</td><td>141.0666411880347</td></tr>
<tr><td>MOESM1</td><td>A4-Strip 2# operating side</td><td>199</td><td>199</td><td>177.7</td><td>177.7</td><td>177.7461312428416</td></tr>
<tr><td>MOESM1</td><td>A4-Strip 2# operating side</td><td>200</td><td>200</td><td>192.7</td><td>192.7</td><td>192.6909073918685</td></tr>
<tr><td>MOESM5</td><td>A5-Strip 2# central</td><td>1</td><td>201</td><td>180</td><td>180.0</td><td>179.98815437622503</td></tr>
<tr><td>MOESM5</td><td>A5-Strip 2# central</td><td>2</td><td>202</td><td>158.9</td><td>158.9</td><td>158.8820447419408</td></tr>
<tr><td>MOESM5</td><td>A5-Strip 2# central</td><td>3</td><td>203</td><td>193.3</td><td>193.3</td><td>193.3164598616798</td></tr>
<tr><td>MOESM5</td><td>A5-Strip 2# central</td><td>199</td><td>399</td><td>174.8</td><td>174.8</td><td>174.75030976673747</td></tr>
<tr><td>MOESM5</td><td>A5-Strip 2# central</td><td>200</td><td>400</td><td>189</td><td>189.0</td><td>188.9653898054085</td></tr>
<tr><td>MOESM6</td><td>A6-Strip 2# drive side</td><td>1</td><td>401</td><td>185.4</td><td>185.4</td><td>185.38849987175706</td></tr>
<tr><td>MOESM6</td><td>A6-Strip 2# drive side</td><td>2</td><td>402</td><td>189.5</td><td>189.5</td><td>189.54431052451912</td></tr>
<tr><td>MOESM6</td><td>A6-Strip 2# drive side</td><td>3</td><td>403</td><td>153</td><td>153.0</td><td>152.96226108345587</td></tr>
<tr><td>MOESM6</td><td>A6-Strip 2# drive side</td><td>199</td><td>599</td><td>193</td><td>193.0</td><td>193.03483910807086</td></tr>
<tr><td>MOESM6</td><td>A6-Strip 2# drive side</td><td>200</td><td>600</td><td>202.1</td><td>202.1</td><td>202.05626021065868</td></tr>
<tr><td>MOESM4</td><td>A1-Strip 1# operating side</td><td>1</td><td>601</td><td>178.7</td><td>178.7</td><td>178.72273239482666</td></tr>
<tr><td>MOESM4</td><td>A1-Strip 1# operating side</td><td>2</td><td>602</td><td>195.3</td><td>195.3</td><td>195.29651855006773</td></tr>
<tr><td>MOESM4</td><td>A1-Strip 1# operating side</td><td>3</td><td>603</td><td>170.7</td><td>170.7</td><td>170.7001701722799</td></tr>
<tr><td>MOESM4</td><td>A1-Strip 1# operating side</td><td>199</td><td>799</td><td>182</td><td>182.0</td><td>182.00919152098436</td></tr>
<tr><td>MOESM4</td><td>A1-Strip 1# operating side</td><td>200</td><td>800</td><td>208.2</td><td>208.2</td><td>208.1514898927647</td></tr>
<tr><td>MOESM2</td><td>A2-Strip 1# central</td><td>1</td><td>801</td><td>177.9</td><td>177.9</td><td>177.90759791077465</td></tr>
<tr><td>MOESM2</td><td>A2-Strip 1# central</td><td>2</td><td>802</td><td>142.1</td><td>142.1</td><td>142.09691247204438</td></tr>
<tr><td>MOESM2</td><td>A2-Strip 1# central</td><td>3</td><td>803</td><td>165.1</td><td>165.1</td><td>165.10594392906444</td></tr>
<tr><td>MOESM2</td><td>A2-Strip 1# central</td><td>199</td><td>999</td><td>188.4</td><td>188.4</td><td>188.41725189671223</td></tr>
<tr><td>MOESM2</td><td>A2-Strip 1# central</td><td>200</td><td>1000</td><td>148.9</td><td>148.9</td><td>148.8800687275927</td></tr>
<tr><td>MOESM3</td><td>A3-Strip 1# drive side</td><td>1</td><td>1001</td><td>182.7</td><td>182.7</td><td>182.69394640740617</td></tr>
<tr><td>MOESM3</td><td>A3-Strip 1# drive side</td><td>2</td><td>1002</td><td>158.4</td><td>158.4</td><td>158.38905478375347</td></tr>
<tr><td>MOESM3</td><td>A3-Strip 1# drive side</td><td>3</td><td>1003</td><td>163.3</td><td>163.3</td><td>163.2541591185126</td></tr>
<tr><td>MOESM3</td><td>A3-Strip 1# drive side</td><td>199</td><td>1199</td><td>162.9</td><td>162.9</td><td>162.86457327400032</td></tr>
<tr><td>MOESM3</td><td>A3-Strip 1# drive side</td><td>200</td><td>1200</td><td>153.4</td><td>153.4</td><td>153.43773953052084</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 against the sheets.** The mean and SD (n-1) of the 200 values of each sheet equal Table 1's average and SD for five of the six rows: Strip 1# central 167.51 / 17.34 (Table 1: 167.5 / 17.3), Strip 1# drive side 171.41 / 18.79 (171.4 / 18.8), Strip 2# operating side 181.95 / 19.48 (182 / 19.5), Strip 2# central 175.28 / 17.01 (175.3 / 17), Strip 2# drive side 180.94 / 16.95 (180.9 / 16.9). The sixth row, Strip 1# operating side, is 169.12 / 17.72 in the sheet (MOESM4) and 175.1 / 22.9 in Table 1.
2. **No window of the Strip 1# operating-side sheet gives Table 1's numbers.** None of the contiguous runs of 10 or more Names has mean 175.1 and SD 22.9 (0 of 18,336 windows).
3. **The recipe is tightly pinned.** For each sheet the search over a and b finds no whole-number pair and exactly one pair with one decimal that reproduces all 200 values: (181.5, 17.9), (176.8, 17.4), (180.4, 18.5), (170.3, 17.7), (168.6, 17.2), (170.5, 18.1).
4. **Sample statistics of the draws.** The six 200-draw blocks have means between -0.088 and 0.050 and SDs between 0.916 and 1.088. That is why a sheet's mean and SD (which Table 1 reports) differ from a and b, for example Strip 2# operating side: a = 181.5, b = 17.9, sheet mean 181.95 and SD 19.48.
5. **The paper's reading of Table 1.** The text says "the first strip exhibits a lower mean Vickers hardness value but a higher standard deviation". Averaged over its three sections, Strip 1# has mean 171.33 and SD 19.67 in Table 1 against 179.40 and 17.80 for Strip 2#. With the sheet values the SDs are 17.95 (Strip 1#) and 17.81 (Strip 2#), so the larger gap rests on the Strip 1# operating-side row.
6. **Layout.** Each sheet holds Names 1 to 200 once each, with at most one decimal; 134 of the 1,200 values are whole numbers.

## Not explained

- **Table 1, Strip 1# operating side (175.1 / 22.9).** It is not the mean and SD of its sheet (169.12 / 17.72) and no contiguous window reproduces it (observation 2). It might come from other measurements, a different version of the sheet, or a typing error; the repository cannot tell.
- **Why the values equal generator output.** The match does not show how the values entered the sheets. The paper says they are measured; the data availability statement says the data are archived with the corresponding author, so the original measurement records, if they exist, were not available.
- **Other content of the paper.** The rest of the paper (Tables 2 and 3, material and Johnson-Cook parameters; the figures with simulation output; "the actual measured surface morphology") was not checked for generator output beyond the screen's own pass over the article's three tables and the six workbooks. The surface morphology data are not among the supplementary files.
- Nothing in the six sheets is left unreproduced: all 1,200 values match, with no gaps in the stream.

## Open checks

- Whether the authors hold original hardness readings that differ from the sheets (not contacted).
- Whether an earlier version of this work (thesis, preprint or conference paper by the same authors) contains different hardness tables; none was searched for or compared.
- `replay.m` was run in GNU Octave, where `randn` is read from `matlab_randn_seed0.csv` (exported from MATLAB R2026b Update 1 by the detector's export script). The MATLAB branch (`rng('default'); randn`) was not run in this session.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–33 | — of 34 |
| F1B2 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 34–67 | — of 34 |
| F1B3 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 68–101 | — of 34 |
| F1B4 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 102–135 | — of 34 |
| F1B5 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 136–169 | — of 34 |
| F1B6 | 41598_2025_31129_MOESM1_ESM.xlsx [A4-Strip 2# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 170–199 | — of 30 |
| F2B1 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 800–833 | — of 34 |
| F2B2 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 834–867 | — of 34 |
| F2B3 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 868–901 | — of 34 |
| F2B4 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 902–935 | — of 34 |
| F2B5 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 936–969 | — of 34 |
| F2B6 | 41598_2025_31129_MOESM2_ESM.xlsx [A2-Strip 1# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 970–999 | — of 30 |
| F3B1 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1033 | — of 34 |
| F3B2 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1034–1067 | — of 34 |
| F3B3 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1068–1101 | — of 34 |
| F3B4 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1102–1135 | — of 34 |
| F3B5 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1136–1169 | — of 34 |
| F3B6 | 41598_2025_31129_MOESM3_ESM.xlsx [A3-Strip 1# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1170–1199 | — of 30 |
| F4B1 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 600–633 | — of 34 |
| F4B2 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 634–667 | — of 34 |
| F4B3 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 668–701 | — of 34 |
| F4B4 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 702–735 | — of 34 |
| F4B5 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 736–769 | — of 34 |
| F4B6 | 41598_2025_31129_MOESM4_ESM.xlsx [A1-Strip 1# operating side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 770–799 | — of 30 |
| F5B1 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 200–233 | — of 34 |
| F5B2 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 234–267 | — of 34 |
| F5B3 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 302–335 | — of 34 |
| F5B4 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 336–369 | — of 34 |
| F5B5 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 268–298 | — of 30 |
| F5B6 | 41598_2025_31129_MOESM5_ESM.xlsx [A5-Strip 2# central], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 370–399 | — of 30 |
| F6B1 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 400–433 | — of 34 |
| F6B2 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 434–467 | — of 34 |
| F6B3 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 468–501 | — of 34 |
| F6B4 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 502–535 | — of 34 |
| F6B5 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 536–569 | — of 34 |
| F6B6 | 41598_2025_31129_MOESM6_ESM.xlsx [A6-Strip 2# drive side], column 'value' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 570–599 | — of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `strip_vickers_hardness.csv` | the 1,200 published values, transcribed from the six workbooks (file, sheet, cell, `Name`, `value`) |
| `matlab_randn_seed0.csv` | the first 1,200 values of MATLAB's `rng('default'); randn` (exported from MATLAB R2026b Update 1) |
| `replay.py` | regenerates the values with NumPy and compares every cell; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | Table 1 recomputed, recipe uniqueness, layout, draw statistics |
| `compare.csv` | published, generated (exact) and difference for every cell |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "No Funding."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
