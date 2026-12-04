# Autonomous Book Translation & Publication — Status Report

**Repository:** `github.com/pro-instcontrol/pro-instcontrol.github.io` (GitHub Pages, live at
`https://pro-instcontrol.github.io/`)
**Working copy:** `C:\Users\Phamd\WorkBuddy AI\2026-10-29-10-38-18\`
**Campaign directive (verbatim):** *"always add all figures, split chapters and TOC, links to TOC,
same standard as the last 3 books, do all autonomously"* — EN/VI only, **no Spanish**.
**Latest publication (2026-12-03):** *Fundamentals of Industrial Instrumentation* Unit 24
“Index” (`1c207f93`) was pushed, completing the reader at **24/24 🟢**. The unit covers
**PDF pp.343–348 = printed pp.323–328**, `PAGES_SRC = 6`, with offset
**printed = PDF − 20**. Content: 294 index entries under 24 letter headings, 1 subtitle
`h3`, 0 figures/tables/equations/refs. `check_links.py` broken 0;
`work/qa_fii_unit24.py` PASS EN/VI; `sitemap.xml` has 1,456 URLs with 1,441 language
siblings; catalog badge `24 of 24` / `24/24`; 8 sitemap entries for the unit. Live EN/VI
deep URLs returned HTTP 200 after propagation, each with 294 entries; live catalogs show
`24 of 24` / `24/24` complete badges.
Prior publication (2026-12-03): FII Unit 11 “Ultrasonic Sensors” (`b176e97c`)
at **11/24 🟠** (PDF pp.193–202 = printed pp.173–182, 3 goals, 12 `h4`, 14 figures,
23 equations, 1 table); before that FII Unit 10 “Piezoelectric Sensors” (`b789afcf`)
at **10/24 🟠** (PDF pp.181–192 = printed pp.161–172, 3 goals, 17 `h4`, 17 figures,
20 equations, 0 tables); before that FII Unit 9 “Signal Conditioning Circuits” (`12ddc184`)
at **9/24 🟠** (PDF pp.155–180 = printed pp.135–160, 4 goals, 33 `h4`, 22 figures,
127 equations, 1 table); before that FII Unit 8 “Flapper-Nozzle System” (`53908af8`)
at **8/24 🟠** (PDF pp.145–154 = printed pp.125–134, 5 goals, 9 `h4`, 13 figures,
17 equations); FII Unit 7 “Flowmeter” (`f3804270`)
at **7/24 🟠** (PDF pp.111–144 = printed pp.91–124, 19 goals, 47 `h4`, 37 figures,
78 equations, 12 problems); FII Unit 6 “Pressure Sensors” (`07790e88`)
at **6/24 🟠** (PDF pp.97–110 = printed pp.77–90, 4 goals, 17 `h4`, 17 figures,
21 equations, 2 problems); FII Unit 5 “Displacement Measurement” (`0bbc260a`)
at **5/24 🟠** (PDF pp.81–96 = printed pp.61–76, 3 goals, 12 `h4`, 27 figures,
24 equations, 3 problems). Before that: FII Unit 4 “Temperature Sensors” (`29d980f5`)
at **4/24 🟠** (PDF pp.59–80 = printed pp.39–60, 20 figures, 50 displayed
equations, 4 tables, 5 problems). Before that: FII Unit 3 “Strain, Load, and Torque
Measurement” (`bc4c81ae`) at **3/24 🟠** (14 figures, 72 displayed equations,
1 table, 1 problem); FII Unit 2 “Dynamic Characteristics” (`3b95a9a0`) at
**2/24 🟠** (8 figures, 50 displayed equations, 13 `h4`, 6 problems); FII Unit 1
“Introduction” (`24c66858`) at **1/24 🟠** (4 figures, 11 displayed equations, 20 `h4`).
Before that: *A Guide to the Automation Body of Knowledge* Unit 39
“Index” (`0120517c`) was pushed at **39/39 🟢**, completing the ABOK reader and the entire
queued EN/VI campaign at that time. The unit covers **PDF pp.476–498 = printed pp.497–519**, `PAGES_SRC = 23`,
with offset **printed = PDF + 21**; the PDF stores the Index before Appendix A while the printed
TOC places the appendix first. Content: 0 highlights, 0 figures, 0 HTML tables,
0 equations, 0 footnotes and 0 references; **1,004 bilingual index entries** are grouped into
23 printed-page paragraphs, preserving every term, subentry, printed page number and dash style.
Deep EN/VI URLs initially returned 404 while Pages served the Unit 38 build, then both returned
HTTP 200 with cache-busting. Live pages show `Printed p. 497` / `Trang in 497`, the retained
printed typo `fevelopment 404`, TOC rows, EN `Fully translated · 39 of 39` and VI
`Đã dịch đầy đủ · 39/39` catalog badges, and 8 sitemap entries.
Prior HEAD `665c1170` was Unit 38 “Appendix A: Control Equipment Structure”
(13 source pages, 14 vector figures, 15 `h4`, 3 refs; offset printed = PDF − 16).
**Next unit:** none — every queued reader, including FII at 24/24 🟢, is now complete.
**Status (2026-11-28):** **all 15 originally registered reader books complete and live 🟢**, plus the newly completed McMillan reader at 22/22 🟢 and the new Hydrocarbon Processing reader at 19/19 🟢 (rows below;
flagship Book 6 *Valve Selection Handbook* 🟢 21/21, Emerson `cvh6` 🟢 15/15, IIH `iih` 🟢 8/8,
IPC `ipc` 🟢 8/8, PPIC `ppic` 🟢 11/11, Baumann `cvp` 🟢 32/32, R. STAHL ExProtection `expb` 🟢
6/6). **Live chapter HEAD `b4fd3ffb`** (McMillan Ch.22 "Radio frequency radiation and static electricity": 34 source pages / printed pp. 616–649 including the book Glossary and Index, 4 vector figures, 3 tables, no body displayed equations, 4 references). Prior chapter HEAD `abd9897f` was McMillan Ch.21 "Documentation, inspection, test and maintenance of explosion protected apparatus, systems and installations" (18 source pages / printed pp. 598–615, no figures, no tables, no body displayed equations, 3 references); before that `7f3cc487` was McMillan Ch.20 "Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems †" (32 source pages / printed pp. 566–597, 21 vector figures, 2 tables, no body displayed equations, 4 references); before that `07b9dfe6` was McMillan Ch.19 "Installation of pressurized apparatus and other uses of the pressurization technique" (28 source pages / printed pp. 538–565, 8 vector figures, 6 tables, 3 displayed equations, 9 references); before that `adb7b30e` was McMillan Ch.18 "Installations in explosive atmospheres of gas, vapour, mist and dust" (35 source pages / printed pp. 503–537, 17 vector figures, 4 tables, 14 references, no numbered or displayed equations). Prior chapter HEAD `b08f2d7a` was McMillan Ch.17 "Selection of power supply, apparatus and interconnecting cabling system for both gas/vapour/mist risks and dust risks" (21 source pages / printed pp. 482–502, 3 vector figures, no tables, 4 unnumbered display blocks, 10 references); prior chapter HEAD `3d1e77dd` was McMillan Ch.16 "Other methods of protection and future apparatus requirements" (8 source pages / printed pp. 474–481, 2 vector figures, no tables, 4 references, no displayed equations); prior chapter HEAD `07dd6606` was McMillan Ch.15 "Protection concepts for apparatus for dust risks" (18 source pages / printed pp. 456–473, 2 vector figures, 2 tables, 10 references, no displayed equations); prior chapter HEAD `11044175` was McMillan Ch.14 "Apparatus using protection concept 'N' ('n')" (29 source pages / printed pp. 427–455, 5 vector figures, 7 tables, 28 references, no displayed equations); before that `759e8f73` was McMillan Ch.13 "Apparatus and systems using protection concept intrinsic safety 'i'" (96 source pages / printed pp. 331–426, 45 vector figures, 12 tables, 17 references, 16 displayed formula/value blocks); before that `1bfe7067` was McMillan Ch.12 "Apparatus with protection concept increased safety 'e'" (35 source pages / printed pp. 296–330, 16 vector figures, 7 tables, 16 references, 2 unnumbered equation blocks); before that `3ddba55b` was McMillan Ch.11 "Apparatus using protection concept pressurization 'p'" (22 source pages, 8 vector figures, 2 tables, 10 references, no equations); before that `3edc08f0` was McMillan Ch.10 "Apparatus using protection concept flameproof enclosure 'd'" (49 source pages / printed pp. 226–274, 29 vector figures, 15 tables, 17 references, no equations); before that `10ecd23e` was McMillan Ch.9 "Apparatus using protection concepts encapsulation 'm', oil immersion 'o' and powder filling 'q'" (17 source pages / printed pp. 209–225, 2 vector figures, 3 tables, 30 references); before that `70ec088b`
(McMillan Ch.8 "General requirements for explosion protected apparatus (gas, vapour and mist
risks)": 31 source pages / printed pp. 178–208, 9 vector figures, 6 tables, 19 references, no
equations). Prior chapter HEAD `11e932ca` (McMillan Ch.7 "Design
philosophy for electrical apparatus for explosive atmospheres": 14 source pages, 7 references, no
figures, tables or equations). Prior chapter HEAD `32bc3380` (McMillan Ch.6 "Area classification practice for dusts": 15 source pages,
3 vector figures, 3 tables, 4 references); before that `9a5fc6fd`
(McMillan Ch.5 "Area classification practice for gases, vapours and mists in areas which are not
freely ventilated": 24 source pages, 15 vector figures, 8 unnumbered equation blocks, 4
references); before that `99e874c5` (McMillan Ch.4, 38 source pages, 3 vector figures, 2 tables,
68 equation blocks, 7 refs); before that `7bcc937a`
was McMillan Ch.3 (44 source pages, 16 vector figures, 4 tables, 6 refs); before that
`023705e9` was ExProtection Global-America-Basics (14 source pages, six bilingual units, six
vector figures, 13 transcribed tables — the new reader book requested from `/books/work/70/`).
Prior chapter HEAD `ee024fab`
(Book 7 Baumann Ch.32 "Pipe Vibration Due to Sound": 5 PDF pages / printed pp. 185–189,
2 vector figures, 6 displayed equations, one worked field case, one additional-reading item
— completing Baumann at 32/32 and the whole campaign). Prior published HEAD `a3fdd131` was
Baumann Ch.31 "Thinking “Green” and Saving Metal" (2 PDF pages / printed pp. 183–184, one
vector cage-valve cross-section, one endnote, three reading items); before that `decac128` was
Baumann Ch.30 "The Bus System to the Rescue" (7 PDF pages / printed pp. 175–181, 4 vector
figures, one endnote, one reference); before that `add4b759` was
Baumann Ch.29 "Saving Energy" (3 PDF pages / printed pp. 171–173, 5 displayed equations,
2 references, no figures/tables); before that `35c0eceb` was Book 9 PPIC Ch.11 "Saturated Adaptive
Output-Feedback Power-Level Control for Modular High Temperature Gas-Cooled Reactors":
29 PDF pages / printed pp. 255–283, 5 vector figures, no tables, 62 numbered equations,
24 references — completing PPIC at 11/11) — prior HEAD `60c5df89` was Book 9 PPIC Ch.9 "Predictive Maintenance Based on Control Charts Applied
at Thermoelectric Power Plant": 30 PDF pages / printed pp. 199–228, 11 vector figures, 2 tables,
12 numbered equations, 40 references — before that `5787c03a` was Book 7 Baumann Ch.23
"Flashing": 2 PDF/printed pp. 145–146, one vector figure, a flashing-sizing relation and one
worked example with a documented printed arithmetic discrepancy — before that `f6b4426f` was
Book 10 IPC Ch.8 "Microprocessor Based Instrumentation System": 44 PDF pages / printed pp.
341–384, 34 vector figures, 30 exercises, completing IPC at 8/8 — and before that `4338ee22`
was PPIC Ch.8 "Optimization and Damping Performance of a Coal-Fired Power Plant Building
Equipped with Multiple Coal Bucket Dampers": 46 PDF pages / printed pp. 153–198, 21 vector
figures, 3 tables, 22 equation blocks, 38 references — and before that `6ffef536` was Book 7
Baumann Ch.22 "Graphical Estimation of Noise Produced by Turbulence and Cavitation of Liquids":
7 PDF/printed pp. 137–143, 5 vector graphs, one 18-row Table 22-1, Equation 22-1 plus many
unnumbered formulas, four worked examples — and before that `dfb96cc7` was Book 10 IPC Ch.7
"Display Devices and Recorders": 24 PDF pages / printed pp. 317–340, 32 vector figures, no tables
or equations, 11 exercise questions — and before that `51251826` was Book 9 PPIC Ch.7 "Spatial Aspects of Environmental Impact of Power Plants": 27 PDF pages /
printed pp. 125–151, 2 vector figures, 6 tables, 59 references, no equations — and before that
`ed5931f4` was Book 7 Baumann Ch.21 "The ABC Method for Estimating Hydrodynamic Sound Level":
3 PDF/printed pp. 133–135, one 11-column table, 28 unnumbered equations, one worked example,
no figures — and before that `b5a7b37e` was Book 10 IPC Ch.6 "Process Control": 45 PDF pages /
printed pp. 272–316, 26 vector figures, equations (6.1)–(6.4), 13 worked examples and a
14-question exercise, no tables — and before that `612baf12` was Book 9 PPIC Ch.6 "Developments
of Power System Protection and Control": 18 PDF pages / printed pp. 107–124, 3 vector figures,
17 references, no tables or numbered equations — and before that
`cf190d85` was Book 7 Baumann Ch.20 "Methods of Aerodynamic Valve Noise Reduction": 7 PDF pages /
printed pp. 125–131, 5 vector figures, Equation 20-1 plus six unnumbered expressions, eight
abatement bullets, two references — and before that `64d01a87` was Book 10 IPC Ch.5 "Signal
Conditioning and Data Acquisition System": 43 PDF pages / printed pp. 229–271, 43 vector figures,
78 unnumbered equations, 11 worked examples and an 18-question exercise — and before that `1065ce57` was Book 9 PPIC Ch.5
"Analysis of the Spatial Separation Effects of Thorium/Uranium Fuels in Block-Type HTRs": 27 PDF
pages / printed pp. 79–105, 17 vector figures, 5 tables, equations (1)–(5), 18 references — and
before that `34f48d9a` was Book 7 Baumann Ch.19 "The Graphical ABC
Method for Gases": 3 PDF pages / printed pp. 121–123, 3 vector graphs A/B/C computed from the
Chapter 18 equations, one pipe-schedule table and one worked example — and before that
`fb826fcb` was Book 10 IPC Ch.4 "Telemetry": 25 PDF pages /
printed pp. 204–228, 30 vector figures, 4 numbered equations (4.1)–(4.4), 4 worked examples
and a 15-question exercise — and before that `3ab39813` was Book 9 PPIC Ch.4 "Nuclear Power Plant Instrumentation Fault Detection Using
Fuzzy Logic": 30 PDF pages / printed pp. 49–78, 11 vector figures, 4 tables, printed equations
(1), (2), (4), 51 references — and before that `d7c9c22f` was Book 7 Baumann Ch.18 "The ABC Method for Gases":
6 PDF pages / printed pp. 115–120, 1 vector figure, 1 gas-constant table, 6 numbered equations,
2 references and 4 reading items — and before that `d42d37e1` was Book 10 IPC Ch.3
"Transducers – III": 80 PDF pages / printed pp. 124–203, 72 vector figures, 45 numbered equations,
14 tables, no references — and before that `d8159c1c` was PPIC Ch.3 "Study of Control Strategy of
the Converter in Solar Photovoltaic Power System": 10 printed pages, 8 vector figures, 13
references, no tables or numbered equations — and before that `128ff523` was Baumann Ch.17 "Will My Valve Be Too Noisy?" (3 printed pages, no figures,
Equation (17-1), 3 references and 5 reading items), and before that `e74d218a` was IPC Ch.2
"Transducers – II"
(58 vector figures, 20 numbered equations, Table 2.1, 12 worked examples and 11 exercise
questions, printed pp. 63–123), and before that `fed6e480` was PPIC Ch.2
"Advanced Measuring (Instrumentation) Methods for Nuclear Installations: A Review", published after
Baumann Ch.16 and the IIH/Emerson work below. The paused Emerson Ch.3 was published,
Ch.4–Ch.15 added (including the 52-page Ch.5 with 39 tables, the 30-page Ch.10 with 53 figures,
the 42-page Ch.13 with 10 data tables / 897 rows, Ch.14 "Pipe Data" with 16 data tables / 521 rows,
and the final 31-page Ch.15 "Conversions and Equivalents" with 19 data tables / 1,108 rows, Index
and Additional Resources), and a glossary-rendering bug fixed in Ch.3/Ch.4. **Emerson `cvh6` is
complete at 15/15**; no further Emerson chapters are queued. IIH Ch.4 "pH Measurement" (22 vector
figures, PDF pp. 143–180) and Ch.5 "Measurement of Flow Rate" (10 vector figures, PDF pp. 181–216)
and Ch.6 "Mechanical Flow Meters" (9 vector figures, PDF pp. 217–256) and Ch.7 "Gas and Liquid
Sampling Techniques" (19 vector figures, 13 data tables, PDF pp. 257–302) and Ch.8 "Control Valves"
(8 vector figures, 111 refs, the book's 108-entry index, PDF pp. 303–347) were then published,
**completing Book 8 at 8/8**. Baumann Ch.5 "Valve Sizing Made Easy" (printed pp. 24–46: 2 vector
figures, 7 data tables, equations 5-1–5-18, 8 references) was then published, together with a
site-wide terminology pass: valve *seat* = đế van / bệ van / mặt tựa của van, *cavitation* = xâm
thực, *flashing* = hóa hơi. Baumann Ch.6 "High-Recovery Valves" (printed pp. 47–50: 2 vector
figures, Table 6-1A/B, the cavitation-noise relation) followed, then Ch.7 "Sizing and Selection—
Let the Computer Do It All!" (no figures, Table 7-1 vendor list, valve-gain footnote). Ch.8
"What About Fail-Safe?" (2 pages, no figures, the 75–80% footnote and a 4-level severity list)
followed, then Ch.9 "Why Most People Choose 'Equal Percentage' as a Flow Characteristic" (9 pages,
4 vector figures, 4 numeric tables, 3 references). Ch.10 "Valve Positioners" (13 pages, 4 vector
figures, Table 10-1, four references) followed, with the prose split across three section modules
and the figures redrawn from the printed SAMSON, Flowserve and Emerson diagrams. Baumann Ch.11
"The Mystery of Line Pressure-Produced Valve Stem Forces" (printed pp. 81–90: 3 vector figures,
Equation 11-1, three source footnotes, 8 references, one additional reading item) followed, with
the ISA data-sheet form, the butterfly-valve dynamic-torque chart and the stall analogy sketch
redrawn from the printed source. Baumann Ch.12 "How to Install a Control Valve" (printed pp. 91–93:
no figures, five installation considerations, twelve common installation failures, three
additional-reading items) followed. Baumann Ch.13 "How Good Is the Valve I Purchased?" (printed
pp. 95–98: 2 vector figures redrawn from the printed Emerson charts, a footnote on installed gain,
2 references, 3 additional-reading items) followed. Baumann Ch.14 "When Do I Need to 'Hard Face'
the Valve Trim and Other Questions Concerning Valve Material" (printed pp. 99–102: no figures,
solid-particle and wet-steam erosion, guide and bearing materials, 1 hardness footnote, 3 refs)
followed. Baumann Ch.15 "Cavitation" (printed pp. 103–108: 5 vector figures, a material-lifetime
table, the cavitation-noise relations, 2 refs and 2 additional-reading items) followed. Baumann
Ch.16 "Concern for the Environment" (printed pp. 109–110: no figures, fugitive emissions, gasket
and bonnet sealing, extended bonnets and packing friction) followed, then Baumann Ch.17
"Will My Valve Be Too Noisy?" (printed pp. 111–113: no figures, the outlet Mach-number relation
(17-1), the 90 dBA OSHA limit, the EC worked examples, ISA-75.17 / IEC 60534-8-3, 3 references
and 5 reading items). PPIC Ch.2 "Advanced Measuring
(Instrumentation) Methods for Nuclear Installations: A Review" (printed pp. 13–38: 7 vector
figures, 76 references and a 26-page review of reactor, fuel-cycle, safeguards and accident
  instrumentation) then followed, then PPIC Ch.3 "Study of Control Strategy of the Converter in
  Solar Photovoltaic Power System" (printed pp. 39–48: 8 vector figures, 13 references, TI
  TMS320F28035 experiments, MATLAB/Simulink and SPWM/LCL-filter waveforms).

---

## 1. What is live right now

### Fully published reader books (all EN + VI, 🟢 complete)
| # | Book | Units | Figures | Status |
|---|------|-------|---------|--------|
| 1 | *The Measurement, Instrumentation and Sensors Handbook* (summary tier) | 113 | redrawn | ✅ live |
| 2 | PC *Process Control* (summary tier) | 14 | 50 redrawn | ✅ live |
| 3 | *Safety Instrumented Systems — Design, Analysis, and Justification* (2nd ed.) | 16 | redrawn | ✅ live |
| 4 | W. Bolton, *Control Systems* (Newnes 2002) | 7 | 19 redrawn | ✅ live |
| 5 | *Inherent Safety in Process Plant Design* (VTT 384) | 16 | redrawn | ✅ live |
| 6 | Crosby *Pressure Relief Valve Engineering Handbook* (TP-V300) | 8 | redrawn | ✅ live |
| 7 | ISA-5.1 *Instrumentation Symbols and Identification* | 7 | redrawn | ✅ live |
| 8 | CSIA *Working with an Integrator Guide* | 9 | 35 redrawn | ✅ live |
| 9 | **Smith & Zappe, *Valve Selection Handbook*, 5th ed. (2004) — flagship** | **21** | **235 redrawn** | ✅ **live, 🟢 21/21** |
| 10 | **Emerson, *Control Valve Handbook*, 6th ed. (2020)** | **15** | **228 redrawn** (ch1–12) + 45 data tables (ch13–15) | ✅ **live, 🟢 15/15** |
| 11 | **3G E-learning, *Illustrated Handbook of Industrial Instrumentation & Control* (2018)** | **8** | **108 redrawn** (ch1–8) + 17 data tables (ch4/ch7/ch8) + 108-entry book index | ✅ **live, 🟢 8/8** |
| 12 | **Prasad/Jayaswal/Priye, *Instrumentation and Process Control* (2019)** | **8** | **346 redrawn** (ch1–8) + 7 tables + 45 numbered equations | ✅ **live, 🟢 8/8** |
| 13 | **L. N. Jalali (ed.), *Handbook on Power Plant Instrumentation and Control* (Bibliotex 2019)** | **11** | **~220 redrawn** + tables + 100+ numbered equations | ✅ **live, 🟢 11/11** |
| 14 | **R. STAHL, *ExProtection Global-America-Basics*** | **6** | **6 redrawn** + 13 transcribed tables | ✅ **live, 🟢 6/6** |

### Registered campaign books — all complete
| Key | Book | Source | Chapters | Done | Figures so far |
|-----|------|--------|----------|------|----------------|
| `cvp` | **Book 7** — H. D. Baumann, *Control Valve Primer*, 5th ed. (ISA/Wiley 2011) | 204 pp | 32 | **32/32** 🟢 | 55 (ch1–6, ch9–11, ch13, ch15, ch18–20, ch22–23, ch26, ch30 = 4; ch17/ch21/ch27/ch28/ch29 have no figures; ch25 = 2 data tables; ch31 = 1; ch32 = 2) |
| `bcv` | **Book 7b** — Borden/Friedmann, *Control Valves* (ISA Practical Guides 1998) — Ch.5 excerpt | 12 pp scan | 1 | **1/1** 🟢 | 4 |

**Library catalog:** 258 works; new works this campaign: 291 (Baumann), 292 (Borden), 293
(Emerson), 294 (IIH), 295 (PPIC), 296 (IPC).

### Published chapters this campaign (EN + VI each)
- Baumann Ch.1 (3 figs) + Ch.2 "Why Not Use a Speed-Controlled Pump?" (no figs, 3 refs)
  + Ch.3 "What Valve Type Shall I Choose?" (3 figs) + Ch.4 "The Self-Acting Regulator: Why Not?"
  (1 fig, printed pp. 21–23)
  + Ch.5 "Valve Sizing Made Easy" (2 figs, 7 tables, equations 5-1–5-18, printed pp. 24–46,
  published in `68cf7511`)
  + Ch.6 "High-Recovery Valves" (2 figs, Table 6-1A/B, printed pp. 47–50, published in `f5ceb53d`)
  + Ch.7 "Sizing and Selection—Let the Computer Do It All!" (0 figs, Table 7-1, printed pp. 51–54,
  published in `d3e54069`)
  + Ch.8 "What About Fail-Safe?" (0 figs, 75–80% footnote, printed pp. 55–56, published in `7fec110f`)
  + Ch.9 "Why Most People Choose 'Equal Percentage' as a Flow Characteristic" (4 figs, 4 tables,
  printed pp. 57–65, published in `3ec4148a`)
  + Ch.10 "Valve Positioners" (4 figs, Table 10-1, 4 refs, printed pp. 67–79, published in
  `a009ad42`)
  + Ch.11 "The Mystery of Line Pressure-Produced Valve Stem Forces, or Selecting the Correct
  Actuator Size" (3 figs, Eq. 11-1, 3 footnotes, 8 refs, printed pp. 81–90, published in
  `630b7742`)
  + Ch.12 "How to Install a Control Valve" (0 figs, 5 considerations, 12 failure cases,
  3 additional-reading items, printed pp. 91–93, published in `e356728c`)
  + Ch.13 "How Good Is the Valve I Purchased?" (2 figs, 1 installed-gain footnote, 2 refs,
  3 additional-reading items, printed pp. 95–98, published in `6721deb7`)
  + Ch.14 "When Do I Need to 'Hard Face' the Valve Trim and Other Questions Concerning Valve
  Material" (0 figs, 1 Rockwell-hardness footnote, 3 refs, printed pp. 99–102, published in
  `251d3805`)
  + Ch.15 "Cavitation" (5 figs, material-lifetime table, cavitation-noise equations, 2 refs,
  2 reading items, printed pp. 103–108, published in `a387b13a`)
  + Ch.16 "Concern for the Environment" (0 figs, fugitive emissions, gasket/bonnet sealing,
  extended bonnets, packing friction and rotary stem packing, printed pp. 109–110, published in
  `21f05412`)
  + Ch.17 "Will My Valve Be Too Noisy?" (0 figs, Equation (17-1), 3 refs, 5 reading items,
  printed pp. 111–113, published in `128ff523`)
  + Ch.18 "The ABC Method for Gases" (1 vector figure, Table 18-1, Equations (18-1)–(18-6),
  2 refs, 4 reading items, printed pp. 115–120, published in `2df01e67` and corrected in
  `d7c9c22f`)
  + Ch.19 "The Graphical ABC Method for Gases" (3 vector graphs, one pipe-schedule table,
  one worked example, printed pp. 121–123, published in `34f48d9a`)
  + Ch.20 "Methods of Aerodynamic Valve Noise Reduction" (5 vector figures, Equation 20-1 plus
  six unnumbered expressions, eight abatement bullets, 2 refs, printed pp. 125–131, published in
  `cf190d85`)
  + Ch.21 "The ABC Method for Estimating Hydrodynamic Sound Level" (0 figs, 28 equations)
  + Ch.22 "Graphical Estimation of Noise Produced by Turbulence and Cavitation of Liquids"
  (5 vector graphs, 18-row Table 22-1, published in `6ffef536`)
  + Ch.23 "Flashing" (1 vector schematic, flashing-sizing relation, one worked example, printed
  pp. 145–146, published in `5787c03a`; printed Cv = 117 retained with an arithmetic note)
  + Ch.24–29 (stem packing, seat leakage, sanitary valves, sixteen commandments, electric vs
  pneumatic actuators, saving energy — see the session logs below for commits and counts)
  + Ch.30 "The Bus System to the Rescue, or What the Future May Bring" (4 vector figures, one
  endnote, 1 ref, printed pp. 175–181, published in `decac128`)
  + Ch.31 "Thinking “Green” and Saving Metal" (1 vector cage-valve cross-section, one endnote,
  3 reading items, printed pp. 183–184, published in `a3fdd131`)
  + Ch.32 "Pipe Vibration Due to Sound" (2 vector figures, 6 displayed equations, one field
  case, one reading item, printed pp. 185–189, published in `ee024fab`) — **Baumann 32/32,
  campaign complete**
- Borden Ch.5 "Control Valve Actuators" (4 figs) — book complete
- Emerson Ch.1 "Introduction to Control Valves" (19 figs, printed pp. 16–33)
  + Ch.2 "Control Valve Performance" (10 figs, printed pp. 34–53)
  + Ch.3 "Valve and Actuator Types" (52 figs, printed pp. 54–81, published in `8909e5fc`)
  + Ch.4 "Control Valve Accessories" (27 figs, printed pp. 82–97, published in `cbc667cc`)
  + Ch.5 "Control Valve Sizing" (18 figs, 39 tables, 13 symbolic equations, printed pp. 98–149,
  published in `56b8a0f9`)
  + Ch.6 "Special and Severe Service Control Valves" (9 figs, 2 tables, printed pp. 150–161,
  published in `d2a1da0a`)
  + Ch.7 "Steam Conditioning" (14 figs, 4 symbolic equations, printed pp. 162–175, published in
  `9e136a59`)
  + Ch.8 "Installation and Maintenance" (11 figs, printed pp. 176–191, published in `dfac0c08`)
  + Ch.9 "Standards and Approvals" (7 figs, printed pp. 192–209, published in `155b8c5c`)
  + Ch.10 "Isolation Valves" (53 figs, printed pp. 210–239, published in `558a8e49`)
  + Ch.11 "Sustainability" (3 figs, printed pp. 240–249, published in `e70bd6a7`)
  + Ch.12 "Safety Instrumented Systems" (5 figs, printed pp. 250–259, published in `8d523ae8`)
  + Ch.13 "Engineering Data" (0 figs, 10 data tables / 897 rows, printed pp. 260–301, published in
  `092d513d`)
  + Ch.14 "Pipe Data" (0 figs, 16 data tables / 521 rows, printed pp. 302–324, published in
  `67f84ff5`)
  + Ch.15 "Conversions and Equivalents" (0 figs, 19 data tables / 1,108 rows, printed pp. 324–355,
  including the 712-row printed index and Additional Resources, published in `89e84b27`) —
  **book complete 15/15**
- IIH Ch.1 "Measurement of Temperature" (6 figs, printed pp. 1–45, 77 refs)
  + Ch.2 "Measurement of Pressure" (21 figs) + Ch.3 "Measurement of Level" (21 figs,
  PDF pp. 97–142 / printed 83–128, 55 refs)
  + Ch.4 "pH Measurement" (22 figs, PDF pp. 143–180 / printed 130–166, published in `399e0cbb`)
  + Ch.5 "Measurement of Flow Rate" (10 figs, 57 refs, PDF pp. 181–216 / printed 167–202,
  published in `db6c38fb`)
  + Ch.6 "Mechanical Flow Meters" (9 figs, 46 refs, PDF pp. 217–256 / printed 203–242,
  published in `dfb266f0`)
  + Ch.7 "Gas and Liquid Sampling Techniques in Process Industry" (19 figs, 13 tables,
  44 refs, PDF pp. 257–302 / printed 243–288, published in `675a28a7`)
  + Ch.8 "Control Valves" (8 figs, 4 tables incl. the 108-entry / 20-band book index, 111 refs,
  PDF pp. 303–347 / printed 289–333, published in `905dd942`) — **book complete 8/8**
- PPIC Ch.1 "Catalytic Reduction of Dissolved Oxygen" (5 figs, 4 tables)
  + Ch.2 "Advanced Measuring (Instrumentation) Methods for Nuclear Installations: A Review"
  (7 figs, 76 refs, no tables, printed pp. 13–38, published in `fed6e480`)
  + Ch.3 "Study of Control Strategy of the Converter in Solar Photovoltaic Power System"
  (8 vector figs, 13 refs, no tables/equations, printed pp. 39–48)
  + Ch.4 "Nuclear Power Plant Instrumentation Fault Detection Using Fuzzy Logic" (11 vector figs,
  4 tables, printed equations (1), (2), (4), 51 refs, printed pp. 49–78, published in `3ab39813`)
  + Ch.5 "Analysis of the Spatial Separation Effects of Thorium/Uranium Fuels in Block-Type
  HTRs" (17 vector figs, 5 tables, equations (1)–(5), 18 refs, printed pp. 79–105, published in
  `1065ce57`)
  + Ch.6 "Developments of Power System Protection and Control" (3 vector figs, 17 refs,
  no tables or numbered equations, printed pp. 107–124, published in `612baf12`)
  + Ch.7 "Spatial Aspects of Environmental Impact of Power Plants" (2 vector figs, 6 tables,
  59 refs, published in `51251826`)
  + Ch.8 "Optimization and Damping Performance of a Coal-Fired Power Plant Building" (21 vector
  figs, 3 tables, 38 refs, published in `4338ee22`)
  + Ch.9 "Predictive Maintenance Based on Control Charts Applied at Thermoelectric Power Plant"
  (11 vector figs, 2 tables, equations (1)–(12), 40 refs, printed pp. 199–228, published in
  `60c5df89`)
- IPC Ch.1 "Transducers – I" (51 figs, 7 tables, printed pp. 1–62)
  + Ch.2 "Transducers – II" (58 vector figs, Table 2.1, 20 numbered equations, 12 worked
  examples, 11 exercise questions, PDF pp. 75–135 / printed pp. 63–123, published in `e74d218a`)
  + Ch.3 "Transducers – III" (72 vector figs, 45 numbered equations, 14 tables including the
  thermocouple tolerance/calibration bands, PDF pp. 136–215 / printed pp. 124–203, published in
  `d42d37e1`)
  + Ch.4 "Telemetry" (30 vector figs, equations (4.1)–(4.4), 4 worked examples, 15 exercises,
  printed pp. 204–228, published in `fb826fcb`)
  + Ch.5 "Signal Conditioning and Data Acquisition System" (43 vector figs, 78 unnumbered
  equations, 11 worked examples, 18 exercises, printed pp. 229–271, published in `64d01a87`)
  + Ch.6 "Process Control" (26 vector figs, equations (6.1)–(6.4), 13 examples, 14 exercises,
  PDF pp. 284–328 / printed pp. 272–316, published in `b5a7b37e`)
  + Ch.7 "Display Devices and Recorders" (32 vector figs, no tables/equations, 11 exercises,
  PDF pp. 329–352 / printed pp. 317–340, published in `dfb96cc7`)
  + Ch.8 "Microprocessor Based Instrumentation System" (34 vector figs, 30 exercises, PDF pp.
  353–396 / printed pp. 341–384, published in `f6b4426f`) — **book complete 8/8**

### Latest live verification (2026-11-26)
- IPC Ch.8, Baumann Ch.23 and PPIC Ch.9 EN/VI deep URLs → **HTTP 200** after Pages negative
  caching cleared; TOCs list 8/8, 23/32 and 9/11, IPC catalog badge `full`.
- Sitemap **1,134 URLs** (1,119 with language siblings); `check_links.py`: **broken 0**.
- QA for the three chapters: IPC 34/34 XML-valid SVGs, 30 exercise items, 0 CJK / bare `&` /
  Spanish / VI-in-EN, 0 label offsets or overlaps; Baumann 1 XML-valid SVG and a documented
  printed arithmetic slip; PPIC 11/11 XML-valid SVGs, 2 tables, 12 numbered equations, 40 refs,
  0 CJK / bare `&` / Spanish / VI-in-EN (Serbian `Đurović` allowlisted), 0 label overlaps.

### Live verification (2026-11-22, after resuming)
- Emerson Ch.3 EN/VI deep URLs → **HTTP 200** (after Pages negative caching cleared); live TOC
  listed Ch.3, catalog badge showed "Translating · 3 of 15 chapters", live sitemap included all
  8 Ch.3 URL entries.
- Ch.4 EN/VI deep URLs → **HTTP 200** after Pages negative caching cleared; live TOC lists Ch.4,
  catalog badge shows "Translating · 4 of 15 chapters", live sitemap includes all 8 Ch.4 URL
  entries. The Ch.3 fix is live: EN shows the English glossary and one source-note box, VI shows
  the Vietnamese glossary and no English source-note box.
- Ch.5 and Ch.6 EN/VI deep URLs → **HTTP 200** after Pages negative caching cleared; live TOC lists
  both units, catalog badge shows "Translating · 6 of 15 chapters" (VI: "Đang dịch · 6/15 chương"),
  live sitemap includes all 8 URL entries per unit.
- Ch.7 and Ch.8 EN/VI deep URLs → **HTTP 200** after Pages negative caching cleared; live TOC lists
  both units, catalog badge shows "Translating · 8 of 15 chapters" (VI: "Đang dịch · 8/15 chương"),
  live sitemap includes all 8 URL entries per unit.
- Ch.9 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.9, catalog
  badge shows "Translating · 9 of 15 chapters" (VI: "Đang dịch · 9/15 chương"), live sitemap includes
  all 8 Ch.9 URL entries.
- Ch.10 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.10, catalog badge
  shows "Translating · 10 of 15 chapters" (VI: "Đang dịch · 10/15 chương"), live sitemap includes all
  8 Ch.10 URL entries.
- Ch.11 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.11, catalog
  badge shows "Translating · 11 of 15 chapters" (VI: "Đang dịch · 11/15 chương"), live sitemap includes
  all 8 Ch.11 URL entries.
- Ch.12 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.12, catalog
  badge shows "Translating · 12 of 15 chapters" (VI: "Đang dịch · 12/15 chương"), live sitemap includes
  all 8 Ch.12 URL entries.
- Ch.13 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.13, catalog
  badge shows "Translating · 13 of 15 chapters" (VI: "Đang dịch · 13/15 chương"), live sitemap includes
  all 8 Ch.13 URL entries.
- Ch.14 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.14, catalog
  badge shows "Translating · 14 of 15 chapters" (VI: "Đang dịch · 14/15 chương"), live sitemap includes
  all 8 Ch.14 URL entries.
- Ch.15 EN/VI deep URLs → **HTTP 200** after Pages propagation (~45 s); live TOC lists Ch.15, catalog
  badge now shows "🟢 Fully translated · 15 of 15 chapters" (VI: "🟢 Đã dịch đầy đủ · 15/15 chương"),
  live sitemap includes all 8 Ch.15 URL entries (2 `<loc>` + 6 hreflang alternates).
- Ch.16 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; live TOC lists
  Ch.16, catalog   badge shows "Translating · 16 of 22 chapters" (VI: "Đang dịch · 16/22 chương"),
  live sitemap includes all 8 Ch.16 URL entries.
- Ch.17 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; live TOC lists
  Ch.17, catalog badge shows "Translating · 17 of 22 chapters" (VI: "Đang dịch · 17/22 chương"),
  live sitemap includes all 8 Ch.17 URL entries.
- Ch.18 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; live TOC lists
  Ch.18, catalog badge shows "Translating · 18 of 22 chapters" (VI: "Đang dịch · 18/22 chương"),
  live sitemap includes all 8 Ch.18 URL entries.
- Local build at `905dd942`: sitemap **1,066 URLs** (1,051 with language siblings);
  `check_links.py` **broken 0**; 1,068 pages / 31,814 local references.
- IIH Ch.4 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.4
  ("pH Measurement", translated), catalog badge shows "Translating · 4 of 8 chapters"
  (VI: "Đang dịch · 4/8 chương"), live sitemap includes all 8 Ch.4 URL entries.
- IIH Ch.5 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.5
  ("Measurement of Flow Rate", translated), catalog badge shows "Translating · 5 of 8 chapters"
  (VI: "Đang dịch · 5/8 chương"), live sitemap includes all 8 Ch.5 URL entries.
- IIH Ch.6 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.6
  ("Mechanical Flow Meters", translated), catalog badge shows "Translating · 6 of 8 chapters"
  (VI: "Đang dịch · 6/8 chương"), live sitemap includes all 8 Ch.6 URL entries.
- IIH Ch.7 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.7
  ("Gas and Liquid Sampling Techniques", translated), catalog badge shows "Translating · 7 of 8
  chapters" (VI: "Đang dịch · 7/8 chương"), live sitemap includes all 8 Ch.7 URL entries.
- IIH Ch.8 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.8
  ("Control Valves", translated), catalog badge now shows "🟢 Fully translated · 8 of 8 chapters"
  (VI: "🟢 Đã dịch đầy đủ · 8/8 chương"), live sitemap includes all 8 Ch.8 URL entries.
- Baumann Ch.5 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.5, catalog
  badge shows "Translating · 5 of 32 chapters" (VI: "Đang dịch · 5/32 chương"), live sitemap
  includes all 8 Ch.5 URL entries. Live terminology spot-check: 0 "chỗ ngồi" and 44 "đế van" on
  the Emerson VI Ch.3 page.
- Baumann Ch.6 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.6, catalog
  badge shows "Translating · 6 of 32 chapters" (VI: "Đang dịch · 6/32 chương"), live sitemap
  includes all 8 Ch.6 URL entries.
- Baumann Ch.7 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.7, catalog
  badge shows "Translating · 7 of 32 chapters" (VI: "Đang dịch · 7/32 chương"), live sitemap
  includes all 8 Ch.7 URL entries.
- Baumann Ch.8 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.8, catalog
  badge shows "Translating · 8 of 32 chapters" (VI: "Đang dịch · 8/32 chương"), live sitemap
  includes all 8 Ch.8 URL entries.
- Baumann Ch.9 EN/VI deep URLs → **HTTP 200** after Pages propagation; live TOC lists Ch.9, catalog
  badge shows "Translating · 9 of 32 chapters" (VI: "Đang dịch · 9/32 chương"), live sitemap
  includes all 8 Ch.9 URL entries.
- Baumann Ch.10 EN/VI deep URLs → **HTTP 200** after Pages propagation; live EN/VI pages each
  contain four `fig-N` figures, both live TOCs list Ch.10 ("Valve Positioners" / "Bộ định vị van"),
  catalog badge shows "Translating · 10 of 32 chapters" (VI: "Đang dịch · 10/32 chương"), and the
  live sitemap includes all 8 Ch.10 URL entries.
- Baumann Ch.11 EN/VI deep URLs → **HTTP 200** after Pages propagation (~2 min; the live site
  stayed at 10/32 briefly after push); live EN/VI pages each contain three `fig-N` figures with
  unique ids, the live TOC lists Ch.11 ("The Mystery of Line Pressure-Produced Valve Stem Forces"
  / "Ẩn số lực thân van do áp suất đường ống…"), the catalog badge shows "Translating · 11 of 32
  chapters" (VI: "Đang dịch · 11/32 chương"), and the live sitemap includes all 8 Ch.11 URL entries.
- Baumann Ch.12 EN/VI deep URLs → **HTTP 200** after Pages propagation (~3 min; the live catalog
  stayed at 11/32 briefly after push); both live pages contain all 20 list items, the live TOC lists
  Ch.12 ("How to Install a Control Valve" / "Lắp đặt van điều khiển thế nào"), the catalog badge
  shows "Translating · 12 of 32 chapters" (VI: "Đang dịch · 12/32 chương"), and the live sitemap
  includes all 8 Ch.12 URL entries.
- Baumann Ch.13 EN/VI deep URLs → **HTTP 200** after Pages propagation (~2 min); live EN/VI pages
  each contain two `fig-N` figures with unique ids, the live TOC lists Ch.13 ("How Good Is the
  Valve I Purchased?" / "Van mình mua tốt đến đâu?"), the catalog badge shows "Translating · 13 of
  32 chapters" (VI: "Đang dịch · 13/32 chương"), and the live sitemap includes all 8 Ch.13 URL
  entries.
- Baumann Ch.14 EN/VI deep URLs → **HTTP 200** after Pages propagation (~3 min); live TOC lists
  Ch.14 ("When Do I Need to 'Hard Face' the Valve Trim..." / "Khi nào cần 'phủ cứng' bộ lót van..."),
  the catalog badge shows "Translating · 14 of 32 chapters" (VI: "Đang dịch · 14/32 chương"),
  and the live sitemap includes all 8 Ch.14 URL entries.
- Baumann Ch.15 EN/VI deep URLs → **HTTP 200** immediately after push; live EN/VI pages each contain
  five unique `fig-N` figures with localized captions (`Figure 15.1…` / `Hình 15.1…`), both live
  TOCs list Ch.15 ("Cavitation" / "Xâm thực"), the catalog badge shows "Translating · 15 of 32
  chapters" (VI: "Đang dịch · 15/32 chương"), and the live sitemap includes all 8 Ch.15 URL
  entries (2 `<loc>` + 6 hreflang alternates).
- Baumann Ch.16 EN/VI deep URLs → initially 404, then **HTTP 200** after two Pages propagation
  checks; both live pages retain six equations and the two-item leakage list with 0 CJK / 2
  shell-only bare ampersands, both live TOCs list Ch.16 ("Concern for the Environment" /
  "Quan tâm đến môi trường"), the catalog badge shows "Translating · 16 of 32 chapters"
  (VI: "Đang dịch · 16/32 chương"), and the live sitemap includes all 8 Ch.16 URL entries
  (2 `<loc>` + 6 hreflang alternates).
- PPIC Ch.2 EN/VI deep URLs → initially 404, then **HTTP 200** after two Pages propagation checks;
  both live pages contain seven unique `fig-N` figures with localized captions (`Figure 2.1…` /
  `Hình 2.1…`) and all 76 references, 0 CJK / 2 shell-only bare ampersands, both live TOCs list
  Ch.2 ("Advanced Measuring (Instrumentation) Methods for Nuclear Installations: A Review" /
  "Phương pháp đo tiên tiến cho các cơ sở hạt nhân: Tổng quan"), the catalog badge shows
  "Translating · 2 of 11 chapters" (VI: "Đang dịch · 2/11 chương"), and the live sitemap includes
  all 8 Ch.2 URL entries (2 `<loc>` + 6 hreflang alternates).
- IPC Ch.2 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 58 XML-valid inline SVGs with 58 unique `fig-N` ids and localized captions
  (`Figure 2.x` / `Hình 2.x`), 21 equations, 0 CJK / 0 bare ampersands in page content, both live
  TOCs list Ch.2 ("Transducers – II" / "Bộ chuyển đổi – II"), the catalog badge shows
  "Translating · 2 of 8 chapters" (VI: "Đang dịch · 2/8 chương"), and the live sitemap includes all
  8 Ch.2 URL entries.
- Baumann Ch.17 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both
  live pages contain two equations including numbered (17-1), 8 list items (3 references + 5
  reading items), 0 figures, 0 CJK / 0 bare ampersands in page content, both live TOCs list Ch.17
  ("Will My Valve Be Too Noisy?" / "Van của tôi có quá ồn không?"), the catalog badge shows
  "Translating · 17 of 32 chapters" (VI: "Đang dịch · 17/32 chương"), and the live sitemap
  includes all 8 Ch.17 URL entries.
- Baumann Ch.18 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation (EN
  four checks, VI one); both live pages contain 1 XML-valid inline SVG with a localized caption,
  Equations (18-1)–(18-6), Table 18-1 and 6 list items (2 references + 4 reading items), 0 CJK /
  0 bare ampersands / 0 Spanish hits in page content, 0 off-canvas /
  0 overlapping figure labels, both live TOCs list Ch.18 ("The ABC Method for Gases" /
  "Phương pháp ABC cho chất khí"), the catalog badge shows "Translating · 18 of 32 chapters"
  (VI: "Đang dịch · 18/32 chương"), and the live sitemap includes all 8 Ch.18 URL entries.
- PPIC Ch.3 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 8 XML-valid inline SVGs with 8 unique `fig-N` ids and localized captions
  (`Figure 3.x` / `Hình 3.x`), 13 reference items, 0 CJK / 0 bare ampersands in page content,
  0 off-canvas / 0 overlapping figure labels, both live TOCs list Ch.3 ("Study of Control Strategy
  of the Converter in Solar Photovoltaic Power System" / "Nghiên cứu chiến lược điều khiển bộ
  chuyển đổi trong hệ thống điện mặt trời quang điện"), the catalog badge shows "Translating ·
  3 of 11 chapters" (VI: "Đang dịch · 3/11 chương"), and the live sitemap includes all 8 Ch.3 URL
  entries.
- PPIC Ch.4 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation (EN four
  checks, VI one); both live pages contain 11 XML-valid inline SVGs with 11 sequential `fig-N`
  ids and localized captions (`Figure 4.x` / `Hình 4.x`), printed equation labels (1), (2), (4),
  4 tables and 61 list items (51 references plus other lists), 0 CJK / 0 bare ampersands /
  0 Spanish hits / 0 Vietnamese diacritics in EN prose, 0 off-canvas / 0 overlapping figure
  labels, both live TOCs list Ch.4 ("Nuclear Power Plant Instrumentation Fault Detection Using
  Fuzzy Logic" / "Phát hiện lỗi thiết bị đo trong nhà máy điện hạt nhân bằng logic mờ"), the
  catalog badge shows "Translating · 4 of 11 chapters" (VI: "Đang dịch · 4/11 chương"), and the
  live sitemap includes all 8 Ch.4 URL entries.
- IPC Ch.3 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation (EN after
  four checks, VI immediately); both live pages contain 72 XML-valid inline SVGs with 72 unique
  `fig-N` ids, 45 numbered equations, 14 tables, 0 CJK / 0 content bare ampersands / 0 Spanish
  hits and 0 Vietnamese diacritics in the EN prose, both live TOCs list Ch.3 ("Transducers – III"
  / "Bộ chuyển đổi – III"), the catalog badge shows "Translating · 3 of 8 chapters" (VI: "Đang dịch
  · 3/8 chương"), and the live sitemap includes all 8 Ch.3 URL entries (2 `<loc>` + 6 hreflang
  alternates).
- IPC Ch.4 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 30 XML-valid inline SVGs with 30 sequential `fig-N` ids and localized captions
  (`Figure 4.x` / `Hình 4.x`), equation labels (4.1)–(4.4), 0 CJK / 0 bare ampersands /
  0 Spanish hits in page content, both live TOCs list Ch.4 ("Telemetry" / "Đo từ xa"), the catalog
  badge shows "Translating · 4 of 8 chapters" (VI: "Đang dịch · 4/8 chương"), and the live sitemap
  includes all 8 Ch.4 URL entries (2 `<loc>` + 6 hreflang alternates).
- Baumann Ch.19 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both
  live pages contain 3 XML-valid inline SVGs (Graphs A/B/C) with localized `Figure 19-N` /
  `Hình 19-N` captions, one pipe-schedule table, the 85 → 81 dB example, 0 CJK / 0 bare
  ampersands / 0 Spanish hits in page content, both live TOCs list Ch.19 ("The Graphical ABC
  Method for Gases" / "Phương pháp ABC dạng đồ thị cho chất khí"), the catalog badge shows
  "Translating · 19 of 32 chapters" (VI: "Đang dịch · 19/32 chương"), and the live sitemap
  includes all 8 Ch.19 URL entries.
- PPIC Ch.5 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 17 XML-valid inline SVGs with 17 sequential `fig-N` ids and localized captions
  (`Figure 5.x` / `Hình 5.x`), five data tables, equation labels (1)–(5), 0 CJK / 0 bare
  ampersands / 0 Spanish hits in page content, both live TOCs list Ch.5 ("Analysis of the Spatial
  Separation Effects of Thorium/Uranium Fuels in Block-Type HTRs" / "Phân tích ảnh hưởng của sự
  tách không gian giữa nhiên liệu thori/urani trong lò HTR dạng khối"), the catalog badge shows
  "Translating · 5 of 11 chapters" (VI: "Đang dịch · 5/11 chương"), and the live sitemap includes
  all 8 Ch.5 URL entries.
- IPC Ch.5 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 43 XML-valid inline SVGs with 43 sequential `fig-N` ids and localized captions
  (`Figure 5.x` / `Hình 5.x`), 78 unnumbered equations, 11 worked examples and an 18-question
  exercise, 0 CJK / 0 bare ampersands / 0 Spanish hits in page content, both live TOCs list Ch.5
  ("Signal Conditioning and Data Acquisition System" / "Điều hòa tín hiệu và Hệ thống thu thập
  dữ liệu"), the catalog badge shows "Translating · 5 of 8 chapters" (VI: "Đang dịch · 5/8
  chương"), and the live sitemap includes all 8 Ch.5 URL entries.
- Baumann Ch.20 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both
  live pages contain 5 XML-valid inline SVGs with sequential `fig-1..5` ids and localized captions
  (`Figure 20-N` / `Hình 20-N`), numbered Equation 20-1 plus six unnumbered expressions, eight
  abatement bullets and two references, 0 CJK / 0 bare ampersands / 0 Spanish hits in page content,
  both live TOCs list Ch.20 ("Methods of Aerodynamic Valve Noise Reduction" / "Phương pháp giảm
  tiếng ồn khí động học của van"), the catalog badge shows "Translating · 20 of 32 chapters" (VI:
  "Đang dịch · 20/32 chương"), and the live sitemap includes all 8 Ch.20 URL entries.
- PPIC Ch.6 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both live
  pages contain 3 XML-valid inline SVGs with sequential `fig-1..3` ids and localized captions
  (`Figure 6.N` / `Hình 6.N`), 17 references, no tables or numbered equations, 0 CJK / 0 bare
  ampersands / 0 Spanish hits / 0 Vietnamese diacritics in EN prose, both live TOCs list Ch.6
  ("Developments of Power System Protection and Control" / "Phát triển bảo vệ và điều khiển hệ
  thống điện"), the catalog badge shows "Translating · 6 of 11 chapters" (VI: "Đang dịch · 6/11
  chương"), and the live sitemap includes all 8 Ch.6 URL entries.
- McMillan Ch.14 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both
  live pages contain 5 XML-valid inline SVGs with sequential `fig-1..5` ids and localized captions
  (`Figure 14.N` / `Hình 14.N`), 7 tables, 28 references and no displayed equations, 0 CJK /
  0 bare ampersands / 0 Spanish hits / 0 Vietnamese diacritics in EN prose, 0 off-canvas /
  0 overlapping figure labels, both live TOCs list Ch.14 ("Apparatus using protection concept 'N'
  ('n')" / "Thiết bị theo nguyên lý 'N' ('n')"), the catalog badge shows "Translating · 14 of 22
  chapters" (VI: "Đang dịch · 14/22 chương"), and the live sitemap includes all 8 Ch.14 URL
  entries.
- McMillan Ch.15 EN/VI deep URLs → initially 404, then **HTTP 200** after Pages propagation; both
  live pages contain 2 XML-valid inline SVGs with sequential `fig-1..2` ids and localized captions
  (`Figure 15.N` / `Hình 15.N`), 2 tables, 10 references and no displayed equations, 0 CJK /
  0 bare ampersands / 0 Spanish hits / 0 Vietnamese diacritics in EN prose, 0 off-canvas /
  0 overlapping figure labels, both live TOCs list Ch.15 ("Protection concepts for apparatus for
  dust risks" / "Nguyên lý bảo vệ thiết bị cho nguy cơ bụi"), the catalog badge shows
  "Translating · 15 of 22 chapters" (VI: "Đang dịch · 15/22 chương"), and the live sitemap
  includes all 8 Ch.15 URL entries.

---

## 2. Build standard (applied uniformly to all books)
- **Every source figure redrawn as a vector** (no raster scans). Figures return the standard
  5-tuple `(svg, caption_vi, caption_en, aria_vi, aria_en)`; bilingual captions
  (`Hình …` / `Figure …`), numbered callouts where the source has them.
- **Each chapter = its own standalone page**; book TOC links every built unit (EN + VI).
- **Full bilingual EN/VI prose**; per-language tables (no cross-language leakage).
- QA gates: SVGs XML-valid, unique `fig-N` ids, **0 CJK, 0 bare ampersands**, `check_links.py`
  broken 0, sitemap regenerated, live 200 checks after push.
- Source OCR typos are preserved in EN with VI following intended meaning; end-of-chapter
  `note()` documents source quirks.

## 3. Shared architecture (don't reinvent)
- `build/bolton_common.py` — page shell, markup helpers, central `BOOK`/`SLUGS` tables.
- Per-book shells: `<key>_common.py` (re-import bolton_common, one `BOOK`/`SLUGS` entry +
  `T(vi,en,lang)`) and runners `reader_<key>.py` (`MODULES = {chapter: module}`).
- `build/reader_book.py` — `BOOKS` registry + TOC generator (`chapters` + `done` slug map;
  `done` must contain ONLY built chapters; empty-`done` fallback
  `spec["done"].get(1, spec["first_en"][0])` creates the 4 transient links).
- `build/vfig.py` — vector primitives; per-book figure modules `<key>fig.py`.
- `build/books_site.py` (`DESC`/`TRANSLATED`/`BOOK_SLUG`/`DROP_WORK_IDS={186}`),
  `make_sitemap.py`, `check_links.py`.
- **Chapter registration = 3 edits:** `<key>_common.SLUGS[key][n]`, `reader_book.py` `done[n]`,
  `books_site.py` `TRANSLATED[...]` progress; then rebuild chapter → TOC → site → sitemap →
  check_links → commit → push → live verify.

## 4. Source material map (all under `D:/Ebooks/Process Control and Automation/`)
| Key | PDF | Text dump | Notes |
|-----|-----|-----------|-------|
| cvp | Control-valve-primer-a-users-guide-fifth-edition.pdf | `work/cvp_raw.txt` | 204 pp, 32 ch |
| bcv | Control Valves Selection Handbook - Borden Friedmann.pdf | image-only | rendered `work/borden_p01..12.png` |
| cvh6 | Emerson-control-valve-handbook-en-3661206.pdf | `work/cvh6_raw.txt` | 355 pp, 15 ch |
| iih | Illustrated-handbook-of-industrial-instrumentation-and-process-control.pdf | `work/ihii_raw.txt` | 348 pp, 8 ch |
| ppic | Handbook-on-power-plant-instrumentation-and-control.pdf | `work/ppic_raw.txt` | 308 pp, 11 ch; printed = PDF−16 |
| ipc | Instrumentation-and-process-control.pdf | `work/ipc_raw.txt` → **decoded `work/ipc_decoded.txt`** | 403 pp, 8 ch; body text stored as glyph codes `/Gnn` → `chr(nn)`; printed = PDF−12 |

## 5. Git / credentials (configured — do not redo)
- PAT via credential-helper store; repo-local config clears the GCM chain — **do not remove**.
- Push pattern: `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never git -c credential.helper= -c
  credential.helper=store push --progress origin main`.
- Session pushes: `0ed011b7` (registration) → `bad2d686` (Baumann ch2 + Emerson ch1) →
  `b370e6f3` (Book 8 registration) → `98bb7d26` (IIH ch1) → `066862d2` (Book 9 registration) →
  `7b60e440` (PPIC ch1) → `671ae45b` (Book 10 registration) → `a15f1de8` (pause/report) →
  `2ca04367` (IPC ch1) → `de891681` (IIH ch2) → `e71e3415` (Baumann ch3) → `fd86e439` (Emerson ch2)
  → `2d19c7d2` (IIH ch3) → `d487a9cb` (Baumann ch4) → `8909e5fc` (Emerson ch3)
  → `cbc667cc` (Emerson ch4 + Ch.3 note fix) → `56b8a0f9` (Emerson ch5)
  → `d2a1da0a` (Emerson ch6)   → `9e136a59` (Emerson ch7) → `dfac0c08` (Emerson ch8) → `155b8c5c` (Emerson ch9) → `558a8e49`
  (Emerson ch10) → `e70bd6a7` (Emerson ch11) → `8d523ae8` (Emerson ch12) → `092d513d`
  (Emerson ch13)   → `67f84ff5` (Emerson ch14) → `89e84b27` (Emerson ch15) → `399e0cbb` (IIH ch4)
  → `db6c38fb` (IIH ch5) → `dfb266f0` (IIH ch6) → `675a28a7` (IIH ch7)
  → `905dd942` (IIH ch8, Book 8 complete) → `68cf7511` (Baumann ch5 + site-wide seat/cavitation/
  flashing terminology pass) → `f5ceb53d` (Baumann ch6) → `d3e54069` (Baumann ch7)
  → `7fec110f` (Baumann ch8) → `3ec4148a` (Baumann ch9)
  → `a009ad42` (Baumann ch10) → `630b7742` (Baumann ch11) → `e356728c` (Baumann ch12)
  → `6721deb7` (Baumann ch13) → `251d3805` (Baumann ch14)
  → `a387b13a` (Baumann ch15) → `21f05412` (Baumann ch16)
  → `fed6e480` (PPIC ch2) → `e74d218a` (IPC ch2) → `128ff523` (Baumann ch17)
  → `d8159c1c` (PPIC ch3) → `d42d37e1` (IPC ch3) → `2df01e67` (Baumann ch18)
  → `d7c9c22f` (Baumann ch18 reading-count correction) → `3ab39813` (PPIC ch4)
  → `fb826fcb` (IPC ch4) → `34f48d9a` (Baumann ch19) → `1065ce57` (PPIC ch5)
  → `64d01a87` (IPC ch5) → `cf190d85` (Baumann ch20) → `612baf12` (PPIC ch6)
  → `b5a7b37e` (IPC ch6) → `ed5931f4` (Baumann ch21) → `51251826` (PPIC ch7)
  → `dfb96cc7` (IPC ch7) → `6ffef536` (Baumann ch22) → `4338ee22` (PPIC ch8)
  → `023705e9` (ExProtection) → `13dfadf3` (McMillan ch1) → `227cf5e3` (McMillan ch2)
  → `7bcc937a` (McMillan ch3) → `99e874c5` (McMillan ch4) → `9a5fc6fd` (McMillan ch5)
  → `32bc3380` (McMillan ch6) → `11e932ca` (McMillan ch7) → `70ec088b` (McMillan ch8)
  → `10ecd23e` (McMillan ch9) → `3edc08f0` (McMillan ch10) → `3ddba55b` (McMillan ch11)
  → `1bfe7067` (McMillan ch12) → `759e8f73` (McMillan ch13)
  → `11044175` (McMillan ch14) → `07dd6606` (McMillan ch15, **live chapter HEAD**).
- Status-document updates are committed separately from chapter pushes.
- GitHub Pages negative caching can briefly 404 deep paths; retry with cache-busting queries.

## 6. Queue (user's stated order)
1. ~~Integrate Book 10 `ipc` Chapter 1~~ — **done** in `2ca04367` (51 figs, 7 tables, broken 0);
   ~~Ch.2 "Transducers – II"~~ — **done** in `e74d218a` (58 figs, Table 2.1, 20 equations, 12
   examples, 11 exercises, broken 0);
   ~~Ch.3 "Transducers – III"~~ — **done** in `d42d37e1` (72 figs, 45 equations, 14 tables,
   broken 0);
   ~~Ch.4 "Telemetry"~~ — **done** in `fb826fcb` (30 vector figs, 4 equations, 4 examples,
   15 exercises, printed pp. 204–228, broken 0);
   ~~Ch.5 "Signal Conditioning and Data Acquisition System"~~ — **done** in `64d01a87` (43 vector
   figs, 78 unnumbered equations, 11 examples, 18 exercises, printed pp. 229–271, broken 0);
   ~~Ch.6 "Process Control"~~ — **done** in `b5a7b37e` (26 vector figs, 4 equations, 13 examples,
   14 exercises, broken 0);
   ~~Ch.7 "Display Devices and Recorders"~~ — **done** in `dfb96cc7` (32 vector figs, 11 exercises,
   PDF pp. 329–352 / printed pp. 317–340, broken 0);
   ~~Ch.8 "Microprocessor Based Instrumentation System"~~ — **done** in `f6b4426f` (34 vector figs,
   30 exercises, printed pp. 341–384, broken 0); **Book 10 complete 8/8**.
2. ~~Book 8 `iih` Ch.3 "Measurement of Level"~~ — **done** in `2d19c7d2` (21 figs)
   ~~Ch.4 "pH Measurement"~~ — **done** in `399e0cbb` (22 figs)
   ~~Ch.5 "Measurement of Flow Rate"~~ — **done** in `db6c38fb` (10 figs)
   ~~Ch.6 "Mechanical Flow Meters"~~ — **done** in `dfb266f0` (9 figs)
   ~~Ch.7 "Gas and Liquid Sampling Techniques"~~ — **done** in `675a28a7` (19 figs, 13 tables)
   ~~Ch.8 "Control Valves"~~ — **done** in `905dd942` (8 figs, 111 refs, book index);
   **Book 8 complete 8/8**.
3. ~~Baumann `cvp` Ch.3 + Ch.4~~ — **done** (`e71e3415`, `d487a9cb`);
   ~~Ch.5 "Valve Sizing Made Easy"~~ — **done** (`68cf7511`, 2 figs, 7 tables, 18 equations);
   ~~Ch.6 "High-Recovery Valves"~~ — **done** (`f5ceb53d`, 2 figs, Table 6-1A/B);
   ~~Ch.7 "Sizing and Selection—Let the Computer Do It All!"~~ — **done** (`d3e54069`, 0 figs,
   Table 7-1);
   ~~Ch.8 "What About Fail-Safe?"~~ — **done** (`7fec110f`, 0 figs, footnote + severity list);
   ~~Ch.9 "Why Most People Choose 'Equal Percentage'..."~~ — **done** (`3ec4148a`, 4 figs,
   4 tables, 3 refs);
   ~~Ch.10 "Valve Positioners"~~ — **done** (`a009ad42`, 4 figs, Table 10-1, 4 refs);
   ~~Ch.11 "The Mystery of Line Pressure-Produced Valve Stem Forces"~~ — **done** (`630b7742`,
   3 figs, Eq. 11-1, 8 refs);
   ~~Ch.12 "How to Install a Control Valve"~~ — **done** (`e356728c`, 0 figs, 5 considerations,
   12 failures, 3 reading items);
   ~~Ch.13 "How Good Is the Valve I Purchased?"~~ — **done** (`6721deb7`, 2 figs, installed-gain
   footnote, 2 refs, 3 reading items);
   ~~Ch.14 "When Do I Need to 'Hard Face' the Valve Trim..."~~ — **done** (`251d3805`, 0 figs,
   hardness footnote, 3 refs);
   ~~Ch.15 "Cavitation"~~ — **done** (`a387b13a`, 5 vector figs, material-lifetime table,
   cavitation-noise equations, 2 refs, 2 reading items);
   ~~Ch.16 "Concern for the Environment"~~ — **done** (`21f05412`, 0 figs, fugitive emissions,
   gasket/bonnet sealing, extended bonnets, packing friction);
   ~~Ch.17 "Will My Valve Be Too Noisy?"~~ — **done** (`128ff523`, 0 figs, Eq. 17-1, 3 refs,
   5 reading items);
   ~~Ch.18 "The ABC Method for Gases"~~ — **done** (`2df01e67`, corrected `d7c9c22f`, 1 fig,
   Table 18-1, Eqs. 18-1–18-6, 2 refs, 4 reading items);
   ~~Ch.19 "The Graphical ABC Method for Gases"~~ — **done** in `34f48d9a` (3 vector graphs,
   pipe-schedule table, 1 example, printed pp. 121–123, broken 0);
   ~~Ch.20 "Methods of Aerodynamic Valve Noise Reduction"~~ — **done** in `cf190d85` (5 vector
   figs, Eq. 20-1 + 6 unnumbered expressions, 8 bullets, 2 refs, printed pp. 125–131, broken 0);
   ~~Ch.21 "The ABC Method for Estimating Hydrodynamic Sound Level"~~ — **done** in `ed5931f4`
   (0 figs, Table 21-1, 28 equations, broken 0);
   ~~Ch.22 "Graphical Estimation of Noise Produced by Turbulence and Cavitation of Liquids"~~
   — **done** in `6ffef536` (5 vector graphs, 18-row Table 22-1, Eq. 22-1, printed pp. 137–143,
   broken 0);
   ~~Ch.23 "Flashing"~~ — **done** in `5787c03a` (1 vector schematic, sizing relation, printed
   pp. 145–146, broken 0); remaining Ch.24–32.
4. ~~Emerson `cvh6` Ch.3–Ch.15~~ — **done** in `8909e5fc`, `cbc667cc`, `56b8a0f9`, `d2a1da0a`,
   `9e136a59`, `dfac0c08`, `155b8c5c`, `558a8e49`, `e70bd6a7`, `8d523ae8`, `092d513d`, `67f84ff5`,
   `89e84b27` (52 + 27 + 18 + 9 + 14 + 11 + 7 + 53 + 3 + 5 figs, broken 0); Ch.13 added 10 data
   tables / 897 rows, Ch.14 added 16 / 521, and Ch.15 added 19 / 1,108 (all three 0 figs).
   **Book complete 15/15.**
5. ~~Register candidate Book 11~~ — *Fundamentals of Industrial Instrumentation* (348 pp,
   2.5 MB) is now registered as `fii` at **5/24 🟠**; Unit 6 is next.
6. **Register candidate Book 12** — *A Guide to the Automation Body of Knowledge*, 2nd ed.
   (511 pp, 34 MB) — located and surveyed, not registered.
7. ~~Book 9 `ppic` Ch.2 "Advanced Measuring (Instrumentation) Methods for Nuclear Installations"~~
   — **done** in `fed6e480` (7 vector figs, 76 refs, printed pp. 13–38, broken 0);
   ~~Ch.3 "Study of Control Strategy of the Converter in Solar Photovoltaic Power System"~~ —
   **done** in `d8159c1c` (8 vector figs, 13 refs, printed pp. 39–48, broken 0);
   ~~Ch.4 "Nuclear Power Plant Instrumentation Fault Detection Using Fuzzy Logic"~~ —
   **done** in `3ab39813` (11 vector figs, 4 tables, printed equations (1), (2), (4), 51 refs,
   printed pp. 49–78, broken 0);
   ~~Ch.5 "Analysis of the Spatial Separation Effects of Thorium/Uranium Fuels in Block-Type
   HTRs"~~ — **done** in `1065ce57` (17 vector figs, 5 tables, equations (1)–(5), 18 refs,
   printed pp. 79–105, broken 0);
   ~~Ch.6 "Developments of Power System Protection and Control"~~ — **done** in `612baf12`
   (3 vector figs, 17 refs, no tables/equations, printed pp. 107–124, broken 0);
   ~~Ch.7 "Spatial Aspects of Environmental Impact of Power Plants"~~ — **done** in `51251826`
   (2 vector figs, 6 tables, 59 refs, broken 0);
   ~~Ch.8 "Optimization and Damping Performance of a Coal-Fired Power Plant Building"~~ — **done**
   in `4338ee22` (21 vector figs, 3 tables, 38 refs, broken 0);
   ~~Ch.9 "Predictive Maintenance Based on Control Charts Applied at Thermoelectric Power Plant"~~
   — **done** in `60c5df89` (11 vector figs, 2 tables, 12 numbered equations, 40 refs, broken 0);
   remaining Ch.10–11.

### Resume notes
- IPC Ch.5 (43 PDF pages / printed pp. 229–271, 43 vector figures, 78 unnumbered equations, 11
  worked examples and an 18-question exercise) was written from `work/ipc_decoded.txt` lines
  9128–10907 with renders `work/ipc5_pages/p241…p283.png`. Eight section writers
  (`ipc_ch05a…h.py`) and four figure suppliers (`ipcfig5_a…d.py`) worked against
  `work/ipc5_brief.md`; `ipcfig5.py` and `ipc_ch05.py` merged them. The brief mislabeled three
  printed figures (5.28 is a weighted-resistor DAC, 5.36 is an RS-232 pin table, 5.39 is an
  Ethernet frame); prose and vector captions follow the printed pages instead. Integration fixed
  a missing default argument in `ipcfig5_c.py`'s `node()` helper; the supplier's other 42 figures
  were unaffected. QA: 43 sequential unique `fig-N` ids per page, 43 XML-valid SVGs, 43/43
  localized captions, 78 equations, 11 examples, 18 exercise items, 0 CJK / 0 content bare `&` /
  0 Spanish / 0 Vietnamese diacritics in EN prose, 0 off-canvas / 0 overlapping figure labels,
  `check_links.py` broken 0, sitemap 1,112 URLs, 8 entries for Ch.5. Published in `64d01a87`;
  live EN/VI 200 after Pages propagation, TOC row and 5/8 badge verified.
- PPIC Ch.5 (27 PDF pages / printed pp. 79–105, 17 vector figures, 5 tables, 5 equations, 18 refs)
  was written from `work/ppic_raw.txt` lines 2478–3213 with renders `work/ppic5_pages/p095…p121.png`.
  Seven section writers (`ppic_ch05a…g.py`) and three figure suppliers (`ppicfig5_a/b/c.py`) worked
  against `work/ppic5_brief.md`. The OCR layer scrambles equations, so (1)–(5) were transcribed
  from printed p110/p115 and all five data tables were checked against page images. Prose writers
  installed non-overwriting `hasattr` figure stubs while suppliers ran in parallel; the merged
  `ppicfig5` registry supplied all 17 real vectors at build time. QA: 17 sequential unique
  `fig-N` ids per page, 17 XML-valid SVGs, 17/17 localized captions, 5 tables, equations (1)–(5),
  18 references, 0 CJK / 0 content bare `&` / 0 Spanish / 0 Vietnamese diacritics in EN prose,
  0 off-canvas / 0 overlapping figure labels, `check_links.py` broken 0, sitemap 1,110 URLs,
  8 entries for Ch.5. Published in `1065ce57`; live EN/VI 200 after Pages propagation, TOC row
  and 5/11 badge verified.
- PPIC Ch.6 (18 PDF pages / printed pp. 107–124, 3 vector figures, 17 references) was written from
  `work/ppic_raw.txt` lines 3224–3757 with 18 pypdfium2 renders `work/ppic6_pages/p123…p140.png`.
  One prose agent produced `ppic_ch06.py` and one figure supplier produced `ppicfig6.py` from
  `work/ppic6_brief.md`. Integration fixed two syntax/import defects in the prose module (a split
  string literal and `_CUR_LANG` on the wrong module) and corrected five timeline years in Figure
  6.1 against the printed p125 render (differential 1908, power-line carrier 1927, computer 1970,
  GPS 1990; distance 1923 retained). QA: 3 sequential unique `fig-N` ids per page, 3 XML-valid
  SVGs, 3/3 localized captions, 17 refs, no tables or equations, 0 CJK / 0 content bare `&` /
  0 Spanish / 0 Vietnamese diacritics in EN prose, 0 off-canvas / 0 overlapping labels,
  `check_links.py` broken 0, sitemap 1,116 URLs, 8 entries for Ch.6. Published in `612baf12`;
  live EN/VI 200 after Pages propagation, TOC row and 6/11 badge verified.
- Baumann Ch.19 (3 PDF pages / printed pp. 121–123, 3 vector graphs) was written from
  `work/cvp_raw.txt` lines 3502–3538 and three pypdfium2 renders `work/cvp19_pages/p123…p125.png`.
  A figure agent computed all curves in `cvpfig19.py` from the Chapter 18 relations
  (`A = 25 log D − 10 + 20 log(Cv/D²)`, `B = 35 log P₁ − 35`, `C = 27 + 30 log(10X) + 20 log Fd`)
  and a prose agent wrote `cvp_ch19.py` with the dual-unit axes, the A/B/C lookup procedure, the
  pipe-schedule table and the 85 → 81 dB worked example. The source prose says schedule 160
  subtracts 6 dB while its printed table says −8; both are retained with a bilingual source note.
  QA: 3 unique `fig-N` ids per page, 3 XML-valid SVGs, 3/3 localized captions, 1 table, 0 CJK /
  0 content bare `&` / 0 Spanish / 0 Vietnamese diacritics in EN prose, 0 off-canvas /
  0 overlapping figure labels, `check_links.py` broken 0, sitemap 1,108 URLs, 8 entries for Ch.19.
  Published in `34f48d9a`; live EN/VI 200 after Pages propagation, TOC row and 19/32 badge
  verified.
- Baumann Ch.20 (7 PDF pages / printed pp. 125–131, 5 vector figures, Equation 20-1 plus six
  unnumbered expressions) was written from `work/cvp_raw.txt` lines 3539–3682 with seven
  pypdfium2 renders `work/cvp20_pages/p126…p132.png`. A prose agent wrote `cvp_ch20.py` from
  `work/cvp20_brief.md`, while a figure agent drew five engineering diagrams in `cvpfig20.py`.
  Equations were transcribed from page images because the OCR layer garbles them; the printed
  restrictor ratio on p130 is 1.1 or 1.15 (not 1.5), and the EN page keeps it. QA: 5 sequential
  unique `fig-N` ids per page, 5 XML-valid SVGs, 5/5 localized captions, one numbered equation,
  seven equations total, eight abatement bullets, two references, no tables, 0 CJK / 0 content
  bare `&` / 0 Spanish / 0 Vietnamese diacritics in EN prose, 0 off-canvas / 0 overlapping figure
  labels, `check_links.py` broken 0, sitemap 1,114 URLs, 8 entries for Ch.20. Published in
  `cf190d85`; live EN/VI 200 after Pages propagation, TOC row and 20/32 badge verified.
- IPC Ch.4 (25 PDF pages / printed pp. 204–228, 30 vector figures, 4 numbered equations,
  4 worked examples and a 15-question exercise) was written from `work/ipc_decoded.txt` lines
  8150–9127 and 25 pypdfium2 renders `work/ipc4_pages/p216…p240.png`. Seven section writers
  (`ipc_ch04_a…g.py`) and two figure suppliers (`ipcfig4_a/b.py`) worked against
  `work/ipc4_brief.md`; `ipcfig4.py` and `ipc_ch04.py` merged them. Integration fixed a missing
  opening quote in the VI key-term string in `ipc_ch04.py`. The printed Example 4.1 arithmetic
  is kept in EN and clarified in VI; Example 4.4's final error calculation was carried over from
  printed p228. QA: 30 sequential unique `fig-N` ids per page, 30 XML-valid SVGs, 30/30 localized
  captions, equations (4.1)–(4.4), 15 exercise items, 0 CJK / 0 content bare `&` / 0 Spanish
  hits / 0 Vietnamese diacritics in EN prose outside the intentionally bilingual SVG strips,
  0 off-canvas / 0 overlapping figure labels, `check_links.py` broken 0, sitemap 1,106 URLs,
  8 entries for Ch.4. Published in `fb826fcb`; live EN/VI 200 after Pages propagation, TOC row
  and 4/8 badge verified.
- PPIC Ch.4 (30 PDF pages / printed pp. 49–78, 11 vector figures, 4 tables, printed equations
  (1), (2), (4) and 51 references) was split across five section writers (`ppic_ch04a…e.py`)
  and three figure suppliers (`ppicfig4_a…c.py`) against `work/ppic4_brief.md`, using
  `work/ppic_raw.txt` and 30 pypdfium2 renders `work/ppic4_p065…p094.png`. `ppicfig4.py`
  merged the 11 figure callables and `ppic_ch04.py` added the bilingual glossary and source
  note. The source discusses three fuzzy frequency values but prints only equations (1), (2)
  and (4), so equation (3) was deliberately not invented. Integration fixed a stray `·`
  outside a quoted Vietnamese literal in `note_terms()`; figure QA found two overlapping
  y-axis labels, fixed by shortening `Temperature (°F)` → `°F` and `Pressure (psia)` → `psia`.
  QA: 11 sequential unique `fig-N` ids per page, 11 XML-valid SVGs, 11/11 localized captions,
  equations `['1', '2', '4']`, 4 tables, 61 list items, 0 CJK / 0 content bare `&` / 0 Spanish /
  0 Vietnamese diacritics in EN prose, 0 off-canvas / 0 overlapping figure labels,
  `check_links.py` broken 0, sitemap 1,104 URLs, 8 entries for Ch.4. Published in `3ab39813`;
  live EN/VI 200 after Pages propagation (EN four checks, VI one), TOC row and 4/11 badge
  verified.
- Baumann Ch.18 (6 PDF pages / printed pp. 115–120, one vector chart, one table, six numbered
  equations) was written from `work/cvp_raw.txt` and six pypdfium2 renders
  `work/cvp18_p117…p122.png`. The OCR layer garbles every equation, so (18-1)–(18-6),
  Table 18-1 and the modifier formulas were read from the p118–p120 images; `cvpfig18.py`
  redraws Figure 18-1 with eight test points and the printed 30 log(10X) slope note. QA: 1
  XML-valid SVG with a localized caption and 0 off-canvas / 0 overlapping labels, 6 equation
  numbers, 1 table, 6 list items, 0 CJK / 0 content bare `&` / 0 Spanish hits, `check_links.py`
  broken 0, sitemap 1,102 URLs / 1,087 with siblings, 8 Ch.18 entries. Published in `2df01e67`;
  `d7c9c22f` corrected the additional-reading count from 3 to 4 after a source cross-check.
  Live EN/VI 200 after Pages propagation (EN four checks, VI one), TOC row and 18/32 badge
  verified. The OCR equation-garbling and the count correction are both recorded in the chapter's
  source note.
- IPC Ch.3 (80 PDF pages / printed pp. 124–203, 72 vector figures, 45 numbered equations,
  14 tables) was found in the working tree as a shell (`ipc_ch03.py`, `ipc_ch03_a.py`,
  `ipc_ch03_lib.py`, `ipcfig3.py`, `ipcfig3_common.py` plus the three registration edits) with
  eight section modules and four figure suppliers missing. Twelve parallel writers produced
  `ipc_ch03_b…i.py` and `ipcfig3_a…d.py` against `work/ipc3_brief.md`. Integration caught five
  duplicated equations ((3.34)–(3.38)) in module g; the overlap was removed after checking the
  printed p185–p187 relations (Q = K√F and F = C A ρ(V²/2g)) against module f. The temporary
  `hasattr(F, …)` figure fallbacks in modules b/c/g/h are inert once the real suppliers register.
  QA: 72 sequential unique `fig-N` ids per page, 72 XML-valid SVGs, 45 equations, 14 tables,
  0 CJK / 0 content bare `&` / 0 Spanish / 0 Vietnamese diacritics in EN, 0 off-canvas /
  0 overlapping labels, `check_links.py` broken 0, sitemap 1,100 URLs / 1,085 with siblings,
  8 entries for Ch.3. Published in `d42d37e1`; live EN/VI 200 after Pages propagation (EN four
  checks, VI one), TOC row and 3/8 badge verified.
- PPIC Ch.3 (10 PDF pages / printed pp. 39–48, 8 vector figures, 13 references) was split across
  four parallel writers: `ppicfig3.py` redrew the PV block diagram, Simulink model, control
  subsystem, SPWM pulse trains, stacked simulation waveforms, TMS320F28035 control card, four
  complementary gate pulses with dead time and the four-channel oscilloscope traces;
  `ppic_ch03a/b/c.py` translated Abstract/Introduction/Structure, Simulation Model, and
  Experiments/Conclusions/References respectively. `ppic_ch03.py` assembled the three streams with
  a bilingual glossary and source-note box. The figure writer's temporary path mismatch was fixed
  by creating zero-padded aliases of the pre-rendered page images. QA: 8 XML-valid SVGs per page,
  8 unique `fig-N` ids, 8/8 localized captions per page, 13 reference items, 0 CJK, 0 content bare
  ampersands, 0 off-canvas / 0 overlapping figure labels, `check_links.py` broken 0, sitemap
  1,098 URLs / 1,083 with siblings, 8 entries for Ch.3. Published in `d8159c1c`; live EN/VI 200
  after Pages propagation, TOC row and 3/11 badge verified.
- Baumann Ch.17 (3 printed pages / PDF pp. 114–116, no figures or tables) was written from scratch
  as one module `cvp_ch17.py` by a single agent: the three noise sources, plug resonance with the
  fₙ relation, the OSHA 90 dBA criterion and 130/110 dBA pipe-damage thresholds, the EC worked
  examples (16,875 and 810), ISA-75.17 versus IEC 60534-8-3, and Equation (17-1) read from the
  printed page (`M_d = 0.20 P₁ Cᵥ F_L / (D² P₂ Cᵢ / 343)`) because the OCR dump garbles it.
  The three references and five reading items are transcribed verbatim, except "Measurement &
  Control" → "Measurement and Control" to satisfy the 0-bare-ampersand gate. A QA review corrected
  one VI phrase ("áp suất âm" → "mức áp suất âm thanh"). QA: 0 CJK, 0 bare ampersands, 0 Spanish,
  2 equations, 0 figures, 3 refs + 5 reading items per page, `check_links.py` broken 0, sitemap
  1,096 URLs / 1,081 with siblings, 8 entries for Ch.17. Published in `128ff523`; live EN/VI 200
  after Pages propagation, TOC row and 17/32 badge verified.
- IPC Ch.2 (61 PDF pages / printed pp. 63–123, 58 vector figures, Table 2.1, 20 numbered
  equations, 12 worked examples, 11 exercise questions) was split across nine parallel writers:
  three figure suppliers (`ipcfig2_a/b/c.py`, 20/20/18 figures) working from `work/ipc2_pages/p075…
  p135.png` and the decoded glyph text, and six prose writers (`ipc_ch02_a…f.py`) using a shared
  `ipc_ch02_lib.py` contract. `ipcfig2.py` merges the three registries and `ipc_ch02.py` assembles
  the six sections with a bilingual glossary, source-note box and about-the-source block. QA:
  58 XML-valid SVGs per page, 58 unique `fig-N` ids, 58/58 localized captions per page, 21
  equations, 1 table, 0 CJK, 0 content bare ampersands, 0 Spanish hits ("con" excluded from the
  guard because Vietnamese "nhóm con" is legitimate), 0 off-canvas / 0 overlapping figure labels,
  `check_links.py` broken 0, sitemap 1,094 URLs / 1,079 with siblings, 8 entries for Ch.2.
  Published in `e74d218a`; live EN/VI 200 after Pages propagation, TOC row and 2/8 badge verified.
- PPIC Ch.2 (26 PDF pages / printed pp. 13–38, 7 vector figures, 76 references) was split across
  four agents: `ppicfig2.py` redrew the MMGAS detector, ATR core cross-section, SWI optical
  network, MPBR fuel loop, Cherenkov detector, probabilistic neural network and ESMADP structure
  from pypdfium2 renders of the printed figures; `ppic_ch02a/b/c.py` translated Abstract through
  Nuclear Power Reactors, Nuclear Fuel Cycle through Safeguards, and Nuclear Accident through the
  76-item reference list respectively. `ppic_ch02.py` integrated the three section streams with a
  bilingual glossary, source-note box and about-the-source block. The first reference-list draft
  included source numbering inside strings that `refs()` already numbers; the 76 leading numbers
  were stripped before build. QA: 8 XML-valid inline SVGs per page (7 content + shell), 7 unique
  `fig-N` ids, 7/7 localized captions, 76 list items, 0 CJK, 2 shell-only bare ampersands, no
  Vietnamese in EN prose, `check_links.py` broken 0, sitemap 1,092 URLs / 1,077 with siblings, 8
  entries for Ch.2. Published in `fed6e480`; live EN/VI 200 after two propagation checks, TOC row
  and 2/11 badge verified.
- Baumann Ch.16 (2 PDF pages / printed pp. 109–110, no figures) was written from scratch as one
  module `cvp_ch16.py`: fugitive emissions, the two leakage paths, flexible ring gaskets and the
  2.5× minimum bolting load, cage-trim thermal-expansion caution, extended bonnets, the
  packing-friction rule of thumb with the worked 1/2-in stem / 100 psi / 500 in² diaphragm
  example (±0.04 psi, 0.6% span), graphite packing, spring-loaded followers, and the rotary-stem
  torque example (80 lb → 40 in-lb → 0.4 psi). All numbers and the printed «longtime leakage»
  and «spring load packing followers» wording retained in EN; six equations are shown explicitly.
  Pre-build scan caught the Spanish-guard false positive «con số», changed to «các giá trị».
  The first build exposed a title mismatch with the registered VI TOC label; the page title was
  changed to "Quan tâm đến môi trường" and the chain rebuilt. QA: 0 CJK, 2 shell-only bare
  ampersands, 0 Spanish, no Vietnamese outside bilingual headings on the EN page, 6 equations,
  `check_links.py` broken 0, sitemap 1,090 URLs / 1,075 with siblings, 8 entries for Ch.16.
  Published in `21f05412`; live EN/VI 200 after two propagation checks, TOC row and 16/32 badge
  verified.
- Baumann Ch.15 (6 PDF pages / printed pp. 103–108, 5 vector figures) was written from scratch as
  the matched pair `cvpfig15.py` + `cvp_ch15.py`: theoretical sound profiles, hollow-stem air
  injection, the sharktooth anticavitation butterfly valve, laboratory sound-test data and the
  damaged plug/orifice photo, all redrawn as labeled SVG from pypdfium2 page renders. The prose
  retains the material-lifetime table, the `X`, `60 log(X/X_Fz)`, `Xy` and acoustic-efficiency
  equations, the 1000-psi worked example, two references and two reading items. Pre-build scans
  caught a missing quote in the VI glossary, the stray CJK fragment «有水» and two caption typos;
  all fixed. Figure-label QA found 0 off-canvas and 0 overlaps; page QA found 0 CJK, 0 content
  bare ampersands, 0 Spanish, 5/5 localized captions per page, `check_links.py` broken 0, sitemap
  1,088 URLs / 1,073 with siblings, 8 entries for Ch.15. Published in `a387b13a`; live EN/VI 200,
  TOC row and 15/32 badge verified immediately after push.
- Baumann Ch.14 (4 PDF pages / printed pp. 99–102, no figures) was written from scratch as one
  module `cvp_ch14.py`: solid-particle and wet-steam erosion, guide and bearing materials, a
  Rockwell-hardness footnote, three references and source notes. All printed material grades and
  numeric values retained (40–46 RC plug / 56–62 RC seat, 58 RC 440C, 38 RC 17-4 pH at 1075°F,
  1350 ft/s sonic steam, 350/450/800/1250°F bearing limits, Cv 0.001–100). Source notes record
  the OCR hyphenations, «chrome-molly», «ALO2» and the twice-printed sand question. Pre-build
  scan caught a missing quote in the VI glossary and a stray CJK fragment in the VI prose; both
  fixed. QA: 0 CJK, 0 content bare ampersands, 0 Spanish, no Vietnamese outside the intentional
  bilingual headings on the EN page, `check_links.py` broken 0, sitemap 1,086 URLs / 1,071 with
  siblings, 8 entries for Ch.14. Published in `251d3805`; live EN/VI 200 after Pages propagation.
- Baumann Ch.13 (4 PDF pages / printed pp. 95–98, 2 vector figures) was written from scratch:
  `cvpfig13.py` redraws the closed-loop variability chart (log τ, curves A/B/C plus the ideal
  line, MANUAL and minimum-variability callouts) and the static step-response chart (I/P input,
  actuator travel and flow across 0.5–10% steps) from pypdfium2 renders of source PDF pp. 99–100;
  `cvp_ch13.py` carries the bilingual prose, installed-gain footnote, 2 references and 3 reading
  items. Two pre-build defects were caught: a `B` variable collision between chart bottom and
  curve B in the figure module, and a bare `&` in the «Pulp & Paper» reference title (escaped as
  `&amp;`). A first build reported "figures 1" because Figure 13-2 had not been inserted into
  either prose body; after adding both `fig(2, …)` calls the count was 2. Figure QA 0 off-canvas
  / 0 overlaps at actual font sizes; page QA 0 CJK, 0 content bare ampersands, 0 Spanish,
  2/2 localized captions, broken 0, sitemap 1,084 URLs / 1,069 with siblings, 8 entries for Ch.13.
  Published in `6721deb7`; live EN/VI 200 after Pages propagation.
- Baumann Ch.12 (3 PDF pages / printed pp. 91–93, no figures) was written from scratch as a single
  module `cvp_ch12.py`: two opening paragraphs, a five-item installation-considerations list (the
  long "Location" item carries two nested paragraphs), a twelve-item installation-failures list,
  a safety/service-life paragraph, three additional-reading items, source notes and an
  about-the-source block. Subheadings are editorial because the source uses only bullets. QA:
  0 CJK, 0 content bare ampersands, 0 Spanish, no Vietnamese outside the intentional bilingual
  headings on the EN page, 3 lists / 20 `<li>` per page, `check_links.py` broken 0, sitemap 1,082
  URLs / 1,067 with siblings, 8 entries for Ch.12; rendered-page visual check clean. Registered
  via the standard 3 edits and published in `e356728c`; live EN/VI 200 after a longer-than-usual
  Pages propagation.
- Baumann Ch.11 (10 PDF pages / printed pp. 81–90, 3 vector figures, Equation 11-1, three source
  footnotes, eight references, one additional reading item) was found at resume as three untracked
  drafts (`cvpfig11.py`, `cvp_ch11a.py`, `cvp_ch11b.py`); a missing integration module
  (`cvp_ch11.py`) was written with the standard bilingual glossary and section concatenation.
  QA found eight duplicate form labels drawn at identical coordinates in Figure 11-1 (generic
  column labels repeated over the explicit ones); these were replaced by one label per column,
  after which all three figures were label-clean at actual per-element font sizes and visually
  checked as rendered PNGs. 0 CJK, 0 content bare ampersands (only the two shell font-URL ones),
  0 Spanish, 3/3 localized captions per page, `check_links.py` broken 0, sitemap 1,080 URLs /
  1,065 with siblings, 8 entries for Ch.11. Published in `630b7742`; live EN/VI 200 after Pages
  propagation.
- Baumann Ch.10 (13 PDF pages, 4 vector figures, one timing table, four references, one additional
  reading item) was split across four parallel agents: a figure supplier working from
  `work/cvp10_p74/p75/p79/p83.png` and three section writers using a fixed `body_vi()` /
  `body_en()` block contract. Integrated in `cvp_ch10.py` with a bilingual glossary, then QA'd:
  all inline SVGs XML-valid, four unique `fig-N` ids per page, 0 CJK, 0 content bare ampersands
  (only the two pre-existing shell font-URL ampersands), no Vietnamese in EN tables, and
  `check_links.py` broken 0. Published in `a009ad42`; sitemap regenerated to 1,078 URLs /
  1,063 with language siblings, including 8 entries for Ch.10.
- Baumann Ch.9 (9 PDF pages, 4 vector figures, 4 numeric tables, 5 equations, 3 references) was
  split across two parallel agents with the standard figure/prose contract: figure supplier
  (`cvpfig9.py`) worked from four pypdfium2 page renders, prose (`cvp_ch09.py`) reconstructed the
  worked installed-characteristic example including all pump/pipe/Cv/signal tables. Published in
  `3ec4148a`; `check_links.py` broken 0, sitemap 1,076 URLs / 1,061 with siblings, 8 entries for
  Ch.9, all SVG labels inside their viewBoxes.
- Baumann Ch.8 (2 PDF pages, no figures/tables, one 75–80% footnote, one 4-item severity list)
  was written by one agent as `cvp_ch08.py`; editorial h2 sections were added because the source
  has no subheadings. Published in `7fec110f`; `check_links.py` broken 0, sitemap 1,074 URLs /
  1,059 with siblings, 8 entries for Ch.8.
- Baumann Ch.7 (4 PDF pages, no figures, Table 7-1 with 7 vendor entries, one valve-gain footnote)
  was written by one agent as a single module (`cvp_ch07.py`), following the short-chapter recipe.
  Published in `d3e54069`; `check_links.py` broken 0, sitemap 1,072 URLs / 1,057 with siblings,
  8 entries for Ch.7. The source note records the Chapter 14 vs Chapter 15 cavitation cross-reference
  discrepancy while retaining the original citation.
- Baumann Ch.6 (4 PDF pages, 2 vector figures, Table 6-1A/B with 4 rows each, one acoustic
  relation) was written by one agent as a matched pair (`cvpfig6.py` + `cvp_ch06.py`); source
  pages were rendered to `work/cvp6_p55.png` / `cvp6_p57.png` so the patent drawing and the
  sound-level chart could be redrawn from the printed originals. Published in `f5ceb53d`;
  `check_links.py` broken 0, sitemap 1,070 URLs / 1,055 with siblings, 8 entries for Ch.6.
- Baumann Ch.5 (23 PDF pages, 2 vector figures, 7 tables / 119 + 11 rows, 18 numbered equations,
  8 references) was split across three parallel section agents (`cvp_ch05a/b/c.py`) against a
  fixed block-parity contract, integrated in `cvp_ch05.py` with a bilingual glossary and a
  source-note box, and published in `68cf7511`. Named HTML entities in the agents' equation
  markup were converted to literal Unicode to meet the 0-bare-ampersand gate. The same push
  applied the user's terminology corrections site-wide: seat → đế van / bệ van / mặt tựa của van
  (including "vật liệu chỗ ngồi" → "vật liệu đế van"), cavitation → xâm thực, flashing → hóa hơi;
  six source strings split across Python line continuations needed a second regex pass. 22 build
  modules and all affected generated pages were rebuilt; `check_links.py` broken 0, sitemap
  1,068 URLs / 1,053 with language siblings, 8 sitemap entries for Ch.5.
- IIH Ch.8 (final chapter, 42 prose pages + 3 index pages, 8 vector figures, 111 refs, 108-entry
  book index in 20 letter bands) was split across two parallel agents with the same figure/prose
  contract as Ch.7; independent QA 0 layout problems, 0 CJK/bare ampersands, 8/8 captions, 4
  tables, broken 0, sitemap 1,066. Fixed one stray CJK full stop in a VI label. Published in
  `905dd942` with `TRANSLATED["illustrated handbook of industrial instrumentation"]` flipped from
  `("progress", 8, 7)` to `("full", 8, 8)`; **Book 8 is complete**.
- IIH Ch.7 (largest IIH chapter: 46 source pages, 19 vector figures, 13 data tables, 44 refs) was
  split across two parallel agents — figure supplier (`iihfig7.py`, 19 functions) and prose
  (`iih_ch07.py`, 1,828 lines) — with a fixed `F.fig_fNN()` contract. Independent QA: 0 layout
  problems, 0 CJK/bare ampersands, 13 tables on each page, 19/19 localized captions, broken 0;
  published in `675a28a7`.
- IIH Ch.6 modules (`iihfig6.py` 9 figures, `iih_ch06.py` 1,541 lines, 46 refs, 40 source pages)
  were written by one background agent, verified independently (0 layout problems, 0 CJK/bare
  ampersands), registered, built, QA'd and published in `dfb266f0`. Fixed one Vietnamese word
  ("với") that had leaked into a shared EN equation by making that fragment language-aware.
- IIH Ch.5 modules (`iihfig5.py` 10 figures, `iih_ch05.py` 1,377 lines, 57 refs, 36 source pages)
  were written by one background agent against the Ch.4 contract, verified independently
  (0 layout problems with actual per-element font sizes, 0 CJK/bare ampersands), registered,
  built, QA'd and published in `db6c38fb`; two inconsistent accented SVG labels were normalized.
- The in-progress IIH Ch.4 draft found in the working tree (22 figure functions, EN/VI prose,
  3 registration edits) was validated, corrected (10 figure-label position/overlap fixes in
  `iihfig4.py`), rebuilt, QA'd and published in `399e0cbb`; it is live.
- The previously paused Emerson Ch.3 working tree was committed in full (`8909e5fc`) and is live.
- The in-progress Ch.9 draft found at resume was validated, built, committed (`155b8c5c`) and is live.
- Ch.10 was written by two parallel agents (figure supplier + prose), integrated and QA'd in one run,
  committed in `558a8e49` and is live.
- Ch.11 and Ch.12 were each written by a single agent (both modules), QA'd and committed in
  `e70bd6a7` and `8d523ae8` respectively, and are live.
- Ch.13 (42 pp. data chapter, 0 figs) was written by six parallel section agents against a shared
  `cvh13_common` table helper, integrated, QA'd (100% of 5,650 source decimal values present),
  committed in `092d513d` and is live.
- Ch.14 (22 pp. data chapter, 0 figs) was written by four parallel section agents using the same
  recipe (via `cvh14_common`), integrated, QA'd (100% of 1,665 source decimal values present),
  committed in `67f84ff5` and is live.
- Ch.15 (31 pp. final data chapter, 0 figs) was written by six parallel section agents (five
  conversion sections plus Index/back matter) via `cvh15_common`, integrated, QA'd (100% of 1,737
  source decimal values present; 712 index rows / 23 letter bands), fixed for a Vietnamese-string
  syntax error and an EN index-header leak, committed in `89e84b27` and is live.
- Emerson `cvh6` is now **complete at 15/15**: 228 vector figures through Ch.12 plus 45 data tables /
  2,526 rows in Ch.13–15. No chapter/site changes are pending for this book.
- Before editing status docs again, check `git status --short` to see what is already committed.

## IPC Chapter 6 — Process Control (2026-11-25)

- Printed pp. 272–316 (PDF pp. 284–328), 45 source pages, EN/VI slug
  `ch06-process-control`, published in `b5a7b37e` and verified live after Pages propagation.
- Nine section modules (`ipc_ch06a…i.py`) and three figure suppliers (`ipcfig6_a/b/c.py`)
  against `work/ipc6_brief.md`. 26 vector figures, equations (6.1)–(6.4), 13 worked examples
  and a 14-question exercise; no printed tables or reference list. Numbered equations were
  transcribed from page images because the glyph-decoded text scrambles them.
- QA: 26/26 sequential XML-valid figures with localized captions, 51 equations, 13 examples,
  14 exercise items, 0 CJK / bare `&` / Spanish / Vietnamese-in-English, 0 label overlaps,
  broken links 0, sitemap 1,118 URLs (8 Ch.6 entries). Live EN/VI deep URLs 200, TOC row
  present, catalog badge "Translating · 6 of 8 chapters" / "Đang dịch · 6/8 chương".
- IPC `ipc` is now **6/8** 🟠; remaining IPC chapters are Ch.7–Ch.8. Next in the standing order:
  Baumann Ch.21 → PPIC Ch.7 → IPC Ch.7.

## Baumann Chapter 21 — The ABC Method for Estimating Hydrodynamic Sound Level (2026-11-25)

- Printed and PDF pp. 133–135 (3 pages), EN/VI slug
  `ch21-the-abc-method-for-estimating-hydrodynamic-sound-level`, published in `ed5931f4` and
  verified live after Pages propagation. For this chapter printed = PDF (unlike Ch.20).
- One writer produced `cvp_ch21.py` from `work/cvp21_brief.md`: zero figures, one 11-column
  Table 21-1, 28 unnumbered equations, the 6-inch butterfly valve worked example (97.1 dBA
  estimate vs 94 dBA test), two additional test points and the closing turbulent-vs-cavitation
  paragraph. Table values and formulas were checked against page images.
- QA: 1 table per language with all printed numbers, 28 equation blocks, no figures or numbered
  equations, 0 CJK / bare `&` / Spanish / Vietnamese-in-English, broken links 0, sitemap 1,120
  URLs (8 Ch.21 entries). Live EN/VI deep URLs 200, TOC rows present, catalog badge 21/32.
- Baumann `cvp` is now **21/32** 🟠; remaining Baumann chapters are Ch.22–Ch.32. Next in the
  standing order: PPIC Ch.7 → IPC Ch.7 → Baumann Ch.22.

## PPIC Chapter 7 — Spatial Aspects of Environmental Impact of Power Plants (2026-11-25)

- PDF pp. 141–167, printed pp. 125–151 (printed = PDF − 16), EN/VI slug
  `ch07-spatial-aspects-of-environmental-impact-of-power-plants`, published in `51251826` and
  verified live after Pages propagation.
- Seven section writers and one figure supplier against `work/ppic7_brief.md`. Two vector figures
  (SEA flowchart and two goal-impact bar panels), six transcribed tables, 59 verbatim references,
  no numbered equations. The bold *Bistrica* / *Djerdap III* chart titles were confirmed against
  the printed page image.
- QA: 2/2 sequential XML-valid figures with localized captions, 6 tables, 59 refs, 0 CJK /
  bare `&` / Spanish / Vietnamese-in-English prose, 0 label overlaps, broken links 0, sitemap
  1,122 URLs (8 Ch.7 entries). The four apparent VI-leak hits were French/Swedish diacritics in
  bibliography entries; the QA gate now excludes the verbatim reference list from that check.
- PPIC `ppic` is now **7/11** 🟠; remaining PPIC chapters are Ch.8–Ch.11. Next in the standing
  order: IPC Ch.7 → Baumann Ch.22 → PPIC Ch.8.

## IPC Chapter 7 — Display Devices and Recorders (2026-11-25)

- PDF pp. 329–352, printed pp. 317–340 (printed = PDF − 12), EN/VI slug
  `ch07-display-devices-and-recorders`, published in `dfb96cc7` and verified live after Pages
  propagation.
- Five section writers and three figure suppliers against `work/ipc7_brief.md`: 32 vector figures
  (potentiometric and chart recorders, magnetic/digital tape, fanfold, X-Y plotter, programmable
  and paperless recorders, LED/LCD cells, seven-segment/dot-matrix/bar-graph displays, Nixie, LVD
  and EPI cells), no tables or numbered equations, and the 11-question exercise. The a/b prose
  boundary joins the printed fanfold sentence mid-clause as in the source; section 7.3 headings
  are split cleanly between writers c and d.
- QA: 32/32 sequential XML-valid SVGs with localized captions, 11 exercise items per language,
  0 CJK / bare `&` / Spanish / Vietnamese-in-English prose, 0 label overlaps, `check_links.py`
  broken 0, sitemap 1,124 URLs (8 Ch.7 entries). Live EN/VI deep URLs 200 (221/231 kB), TOC row
  present, catalog badge "Translating · 7 of 8 chapters" / "Đang dịch · 7/8 chương".
- IPC `ipc` is now **7/8** 🟠; remaining IPC chapter is Ch.8 only.

## Baumann Chapter 22 — Graphical Estimation of Noise Produced by Turbulence and Cavitation of Liquids (2026-11-25)

- PDF pp. 136–142 = printed pp. 137–143 (printed = PDF + 1), EN/VI slug
  `ch22-graphical-estimation-of-noise-produced-by-turbulence-and-cavitation-of-liquids`,
  published in `6ffef536` and verified live after Pages propagation. Printed p.144 is absent
  from this e-book; Ch.23 starts on printed p.145.
- One figure supplier and three prose writers against `work/cvp22_brief.md`. Five graph figures
  (Graph A pipe-diameter/Cv curves, Graph B inlet pressure, Graph C turbulence/cavitation
  families, rotary-plug test data, multistep-trim test data), Table 22-1 with 18 data rows and
  12 columns, Equation 22-1 and many unnumbered formulas, four worked examples, and the
  schedule-40/80/160 modifiers. The OCR layer garbles every equation and many table cells;
  all were transcribed from page renders. Printed arithmetic quirks kept in EN (`log(156)`,
  `10.31`, `371`, `18,6`, `028`), corrected meanings in VI.
- QA: 5/5 sequential XML-valid SVGs with localized captions, one table with 19 `tr` elements
  (header + 18 rows), 16 equation blocks in EN / 15 in VI, 0 CJK / bare `&` / Spanish /
  Vietnamese-in-English prose, 0 label overlaps, `check_links.py` broken 0, sitemap 1,126 URLs.
  Live EN/VI deep URLs 200 (101/104 kB), TOC row present, catalog badge 22/32.
- Baumann `cvp` is now **22/32** 🟠; remaining Baumann chapters are Ch.23–32.

## PPIC Chapter 8 — Optimization and Damping Performance of a Coal-Fired Power Plant Building (2026-11-25)

- PDF pp. 169–214, printed pp. 153–198 (printed = PDF − 16), EN/VI slug
  `ch08-optimization-and-damping-performance-coal-fired-power-plant`, published in `4338ee22`
  and verified live after Pages propagation.
- Seven prose writers and three figure suppliers against `work/ppic8_brief.md`. Full translation
  of the optimization method for multiple coal bucket dampers (CBDs), the 1:30 shaking-table
  model, 53 seismic excitations, FEA validation and conclusions, with **21 vector figures**,
  **3 tables**, **22 equation blocks** and all **38 references**. Table values, equation
  coefficients and chart series were read from the rendered pages; printed equation numbers
  (1)–(13), (14)–(23) and all figure numbers are preserved.
- QA: 21/21 sequential XML-valid SVGs with localized captions, 3 tables, 22 equation blocks,
  38 references, 0 CJK / bare `&` / Spanish (with "El Centro" allowlisted) / Vietnamese-in-English
  prose, 0 label overlaps, `check_links.py` broken 0, sitemap 1,128 URLs. Live EN/VI deep URLs
  200 (598/608 kB), TOC row present, catalog badge 8/11.
- PPIC `ppic` is now **8/11** 🟠; remaining PPIC chapters are Ch.9–11. Next in the standing order:
  IPC Ch.8 → Baumann Ch.23 → PPIC Ch.9.

## IPC Chapter 8 — Microprocessor Based Instrumentation System (2026-11-26)

- PDF pp. 353–396, printed pp. 341–384 (printed = PDF − 12), EN/VI slug
  `ch08-microprocessor-based-instrumentation-system`, published in `f6b4426f` and verified live
  after Pages propagation.
- Six prose writers and four figure suppliers against `work/ipc8_brief.md`. Full translation of
  the stored-program/microprocessor concept, interfacing (PIA, isolation, masking, ADC/DAC),
  system bus and interrupts, Modbus/ABDH/ARCNET/IEEE 1118/PROFIBUS/FIP, PLC components and ladder
  programming, DCS architecture and the 30-question exercise, with **34 vector figures**, no
  printed tables or numbered equations. Figure 34 is a basic-controller slot; the brief's label
  was imprecise and the printed p.390 render was followed.
- QA: 34/34 sequential XML-valid SVGs, 30 exercise items per language, 0 CJK / bare `&` /
  Spanish / Vietnamese-in-English prose, 0 label offsets or overlaps, `check_links.py` broken
  0, sitemap 1,130 URLs. Live EN/VI deep URLs 200 (289/283 kB), TOC 8/8, catalog badge `full`.
- IPC `ipc` is now **8/8** 🟢 — **Book 10 complete**; no further IPC chapters queued.

## Baumann Chapter 23 — Flashing (2026-11-26)

- PDF pp. 143–144 = printed pp. 145–146 (printed = PDF + 2), EN/VI slug `ch23-flashing`,
  published in `5787c03a` and verified live after Pages propagation.
- One prose module and one figure module. The printed photograph of a flashing water jet was
  redrawn as a labelled vector schematic (valve body/seat, two-phase jet, entrained vapor,
  open-air redissolution). The OCR-garbled sizing relation
  `Cv = Q / [(P1 − Pv × Ff)^0.5 / FL]` and `Ff = 0.96 − 0.28 (Pv/Pc)^0.5 Pv` were transcribed
  from the rendered page. The printed worked example states `Cv = 117` although direct
  substitution gives ≈41.6; the English text retains the printed result and both languages
  flag the discrepancy.
- QA: 1 XML-valid SVG, unique `fig-1`, 0 CJK / bare `&` / Spanish, `check_links.py` broken 0,
  sitemap 1,132 URLs. Live EN/VI deep URLs 200, TOC row present, catalog badge 23/32.
- Baumann `cvp` is now **23/32** 🟠; remaining Baumann chapters are Ch.24–32.

## PPIC Chapter 9 — Predictive Maintenance Based on Control Charts (2026-11-26)

- PDF pp. 215–244, printed pp. 199–228 (printed = PDF − 16), EN/VI slug
  `ch09-predictive-maintenance-based-on-control-charts`, published in `60c5df89`.
- Five prose writers and three figure suppliers against `work/ppic9_brief.md`. Full translation
  of the TEKO coal-mill grinding-table condition-monitoring study: acoustic signals, spectrogram
  features, Hotelling T² charts, hidden Markov model, results and all 40 references, with **11
  vector figures**, **2 tables** and printed equations **(1)–(12)**. Table 1 (7 rows), Table 2
  (5 rows × 4 significance levels) and the UCL values were transcribed from rendered pages;
  the coordinator restored equation numbers that the writer had left unnumbered.
- QA: 11/11 sequential XML-valid SVGs with localized captions, 2 tables, 12 numbered equation
  blocks, 40 references, 0 CJK / bare `&` / Spanish / Vietnamese-in-English prose (Serbian
  `Đurović` allowlisted), 0 label offsets or overlaps, `check_links.py` broken 0, sitemap
  1,134 URLs. EN/VI pages and TOCs pushed at `60c5df89`; deep URLs verified **HTTP 200** after
  Pages propagation.
- PPIC `ppic` is now **9/11** 🟠; remaining PPIC chapters are Ch.10–11. Next in the standing
  order: Baumann Ch.24 → PPIC Ch.10.

## Baumann Chapter 24 — Avoiding Leaky Valve Stem Packing (2026-11-26)

- PDF pp. 145–150, printed pp. 147–152 (printed = PDF + 2), EN/VI slug
  `ch24-avoiding-leaky-valve-stem-packing`, published in `38e1806b`.
- One prose module (`cvp_ch24.py`) and one figure module (`cvpfig24.py`). Full bilingual
  translation of the eight packing rules, leakage examples, bellows failure modes, two
  references and two additional-reading items. Figure 24-1 is a vector bellows-seal assembly
  with internal pressurization, labelled in both languages; the printed canvas was enlarged
  after visual QA corrected clipped callouts.
- QA: 1 XML-valid SVG, unique `fig-1`, localized caption, 0 CJK / bare `&` / Spanish /
  Vietnamese-in-English prose, `check_links.py` broken 0, sitemap 1,136 URLs. Live EN/VI deep
  URLs HTTP 200, TOC row present, catalog badge 24/32.
- Baumann `cvp` is now **24/32** 🟠; remaining Baumann chapters are Ch.25–32. Next in the
  standing order: PPIC Ch.10 "Models for the Reliability Analysis of Digital Instrumentation
  and Control Systems for Nuclear Power Plants" (PDF pp. 245–269).

## PPIC Chapter 10 — Models for the Reliability Analysis of Digital I&C Systems (2026-11-26)

- PDF pp. 245–269, printed pp. 229–253 (printed = PDF − 16; PDF p.270 blank), EN/VI slug
  `ch10-models-for-the-reliability-analysis-of-digital-instrumentation-and-control-systems`,
  published in `5a71fc4f`.
- Five prose writers and three figure suppliers against `work/ppic10_brief.md`. Full bilingual
  translation of the DFM and Markov/CCMT comparison: pressurizer control logic and prime
  implicants, PSA/SAPHIRE incorporation, CPU and feedwater-valve FMEAs, finite-difference time
  step, CVSS cell partitioning, top-event probability and reliability results, conclusions and
  all 25 references. **5 vector figures**, **12 tables** and numbered equations **(1)–(8)**.
  All equations and table symbols were re-read from rendered pages. Two printed quirks were
  preserved and flagged: the duplicated “Sprays” row in Table 6 and the m→cm unit switch in
  Table 10.
- QA: 5/5 sequential XML-valid SVGs with localized captions, 12 tables, 8 numbered equation
  blocks, 25 references, 0 CJK / bare `&` / Spanish / Vietnamese-in-English prose, 0 label
  offsets or overlaps, `check_links.py` broken 0, sitemap 1,138 URLs. EN/VI deep URLs HTTP 200
  after Pages propagation, both TOCs list Ch.10, sitemap has 8 Ch.10 entries, catalog badge
  10/11.
- PPIC `ppic` was **10/11** 🟠 at this point; next was PPIC Ch.11 → Baumann Ch.25–32.

## PPIC Chapter 11 — Saturated Adaptive Output-Feedback Power-Level Control (2026-11-26)

- PDF pp. 271–299, printed pp. 255–283 (printed = PDF − 16; PDF p.300 blank), EN/VI slug
  `ch11-saturated-adaptive-output-feedback-power-level-control`, published in `35c0eceb`.
  Author Zhe Dong (Tsinghua University / Key Laboratory of Advanced Reactor Engineering and
  Safety). **PPIC is now complete at 11/11** 🟢.
- Five prose writers, four equation writers and three figure suppliers worked against
  `work/ppic11_brief.md`. Full bilingual translation of the MHTGR/NSSM model, point kinetics,
  ISS problem formulation, Theorem 1 and its saturated adaptive output-feedback controller,
  the two-step Lyapunov proof with shifted-ectropy functions, both six-panel simulation cases
  (power up 50→100% RFP, power down 100→50% RFP at 10% RFP/min), discussion, conclusions,
  acknowledgments and all 24 references. **5 vector figures**, **no tables**, **62 numbered
  equations (1)–(62)**.
- The PDF text layer omits every displayed equation and the simulation figures span several
  pages; all equations and figure trends were re-read from rendered pages. Printed quirks kept
  verbatim: duplicated `x₁` denominators in several fractions, `ch`/`th` hyperbolic notation,
  θ̃ tildes in the Lyapunov functions, the two-page equation (58) chain, and mangled reference
  entries. The chapter explicitly warns that the controller is for normal power operation,
  **not reactor startup**.
- QA: 5/5 sequential XML-valid SVGs with localized captions, 62 equation numbers (1–62) exactly
  once per language, 24 references, 0 tables, 0 CJK / bare `&` / Spanish / Vietnamese-in-English
  prose, 0 off-canvas labels or label overlaps, `check_links.py` broken 0, sitemap 1,140 URLs.
  EN/VI deep URLs initially 404 from Pages negative caching, then HTTP 200; both TOCs list
  Ch.11, 8 Ch.11 sitemap entries, catalog badge **“Fully translated · 11 of 11 chapters”** /
  **“Đã dịch đầy đủ · 11/11 chương”**.
- Next in the standing order was Baumann `cvp` Ch.25–32. Books 11/12 located but unregistered.

## Baumann Chapter 25 — Seat Leakage and Seat Materials (2026-11-26)

- Printed pp. 153–155 (PDF pp. 151–153; printed = PDF + 2), EN/VI slug
  `ch25-seat-leakage-and-seat-materials`, published in `0d6c5f5b`. A compact **three-page data
  chapter**: **two tables**, no figures, no equations, no references.
- Full bilingual translation of the ANSI/FCI seat-leakage discussion: soft versus metal seating,
  rangeability versus leakage rate, Buna N / Teflon / Type 316 / Type 440 C / Stellit seat
  materials and their temperature limits, the Class V gas-test derivation (4.7 × 4 = 18.8
  cc/min for a 4-inch seat), and the “How Does a Valve Close?” section on push-down versus
  sliding seals and positioner calibration at 4/3 psia (fail close) and 14/15 psi (fail open).
- Table 25-1 transcribes all six ANSI/FCI leakage classes with original footnotes (*, **, (b),
  (c)) and the IEC 60534-4-4 (2008) revision note. Table 25-2 transcribes all twelve Class VI
  leakage-rate rows (1–16 inch seats). Tables appear adjacent in the printed source; Table 25-1
  was placed first because it is cited first.
- QA script `work/qa_cvp25.py` (both EN and VI PASS): 2 tables with 7/13 rows, all 21 checked
  source values present in each language (decimal comma localized in VI), 0 figures, 0 CJK /
  bare `&` / Spanish / Vietnamese-in-English prose, `check_links.py` broken 0, sitemap 1,142
  URLs. TOC lists Ch.25, catalog badge 25/32.
- Baumann `cvp` was **25/32** 🟠 at this point; next was Baumann Ch.26.

## Baumann Chapter 26 — Valves for Sanitary or Aseptic Service (2026-11-26)

- Printed pp. 157–163 (PDF pp. 154–160; printed = PDF + 3), EN/VI slug
  `ch26-valves-for-sanitary-or-aseptic-service`, published in `db21261a`. Seven printed pages,
  **4 vector figures**, **1 table** and **3 references**, no equations.
- Full bilingual translation of sanitary versus aseptic (germ-free) valves, CIP/SIP cleaning,
  orbital welding, modulating control in bioprocessing (0.001–500 L/min high-purity water),
  3-A Council food-industry design, the four valve figures (self-draining angle valve with
  metal plug; modern flow-to-open sanitary/aseptic valve with tapered grooves; diaphragm valve;
  improved modulating diaphragm valve with toggle mechanism, secondary seal and telltale),
  the EPDM/PTFE diaphragm, the ~45° retracted slope and FL ≥ 0.85 low-cavitation flow path,
  and the <2% deadband permitting operation without a separate positioner.
- Figure captions were redrawn from page renders; the printed “septic service” wording in the
  Figure 26-4 caption and the “0.4 t to 0.5” typo in Table 26-1 are preserved and flagged.
- QA script `work/qa_cvp26.py` (both EN and VI PASS): 4 sequential XML-valid SVGs with localized
  captions, 1 surface-finish table with correct values, 3 references, 0 CJK / bare `&` /
  Spanish / Vietnamese-in-English prose, `check_links.py` broken 0, sitemap 1,144 URLs. TOC lists
  Ch.26, catalog badge 26/32.
- Baumann `cvp` was **26/32** 🟠 at this point; next was Baumann Ch.27.

## Baumann Chapter 27 — Sixteen Commandments: What You Shall Not Do! (2026-11-26)

- Printed pp. 165–166 (PDF pp. 161–162; **printed = PDF + 4 here**), EN/VI slug
  `ch27-sixteen-commandments-what-you-shall-not-do`, published in `2db5f9a9`. Two printed pages,
  sixteen numbered rules, no figures, tables, equations or references.
- Full bilingual translation of all sixteen “You shall not” commandments: steam valves on
  down-headers, steam traps, condensate return placement, cage-trim supports, I/P transducer
  and actuator-spring ranges, wafer valves in fire-hazard areas, packing tightness at startup,
  hydrostatic testing of bellows-sealed valves, single-seated globe flow direction, carbon
  steel in condensate service, pipe/valve diameter ratio, unstable controllers and leaky
  packing, low-noise-trim outlet velocity, unsupported heavy actuators, cryogenic bonnet
  insulation, and plugged pneumatic vents.
- QA script `work/qa_cvp27.py` (both EN and VI PASS): 16 list items per language, original
  numbers and units (3 ft, 3–15 psi, 250 ft/s) present, no figures or tables, 0 CJK / bare `&` /
  Spanish / Vietnamese-in-English prose, `check_links.py` broken 0, sitemap 1,146 URLs. TOC lists
  Ch.27, catalog badge 27/32.
- Baumann `cvp` was **27/32** 🟠 at this point; next was Baumann Ch.28.

## Baumann Chapter 28 — Electric versus Pneumatic Actuators (2026-11-26)

- Printed pp. 167–169 (PDF pp. 163–165; **printed = PDF + 4 here**), EN/VI slug
  `ch28-electric-versus-pneumatic-actuators`, published in `5dfda7d5`. Three printed pages,
  six application bullets, four electric actuator types, two references; no figures, tables
  or equations.
- Full bilingual translation of the 1965 forecast that 85% of valves would be electric by
  1975 versus the <5% reality; the six electric-actuator niches (zero-deadband positioning
  with 0.02% resolution, remote sites without instrument air, severe stem dynamic forces,
  high stem force at low frequency, packing friction/breakaway torque, “as is” failure
  position); the four types (AC gear drive at 1000 rpm reduced to 10 rpm, 25% duty cycle,
  up to 5000 ft × lb; DC stepping motors at 1 in 5000 steps; electric-hydraulic units with
  100% duty cycle and return-spring fail-safe; low-power modulating solenoids with
  pressure-balanced trim for HVAC); HART / Foundation Fieldbus / PROFIBUS control; and the
  pneumatic case — lower cost and mass, inherent fail-safe, ±0.01 psi at 2 Hz absorbed like
  a capacitor, versus gear-tooth fatigue after roughly a million ripple cycles.
- QA script `work/qa_cvp28.py` (both EN and VI PASS): 6/4 bullets, 3 subsections, 2 refs,
  key numbers present (85%, 5%, 0.02%, 1000 rpm, 10 rpm, 25%, 5000 ft × lb, 1 in 5000
  steps / 1 trên 5000 bước, ±0.01 psi, 2 Hz, 100%), no figures or tables, 0 CJK / bare `&` /
  Spanish / Vietnamese-in-English prose, `check_links.py` broken 0, sitemap 1,148 URLs.
  TOC lists Ch.28, catalog badge 28/32.
- Baumann `cvp` was **28/32** 🟠 at this point; next was Baumann Ch.29.

## Baumann Chapter 29 — Saving Energy (2026-11-26)

- Printed pp. 171–173 (PDF pp. 166–168; **printed = PDF + 5 here**), EN/VI slug
  `ch29-saving-energy`, published in `add4b759`. Three printed pages, five displayed
  equations (the main power formula, the worked 120 gpm example, and three Singleton
  relations), 2 references; no figures or tables.
- Full bilingual translation of the 5% / 5–10 psi pressure-drop rule versus the old 50%
  dynamic-head rule, the pump-power relation `P = 4.2 × 10⁻⁴ × ΔP × q`, the 120 gpm oil
  example (50 psi → 2.5 kW; 1½ in valve, Cᵥ 15.1), the 5 psi alternative (0.25 kW;
  2.25 kW per hour saved, 20,000 kW per year; 2 in valve, Cᵥ 48; $2,000 per year saved;
  2 in line removes reducers), reduced trim vibration and cavitation, Engel’s German
  pump/valve statistics (120,000 pumps, 200,000 valves, 180 MW, 1.5 million MWh per year;
  4–5 million MWh per year in the US), and the choked/nonchoked liquid and choked-gas
  energy equations with psia, Cᵥ, Fʟ and Gf definitions. No endorsement of
  speed-controlled pumps.
- The PDF text layer garbled every equation; all five were transcribed from high-resolution
  pypdfium2 renders of printed pp. 171–173. VI decimal points were localized to commas;
  the source’s “kW per hour” wording was retained verbatim.
- QA script `work/qa_cvp29.py` (both EN and VI PASS): 5 equations, 2/4 definition lists,
  2 h3 sections, 2 refs, all key numbers/units present, no figures or tables, 0 CJK /
  bare `&` / Spanish / Vietnamese-in-English prose, `check_links.py` broken 0, sitemap
  1,150 URLs. TOC lists Ch.29, catalog badge 29/32.
- Baumann `cvp` was **29/32** 🟠 at this point; next was Baumann Ch.30.

## Baumann Chapter 30 — The Bus System to the Rescue, or What the Future May Bring (2026-11-26)
- Published in `decac128` (status docs in the follow-up commit). Source `work/cvp_raw.txt`
  pages 169–175 = printed pp. 175–181 (**printed = PDF + 6** in this chapter), rendered as
  `work/cvp30_pages/p169.png`…`p175.png` from the book PDF at
  `D:/Ebooks/Process Control and Automation/Control-valve-primer-a-users-guide-fifth-edition.pdf`.
- Full bilingual translation of the solid-state valve (bimetallic-silicon diaphragm, suspended
  mass, 0–150 cc/min at 1–50 psig), fieldbus positioners and the intrinsically-safe current
  limit / multiplexing problem, distributed control and smart valves with a vortex flow meter,
  the air-loaded regulator alternative, and wireless Ethernet (ISA-100, Wireless HART,
  20-mile range). All printed numbers retained: 4–20 mA, 10 data channels, 500 loops, 10%
  pressure drop, 1/2-inch bulb with 60–180 s lag.
- Four figures redrawn as labelled vectors in `cvpfig30_a.py` (solid-state valve cross-section,
  fieldbus schematic) and `cvpfig30_b.py` (distributed-control patent drawing with its block
  diagram, air-loaded regulator with its loop diagram). One endnote and one reference; no
  tables or equations.
- Brief `work/cvp30_brief.md`; QA script `work/qa_cvp30.py`: both EN and VI PASS — figs
  `[1,2,3,4]`, 4 XML-valid SVGs, 4/4 correctly-prefixed captions, 2 h3 sections, 1 ref,
  2 footnotes, all key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose,
  `check_links.py` broken 0, sitemap 1,152 URLs. Live EN/VI deep URLs **200** after Pages
  negative caching cleared; both TOCs list Ch.30, catalog badge 30/32.
- Baumann `cvp` was **30/32** 🟠 at this point; next was Ch.31.

## Baumann Chapter 31 — Thinking “Green” and Saving Metal (2026-11-26)
- Published in `a3fdd131` (status docs in the follow-up commit). Source `work/cvp_raw.txt`
  PDF pp. 176–177 = printed pp. 183–184 (printed = PDF + 7), rendered to
  `work/cvp31_pages/p176.png`–`p177.png`. Two printed pages, one figure, one long endnote,
  three additional-reading items, no tables or equations.
- Content: lower pressure drops per Ch.29 and valve selection per Ch.6, the cage-valve
  bonnet flange weight cut in half by proper cage retention, rotary (not on-off) valves at
  less than half the weight of globes with about 20% more Cv, lower pumping energy and
  freight, and better margins for maker and user. Electroheat Induction endnote retained
  with its full URL and 550–575 kWh/ton figure.
- Figure 31-1 redrawn as a labelled vector cross-section (`cvpfig31.py`, `fig_f311()`) with
  flanges, bonnet, cage, double-stage plug/stem, seals A–E and bilingual callouts.
- Brief `work/cvp31_brief.md`; QA script `work/qa_cvp31.py`: both EN and VI PASS — one
  XML-valid SVG, correct caption, 1 h3, 3-item reading list, all key numbers present,
  0 CJK / bare `&` / Spanish / VI-in-EN prose, `check_links.py` broken 0, sitemap 1,154
  URLs. Live EN/VI deep URLs **200** after Pages negative caching cleared; both TOCs list
  Ch.31, catalog badge 31/32.
- Baumann `cvp` was **31/32** 🟠 at this point; next was Ch.32.

## Baumann Chapter 32 — Pipe Vibration Due to Sound (2026-11-26) — CAMPAIGN COMPLETE
- Published in `ee024fab` (status docs in the follow-up commit). Source `work/cvp_raw.txt`
  PDF pp. 178–182 = printed pp. 185–189 (printed = PDF + 7), rendered to
  `work/cvp32_pages/p178.png`–`p182.png`. Five printed pages, two figures, six displayed
  equations, one worked field case, one Summary example, one additional-reading item.
- All six equations were garbled in the PDF text layer and were transcribed from the page
  images: Lwi = 10 log(Wa/10⁻¹²), Lwi = 120 + 10 log(M ci²/2) + η, the −40 dB sonic
  acoustic-efficiency factor, the jet-diameter/peak-frequency relation and the
  386 m/s ÷ 0.097 m = 3980 Hz worked proof. Retained the Exxon 160 dB / 148 dB / 60 G / 100 G
  findings, the 4 million SCFH natural-gas case (111 dBA → 78 dBA after a low-noise valve),
  and the 20,000 lb/h steam example (98 dB, 136 dB, 2200 Hz, 10 G).
- Figures redrawn as vectors in `cvpfig32.py`: a log-log acceleration/frequency graph with
  Lwi = 160/120/80 dB lines computed from a ∝ f·10^(Lwi/20) and the 4000 Hz → 140 m/s²
  (14 G) dotted guide, and an angle-valve jet schematic with Mach 0.1/1/1/0.1 zones.
- Brief `work/cvp32_brief.md`; QA script `work/qa_cvp32.py`: both EN and VI PASS — figs
  `[1,2]`, 2 XML-valid SVGs, 2/2 correct captions, 6 equations, 1-item reading list, all
  key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose, `check_links.py` broken 0,
  sitemap 1,156 URLs. Catalog badge flipped to `full` at 32/32.
- At this point all 14 registered reader books and every queued chapter were translated and
  live; Books 11/12 remained unregistered pending user confirmation.

## ExProtection Global-America-Basics — new reader book from work/70 (2026-11-26)
- At the user's request the R. STAHL 14-page primer at `/books/work/70/` was translated and
  published as a new reader book (`023705e9`). Source PDF
  `D:/Ebooks/Process Control and Automation/ExProtection_Global-America-Basics.pdf`, text
  `work/exprotection_raw.txt`, page renders `work/exprotection_pages/p01.png`–`p14.png`,
  brief `work/expb_brief.md`. Printed labels A–A13 map to PDF pages 1–14.
- Split into six bilingual units: hazardous locations/two systems; classes, groups and
  temperature classes; protection methods and enclosure types; environmental/ingress
  protection; North American certification; ATEX, CE and IECEx. All 13 printed tables were
  transcribed as HTML and six diagrams were redrawn as labelled vectors (two risk charts,
  fire triangle, IP chart, NEC 505 and ATEX/CENELEC marking diagrams).
- Registered `expb` in `reader_book.py`, added `expb_common.py`/`reader_expb.py`, badge
  `full` 6/6 and a `BOOK_SLUG` entry so both the catalog card and work/70 link to the reader.
- QA script `work/qa_expb.py`: all 12 EN/VI pages PASS — figure/table counts as expected,
  all SVGs XML-valid, 0 CJK / bare `&` / Spanish / VI-in-EN prose. Fixed two bare ampersands
  in the NEMA 7/8 and 9/10 group caption and neutralised the French proper name
  “Conformité Européenne” in the leak guard. `check_links.py` broken 0, sitemap 1,170 URLs.
- **All 15 registered reader books are now complete and live.** Books 11/12 from the older
  candidate list remain unregistered pending explicit confirmation.

## McMillan reader — new ongoing book (2026-11-26)
- A 22-chapter reader from Alan McMillan, *Electrical Installations in Hazardous Areas*
  (Butterworth-Heinemann, 1998; 678 PDF pages; printed = PDF − 21) has been registered and
  is being translated one chapter at a time. Chapter 1 “Introduction” (`13dfadf3`, 21 pages,
  7 vector figures, 2 tables) and Chapter 2 “Area classification” (`227cf5e3`, 21 pages,
  6 vector figures, 1 table) preceded Chapter 3 “Area classification practice for gases,
  vapours and mists in freely ventilated situations” (`0bb7546`, merged as `7bcc937a`),
  Chapter 4 “Calculation of release rates and the extents of hazardous areas” (`99e874c5`),
  Chapter 5 “Area classification practice for gases, vapours and mists in areas which are not
  freely ventilated” (`9a5fc6fd`) and Chapter 6 “Area classification practice for dusts”
  (`32bc3380`).
- Chapter 3 covers printed pp. 43–86 (PDF pp. 64–107, `PAGES_SRC = 44`): all eleven sections
  3.1–3.4.11, 16 vector redraws (printed Figs 3.1–3.5 and 3.9–3.19), four transcribed tables
  (3.1–3.4) and six references. Eight PDF pages 80–87 (printed 59–66) are literal
  “MISSING PAGE” placeholders in the supplied PDF; the tail of 3.3.3, all of 3.3.4, most of
  3.3.5, Figs 3.6–3.8 and Tables 3.5–3.10 are unavailable and are flagged in both languages.
- Brief `work/mcmillan_ch03_brief.md`; QA script `work/qa_mcmillan_ch03.py`: both EN and VI
  pages PASS — figs 1–16, 16 XML-valid SVGs, 4 tables (13/11/8/8 rows), 6 refs, 1 h2 / 4 h3 /
  21 h4, all key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose. The catalog badge
  is 🟠 3/22; `check_links.py` broken 0, merged sitemap 1,212 URLs after reconciling four
  upstream focus-section commits.
- Chapter 4 covers printed pp. 87–124 (PDF pp. 108–145, `PAGES_SRC = 38`): all six sections
  4.1–4.6, six worked examples, 34 numbered equations (4.22 is absent in print), 68 equation
  blocks, three vector figures (dispersion-changeover chart, release geometry, Reynolds chart)
  and two transcribed tables (196 material rows in Table 4.1 plus 13 vapour-pressure rows in
  Table 4.2). Unlike Chapter 3, the source span has no MISSING PAGE placeholders.
- Brief `work/mcmillan_ch04_brief.md`; QA scripts `work/qa_mcmillan_ch04.py` and
  `work/qa_mcmillan_ch04_figs.py`: both EN and VI pages PASS — figs 1–3, 3 XML-valid SVGs,
  3/3 localized captions, 2 tables (197/14 rows including headers), 7 refs, 68 equation blocks,
  1 h2 / 6 h3 / 7 h4, all key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose,
  0 clipped or overlapping SVG labels. Named HTML entities in the draft prose were normalized
  to literal Unicode to satisfy the bare-ampersand gate. Pushed `99e874c5`; live EN/VI deep
  URLs initially 404, then HTTP 200 after Pages propagation; live pages, TOC row, 4/22 badge
  and 8 sitemap entries verified. `check_links.py` broken 0, sitemap 1,246 URLs.
- Chapter 5 covers printed pp. 125–148 (PDF pp. 146–169, `PAGES_SRC = 24`): all sections
  5.1–5.7, 15 vector figures (wall geometries, roof geometries, ventilation schematics and the
  paint-spray booth), one worked example reusing Eqs. 4.7/4.31/4.32, 8 unnumbered equation
  blocks and four references. No table and no new numbered equation is printed; unlike Chapter 3
  the source span has no MISSING PAGE placeholders.
- Brief `work/mcmillan_ch05_brief.md`; QA scripts `work/qa_mcmillan_ch05.py` and
  `work/qa_mcmillan_ch05_figs.py`: both EN and VI pages PASS — figs 1–15, 15 XML-valid SVGs,
  15/15 localized captions, 0 tables, 4 refs, 8 equation blocks, 1 h2 / 8 h3 / 17 h4, all key
  values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 clipped or overlapping SVG
  labels. Preserved printed quirks: duplicate 5.3.2 heading, the “Table 4.2” ventilation
  cross-reference, Fig. 5.8’s undefined Y/y legend symbols, Fig. 5.14’s missing word, the
  “eveness” typo in Fig. 5.15 and the worked-example typography/grouping problems. Pushed
  `9a5fc6fd`; live EN/VI deep URLs initially 404, then HTTP 200 after Pages propagation; live
  pages, TOC row, 5/22 badge and 8 sitemap entries verified. `check_links.py` broken 0,
  sitemap 1,248 URLs.
- Chapter 6 covers printed pp. 149–163 (PDF pp. 170–184, `PAGES_SRC = 15`): chapter opener,
  §§6.1–6.3.3, three vector figures (cyclone/bag filter, indoor hopper, outdoor hopper) and three
  transcribed tables (Table 6.1 Zone relationship, 39-row/2-page Table 6.2 dust properties, Table
  6.3 grade/Zone relationship with layer effects), plus four references. No numbered equation or
  worked example is printed. Unlike Chapter 3 the source span has no MISSING PAGE placeholders;
  the two landscape Table 6.2 pages were transcribed from high-zoom renders, not the garbled text
  layer.
- Brief `work/mcmillan_ch06_brief.md`; QA scripts `work/qa_mcmillan_ch06.py` and
  `work/qa_mcmillan_ch06_figs.py`: both EN and VI pages PASS — figs 1–3, 3 XML-valid SVGs, 3/3
  localized captions, 3 tables with body rows `[3, 43, 3]`, 4 refs, 0 equation blocks,
  1 h2 / 3 h3 / 10 h4, all key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose,
  0 clipped or overlapping SVG labels. Printed quirks preserved with notes include the doubled
  "been", "and, is in definition, synonymous", plural "Factories Acts", IEC standard-number
  variants, Fig. 6.2's "Zone 2" note, mixed x/y/z and X/y dimension case, hyphenated "50-100"
  and "1-1.5", lowercase "once again", and Table 6.2's `mj` / g/l / blank / non-numeric /
  near-duplicate rows. Pushed `32bc3380`; live EN/VI deep URLs initially 404, then HTTP 200
  after Pages propagation; live pages, TOC row, 6/22 badge and 8 sitemap entries verified.
  `check_links.py` broken 0, sitemap 1,250 URLs.
- Chapter 7 covers printed pp. 164–177 (PDF pp. 185–198, `PAGES_SRC = 14`): chapter opener and
  golden rule, §§7.1–7.5.4 (history, protection concepts ‘o’/‘m’/‘p’/‘e’/‘d’/‘q’/‘i’/‘ia’/‘ib’/‘s’,
  Zone 2 type ‘n’, dust risks, apparatus construction Standards and the marketing situation),
  plus seven references. It is a pure prose chapter: 0 figures, 0 tables, 0 equations and 0 worked
  examples; the nine BS 5501 mappings and standard headings are bold text, not tables. No
  MISSING PAGE placeholders occur in the span.
- Brief `work/mcmillan_ch07_brief.md`; five prose modules `mcmillan_ch07a…e.py` merged by
  `mcmillan_ch07.py`; QA gate `work/qa_mcmillan_ch07.py`: both EN and VI pages PASS — 1 h2 /
  6 h3 / 11 h4, 7 refs, 0 figures/tables/equations, all key values present, 0 CJK / bare `&` /
  Spanish / VI-in-EN prose. Printed quirks preserved with notes include the italic golden rule,
  “Selected Industrial Apparatus”, “1970's⁴”, the ‘o’-letter trap, Zone-suitability variants,
  “European Journal⁷”, “third editions of These standards”, the CENELEC expansion, “These was”,
  “Section 7.4.1”, “BS 7535” twice, “BS 5501, Part 2 (1997)” and the IEC 79/15 versus IEC 79–15
  variants. The Vietnamese h2 was corrected to match the registered TOC title before build.
  Pushed `11e932ca`; live EN/VI deep URLs initially 404, then HTTP 200 after Pages propagation;
  live pages, TOC row, 7/22 badge and 2 sitemap URLs plus hreflang alternates verified.
  `check_links.py` broken 0, sitemap 1,252 URLs.
- Chapter 8 covers printed pp. 178–208 (PDF pp. 199–229, `PAGES_SRC = 31`): "General requirements
  for explosion protected apparatus (gas, vapour and mist risks)" — Standards shall/should/must,
  BS/EN 50014 (1993) and its eight matters, Group I/II and IIA/IIB/IIC sub-groups (160/80/40 µJ,
  MIC ratios, MESG), temperature classes T1–T6, enclosure impact/IP/residual-charge/plastics
  requirements, fasteners/interlocks/bushings/cements, connection facilities and cable entries,
  rotating machines/switchgear/fuses/plugs/luminaires, Ex components and EEx marking. Nine vector
  figures, six transcribed tables and 19 references; no numbered equations or worked examples.
- Brief `work/mcmillan_ch08_brief.md` plus writer contract `work/mcmillan_ch08_writer_contract.md`;
  six prose modules `mcmillan_ch08a…f.py`, one figure supplier `mcmillanfig08.py` and three table
  modules `mcmillan_tbl81_82.py`, `mcmillan_tbl83_84.py`, `mcmillan_tbl85_86.py` merged by
  `mcmillan_ch08.py`. Table 8.3's printed row order (1–6) and row-6 value (2/1 J) were corrected
  from the page render; Table 8.5's source line follows the print "from BS/EN 50014¹". QA scripts
  `work/qa_mcmillan_ch08.py` and `work/qa_mcmillan_ch08_figs.py`: both EN and VI pages PASS —
  9/9 XML-valid SVGs with localized captions, 6 tables, 19 refs, 1 h2 / 5 h3 / 21 h4, all key
  values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 clipped or overlapping labels.
  Printed quirks preserved with notes include heading "8.7.4" for fasteners, "1450 °C" for the T1
  limit, lower-case "european" in Table 8.1, the "IS0" zero, `Exm`/`Ex m` and the unmatched
  "Section 8.5.1" cross-reference. Pushed `70ec088b`; live EN/VI deep URLs initially 404, then
  HTTP 200 after Pages propagation; live pages, TOC rows, 8/22 catalog badges in both languages
  and 8 sitemap entries verified. `check_links.py` broken 0, sitemap 1,254 URLs.
- Chapter 9 covers printed pp. 209–225 (PDF pp. 230–246, `PAGES_SRC = 17`): "Apparatus using
  protection concepts encapsulation 'm', oil immersion 'o' and powder filling 'q'" — ten
  exclusions from BS 5501 Part 1 (1977), encapsulation specification/apparatus/circuits/process/
  components and type testing, oil-immersion construction/containment/oil requirements/connections,
  and powder-filling material/enclosure/circuits/connections/type testing. Two vector figures,
  three transcribed tables and 30 references (29 numbered plus unnumbered BS 5784); no equations
  or worked examples.
- Brief `work/mcmillan_ch09_brief.md` plus writer contract `work/mcmillan_ch09_writer_contract.md`;
  five prose modules `mcmillan_ch09a…e.py`, one figure supplier `mcmillanfig09.py` and one table
  module `mcmillan_tbl91_93.py` merged by `mcmillan_ch09.py`. QA scripts `work/qa_mcmillan_ch09.py`
  and `work/qa_mcmillan_ch09_figs.py`: both EN and VI pages PASS — 2/2 XML-valid SVGs with
  localized captions, 3 tables, 30 refs, 1 h2 / 11 h3 / 16 h4, all key values present, 0 CJK /
  bare `&` / Spanish / VI-in-EN prose, 0 clipped or overlapping labels. Two Spanish-guard false
  positives (`que thăm dầu`, `nếu que`) and three localization differences (`Vùng 1/2`,
  `60 giây`) were resolved in the VI QA gate. Printed quirks preserved with notes include
  headings "9.7.7" and "9.2.7", BS 5501 part 8 "(1998)" against ref 3 "(1988)", `1OOOV dc`,
  BS/EN 50019 (1993) against ref 10 (1994), and BS 2782²⁸. Pushed `10ecd23e`; live EN/VI deep
  URLs initially 404/200, then both HTTP 200 after Pages propagation; live pages, TOC rows,
  9/22 catalog badges in both languages and 8 sitemap entries verified. `check_links.py` broken 0,
  sitemap 1,256 URLs.
- Chapter 10 covers printed pp. 226–274 (PDF pp. 247–295, `PAGES_SRC = 49`): "Apparatus using
  protection concept flameproof enclosure 'd'" — standards history, flamepath construction and
  testing, flat/flanged/spigot/cylindrical/threaded/cemented joints, shaft and rotating-machine
  joints, enclosure construction and entry facilities, fasteners, component parts, freestanding
  components and lampholders. 29 vector figures, 15 transcribed tables and 17 references; no
  equations or worked examples. No `MISSING PAGE` placeholders.
- Assembled brief `work/mcmillan_ch10_brief.md` from six verified surveys, writer contract
  `work/mcmillan_ch10_writer_contract.md`, fixed module map `work/mcmillan_ch10_module_map.md`,
  49 page renders, nine prose modules `mcmillan_ch10a…i.py`, four figure suppliers
  `mcmillanfig10a…d.py` and three table modules `mcmillan_tbl10_1_5.py`,
  `mcmillan_tbl10_6_10.py`, `mcmillan_tbl10_11_15.py`, merged by `mcmillan_ch10.py`. QA scripts
  `work/qa_mcmillan_ch10.py` and `work/qa_mcmillan_ch10_figs.py`: both EN and VI pages PASS —
  29/29 XML-valid SVGs with localized captions, 15 tables, 17 refs, 1 h2 / 6 h3 / 28 h4, all key
  values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or overlapping
  labels. QA allowlisted the French proper noun `Européen` in the CENELEC reference and the
  localized `0,1 mm` decimal comma in VI. Pushed `3edc08f0`; EN/VI deep URLs initially 404, then
  both HTTP 200 after Pages propagation; live pages, TOC rows, 10/22 catalog badges and 8 sitemap
  entries verified. `check_links.py` broken 0, sitemap 1,258 URLs.
- Chapter 11 covers printed pp. 275–296 (PDF pp. 296–317, `PAGES_SRC = 22`): "Apparatus using
  protection concept pressurization 'p'" — standards background (CP 1003, NEC, 76/117/EEC,
  CENELEC, BS 5501 Part 3, BS/EN 50016), static pressurization / leakage compensation / continuous
  dilution, purge and dilution gases, flammable materials imported into enclosures, enclosures,
  ducting and internal components, spark and particle arresters, internal releases, and the
  pressure/purge detection and safety-sequence provisions. Eight vector figures, two transcribed
  tables (11.1 pressurization vs release conditions, 11.2 spark/particle barrier requirements)
  and 10 references; no equations or worked examples. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch11_brief.md` from three verified surveys, writer contract
  `work/mcmillan_ch11_writer_contract.md`, fixed module map `work/mcmillan_ch11_module_map.md`,
  22 page renders, five prose modules `mcmillan_ch11a…e.py`, one figure supplier
  `mcmillanfig11.py` and one table supplier `mcmillan_tbl11_1_2.py`, merged by
  `mcmillan_ch11.py`. QA scripts `work/qa_mcmillan_ch11.py` and `work/qa_mcmillan_ch11_figs.py`:
  both EN and VI pages PASS — 8/8 XML-valid SVGs with localized captions, 2 tables with localized
  VI rows, 10 refs, 1 h2 / 4 h3 / 18 h4, all key values present, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 0 off-canvas or overlapping labels. QA removed a stale "IEC 79" token left over
  from the Chapter 10 gate, localized the "spark and particle" check for VI, and allowlisted the
  French proper noun `Centre Européen de Normalisation Électrique` in the EN reference list.
  Printed quirks retained with notes include the heading's `(1995)` against the body's `(1996)⁶`,
  'as described in Chapter 11' inside Chapter 11, `made,?`, `gasflow`, `chromotographs`,
  `BS/EN 500147` OCR corruption, and the unclosed parenthesis in `worn BSEN 50026)`. Pushed
  `3ddba55b`; live EN/VI deep URLs initially 404, then both HTTP 200 after Pages propagation;
  live pages, TOC rows, 11/22 catalog badges and 8 sitemap entries verified. `check_links.py`
  broken 0, sitemap 1,260 URLs.
- Chapter 12 covers printed pp. 296–330 (PDF pp. 317–351, `PAGES_SRC = 35`): "Apparatus with
  protection concept increased safety 'e' (BS/EN 50019 (1994))" — standards background; basic
  construction requirements for enclosures, terminals, separation of conducting parts, creepage
  and clearance, insulation and windings; additional requirements for terminal enclosures,
  mains-powered luminaires, caplamps, measuring instruments and transformers, secondary
  batteries, heating devices, rotating machines and other apparatus. Sixteen vector figures,
  seven transcribed tables (12.1–12.7), sixteen references, and two unnumbered displayed
  formulas (the H₂ generation rate and the rotating-machine air gap). No `MISSING PAGE`
  placeholders.
- Brief `work/mcmillan_ch12_brief.md` from six verified surveys, writer contract
  `work/mcmillan_ch12_writer_contract.md`, fixed module map `work/mcmillan_ch12_module_map.md`,
  35 page renders, six prose modules `mcmillan_ch12a…f.py`, four figure suppliers
  `mcmillanfig12_a…d.py` and two table modules `mcmillan_tbl12_1_4.py`,
  `mcmillan_tbl12_5_7.py`, merged by `mcmillan_ch12.py`. QA scripts
  `work/qa_mcmillan_ch12.py` and `work/qa_mcmillan_ch12_figs.py`: both EN and VI pages PASS —
  16/16 XML-valid SVGs with localized captions, 7 tables with VI-specific rows where needed,
  16 refs, 2 displayed formulas, 1 h2 / 8 h3 / 16 h4, all key values present, 0 CJK / bare `&` /
  Spanish / VI-in-EN prose, 0 off-canvas or overlapping labels. Integration corrected module E's
  `fig_f1212` supplier reference from figure module D to C, and the QA gate was updated from 0 to
  2 displayed equations. Printed quirks retained with notes include the unnumbered Fig. 12.2
  caption, 'Figure continued' notes on Figs 12.6–12.7, `spade/eylet`, `Flameoroof`, `t, time`,
  `IJn ratios`, `IF’ Code` and `5 second`. Pushed `1bfe7067`; live EN/VI deep URLs initially 404,
  then both HTTP 200 after Pages propagation; live pages, TOC rows, 12/22 catalog badges and 8
  sitemap entries verified. `check_links.py` broken 0, sitemap 1,262 URLs. Next unit: McMillan
  Chapter 13.
- Catalog restoration (2026-11-27): the four curated cross-book cards — Measurement
  Instrumentation for Upstream Oil & Gas, Instrumentation & Control Systems focus, Oil Refining
  focus and Petrochemical Industry focus — were dropped when the Chapter 4 rebuild regenerated
  `books/index.html`. They are now owned by `build/catalog_extra_cards.py` and survive rebuilds
  (`0f80f56f`). Live EN/VI catalogs again show 21 translated cards, 261 works / 186,211 pages
  and all four reader links; `check_links.py` broken 0.

- Chapter 13 covers printed pp. 331–426 (PDF pp. 352–447, `PAGES_SRC = 96`): "Apparatus and
  systems using protection concept intrinsic safety 'i'" — standards background (BS 1259,
  BASEEFA, BS 5501 Parts 7/9, EN/BS-EN 50020, IEC 79-11), definitions and system boundaries,
  spark-test apparatus and ignition thresholds (inductive, capacitive, resistive, composite and
  crowbar-protected circuits), hot-surface ignition and small-component temperature relaxations,
  component ratings and construction, clearances/creepages/separations, infallible transformers and
  assemblies, zener-diode safety barriers, input/output parameters, fault counting, multicore
  cables, cable capacitance/inductance and the closing L/R paragraph. Forty-five vector figures,
  twelve transcribed tables and seventeen references; no numbered equations, but sixteen displayed
  formula/value blocks. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch13_brief.md` from six verified surveys, writer contract
  `work/mcmillan_ch13_writer_contract.md`, fixed module map `work/mcmillan_ch13_module_map.md`,
  96 page renders, six prose modules `mcmillan_ch13a…f.py`, six figure suppliers
  `mcmillanfig13_a…f.py` and three table modules `mcmillan_tbl13_1_4.py`,
  `mcmillan_tbl13_5_8.py`, `mcmillan_tbl13_9_12.py`, merged by `mcmillan_ch13.py`. QA scripts
  `work/qa_mcmillan_ch13.py` and `work/qa_mcmillan_ch13_figs.py`: both EN and VI pages PASS —
  45/45 XML-valid SVGs with localized captions, 12 tables, 17 refs, 1 h2 / 28 h3 / 86 h4, 16
  displayed equations, all key values present, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0
  off-canvas or overlapping labels. Printed quirks retained with notes include OCR `μJ` as `pJ`,
  heading `13.5. I`, the wrong "Table 13.6 on page 362" cross-reference, `01.3`, `195.0`,
  `117.0`, `BSIEN 50020`, `13.70.4`, `Out out`, `Exelsior`, `R_o/L`, `Associate apparatus`, the
  truncated Fig. 13.39 caption, `ration`, and the 0.033/0.035 μF conflict. Pushed `759e8f73`;
  live EN/VI deep URLs initially 404, then both HTTP 200 after Pages propagation; live pages,
  TOC rows, 13/22 catalog badges in both languages and 8 sitemap entries verified.
  `check_links.py` broken 0, sitemap 1,264 URLs.
- Chapter 14 covers printed pp. 427–455 (PDF pp. 448–476, `PAGES_SRC = 29`): "Apparatus using
  protection concept 'N' ('n')" — Zone 2 rationale and BS 6941/IEC 79-15 standardization,
  general constructional requirements (impact, IP ratings, wiring, external connections,
  creepage/clearance and insulation tests), additional requirements for rotating machines,
  fuses, luminaires and electronic/low-power apparatus, and apparatus producing arcs, sparks or
  hot surfaces (enclosed break devices, hermetically sealed devices, energy-limited circuits and
  restricted breathing enclosures), plus 28 references. Five vector figures, seven transcribed
  tables and no numbered/displayed equations. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch14_brief.md` from three verified surveys, writer contract
  `work/mcmillan_ch14_writer_contract.md`, fixed module map `work/mcmillan_ch14_module_map.md`,
  29 page renders, three prose modules `mcmillan_ch14a…c.py`, one figure supplier
  `mcmillanfig14.py` (Figs 14.1–14.5) and three table modules `mcmillan_tbl14_1_3.py`,
  `mcmillan_tbl14_4_5.py`, `mcmillan_tbl14_6_7.py`, merged by `mcmillan_ch14.py`. The three
  surveys caught a raw-line anchor drift (`=== PAGE 458 ===` at LF 18896, not 18939); survey A's
  transcription was already correctly limited to PDF 448–457. Integration fixed module B
  returning a list instead of a joined string. QA scripts `work/qa_mcmillan_ch14.py` and
  `work/qa_mcmillan_ch14_figs.py`: both EN and VI pages PASS — 5/5 XML-valid SVGs with localized
  captions, 7 tables, 28 refs, 1 h2 / 16 h3 / 28 h4, 0 displayed equations, 0 CJK /
  bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or overlapping labels. Printed quirks retained
  with notes include `historically`, `counties`, unclosed `Type ‘N` quotes, `Kg`, `20cms`, `(K)`
  table unit, `70 °C` vs `80°C`, `premiss`, `machmes`, `tₑ`, `80±2°C for 168 hours (7 days)`,
  `2 × 10⁶ N/m² for 96 Hours (4 days)`, `L/R ration`, `rigourous`, `Notwithstanding ths`,
  `less then 40 °C`, `Specific for Starters`, and the missing full stop in reference 25.
  Pushed `11044175`; live EN/VI deep URLs initially 404, then both HTTP 200 after Pages
  propagation; live pages, TOC rows, 14/22 catalog badges in both languages and 8 sitemap
  entries verified. `check_links.py` broken 0, sitemap 1,266 URLs.
- Chapter 15 covers printed pp. 456–473 (PDF pp. 477–494, `PAGES_SRC = 18`): "Protection concepts
  for apparatus for dust risks" — dust Zones 20/21/22, BS 6467 and BS 7535 standardization,
  dust-tight and dust-protected enclosures, IP codes and temperature classification, equivalent
  dust ignition temperatures, constructional requirements for joints and finishes, connection
  facilities and cable entries, plugs/sockets/luminaires, and selection of gas/vapour/mist
  protection concepts for dust risks, plus 10 references. Two vector figures, two transcribed
  tables and no numbered/displayed equations. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch15_brief.md` from three verified surveys, writer contract
  `work/mcmillan_ch15_writer_contract.md`, fixed module map `work/mcmillan_ch15_module_map.md`,
  18 page renders (newly rendered from the source PDF), three prose modules `mcmillan_ch15a…c.py`,
  one figure supplier `mcmillanfig15.py` (Figs 15.1–15.2) and one table module
  `mcmillan_tbl15_1_2.py` (Tables 15.1–15.2), merged by `mcmillan_ch15.py`. Survey B/C anchor
  drift was caught: PDF p.489 begins at LF 20071 and p.490 at 20111; survey C covered all six
  assigned pages from 20071–20314, so there was no transcription gap. QA scripts
  `work/qa_mcmillan_ch15.py` and `work/qa_mcmillan_ch15_figs.py`: both EN and VI pages PASS —
  2/2 XML-valid SVGs with localized captions, 2 tables, 10 refs, 1 h2 / 20 h3 / 19 h4, 0 displayed
  equations, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or overlapping labels.
  Printed quirks retained with notes include `{[280 × 2/3] − 10)`, the 85 °C rule against
  `225 − 75 − 10`, T1/T4/T2/T3/T5/T6 table order, `‘N(’n’)’`, `6.3μm`, `Semi-permanent`,
  `‘o’ ring`, `A ≥ 5 mm`, `≤16`, `1000V ac and 1200V dc` and the two-column reference mispairings.
  Pushed `07dd6606`; live EN/VI deep URLs initially 404, then both HTTP 200 after Pages
  propagation; live pages, TOC rows, 15/22 catalog badges in both languages and 8 sitemap
  entries verified. `check_links.py` broken 0, sitemap 1,268 URLs. Next unit: McMillan Chapter 16.
- Chapter 16 covers printed pp. 474–481 (PDF pp. 495–502, `PAGES_SRC = 8`): "Other methods of
  protection and future apparatus requirements" — the 76/117/EEC and 94/9/EC regimes, Inspection
  Certificates versus Certificates of Conformity, essential requirements and the five general
  requirements, materials of construction, general design and constructional requirements,
  Category 1/2/3 apparatus and protective systems, and the use of apparatus, plus 4 references.
  Two vector figures (16.1 CE/Community Mark and 16.2 hexagon `Ex` mark) and no tables or
  numbered/displayed equations. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch16_brief.md` from two verified surveys, writer contract
  `work/mcmillan_ch16_writer_contract.md`, fixed module map `work/mcmillan_ch16_module_map.md`,
  8 page renders, three prose modules `mcmillan_ch16a…c.py` and one figure supplier
  `mcmillanfig16.py` (Figs 16.1–16.2), merged by `mcmillan_ch16.py`. QA scripts
  `work/qa_mcmillan_ch16.py` and `work/qa_mcmillan_ch16_figs.py`: both EN and VI pages PASS —
  2/2 XML-valid SVGs with localized captions, 0 tables, 4 refs, 1 h2 / 4 h3 / 12 h4, 0 displayed
  equations, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or overlapping labels.
  The English QA treats the printed `Européen` in reference 4 as legitimate, not a VI leak.
  Printed quirks retained with notes include `Zone 0 and 1`, `‘q’` against OCR `4`,
  `not withstanding`, `formed by is own release`, `in much the same vane`, `not has been`,
  lowercase `chapter 15` and `Chapters 9,10,11,12,13 and 15`. Pushed `3d1e77dd`; live EN/VI deep
  URLs initially 404, then both HTTP 200 after Pages propagation; live pages, TOC rows, 16/22
  catalog badges in both languages and 8 sitemap entries verified. `check_links.py` broken 0,
  sitemap 1,270 URLs. Next unit at that point: McMillan Chapter 17.
- Chapter 17 covers printed pp. 482–502 (PDF pp. 503–523, `PAGES_SRC = 21`): "Selection of power
  supply, apparatus and interconnecting cabling system for both gas/vapour/mist risks and dust
  risks" — TN-C-S/TN-S supplies and earthing, electrical protection, apparatus selection by gas,
  vapour, mist and dust risks and by zone, MIC/MESG sub-groups, T1–T6 temperature classes, ambient
  derating, and conduit/cable systems for zones 0/1/2/20/21/22, plus 10 references. Three vector
  figures (17.1 TN-C-S distribution, 17.2 TN-S distribution, 17.3 earthing arrangements), no
  tables, no numbered equations and four unnumbered display blocks. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch17_brief.md` from three verified surveys A–C of all 21 renders, writer
  contract `work/mcmillan_ch17_writer_contract.md`, fixed module map
  `work/mcmillan_ch17_module_map.md`, three prose modules `mcmillan_ch17a…c.py` and one figure
  supplier `mcmillanfig17.py`, merged by `mcmillan_ch17.py`. The older survey D was superseded by C.
  Verified anchors: `=== PAGE 511 ===` LF 20913, `=== PAGE 518 ===` LF 21195, Chapter 18 start
  LF 21453. QA scripts `work/qa_mcmillan_ch17.py` and `work/qa_mcmillan_ch17_figs.py`: both EN
  and VI pages PASS — 3/3 XML-valid SVGs with localized captions, 0 tables, 4 unnumbered `eq`
  blocks, 10 refs in printed order, 1 h2 / 11 h3 / 21 h4, 0 CJK / bare `&` / Spanish / VI-in-EN
  prose, 0 off-canvas or overlapping labels. The English QA exempts the printed French phrase
  `raison d’être` from the diacritic guard. Printed quirks retained with notes include
  `240 V rms`, `nuisance rips`, `carbon disulphide in not addressed`, `exits` in Fig. 17.3,
  inverted-looking Sub-group IIB bounds, descending T3–T1 list, `94/9/EU`, `ignition ignition`,
  `enlosures`, `raison d’être`, `Type ‘s’`, `Flameproof enclosures ‘p’`, `(See Chapter 15)`,
  duplicated `(CSP)`, missing full stop after `60 V peak ac or dc`, and scrambled two-column
  reference order. Pushed `b08f2d7a`; live EN/VI deep URLs initially 404, then both HTTP 200 after
  Pages propagation; live pages, TOC rows, 17/22 catalog badges and 8 sitemap entries verified.
  `check_links.py` broken 0, sitemap 1,272 URLs. Next unit at that point: McMillan Chapter 18.
- Chapter 18 covers printed pp. 503–537 (PDF pp. 524–558, `PAGES_SRC = 35`): "Installations in
  explosive atmospheres of gas, vapour, mist and dust" — Codes of Practice versus Standards,
  legislation and enforcement, pre-installation/general/post-installation checks, earthing and
  bonding, fault-current return and potential gradient, conduit and cable installation, additional
  requirements and relaxations for flameproof ‘d’, increased safety ‘e’, Type ‘N’ and other
  concepts, heating tapes, and 14 references. Seventeen vector figures (18.1–18.17), four tables
  (18.1 termination glands, 18.2 flamepath separation, 18.3 thread engagement, 18.4 winding
  insulation temperatures), no numbered or displayed equations. No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch18_brief.md` from five verified surveys A–E of all 35 renders, writer
  contract `work/mcmillan_ch18_writer_contract.md`, fixed module map
  `work/mcmillan_ch18_module_map.md`, five prose modules `mcmillan_ch18a…e.py`, three figure
  suppliers `mcmillanfig18_a/b/c.py` merged by `mcmillanfig18.py`, and three table modules
  `mcmillan_tbl18_*.py`, all merged by `mcmillan_ch18.py`. Verified anchors: `PAGE 530` LF 21681,
  `PAGE 537` LF 21909, `PAGE 544` LF 22119, `PAGE 545` LF 22164, `PAGE 551` LF 22415, Chapter 19
  start LF 22743. QA scripts `work/qa_mcmillan_ch18.py` and `work/qa_mcmillan_ch18_figs.py`: both
  EN and VI pages PASS — 17/17 XML-valid SVGs with localized captions, 4 tables, 0 eq blocks, 14
  refs in printed order, 1 h2 / 13 h3 / 25 h4, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0
  off-canvas or overlapping labels. Printed quirks retained with notes include `4.5 cms`,
  `a the enclosure`, `Non-amoured`, `equalisation`, the `60079–14` en dash, `BS 31,⁵`,
  `IEC 614⁷`, `BS 229⁸/⁹`, `siezes`, `design maximum design gap`,
  `Increased safety mill gland`, `Type 'N apparatus`, the Table 18.3 four-Notes/three-Notes
  mismatch, `eg.,` and the unclosed parenthesis in Table 18.4 Note 2, and scrambled two-column
  reference order. Pushed `adb7b30e`; live EN/VI deep URLs initially 404, then both HTTP 200 after
  Pages propagation; live pages, TOC rows, 18/22 catalog badges and 8 sitemap entries verified.
  `check_links.py` broken 0, sitemap 1,274 URLs. Next unit: McMillan Chapter 19.

- Chapter 19 covers printed pp. 538–565 (PDF pp. 559–586, `PAGES_SRC = 28`):
  "Installation of pressurized apparatus and other uses of the pressurization technique" — standards
  and certification for pressurization, basic installation approach, static/leakage-compensation/
  continuous-dilution arrangements, spark arresters, safety devices and control systems, multiple
  enclosures, pressurized rooms, and analyser houses, plus 9 references. Eight vector figures
  (19.1–19.8), six tables (19.1–19.6) and three displayed equation blocks (purge time, turbulent
  velocity, analyser-house airflow). No `MISSING PAGE` placeholders.
- Brief `work/mcmillan_ch19_brief.md` from four verified surveys A–D of all 28 renders, writer
  contract `work/mcmillan_ch19_writer_contract.md`, fixed module map
  `work/mcmillan_ch19_module_map.md`, four prose modules `mcmillan_ch19a…d.py`, two figure
  suppliers `mcmillanfig19_a/b.py` merged by `mcmillanfig19.py`, and two table modules
  `mcmillan_tbl19_1_3.py` / `mcmillan_tbl19_4_6.py`, all merged by `mcmillan_ch19.py`. Verified
  anchors: `PAGE 573` LF 23330, `PAGE 580` LF 23587, `PAGE 587` LF 23853 (Chapter 20 start).
  QA scripts `work/qa_mcmillan_ch19.py` and `work/qa_mcmillan_ch19_figs.py`: both EN and VI pages
  PASS — 8/8 XML-valid SVGs with localized captions, 6 tables, 3 eq blocks, 9 refs in printed
  order, 1 h2 / 18 h3 / 20 h4, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or
  overlapping labels. Printed quirks retained with notes include `had it it been`,
  `limits itself, to`, `with an possible internal release`, `10cm`, lowercase `reynolds`,
  `in principal`, `should be not exceed`, `IP6X (for Zone 21) or IP5X for (Zone 22)`,
  `These are not enclosure`, `50 V TFR+ Sockets`, `e.g flameproof`, the `< 50 N/m²` figure-label
  versus prose-pressure contradiction, the dangling Table 19.4 Note 4, and the unmatched `)` in
  reference 6. Pushed `07b9dfe6`; live EN/VI deep URLs initially 404, then both HTTP 200 after
  Pages propagation; live pages, TOC rows, 19/22 catalog badges and 8 sitemap entries verified.
  `check_links.py` broken 0, sitemap 1,276 URLs. Next unit: McMillan Chapter 20.

- Chapter 20 covers printed pp. 566–597 (PDF pp. 587–618, `PAGES_SRC = 32`):
  "Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems †"
  — Standards and Codes, basic installation, cables/conduits/conductors, conductor terminations,
  earthing and bonding, Zone 0/20 circuits, special circuits, and 4 references. Twenty-one vector
  figures (20.1–20.21) and two tables (20.1–20.2). No body displayed equations; the `(V + v)/R`
  expression and Fig. 20.12 current symbols belong to figure captions/artwork. No `MISSING PAGE`
  placeholders.
- Brief `work/mcmillan_ch20_brief.md` from four verified surveys A–D of all 32 renders, writer
  contract `work/mcmillan_ch20_writer_contract.md`, fixed module map
  `work/mcmillan_ch20_module_map.md`, four prose modules `mcmillan_ch20a…d.py`, four figure
  suppliers `mcmillanfig20_a…d.py` merged by `mcmillanfig20.py`, and one table module
  `mcmillan_tbl20_1_2.py`, all merged by `mcmillan_ch20.py`. Verified anchors: `PAGE 595` LF 24189,
  `PAGE 603` LF 24507, `PAGE 611` LF 24814, `PAGE 619` LF 25100 (Chapter 21 start). QA scripts
  `work/qa_mcmillan_ch20.py` and `work/qa_mcmillan_ch20_figs.py`: both EN and VI pages PASS —
  21/21 XML-valid SVGs with localized captions, 2 tables, 0 body eq blocks, 4 refs in printed
  order, 1 h2 / 9 h3 / 17 h4, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 0 off-canvas or
  overlapping labels. Printed quirks retained with notes include the title dagger, `20.3.1`
  misread as `20.3.7`, `must, be insulated`, `rather, than`, `Type 9 multicore cables`, `374V`
  against `375V`, `Two Independent crimping points`, `1Ω`, the `500 N insulation test` label,
  `collection box` versus `collection bar`, `restraining harness or trunk`,
  `The effect of these two options are shown`, `it is recommended, that`,
  `must be also be treated`, and `(1993)Electrical`. Pushed `7f3cc487`; live EN/VI deep URLs
  returned HTTP 200 on the first cache-busted check; live pages show 21 figures / 2 tables each,
  TOC rows, `20 of 22` (EN) and `20/22` (VI) catalog badges, and 8 sitemap entries.
  `check_links.py` broken 0, sitemap 1,278 URLs. Next unit: McMillan Chapter 21.

- Chapter 21 covers printed pp. 598–615 (PDF pp. 619–636, `PAGES_SRC = 18`):
  "Documentation, inspection, test and maintenance of explosion protected apparatus, systems and
  installations" — documentation requirements, initial/routine/visual inspection, inspection after
  repair and classification change, testing (voltage/current monitoring, insulation resistance,
  conductivity), maintenance, equivalence conditions, eight repair methods and 3 references.
  No figures, no tables and no body displayed equations; the numbered inspection lists are prose.
- Brief `work/mcmillan_ch21_brief.md` from four verified surveys A–D of all 18 renders, writer
  contract `work/mcmillan_ch21_writer_contract.md`, fixed module map
  `work/mcmillan_ch21_module_map.md`, and four prose modules `mcmillan_ch21a…d.py` merged by
  `mcmillan_ch21.py`, which owns the h2, 3 references, glossary, source-quirk note and copyright.
  The older handoff anchor for `PAGE 619` (LF 25100) was stale; the verified start is LF 48963.
  Verified anchors: `PAGE 625` LF 49437, `PAGE 630` LF 49809, `PAGE 634` LF 50117,
  `References` LF 50281. QA scripts `work/qa_mcmillan_ch21.py` (no figure script needed): both
  EN and VI pages PASS — 0 figures / 0 tables / 0 eq, 3 refs in printed order, 1 h2 / 4 h3 /
  8 h4, navigation to Ch.20, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 8 sitemap entries.
  Printed quirks retained with notes include `and stopper and cable boxes`, `Bolts glands and
  stoppers`, `require close access be used`, `plus 0.05mm`, `The pressure and flow of pressurizing
  gas is adequate`, `eqipotential bonding system`, the `21.2.3` cross-reference for visual
  inspection, the visual-list numbering jump 1/10/11/12/13/15/16, `Earth Electrode`,
  `If this option chosen`, `principle among`, `dimensional faculties`, `Metal Spraying`,
  `generates`, `is cases`, `2.5 cm approximately`, `24 hours`, `IP rating`, and the
  BS 5345/4641/4758 superscripts. Pushed `abd9897f`; `check_links.py` broken 0, sitemap 1,280
  URLs. Live EN/VI deep URLs initially 404, then verified after Pages propagation; live pages,
  TOC rows, 21/22 catalog badges and 8 sitemap entries checked. Next unit was McMillan Chapter 22.

- Chapter 22 covers printed pp. 616–649 (PDF pp. 637–670, `PAGES_SRC = 34`):
  "Radio frequency radiation and static electricity" — RF/static hazards, basic situation,
  static charge and lightning, six RF safety criteria, hazard mitigation, the book's full
  Glossary (125 printed terms) and Index (printed pp. 637–649), plus 4 references. Four vector
  figures (22.1–22.4) and three tables (22.1–22.3). No body displayed equations. PDF 657 and
  671–677 are blank; PDF 678 is the publisher back cover and is excluded.
- Brief `work/mcmillan_ch22_brief.md`, writer contract `work/mcmillan_ch22_writer_contract.md`
  and fixed module map `work/mcmillan_ch22_module_map.md` from 34 authoritative page renders.
  Four prose modules `mcmillan_ch22a…d.py`, figure supplier `mcmillanfig22.py` (4 vector redraws)
  with `mcmillanfig22_common.py`, `mcmillan_tbl22.py` (3 tables), two glossary modules
  `mcmillan_gloss_a/b.py` (57 + 68 terms) and three index modules `mcmillan_idx_a/b/c.py` were
  merged by `mcmillan_ch22.py`, which owns the h2, Glossary/Index h3s, 4 references, glossary,
  source-quirk note and copyright. The two-column index text layer was reordered from page
  images and no page number was silently corrected.
- QA script `work/qa_mcmillan_ch22.py`: both EN and VI pages PASS — 4/4 XML-valid SVGs with
  localized captions and no off-canvas text, 3 tables, 0 eq blocks, 4 refs in printed order,
  1 h2 / 8 h3 / 8 h4, Ch.21 nav link, 125 glossary terms, 55 index groups, 0 CJK / bare `&` /
  Spanish / VI-in-EN prose, 8 sitemap entries. Printed quirks retained with notes include
  `to a some degree`, `the one which was there is in the right`, `Lightening` in reference 3,
  `Zone Y`/`Zone Z`, `288.289`, `2a and, 2b`, `starting current ration`, the restored
  two-column index order, the µs/µJ OCR fixes and the BS 5958/6651/6656 superscripts.
  Pushed `b4fd3ffb`; `check_links.py` broken 0, sitemap 1,282 URLs. Live EN/VI deep URLs,
  TOC rows, 22/22 full catalog badges and 8 sitemap entries verified. **McMillan is complete
  at 22/22 🟢; no further chapter is queued.**

## 7. Hydrocarbon Processing advanced-control handbook (new book, 19 editorial units)

- Book 15 `hp` — *Hydrocarbon Processing's Advanced Process Control & Information Systems
  Handbook* (2005, 215 PDF pages) — was registered and published in batches on
  2026-11-29: unit 1 (`6eaae39d`, front matter and indexes), 2 (`675a93ad`, 5 figures),
  3 (`ec44f350`, 6 figures), 4–5 (`be82aa2d`, 10 figures), 6–7 (`08649143`, 5 figures),
  8–9 (`0728409c`, 9 figures), 10–11 (`d65973a6`, 6 figures), 12–13 (`86f7908a`,
  4 figures), 14 (`4bf8825a`, 6 figures and 1 table), 15 (`32470853`, 6 figures), 16
  (`1c683bb3`, 16 figures), 17 (`de6b7349`, 8 figures), 18 (`253a9fe6`,
  4 figures), then 19 (`1559e9de`, 1 figure). **HP is 19/19 complete 🟢; all 19
  editorial units are published.**
- Source: `work/hp_pages.txt` (`=== PDFPAGE N ===` markers; all 19 unit titles are already in
  `BOOKS["hp"]["chapters"]`). The reader groups the 215-page alphabetical application
  directory into 19 editorial units; `build/reader_hp.py` maps unit → module and
  `build/hp_common.py` owns the bilingual shell and slug map. Short units use one prose
  module plus one vector figure supplier (`hpfigNN.py`); longer units split prose across
  `hp_chNNa/b/c.py`. Printed web-navigation strips and sponsor banners are noted, not translated.
- Unit 12 (PDF pp. 100–103): `hp_ch12.py`/`hp_ch12a.py` plus `hpfig12.py` — Methanol plant
  (continued label), Middle distillate pool management and MTBE; three simplified vector
  redrawings (MVC-module diagram, TOPNIR NIR chart, MTBE reactor/fractionator schematic).
  Unit 13 (PDF pp. 104–105): `hp_ch13.py`/`hp_ch13a.py` plus `hpfig13.py` — NGL plant and its
  continued portion, with one simplified vector flowsheet.
- Unit 14 (PDF pp. 106–127, `PAGES_SRC = 22`): `hp_ch14.py` integrates `hp_ch14a/b/c.py`
  and `hpfig14.py` — oil movement management, oil movements/blending, eight olefins entries
  through the production optimizer, controller maintenance, operational excellence
  operations/safety solutions and FCCU/ROC/DCC. Six vector redrawings cover the printed
  diagrams on pp. 106, 108, 109, 111, 115 and 123; the unnumbered p. 112 Honeywell hierarchy
  is a bilingual four-row table. The 14 printed references in the predictive-control entry,
  1 in the production-optimizer entry and 5 in FCCU/ROC/DCC are kept in printed order.
- QA for units 12–13: all four SVGs XML-valid, in-bounds, localized captions and aria labels;
  1 h2 per page, sequential figure ids, 0 CJK / bare `&` / named HTML entities / Spanish /
  VI-in-EN prose; `work/qa_hp_unit.py` PASS both languages; `check_links.py` broken 0,
  sitemap 1,312 URLs with 8 entries per unit; catalog badge 13/19. The four live EN/VI deep
  URLs returned 200 after Pages propagation, with TOC rows, `13 of 19` / `13/19` catalog
  badges and 8 live sitemap entries per unit.
- QA for unit 14: `work/qa_hp_unit.py` PASS in EN and VI — 6/6 XML-valid in-bounds SVGs with
  localized captions and aria labels, 1 table, 20 list-item references, 1 h2, unique fig ids
  1–6, TOC row, badge 14/19, 8 sitemap entries. `check_links.py` broken 0, sitemap 1,314 URLs.
  All figures came from the rendered source pages because the PDF text layer garbles the
  private-use labels. The reusable Spanish guard now allowlists the printed proper noun
  “Los Angeles” in the reference list. Pushed `4bf8825a`; live EN/VI deep URLs, TOC rows,
  `14 of 19` / `14/19` catalog badges and 8 live sitemap entries verified after propagation.
- Unit 15 (PDF pp. 128–142, `PAGES_SRC = 15`): `hp_ch15.py` integrates `hp_ch15a/b/c.py`
  and `hpfig15.py` — paraxylene GPC, partial oxidation reactor, petrochemical
  purification/reactions, two phenol entries, and four planning/scheduling entries through
  aspenONE. Six vector redrawings cover the printed diagrams on pp. 128, 130, 134, 136,
  138 and 140; pp. 138/140 reuse the printed generic nonlinear-model artwork with distinct
  captions. The p. 128 prose reference to “the plot below” is retained although the printed
  artwork is a process schematic.
- QA for unit 15: `work/qa_hp_unit.py` PASS EN/VI — 6/6 XML-valid in-bounds SVGs, localized
  captions/aria, 1 h2, unique fig ids 1–6, TOC row, badge 15/19, 8 sitemap entries;
  `check_links.py` broken 0, sitemap 1,316 URLs. Pushed `32470853`; live EN/VI deep URLs, TOC
  rows, `15 of 19` / `15/19` catalog badges and 8 live sitemap entries verified after
  propagation.
- Unit 16 (PDF pp. 143–174, `PAGES_SRC = 32`): `hp_ch16.py` integrates `hp_ch16a/b/c/d.py`
  and the merged `hpfig16.py` registry — all `Plant information`, `Plant information
  integration` and `Plant information management` entries (benchmarking, alarms, critical
  conditions, data reconciliation, chemical/KPI/inventory management, GERA/GPC/RESOLUTION/
  ProcessNet tools, ERP/SCM/CRM integration and Exaquantum PIMS). Sixteen vector redrawings
  replace printed diagrams/dashboards/screenshots; the p. 169 product photograph is not
  redrawn and numbering stays contiguous through the p. 173 PIMS architecture. All printed
  `continued` headings are restored.
- QA for unit 16: `work/qa_hp_unit.py` PASS EN/VI — 16/16 XML-valid in-bounds SVGs, localized
  captions/aria, 1 h2, unique fig ids 1–16, TOC row, badge 16/19, 8 sitemap entries;
  `check_links.py` broken 0, sitemap 1,318 URLs. Pushed `1c683bb3`; live EN/VI deep URLs, TOC
  rows, `16 of 19` / `16/19` catalog badges and 8 live sitemap entries verified after
  propagation.
- Unit 17 (PDF pp. 175–205, `PAGES_SRC = 31`): `hp_ch17.py` integrates `hp_ch17a/b/c/d.py`
  and `hpfig17.py` — every printed process-index entry from `Plant operations` through
  `Sulfur complex`, including plant operations/performance/production management, FORWARD
  scheduling, polycarbonate and polyethylene applications, production accounting and S-TMS.
  Eight vector redrawings replace the printed diagrams and Gantt screenshot; private-use
  glyph labels were read from page renders. A source audit corrected the continuation map:
  printed markers occur on pp. 177, 178, 179, 184, 185, 189, 190, 197 and 198; the named
  labels on 177/179/185/190/197/198 are kept and the bare navigation markers on
  178/184/189 are omitted.
- QA for unit 17: `work/qa_hp_unit.py` PASS EN/VI — 8/8 XML-valid in-bounds SVGs, localized
  captions/aria, 1 h2, unique fig ids 1–8, TOC row, badge 17/19, 8 sitemap entries;
  `check_links.py` broken 0, sitemap 1,320 URLs. Pushed `de6b7349`; live EN/VI deep URLs,
  TOC rows, `17 of 19` / `17/19` catalog badges and 8 live sitemap entries verified after
  propagation.
- Unit 18 (PDF pp. 206–214, `PAGES_SRC = 9`): `hp_ch18.py` integrates `hp_ch18a.py` and
  `hp_ch18b.py` with `hpfig18.py` — every printed S–V entry from `Syngas generation plant`
  through `Vinyl chloride monomer`, including three separate `Terephthalic acid` entries,
  the fuzzy-logic dehydrator entry, two separate `Utilities` entries, `Urea`,
  `Value chain management` and VCM. Four vector redrawings cover the printed diagrams on
  pp. 206, 208, 209 and 211; private-use glyph labels on p. 211 were read from the renders.
- QA for unit 18: `work/qa_hp_unit.py 18 ch18-process-applications-s-v fig-1,fig-2,fig-3,fig-4 18`
  PASS EN/VI — 4/4 XML-valid in-bounds SVGs, localized captions/aria, 1 h2, unique fig ids
  1–4, TOC rows, badges 18/19, 8 sitemap entries. `check_links.py` broken 0, sitemap 1,322
  URLs. Pushed `253a9fe6` (14 files / 924 insertions); live EN/VI deep URLs, TOC rows,
  `18 of 19` / `18/19` catalog badges and 8 live sitemap entries verified after propagation.
- Unit 19 (PDF p. 215, `PAGES_SRC = 1`): `hp_ch19.py` integrates `hp_ch19a.py` and
  `hpfig19.py` — the final printed entry `Waste incinerator load optimization`, with its
  Gensym/G2 expert system, nine mixed-integer constraint bullets and one vector redrawing
  of the incinerator allocation diagram. The badge was flipped from `progress` to `full`.
- QA for unit 19: `work/qa_hp_unit.py 19 ch19-process-applications-w fig-1 19` PASS EN/VI —
  1 XML-valid in-bounds SVG, localized caption/aria, 1 h2, fig id 1, nine bullets, TOC row,
  full badge 19/19, 8 sitemap entries. `check_links.py` broken 0, sitemap 1,324 URLs.
  Pushed `1559e9de` (13 files / 231 insertions); live EN/VI deep URLs, TOC rows,
  `19 of 19` / `19/19` full catalog badges and 8 live sitemap entries verified after
  propagation.
- Reusable QA gate: `python work/qa_hp_unit.py <unit> <slug> <fig-1,fig-2,...> <badge-count>`.
  Note the figure IDs are the literal `fig-N` strings and the badge count is the book-wide
  done count, not the unit number.

## 8. ISA Automation Body of Knowledge (new book, 39 editorial units)

- Book 16 `abok` — *A Guide to the Automation Body of Knowledge*, 2nd ed. — was registered on
  2026-11-30 and its **Unit 1 was published in `1481d057`**. The 511-page source is grouped into
  39 editorial units: preface plus Topic 1 in Unit 1, Topics 2–37 in Units 2–37, Appendix A in
  Unit 38 and the Index in Unit 39. `BOOKS["abok"]` carries all 39 chapter titles;
  `SLUGS["abok"]` currently registers Unit 1 only. Catalog badge is 🟠 `1 of 39` / `1/39`.
- Source: `D:/Ebooks/Process Control and Automation/A Guide to the Automation Body of Knowledge.pdf`.
  Printed p. 3 starts at PDF p. 14, so printed page = PDF page − 11 in the main text; the preface
  is printed xv–xvii on PDF pp. 3–5. Text was extracted to `work/abok_ch01_text.txt` and all
  twenty source pages were rendered to `work/abok_pNNN.png` plus contact sheets.
- Unit 1 (`PAGES_SRC = 20`) covers PDF pp. 1–5 and 14–28: both prefaces, the full Topic 1
  “Process Instrumentation” (measurement concepts, pressure, level, flow, temperature and smart
  instruments), eight printed references, the acknowledgment and author note. `abokfig01.py`
  redraws all twelve printed figures — 1-1 through 1-12, including the Endress+Hauser photographs
  — as simplified labelled vectors with localized captions and aria labels. The Reynolds-number
  equation is reset as (1-1) with ρ and μ.
- New files: `build/abok_common.py`, `build/reader_abok.py`, `build/abok_ch01.py` and
  `build/abokfig01.py`. Registration edits: `reader_book.py` `BOOKS["abok"]` (39 chapters,
  1 done), `books_site.py` `TRANSLATED["automation body of knowledge"] = ("progress", 39, 1)`
  and `BOOK_SLUG["automation body of knowledge"] = "guide-automation-body-of-knowledge"`.
  The `DESC` entry for this title already existed.
- QA: `work/qa_abok_unit01.py` PASS in EN and VI — 12/12 XML-valid in-bounds SVGs, localized
  captions `Figure 1-` / `Hình 1-`, fig ids 1–12, 0 CJK, 0 bare `&`, 0 Spanish, 0 VI-in-EN prose,
  1 h2 / 3 h3 / 16 h4, 1 equation, 0 tables, 8 references, TOC row and 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,328 URLs. Both TOCs list 39 rows with 1 done.
- Pushed `1481d057` (531 files / 2,254 insertions). Live EN/VI deep URLs initially 404 from
  Pages negative caching, then returned 200 with correct localized captions; live TOC rows,
  `1 of 39` / `1/39` catalog badges and 8 live sitemap entries verified.
- Unit 2 (`PAGES_SRC = 10`) was published in `d49df633`: Topic 2 “Analytical Instrumentation” by
  James F. Tatera, PDF pp. 29–38 / printed pp. 19–28. Here printed page = PDF page − 10 (printed
  p. 18 is absent from the PDF). The unit covers introductory classification, sample-point
  selection, instrument selection, sample conditioning, installation, maintenance, utilization
  of results, five references and the author note. Table 2-1 is transcribed as HTML with the
  printed `Compositional / Single Component` pairs and `LEL`; five equipment photographs are
  redrawn as simplified labelled vectors (`abokfig02.py`, figs 2-1–2-5, including the five
  Figure 2-5 GC-oven callouts). Printed quirks such as 50–80% analyzer failures from conditioning,
  a $25,000 laser twice a year on a $150,000 system, “with in”, “Analysers”, TURPAs and the
  unexplained “CP” label are retained and noted.
- QA for unit 2: `work/qa_abok_unit02.py` PASS EN/VI — 5/5 XML-valid in-bounds SVGs with localized
  captions, fig ids 1–5, 1 table, 0 equations, 5 refs, 1 h2 / 1 h3 / 9 h4, 0 CJK / bare `&` /
  Spanish / VI-in-EN prose, 39 TOC rows with 2 done, badge 2/39, 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,330 URLs. Live EN/VI deep URLs, TOC rows, `2 of 39` /
  `2/39` catalog badges and 8 live sitemap entries verified after Pages propagation.
- Unit 3 (`PAGES_SRC = 20`) was published in `477bbf8d`: Topic 3 “Continuous Control” by Harold
  Wade, PDF pp. 39–58 / printed pp. 29–48, with printed page = PDF page − 10. It covers 3.1–3.6
  and the author note: continuous versus discrete information, feedback-loop components, ISA-5.1
  symbols and P&IDs, process characteristics, ideal / interactive / parallel / time-proportioning
  PID, manual-automatic and direct/reverse action, discrete position and velocity forms, open-
  and closed-loop tuning, lambda tuning, the relay method, intelligent trial-and-error and
  self-tuning, then ratio, cascade, feedforward, decoupling and selector control.
- New files: `build/abok_ch03.py` and `build/abokfig03.py`. `abokfig03.py` redraws all 17 printed
  figures 3-1–3-17 — the feedback loop, heat-exchanger P&ID, ISA symbol matrix, step and decay
  plots, five PID block diagrams, relay and FOPDT plots, and six P&ID/block diagrams for advanced
  regulatory control — as labelled vectors with localized captions and aria labels. Equations
  3-1–3-12 are reset in HTML notation (3-3 is a three-line group), Tables 3-1 and 3-2 are HTML,
  and the six references retain the printed lower-case article title. Printed quirks such as the
  missing space in `ISA-5.1-1984 (R1992) -Instrumentation…`, `15o` and the Figure 3-5 en dash are
  noted in the source-note box.
- QA for unit 3: `work/qa_abok_fig03.py` PASS for all 17 figures; `work/qa_abok_unit03.py` PASS
  EN/VI — 17/17 XML-valid in-bounds SVGs, captions `Figure 3-` / `Hình 3-`, fig ids 1–17, eqs
  3-1–3-12, 2 tables, 6 refs, 1 h2 / 1 h3 / 25 h4, 0 CJK / bare `&` / Spanish / VI-in-EN prose,
  39 TOC rows with 3 done, badge 3/39, 8 sitemap entries. `check_links.py` broken 0; sitemap
  1,332 URLs. Live EN/VI deep URLs initially 404 from Pages negative caching, then returned 200;
  live TOC rows, `3 of 39` / `3/39` badges and 8 sitemap entries verified.
- Unit 4 (`PAGES_SRC = 11`) was published in `c870fdae`: Topic 4 “Control Valves” by James Reed,
  PDF pp. 59–69 / printed pp. 49–59, with printed page = PDF page − 10. Printed p. 60 is absent
  from the file; Topic 5 begins on printed p. 61. The unit covers 4.1–4.7 and the author note:
  linear and rotary valve styles, segmental ball / butterfly / eccentric-disc designs, post- and
  cage-guided trims, ASME/ANSI and ISA/FCI standards, Cv sizing, vena contracta, cavitation,
  flashing and choked flow, leakage classes, inherent versus installed characteristics, and the
  three actuator groups with positioners, limit switches and pressure transducers.
- New files: `build/abok_ch04.py` and `build/abokfig04.py`. The nine vector figures 4-1–4-9 redraw
  the valve cross-sections, the pressure-recovery profile, the trim-characteristic chart and the
  direct/reverse spring-diaphragm actuators, keeping the printed callouts, model lines and
  Masoneilan/Dresser and Norriseal credits. The basic sizing equation `Cv = Q √(Gf / ΔP)` is
  displayed but unnumbered, as in the source; the six references include two books and four
  standards. Source quirks noted include the missing printed p. 60, `50o`, the missing comma in
  `Classes I, II, III IV, V, and VI` and the two spellings of the FCI leakage standard.
- QA for unit 4: `work/qa_abok_fig04.py` PASS for all 9 figures; `work/qa_abok_unit04.py` PASS
  EN/VI — 9/9 XML-valid in-bounds SVGs, captions `Figure 4-` / `Hình 4-`, fig ids 1–9, one
  unnumbered equation, 0 tables, 6 refs, 1 h2 / 1 h3 / 8 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 4 done, badge 4/39, 8 sitemap entries. `check_links.py`
  broken 0; sitemap 1,334 URLs. Live EN/VI deep URLs initially 404 from Pages negative caching,
  then returned 200; live TOC rows, `4 of 39` / `4/39` badges and 8 sitemap entries verified.
  **Next unit: 5 “Analog communications”; the Unit 5 survey corrected the span to PDF pp.
  70–82 / printed pp. 61–74.**

- Unit 5 (`PAGES_SRC = 13`) was published in `fea89871`: Topic 5 “Analog Communications” by
  Richard Caro and Lawrence (Larry) M. Thompson, PDF pp. 70–82 / printed pp. 61–73. From this
  topic onward **printed page = PDF page − 9** rather than − 10. Printed pp. 60 and 74 are
  absent from the file; Topic 6 starts at PDF p. 83 / printed p. 75. The earlier 70–84 /
  61–74 pointer was corrected by the survey before writing. The unit covers 5.1–5.7 and both
  author bios: self-actuating controllers, pneumatic transmission at 3–15 psig / 20–100 kPa,
  4–20 mA DC versus 10–50 mA, live zero, two-wire loops, I/P conversion, HART, zero
  suppression and elevation, wet legs, voice channels, binary codes, weighted-resistor and
  R-2R D/A networks, successive approximation and flash A/D conversion.
- New files: `build/abok_ch05.py` and `build/abokfig05.py`. The nine vector figures 5-1–5-9
  redraw the self-actuating controller, pneumatic and electronic transmission loops, a
  loop-powered two-wire circuit, the wet leg, the weighted-resistor and R-2R networks, the
  successive-approximation blocks and the flash A/D ladder/comparators, with localized
  captions and aria labels. Tables 5-1–5-4 are transcribed as HTML: Table 5-1 keeps four
  separate bit columns, decimal, sixteenths and the unlabeled reduced-fraction column;
  Equation 5-1 is numbered and keeps the printed “No. of bits” denominator. Two standards
  are referenced. The source-note box records all of the above quirks plus `3 KHz`,
  `error inherent`, `Switch = 1, 5V`, 4–6 V, 90 VDC ringing about 20 times a second and
  600 ohms (500 in some cases).
- QA for unit 5: `work/qa_abok_fig05.py` PASS for all 9 figures; `work/qa_abok_unit05.py`
  PASS EN/VI — 9/9 XML-valid in-bounds SVGs, captions `Figure 5-` / `Hình 5-`, fig ids 1–9,
  4 tables, equation (5-1), 2 refs, 1 h2 / 1 h3 / 21 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 5 done, badge 5/39, 8 sitemap entries. `check_links.py`
  broken 0; sitemap 1,336 URLs. QA caught an unreachable English return in `_source_note()`
  that had inserted `None` into the EN page; it was dedented before the final build. Live
  EN/VI deep URLs initially 404 from Pages negative caching, then returned 200; live TOC
  rows, `5 of 39` / `5/39` badges and 8 sitemap entries verified.
  **Next unit: 6 “Control system documentation”; the survey confirmed PDF pp. 83–96 /
  printed pp. 75–88.**

- Unit 6 (`PAGES_SRC = 14`) was published in `115c2571`: Topic 6 “Control System
  Documentation” by Fred Meier, PDF pp. 83–96 / printed pp. 75–88. Printed page = PDF page − 9
  continues from Unit 5. Topic 7 “Control Equipment” starts at PDF p. 97 / printed p. 89, so this
  unit ends at PDF p. 96 / printed p. 88; printed p. 89 is a chapter opener without a folio.
  The unit covers 6.1–6.12 and the author bio: reasons for documentation, PFDs, P&IDs, loop
  numbering, instrument lists, specification forms, binary logic, location plans, installation
  details, loop diagrams, mandatory and consensus standards, and operating instructions.
- New files: `build/abok_ch06.py` and `build/abokfig06.py`. Thirteen vector figures 6-1–6-13
  redraw the instrument drawing schedule, knockout-drum PFD, P&ID for D-001, level loop LIC-100,
  instrument numbering examples, instrument list, ISA Form S20.26 for LT-100, AND/OR and
  NOT/MEMORY symbols, motor-start logic, location plan, D/P flow-transmitter installation detail
  and the FIC-301 electronic loop diagram. There are no numbered tables or equations. Two
  references are retained; the source-note box records `A&C` versus `I&C`, the extra hyphens in
  `ISA-5.1-1984-(R1992)`, `ISA-20-1981` beside `TR20.00.01-2001`, `0.9 @ 60 F`, `24Vdc`,
  `BY PIPING` / `BY INSTR` and `FRESH FEED FLOW CONTROL TO UNIT 3`.
- QA for unit 6: `work/qa_abok_fig06.py` PASS for all 13 figures; `work/qa_abok_unit06.py`
  PASS EN/VI — 13/13 XML-valid in-bounds SVGs, captions `Figure 6-` / `Hình 6-`, fig ids 1–13,
  0 tables, 0 equations, 2 refs, 1 h2 / 1 h3 / 17 h4, 0 CJK / bare `&` / Spanish / VI-in-EN
  prose, 39 TOC rows with 6 done, badge 6/39, 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,338 URLs. Live EN/VI deep URLs initially 404 from Pages negative caching, then
  returned 200; live TOC rows, `6 of 39` / `6/39` badges and 8 sitemap entries verified.
  **Next unit: 7 “Control equipment”, PDF p. 97 / printed p. 89 onward — survey exact span
  before writing.**

- Unit 7 (`PAGES_SRC = 12`) was published in `7ff7c256`: Topic 7 “Control Equipment” by
  Douglas C. White, PDF pp. 97–108 / printed pp. 89–100. From this topic onward **printed
  page = PDF page − 8** (Unit 6 used − 9). Printed pp. 101–102 are absent: PDF p. 109 is
  printed p. 103 and starts Topic 8, so this unit ends at PDF p. 108 / printed p. 100. The
  unit covers 7.1–7.10 and the author bio: the operator as controller, the Watt governor and
  Fisher regulator, DDC and DCS evolution, I/O and marshalling, pneumatic 3–15 psi and
  electronic 4–20 mA, discrete/serial/HART/digital-bus/specialized/wireless I/O, the control
  bus and ISO-OSI layers, the complete real-time control-module task list, database,
  configuration, redundancy, backup and online upgrades, HMI operator stations, faceplates,
  custom graphics, alarms, sequence of events and historian, the system workstation,
  application servers with OPC/XML/SOAP/Web Services, ESD/PLC/HMI-SCADA and future DCS
  evolution.
- New files: `build/abok_ch07.py` and `build/abokfig07.py`. The five vector figures 7-1–7-5
  redraw the modern DCS elements, configuration screen, multi-screen operator console,
  superimposed FIC-301 faceplate and four-pen trend display with its alarm table, keeping the
  printed `HART/ Classic I/O`, `H1 Fieldbus`, `Profibus`, `Flow Transmitter`, `FIC-301 PID`,
  `FC-902-A PLC` and `FIC-301 - 001` callouts. There are no numbered tables or equations.
  Three references are retained; the source-note box records the offset change, missing
  printed pp. 101–102, `16-bit converters`, `about 0.1%, i.e., 4 significant digits`, the
  unspaced `Execute step`/`Diagnostics` bullets, `Object Linking and Execution (OLE)`,
  `7.6 HMI—System Workstation` versus `HMI-SCADA`, and the printed reference punctuation.
- QA for unit 7: `work/qa_abok_fig07.py` PASS for all 5 figures; `work/qa_abok_unit07.py`
  PASS EN/VI — 5/5 XML-valid in-bounds SVGs, captions `Figure 7-` / `Hình 7-`, fig ids 1–5,
  0 tables, 0 equations, 3 refs, 1 h2 / 1 h3 / 35 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 7 done, badge 7/39, 8 sitemap entries. `check_links.py`
  broken 0; sitemap 1,340 URLs. Live EN/VI deep URLs initially 404 from Pages negative
  caching, then returned 200 with correct localized captions and both source notes; live
  TOC rows, `7 of 39` / `7/39` badges and 8 live sitemap entries verified.
  **Next unit: 8 “Discrete input/output devices and general manufacturing measurements”;
  survey PDF p. 109 / printed p. 103 onward before writing.**

- Unit 8 (`PAGES_SRC = 13`) was published in `fcea673e`: Topic 8 “Discrete Input & Output
  Devices and General Manufacturing Measurements” by Kenneth C. Crater, PDF pp. 109–121 /
  printed pp. 103–115. From this topic onward **printed page = PDF page − 6** (Unit 7 used
  − 8). Printed pp. 101–102 are absent; PDF p. 122 is printed p. 117 and starts Topic 9, so
  printed p. 116 is absent and this unit ends at PDF p. 121 / printed p. 115. The unit covers
  8.1–8.5 and the author bio: cam-driven machines and relays, flexible actuation and sensing,
  pneumatic force and limitations, two/three/four-way and piloted valves, proportionate
  valves, motor starters, VFDs and DC motors, open-collector sourcing/sinking outputs and
  output precautions, AC outputs and triac leakage, limit switches and position sensing, RFID
  and machine vision, and remote/networked I/O.
- New files: `build/abok_ch08.py` and `build/abokfig08.py`. Equation (8-1) `F = PA` is
  displayed with its three definition lines; there are no tables. The four vector figures
  8-1–8-4 redraw the Clippard manifold/board photograph, the sourcing and sinking
  open-collector circuits, the triac/snubber/leakage circuit and the Omron limit-switch
  photograph, keeping printed labels such as `+24 V.D.C.`, `PNP TRANSISTOR`,
  `SINKING CONFIGURATION`, `R-C SNUBBER NETWORK` and `LEAKAGE PATH`. Twelve reference lines
  are retained (the IEC 61131 parent plus seven parts); the source-note box records the
  offset change, missing printed pp. 101–102 and 116, the inconsistent `▪` bullet spacing,
  `0 to ±10 VDC`, `voicecoil actuators`, both `back EMF` spellings and the reference
  punctuation.
- QA for unit 8: `work/qa_abok_fig08.py` PASS for all 4 figures; `work/qa_abok_unit08.py`
  PASS EN/VI — 4/4 XML-valid in-bounds SVGs, captions `Figure 8-` / `Hình 8-`, fig ids 1–4,
  0 tables, equation (8-1), 12 refs, 1 h2 / 1 h3 / 24 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 8 done, badge 8/39, 8 sitemap entries. `check_links.py`
  broken 0; sitemap 1,342 URLs. Live EN/VI deep URLs initially 404 from Pages negative
  caching, then returned 200 with correct localized captions and both source notes; live
  TOC rows, `8 of 39` / `8/39` badges and 8 live sitemap entries verified.
  **Next unit: 9 “Discrete and sequencing control”; survey PDF p. 122 / printed p. 117
  onward before writing.**

- Unit 9 (`PAGES_SRC = 16`) was published in `ef865637`: Topic 9 “Discrete and Sequencing
  Control” by Bob Kretschmann and Jim Christensen, PDF pp. 122–137 / printed pp. 117–132.
  From this topic onward **printed page = PDF page − 5** (Unit 8 used − 6); PDF p. 138 /
  printed p. 133 starts Topic 10. The unit covers 9.1–9.7: PLC functional structure and
  hardware/port descriptions, system-description information flow, selection criteria for
  the main processing unit and the human-machine interface, and all eight IEC 61131
  programming-language subsections with their SFC, IL, ST, ladder and FBD figures and
  application examples. Thirteen reference lines and both author bios are retained.
- New files: `build/abok_ch09.py` and `build/abokfig09.py`, produced by two parallel writers
  against a fixed `fig_f901()`–`fig_f912()` contract. The twelve vector figures redraw the
  PLC block/hardware/port diagrams, information flow, SFC editor, IL and ST code listings,
  ladder and FBD screenshots, and the three application examples, keeping printed code and
  callouts verbatim. Table 9-1 (main processing unit selection) and Table 9-2 (HMI selection)
  are localized HTML tables; there are no numbered equations. The source-note box carries
  the offset change, the trailing period in `9.4.4. Alarms`, unhyphenated `human machine
  interface` beside `Human-Machine Interface`, `IEC 61131` / `IEC 1131`, `PADT`,
  `ANSI/ISA-77.44.01 &.02-1995`, `Manual over-ride`, the Figure 9-4 `contactor` and
  `Specifications , need` quirks, inconsistent `▪` spacing, `get/put`, `two out of three`,
  `on-line/off-line`, the language list and the printed bio oddities. The survey/brief were
  corrected from eleven to twelve port definitions after the figure writer verified all
  printed rows.
- QA for unit 9: `work/qa_abok_fig09.py` PASS for all 12 figures; `work/qa_abok_unit09.py`
  PASS EN/VI — 12/12 XML-valid in-bounds SVGs, captions `Figure 9-` / `Hình 9-`, fig ids 1–12,
  2 tables, 0 equations, 13 refs, 1 h2 / 1 h3 / 26 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 9 done, badge 9/39, 8 sitemap entries. `check_links.py`
  broken 0; sitemap 1,344 URLs. Live EN/VI deep URLs initially 404 from Pages negative
  caching, then returned 200 with correct localized captions and both source notes; live
  TOC rows, `9 of 39` / `9/39` badges and 8 live sitemap entries verified.
  **Next unit: 10 “Motor and drive control”; survey PDF p. 138 / printed p. 133 onward
  before writing (title to confirm from the source).**

- Unit 10 (`PAGES_SRC = 20`) was published in `b4865e0c`: Topic 10 “Motor and Drive
  Control” by Dave Polka, PDF pp. 138–157 / printed pp. 133–152. The offset stays at
  **printed page = PDF page − 5**; PDF p. 158 / printed p. 153 starts Topic 11
  “Motion Control”. The unit covers 10.1–10.10 and every subsection: DC and AC motor
  principles and enclosures/protection/ratings, DC and AC motor types, motor selection,
  electronic DC drives, electronic AC/VFD drives, automation use of VFDs and the
  chapter summary. Nine reference lines and the singular author bio are retained.
- New files: `build/abok_ch10.py` and `build/abokfig10.py`, produced by two parallel
  writers against a fixed `fig_f1001()`–`fig_f1018()` contract. Equations (10-1)
  `N = (120 × F) / P − Slip` and (10-2) `HP = (T × N) / 5252` are displayed with
  their printed definitions. The eighteen vector figures redraw DC machine and shunt
  characteristics, exploded/cutaway induction motors, the two-pole stator, NEMA curves,
  vector flux relationships, SCR/PWM/VFD blocks, quadrant and braking diagrams, DTC,
  dynamic braking and the pumping PID application, keeping printed callouts such as
  `I F`, `I A`, `ψs`, `ψr`, `DTC™`, `IGBT's`, `Ai1`, `A12` and `250 Mg Capacity`.
  There are no tables. The source-note box carries `10.9.` with its trailing period,
  the wrapped `10.8.3` heading, inconsistent temperature notation, `NEMA MG1` /
  `NEMA MG-1`, `Amps/Field &amp; Armature`, `Torque and Flux actual valves` and the
  printed reference punctuation.
- QA for unit 10: `work/qa_abok_fig10.py` PASS for all 18 figures; `work/qa_abok_unit10.py`
  PASS EN/VI — 18/18 XML-valid in-bounds SVGs, captions `Figure 10-` / `Hình 10-`, fig ids
  1–18, 0 tables, equations (10-1)/(10-2), 9 refs, 1 h2 / 1 h3 / 44 h4, 0 CJK /
  bare `&` / Spanish / VI-in-EN prose, 39 TOC rows with 10 done, badge 10/39,
  8 sitemap entries. `check_links.py` broken 0; sitemap 1,346 URLs. Live EN/VI deep
  URLs initially 404 from Pages negative caching, then returned 200 with correct
  localized captions and both source notes; live TOC rows, `10 of 39` / `10/39` badges
  and 8 live sitemap entries verified.

- Unit 11 (`PAGES_SRC = 10`) was published in `7fee405d`: Topic 11 “Motion Control” by
  Thomas B. Bullock and Lee A. Lane, PDF pp. 158–167 / printed pp. 153–162. Printed
  pp. 163–164 are absent; PDF p.168 starts Topic 12 “Process Modeling”. The unit covers
  11.1–11.14 and all 23 numbered headings: motion-control fundamentals, feedback devices,
  actuators, motor types, controllers, servos, placement, multiple axes, leader/follower,
  interpolation, performance and conclusion, with two references and both author bios.
- New files: `build/abok_ch11.py` and `build/abokfig11.py`. The five vector figures redraw
  resolver/encoder feedback, the three-bit code disc, permanent-magnet DC and brushless AC
  motors, and the servo loop. Printed oddities retained include `Magnetorestrictive`,
  `4092` versus `4096`, `Asi`/`Devicenet` capitalization, `T=Kt*A`, `RS-274`, `0.7071`,
  `arc over` and the `30-Hertz ballpark`.
- QA for unit 11: `work/qa_abok_fig11.py` PASS for all 5 figures; `work/qa_abok_unit11.py`
  PASS EN/VI — 5/5 XML-valid in-bounds SVGs, captions `Figure 11-` / `Hình 11-`, fig ids
  1–5, 0 tables/equations, 2 refs, 1 h2 / 1 h3 / 24 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 11 done, badge 11/39, 8 sitemap entries. Live EN/VI
  deep URLs return 200; TOC rows and `11 of 39` / `11/39` badges verified.
  **Next unit: 12 “Process Modeling”, PDF p. 168 / printed p. 165 onward.**

- Unit 12 (`PAGES_SRC = 10`) was published in `57152240`: Topic 12 “Process Modeling” by
  Gregory K. McMillan, PDF pp. 168–177 / printed pp. 165–174. PDF p.178 / printed p.175
  starts Topic 13 “Advanced Process Control”. The unit covers 12.1–12.8 and the singular
  author bio: fundamentals of dynamic/steady-state model fidelity, LDE and tieback models,
  MSPC/PCA/PLS, artificial neural networks, first-principal models, capabilities and
  limitations, costs and benefits, and four references.
- New files: `build/abok_ch12.py` and `build/abokfig12.py`, built from a verified survey
  (`work/abok_ch12_survey.md`) and brief. The seven vector figures redraw the two fidelity
  models, the LDE and tieback signal paths, the 3-to-2 principal-component reduction, the
  worm plot, the one-hidden-layer neural network and the dynamic/steady-state level model.
  Printed oddities retained include `principle components`, `times constants`,
  `process principals`, `K1fb` versus `Kfb`, `Terrance` versus `Terrence`,
  `Vol. 17 No. 5`, `pp. 41 – 48`, `p. 56+` and `10-to-20%`.
- QA for unit 12: `work/qa_abok_fig12.py` PASS for all 7 figures; `work/qa_abok_unit12.py`
  PASS EN/VI — 7/7 XML-valid in-bounds SVGs, captions `Figure 12-` / `Hình 12-`, fig ids
  1–7, 0 tables/equations, 4 refs, 1 h2 / 1 h3 / 9 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 12 done, badge 12/39, 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,350 URLs. Live EN/VI deep URLs return 200 (the EN
  URL needed cache-busted retries after Pages propagation); TOC rows, `12 of 39` /
  `12/39` badges and 8 live sitemap entries verified.
  **Next unit: 13 “Advanced Process Control”, PDF p. 178 / printed p. 175 onward.**

- Unit 13 (`PAGES_SRC = 16`) was published in `fefd378b`: Topic 13 “Advanced Process
  Control” by Gregory K. McMillan, PDF pp. 178–193 / printed pp. 175–190. The printed
  page offset changes to **printed = PDF − 3** after the two missing pp.163–164;
  PDF p.194 starts Topic 14 “Control of Batch Processes”. Coverage includes 13.1–13.8
  and the singular author bio: fundamentals, four-rule fuzzy logic controller,
  adaptive PID tuning, MPC superposition and mirror-image control, RTO, capabilities
  and limitations, and costs/benefits.
- New files: `build/abok_ch13.py`, `build/abok_ch13a.py`, `build/abok_ch13b.py`,
  `build/abokfig13.py`, `build/abokfig13a.py` and `build/abokfig13b.py`, built from
  `work/abok_ch13_brief.md` and two verified page surveys. The eleven vector figures
  redraw the fuzzy membership plots and center-of-gravity result, adaptive PID blocks,
  MPC response/shift plots, the batch-reactor matrix, LP constraint polygon, virtual
  adaptation loop, full control-loop block diagram and MPC/PID trajectory comparison.
  Equations (13-1)–(13-13) and eight worked substitutions are displayed; quirks such
  as `CV_E`/`SD_E`, `minimum`/`maximum`, `Vol. 67. No. 9`, `Terrance`/`Terrence`,
  `B.S.`/`M.S.` and the condition number above 10,000 are retained.
- QA for unit 13: `work/qa_abok_fig13.py` PASS for all 11 figures; `work/qa_abok_unit13.py`
  PASS EN/VI — 11/11 XML-valid in-bounds SVGs, captions `Figure 13-` / `Hình 13-`, fig ids
  1–11, 0 tables, 21 eq blocks with numbers 13-1…13-13, 4 refs, 1 h2 / 1 h3 / 9 h4,
  0 CJK / bare `&` / Spanish / VI-in-EN prose, 39 TOC rows with 13 done, badge 13/39,
  8 sitemap entries. `check_links.py` broken 0; sitemap 1,352 URLs. Live EN/VI deep
  URLs, TOC rows, `13 of 39` / `13/39` badges and 8 live sitemap entries verified.
  **Next unit: 14 “Control of Batch Processes”, PDF p. 194 / printed p. 191 onward.**

- Unit 14 (`PAGES_SRC = 11`) was published in `61164550`: Topic 14 “Control of Batch
  Processes” by Lynn W. Craig, PDF pp. 194–204 / printed pp. 191–201. The offset stays at
  **printed page = PDF page − 3**; printed p.202 is absent and PDF p.205 / printed p.203
  starts Topic 15 “Environmental”. The unit covers 14.1–14.5 and all 13 numbered headings:
  batch-process rationale, plant configurations, batch versus continuous control, the
  ANSI/ISA-88 standard and its five principles, equipment entities and modules, recipes,
  schedules and recipe linkage, plus the singular author bio.
- New files: `build/abok_ch14.py` and `build/abokfig14.py`, produced against the verified
  `work/abok_ch14_brief.md` and `work/abok_ch14_writer_contract.md`. The four vector figures
  redraw the physical/control activity model, equipment entities, procedure model and
  recipe-to-equipment linkage, retaining printed labels such as `Process Cell`,
  `Recipe Domain`, `Equipment Phase` and `At the Phase Level`. There are no tables or
  equations. Seven reference lines are retained. Printed oddities preserved include
  `ISA-S88.01` / `ANSI/ISA-88.01-1995` / `IEC 61512-1`, `Figure 14-2.` with its terminal
  period, `V. Pillia`, `formally World Batch Forum`, bare URLs and the mixed straight and
  curly apostrophes in the author bio.
- QA for unit 14: `work/qa_abok_fig14.py` PASS for all 4 figures; `work/qa_abok_unit14.py`
  PASS EN/VI — 4/4 XML-valid in-bounds SVGs, captions `Figure 14-` / `Hình 14-`, fig ids
  1–4, 0 tables/equations, 7 refs, 1 h2 / 1 h3 / 14 h4, 0 CJK / bare `&` / Spanish /
  VI-in-EN prose, 39 TOC rows with 14 done, badge 14/39, 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,354 URLs. The first page-QA run false-failed on the
  two-line `Equipment Phase` label; the QA gate was corrected to accept the printed wrap,
  with no content change. Live EN/VI deep URLs initially 404 from Pages negative caching,
  then returned 200 with correct localized captions and both source notes; live TOC rows,
  `14 of 39` / `14/39` badges and 8 live sitemap entries verified.
  **Next unit: 15 “Environmental”; survey PDF p. 205 / printed p. 203 onward before writing.**

- Unit 15 (`PAGES_SRC = 4`) was published in `e434b27c`: Topic 15 “Environmental” by
  Ian Verhappen, PDF pp. 205–208 / printed pp. 203–206. The offset stays at
  **printed page = PDF page − 3**; PDF p. 209 / printed p. 207 starts Topic 16
  “Environmental Monitoring” by Joe Bingham. The unit covers 15.1–15.6 and all 8
  numbered headings: carrot-and-stick incentives, risk reduction, economic incentives,
  building controls, environmental control issues, accuracy, maintenance, references
  and the singular author bio.
- New files: `build/abok_ch15.py` and `build/abokfig15.py`, produced against the verified
  `work/abok_ch15_survey.md`, `work/abok_ch15_brief.md` and
  `work/abok_ch15_writer_contract.md`. The single vector figure redraws the rotated
  distribution comparison `Figure 15-1: Impact of Tighter Loop Control`, keeping the
  printed `Control or License Limit`, `Closed Loop` and `Manual` labels and no courtesy
  credit. There are no tables or equations. Three reference lines are retained.
  Printed oddities preserved include `environment controls`, the quoted terms,
  `CEMS`/`LDAR`/`EPA`/`CFR`/`SQC`, `feed stock`, `environment/envelope`,
  `maintain/verify`, reference punctuation and the author bio's missing comma after
  `Inc.`
- QA for unit 15: `work/qa_abok_fig15.py` PASS for the single figure;
  `work/qa_abok_unit15.py` PASS EN/VI — 1/1 XML-valid in-bounds SVG, caption
  `Figure 15-` / `Hình 15-`, fig id 1, 0 tables/equations, 3 refs, 1 h2 / 1 h3 /
  9 h4, 0 CJK / bare `&` / Spanish / VI-in-EN prose, 39 TOC rows with 15 done,
  badge 15/39, 8 sitemap entries. `check_links.py` broken 0; sitemap 1,356 URLs.
  Live EN/VI deep URLs initially 404 from Pages negative caching, then returned 200
  with correct localized captions and both source notes; live TOC rows,
  `15 of 39` / `15/39` badges and 8 live sitemap entries verified.
  **Next unit: 16 “Environmental Monitoring”; survey PDF p. 209 / printed p. 207
  onward before writing.**

- Unit 16 (`PAGES_SRC = 9`) was published in `36a8ff6f`: Topic 16 “Environmental
  Monitoring” by Joe Bingham, PDF pp. 209–217 / printed pp. 207–215, with the
  offset unchanged at **printed = PDF − 3**. PDF p. 218 / printed p. 216 starts
  Topic 17 “Building Automation”. The unit covers 16.1–16.14, 16.4.1–16.4.4,
  16.4.4.1/16.4.4.2/16.4.4.3/16.4.4.4/16.4.4.6 (the printed numbering skips
  16.4.4.5), and the singular author bio. All 16 Topic Highlights items are
  present; five of them are indented in print and the source note records that.
- New files: `build/abok_ch16.py`, `build/abok_ch16a.py`, `build/abok_ch16b.py`
  and `build/abokfig16.py`, produced against the verified
  `work/abok_ch16_survey.md`, `work/abok_ch16_brief.md` and
  `work/abok_ch16_writer_contract.md`. Five vector figures redraw the CEMS
  enclosure (eleven verbatim labels), heated sample probe, sample bundle
  cross-section (eight verbatim labels), multi-pollutant analyser and source test
  van; the three photographed figures carry no invented labels. The unnumbered
  `BAF = 1 + |d| / |CEM|` equation and eight reference lines are retained.
  Printed oddities preserved or documented include `its affects`, `HMI’s`,
  `measurement call`, the duplicated `fuel temperature`, `you RFP`,
  `than the parameter fails`, `Figure16-3:`, the missing 16.4.4.5 and the
  mixed-case reference URLs.
- QA for unit 16: `work/qa_abok_fig16.py` PASS (5/5 figures);
  `work/qa_abok_unit16.py` PASS EN/VI — 5/5 XML-valid in-bounds SVGs, localized
  captions, fig ids 1–5, 1 unnumbered equation, 8 refs, 1 h2 / 1 h3 / 24 h4,
  0 tables / CJK / bare `&` / Spanish / VI-in-EN prose, 39 TOC rows with 16 done,
  badge 16/39, 8 sitemap entries. `check_links.py` broken 0; sitemap 1,358 URLs.
  Live EN/VI deep URLs, TOC rows, `16 of 39` / `16/39` badges, captions, source
  notes, equation and 8 sitemap entries verified 200 after Pages propagation.
  **Next unit: 17 “Building Automation”; survey PDF p. 218 / printed p. 216
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Units 17–18, 2026-12-01

- Unit 17 “Building Automation” by Ken Sinclair was published in `51f67801`:
  PDF pp. 218–227 / printed pp. 217–226 (`PAGES_SRC = 10`). The offset shifts
  here to **printed = PDF − 1** and printed pp. 227–228 are absent. The unit
  carries three vector figures, the 49-row Table 17-1 points list, six topic
  highlights, no equations and no numbered reference list.
- Unit 18 “Alarm Management” by Nick Sands was published in `c2daa8f1`:
  PDF pp. 228–234 / printed pp. 229–235 (`PAGES_SRC = 7`), with the offset
  still at **printed = PDF − 1** and PDF p.235 jumping to printed p.237 to open
  Topic 19 “Reliability”. The unit covers 18.1–18.5, all 13 topic highlights,
  four tables (two unnumbered examples plus Tables 18-1 and 18-2), six numbered
  references and the singular author bio. There are no figures and no equations.
- New files: `build/abok_ch18.py`, `build/abok_tbl181.py`,
  `work/abok_ch18_survey.md`, `work/abok_ch18_brief.md` and
  `work/qa_abok_unit18.py`. Printed quirks retained or documented include
  `$13B USD`, `malfunction of abnormal condition`, `INWC`, `Yellow Diamond`,
  `First-out (First-up)`, `more than 10 alarms per 10 minutes`,
  `Rate of alarms greater than 10/minute.`, EEMUA Publication 191,
  `they are sometime used as a layer of protection`, the BPCS limit of 10 and
  `Sections 9.4.2 and 9.4.3.` The bilingual tables preserve every code, unit
  and threshold from the printed pages.
- QA for unit 18: `work/qa_abok_unit18.py` PASS EN/VI — 4 tables / 28 rows,
  2 numbered captions, 16 `h4`, 1 `h2`/`h3`, 6 refs, 0 figures / equations /
  CJK / bare `&` / Spanish / VI-in-EN, 39 TOC rows with 18 done, badge 18/39,
  8 sitemap entries. `check_links.py` broken 0; sitemap 1,362 URLs.
  Live TOC and catalog pages returned 200; the two new chapter deep URLs were
  still negative-cached 404 at the first check and then returned 200 on
  retry, with the localized titles, both numbered table captions, the author
  bio and the sitemap entry all verified live.
  **Next unit: 19 “Reliability”; survey PDF p. 235 / printed p. 237 onward
  before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 19, 2026-12-01

- Unit 19 “Reliability” by William Goble was published in `c76d6f11`:
  PDF pp. 235–247 / printed pp. 237–249 (`PAGES_SRC = 13`). The offset changes
  to **printed = PDF + 2**; printed p.250 is absent and PDF p.248 / printed
  p.251 opens Topic 20 “Process Safety and Safety Instrumented Systems”.
- Coverage includes all eight topic highlights, 19.1–19.10, eight vector
  figures, four tables, 17 numbered equations plus three unnumbered displayed
  equations, four numbered references and the singular author bio.
- New files: `build/abok_ch19.py`, `build/abok_ch19a.py`,
  `build/abok_ch19b.py`, `build/abokfig19_a.py`, `build/abokfig19_b.py`,
  `build/abok_tbl191.py`, `work/abok_ch19_survey.md`,
  `work/abok_ch19_brief.md`, `work/qa_abok_fig19.py` and
  `work/qa_abok_unit19.py`. Printed quirks retained or documented include the
  exponent inconsistency `e^(λt) = 1 + λt` immediately after
  `Substituting –λt for x`, `system reliability is 0.95"`, the `35 years`
  against `300 years` MTTF anecdote, `one's complement`, Dr. Julia V.
  Bukowski's periodic impulse function, the table footnotes
  `* unpredictable - assume worst case`, and the reference punctuation quirks.
- QA for unit 19: `work/qa_abok_fig19.py` PASS (8/8 XML-valid, in-bounds,
  non-overlapping vector figures); `work/qa_abok_unit19.py` PASS EN/VI — 8
  figures, 4 tables / 42 rows, 21 equation blocks with numbered equations
  19-1…19-17, 11 `h4`, 1 `h2`/`h3`, 4 refs, 0 CJK / bare `&` / Spanish /
  VI-in-EN, 39 TOC rows with 19 done, badge 19/39, 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,364 URLs.
  Live TOC and catalog pages returned 200; the two new chapter deep URLs were
  still negative-cached 404 at the first check and then returned 200 on retry,
  with localized titles, figure/table captions, equations and the author bio
  verified live.
  **Next unit: 20 “Process Safety and Safety Instrumented Systems”; survey
  PDF p. 248 / printed p. 251 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 20, 2026-12-01

- Unit 20 “Process Safety and Safety Instrumented Systems” by Paul Gruhn was
  published in `4a079593`: PDF pp. 248–259 / printed pp. 251–262
  (`PAGES_SRC = 12`). The offset is **printed = PDF + 3**; printed p.250 is
  absent and PDF p.260 / printed p.263 begins Topic 21 “Electrical
  Installations”.
- Coverage includes four topic highlights, 20.1–20.8.4 (22 numbered headings
  plus the author bio), three vector figures, two tables, one unnumbered
  risk-reduction equation, 18 references in four subsections, and the nine
  Key Points and five Rules of Thumb lists.
- New files: `build/abok_ch20.py`, `build/abok_ch20a.py`, `build/abok_ch20b.py`,
  `build/abokfig20.py`, `build/abok_tbl201.py`, `work/abok_ch20_survey.md`,
  `work/abok_ch20_brief.md`, `work/qa_abok_fig20.py` and
  `work/qa_abok_unit20.py`. Printed quirks retained or documented include
  `Hazard &amp; Risk Analysis`, `SIS Design &amp; Engineering`, the Trevor
  Kletz quote, OSHA 29 CFR 1910.119, the LOPA example ending at 1/10,000 and
  SIL 1, `KISS`, TT2301/XV5301/XV5302, prefix decimals in Table 20-1, the ten
  Table 20-2 notes with `1oo2`/`2oo3`, `ASM®`, `TÜV` and the four reference
  subsections.
- QA for unit 20: `work/qa_abok_fig20.py` PASS (3/3 XML-valid, in-bounds,
  non-overlapping vector figures); `work/qa_abok_unit20.py` PASS EN/VI — 3
  figures, 2 tables / 9 rows, 1 equation, 23 `h4`, 1 `h2`/`h3`, 4 reference
  lists / 18 items, 0 CJK / bare `&` / Spanish / VI-in-EN, 39 TOC rows with
  20 done, badge 20/39, 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,366 URLs.
  Live TOC and catalog pages returned 200; the two new chapter deep URLs were
  still negative-cached 404 at the first check and then returned 200 on retry,
  with localized titles, figure/table captions, the equation strip and the
  author bio verified live.
  **Next unit: 21 “Electrical Installations”; survey PDF p. 260 / printed
  p. 263 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 21, 2026-12-01

- Unit 21 “Electrical Installations” by Victor Maggioli Sr., Graham Elvis and
  Lawrence (Larry) M. Thompson was published in `602b4337`: PDF pp. 260–278 /
  printed pp. 263–281 (`PAGES_SRC = 19`). The offset stays at printed = PDF + 3;
  printed p.282 is absent and PDF p.279 / printed p.283 opens Topic 22 “Safe use
  and application of electrical apparatus”.
- Coverage includes twelve topic highlights ending with “It depends upon the
  application.”, 21.1–21.12 (48 numbered headings plus three author bios under
  `About the Authors` = 49 `h4`), ten vector figures, three tables, fourteen
  references (5 ISA / 6 IEEE / 2 NFPA / 1 Other) and no equations. Printed
  quirks retained or documented include the escaped byline ampersand, the
  dropped `21.` prefix in `2.11.3.3` and `2.11.3.4`, 25/10/5 ohms, 3 m (10 ft)
  triads, the 1 MHz single/multiple-point rule, 60dB/80dB shield attenuation,
  `>5nS`/`&lt;5nS` TVSS response times, `0.1500 HP`, offline 4 ms and 90V/120V,
  NEMA Types 4/4X/6P/7/8/9/10, the fuse rejection fractions and GFCI 4 mA/10 mA.
- New files: `build/abok_ch21.py`, `abok_ch21a.py`, `abok_ch21b.py`,
  `abok_ch21c.py`, `abokfig21_a.py`, `abokfig21_b.py`, `abok_tbl211.py`,
  `work/abok_ch21_survey.md`, `work/abok_ch21_brief.md`,
  `work/qa_abok_fig21.py` and `work/qa_abok_unit21.py`.
- QA for unit 21: `work/qa_abok_fig21.py` PASS (10/10 XML-valid, in-bounds,
  non-overlapping vector figures); `work/qa_abok_unit21.py` PASS EN/VI — 10
  figures, 3 tables / 39 rows, 0 equations, 49 `h4`, 1 `h2`/`h3`, 4 reference
  lists / 14 items, 0 CJK / bare `&` / Spanish / VI-in-EN, 39 TOC rows with
  21 done, badge 21/39, 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,368 URLs. Live TOC and catalog pages returned 200; the two new
  chapter deep URLs were negative-cached 404 at the first check and then
  returned 200 on retry, with localized titles, all ten figure captions, three
  table captions, the dropped heading numbers, reference groups and three
  author bios verified live.
  **Next unit: 22 “Safe use and application of electrical apparatus”; survey
  PDF p. 279 / printed p. 283 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 22, 2026-12-01

- Unit 22 “Safe Use and Application of Electrical Apparatus” by Ernie Magison
  was published in `20d30785`: PDF pp. 279–292 / printed pp. 283–296
  (`PAGES_SRC = 14`). The offset changes to printed = PDF + 4; printed p.282 is
  absent after Unit 21 and PDF p.293 / printed p.299 opens Topic 23 “Digital
  Communications” (printed pp.297–298 absent).
- Coverage includes three topic highlights, 22.1–22.5 (9 numbered headings plus
  the author bio = 10 `h4`), three vector figures, six tables (four numbered,
  plus the material-group equivalence box and the temperature-class table),
  twenty references in five lists and no equations. Printed quirks retained or
  documented include `Group A –Acetylene`, `Material group IIA - equivalent to
  Group D`, `Class I. Zone 2, IIA, T6`, `of by damage`, `etc..`, `ao ignition`,
  `Class I, Zones 0, 1 &amp; 2`, 30V AC / 42.4V peak / 60V DC, ia factors
  1.5/1.5/1.0, 40 microjoules, `Ex d e mb IIC, T4`, the acknowledgment to
  William G. Lawrence, P.E., FM Approvals, and 4 ISA / 4 IEC / 6 NFPA / 3
  websites / 3 books references.
- New files: `build/abok_ch22.py`, `abok_ch22a.py`, `abok_ch22b.py`,
  `abokfig22.py`, `abok_tbl221.py`, `work/abok_ch22_survey.md`,
  `work/abok_ch22_brief.md`, `work/extract_render_abok22.py`,
  `work/qa_abok_fig22.py` and `work/qa_abok_unit22.py`.
- QA for unit 22: `work/qa_abok_fig22.py` PASS (3/3 XML-valid, in-bounds,
  non-overlapping vector figures); `work/qa_abok_unit22.py` PASS EN/VI — 3
  figures, 6 tables / 44 rows, 0 equations, 10 `h4`, 1 `h2`/`h3`, 5 reference
  lists / 20 items, 0 CJK / bare `&` / Spanish / VI-in-EN, 39 TOC rows with
  22 done, badge 22/39, 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,370 URLs. Note that two `Division 1`/`Division 2` rows in Table
  22-1 are group-header rows (`<tr class="grp">`), so the QA counts `<tr`
  rather than literal `<tr>`. Live TOC and catalog pages returned 200; the two
  new chapter deep URLs were negative-cached 404 at the first check and then
  returned 200 with cache-busting queries, with localized titles, three figure
  captions, six table captions, all marking examples, reference groups and the
  author bio verified live.
  **Next unit: 23 “Digital Communications”; survey PDF p. 293 / printed p. 299
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 23, 2026-12-01

- Unit 23 “Digital Communications” by Dick Caro and Tom Phinney was published in
  `7780d848`: PDF pp. 293–306 / printed pp. 299–312 (`PAGES_SRC = 14`). The
  offset changes to printed = PDF + 6; printed pp. 297–298 are absent after
  Unit 22, and PDF p.307 / printed p.313 opens Topic 24 “Industrial Networks”.
- Coverage: five topic highlights (including `Bibliography`, omitting
  `Introduction`), 25 numbered sections 23.1–23.6 plus the two-author bio
  (26 `h4` per language), eight vector figures, two tables, three bibliography
  entries in one list and no equations. Printed quirks kept or documented:
  `5BaseT Ethernet`, EtherNet/IP port `44418`, `Worldwide Web http`,
  `Universal Datagram Protocol`, `Dynamic Host Communications Protocol`,
  `Wireless Protected Access`, `Ed. 1.0 b:2005`, `International
  Electrotechnical Committee`, `between two IP address`, and the escaped
  `Standards &amp; Practices`.
- New files: `build/abok_ch23.py`, `abok_ch23a.py`, `abok_ch23b.py`,
  `abokfig23.py`, `abok_tbl231.py`, `work/extract_render_abok23.py`,
  `work/abok_ch23_text.txt`, `work/abok_ch23_brief.md`,
  `work/qa_abok_fig23.py` and `work/qa_abok_unit23.py`.
- QA: `work/qa_abok_fig23.py` PASS (8/8 XML-valid, in-bounds, non-overlapping
  figures); `work/qa_abok_unit23.py` PASS EN/VI — 8 figures, 2 tables / 13
  `<tr>`, 0 equations, 26 `h4`, 1 reference list / 3 items, 5 highlights,
  0 CJK / bare `&` / Spanish / VI-in-EN, badge 23/39 and 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,372 URLs. TOC rows 39, done rows 23.
  **Next unit: 24 “Industrial Networks”; survey PDF p.307 / printed p.313
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 24, 2026-12-01

- Unit 24 “Industrial Networks” by Tom Phinney and Dick Caro was published in
  `63eae9f8`: PDF pp. 307–325 / printed pp. 313–331 (`PAGES_SRC = 19`). The
  offset stays at printed = PDF + 6; printed p.332 is absent and PDF p.326 /
  printed p.333 opens Topic 25 “Manufacturing Execution Systems &amp; Business
  Integration”.
- Coverage: 16 topic highlights, 27 numbered sections 24.1–24.3 plus the
  two-author bio (28 `h4` per language), 13 vector figures, three tables
  (35 rows), eight bibliography entries in one numbered list and no equations.
  Printed quirks kept or documented include `Hunk 1 (H1)` / `Hunk 2 (H2)`,
  `Profibus PD/PA Coupler`, `User Datagram Protocol`, `Gerätestammdaten`,
  `ISO 3309- HDLC`, `IEEE802.3`, `Modbus+ (Plus)`, the empty first cell in
  Table 24-1 row 2, `Profile 1:` … `Profile 4:`, the `(Chicken Foot)` suffix
  only on Figure 24-8, and the escaped `Standards &amp; Practices`.
- New files: `build/abok_ch24.py`, `abok_ch24a.py`, `abok_ch24b.py`,
  `abok_ch24c.py`, `abokfig24.py`, `abok_tbl241.py`,
  `work/extract_render_abok24.py`, `work/abok_ch24_text.txt`,
  `work/abok_ch24_brief.md`, `work/qa_abok_fig24.py` and
  `work/qa_abok_unit24.py`.
- QA: `work/qa_abok_fig24.py` PASS (13/13 XML-valid, in-bounds,
  non-overlapping figures); `work/qa_abok_unit24.py` PASS EN/VI — 13 figures,
  3 tables / 35 `<tr>`, 0 equations, 28 `h4`, 1 reference list / 8 items,
  16 highlights, 0 CJK / bare `&` / Spanish / VI-in-EN, badge 24/39 and
  8 sitemap entries. `check_links.py` broken 0; sitemap 1,374 URLs. TOC rows
  39, done rows 24.
  **Next unit: 25 “Manufacturing Execution Systems &amp; Business
  Integration”; survey PDF p.326 / printed p.333 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 25, 2026-12-01

- Unit 25 “Manufacturing Execution Systems &amp; Business Integration” by
  Dennis Brandl was published in `493d3e0a`: PDF pp. 326–333 / printed
  pp. 333–340 (`PAGES_SRC = 8`). The offset changes to **printed = PDF + 7**;
  printed p.332 is absent and PDF p.334 / printed p.341 opens Topic 26
  “System and Network Security”.
- Coverage: 13 topic highlights (items 5–11 indented under item 4), 16
  numbered sections 25.1–25.8.1 plus the author bio (17 `h4` per language),
  3 vector figures, no tables or equations, 6 references in 25.8 plus 2
  practical references in 25.8.1 (two separate lists), and one bio. Printed
  quirks kept or documented: `four rules` followed by five a–e conditions,
  `ANSI/ISA-95.00.02-2001` in the body versus `-2000` in the references,
  `Enterprise-Control` versus `Enterprise/Control`, `Level 3-4` with a
  hyphen, `sometime referred to`, `Kanbans`, `BR&amp;L`, `Carnegie-Mellon`,
  and the three verbatim level time frames.
- New files: `build/abok_ch25.py`, `abok_ch25a.py`, `abok_ch25b.py`,
  `abokfig25.py`, `work/extract_render_abok25.py`, `work/abok_ch25_text.txt`,
  `work/abok_ch25_brief.md`, `work/qa_abok_fig25.py` and
  `work/qa_abok_unit25.py`.
- QA: `work/qa_abok_fig25.py` PASS (3/3 XML-valid, in-bounds,
  non-overlapping figures); `work/qa_abok_unit25.py` PASS EN/VI — 3 figures,
  0 tables, 0 equations, 17 `h4`, 13 highlights, 2 reference lists / 8 items,
  0 CJK / bare `&` / Spanish / VI-in-EN, badge 25/39 and 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,376 URLs. TOC rows 39, done rows 25.
  **Next unit: 26 “System and Network Security”; survey PDF p.334 /
  printed p.341 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 26, 2026-12-01

- Unit 26 “System and Network Security” by Robert C. Webb was published in
  `215aadb1`: PDF pp. 334–343 / printed pp. 341–350 (`PAGES_SRC = 10`). The
  offset stays at printed = PDF + 7; no page is missing, and PDF p.344 /
  printed p.351 opens Topic 27 “Operator Interface”.
- Coverage: 4 topic highlights, 27 numbered sections (26.1–26.5, including
  26.1.1–2, 26.2.1–13 and 26.3.1–7) plus the author bio (28 `h4` per
  language), **no figures, no tables and no equations**, six numbered
  footnotes rendered as bilingual `note()` blocks with stable `<sup>` markers,
  2 references in one `refs()` list and one bio. Printed quirks kept or
  documented include `principals`, `how they will coordination`, `and or`,
  `incapable to doing what is needed`, the em/en/spaced-hyphen dash
  distinctions, `Role Based`, `Post Installation`, `Finalize &amp; Implement
  Operational Security Measures`, ANSI/ISA-TR99.00.01/02-2004, ISA SP99 and
  CIDX.
- New files: `build/abok_ch26.py`, `abok_ch26a.py`, `abok_ch26b.py`,
  `work/extract_render_abok26.py`, `work/abok_ch26_text.txt`,
  `work/abok_ch26_brief.md` and `work/qa_abok_unit26.py`. No figure or table
  module was created.
- QA: `work/qa_abok_unit26.py` PASS EN/VI — 0 figures, 0 tables, 0 equations,
  28 `h4`, 4 highlights, 6 footnote markers/labels in order, 1 reference list
  / 2 items, 0 CJK / bare `&` / Spanish / VI-in-EN, badge 26/39 and 8 sitemap
  entries. `check_links.py` broken 0; sitemap 1,378 URLs. TOC rows 39, done
  rows 26.
  **Next unit: 27 “Operator Interface”; survey PDF p.344 / printed p.351
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 27, 2026-12-01

- Unit 27 “Operator Interface” by Jonas Berge was published in
  `30517d1b`: PDF pp. 344–354 / printed pp. 351–361 (`PAGES_SRC = 11`).
  The offset remains printed = PDF + 7; printed p.362 is absent and PDF
  p.355 / printed p.363 opens Topic 28 “Data Management”. No page is
  missing inside the unit span.
- Coverage: 6 topic highlights, 40 numbered sections (27.1–27.8 with
  27.2.1–11, 27.3.1–6, 27.4.1–7, 27.5.1–5, 27.7.1–3) plus the author bio
  (41 `h4` per language), **10 vector figures** (nine redrawn software
  screenshots plus one ergonomic drawing), **no tables, no equations and
  no footnotes**, and 6 references in a single `refs()` list. All source
  credits (`Screenshot: Wonderware InTouch`, `Screenshot: Software Toolbox
  Symbol Factory`, `Screenshot: SMAR SYSTEM302` ×7, `Courtesy: Evans
  Console`) are retained verbatim. Printed quirks preserved include
  `OLE_DB`, `OPC-XML-DA`, `Advanced and generic reporting`, `Distributing
  reports`, `a luminance equal to one lumen per square meter`, the two
  distinct EEMUA names, `EC-MK-WP-ECC–V1.0` (en dash) versus
  `EC-MK-WP-EP-1.2` (hyphens), `Publication No.191`, `Smar's`,
  `16 colors`, `500-1,000 lux`, 10 alarms / 10 minutes and the 10%/20%
  ceilings. The EEMUA attribute list is a hanging text list, not a table.
- New files: `build/abok_ch27.py`, `abok_ch27a.py`, `abok_ch27b.py`,
  `abok_ch27c.py`, `abokfig27.py`, `work/extract_render_abok27.py`,
  `work/abok_ch27_text.txt`, `work/abok_ch27_brief.md`,
  `work/qa_abok_fig27.py` and `work/qa_abok_unit27.py`.
- QA: `work/qa_abok_fig27.py` PASS (10/10 XML-valid, in-bounds,
  non-overlapping vectors); `work/qa_abok_unit27.py` PASS EN/VI — 10
  figures, 0 tables, 0 equations, 41 `h4`, 6 highlights, 1 ref list / 6
  items, 0 CJK / bare `&` / Spanish / VI-in-EN, badge 27/39 and 8 sitemap
  entries. `check_links.py` broken 0; sitemap 1,380 URLs. TOC rows 39,
  done rows 27. Live EN/VI deep URLs initially 404 from Pages negative
  caching, then both returned 200 with 10 localized captions each; live
  TOC rows, `27 of 39` / `27/39` catalog badges and live sitemap entries
  verified.
  **Next unit: 28 “Data Management”; survey PDF p.355 / printed p.363
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 28, 2026-12-01

- Unit 28 “Data Management” by Diana C. Bouchard was published in
  `cf8c5c74`: PDF pp. 355–364 / printed pp. 363–372 (`PAGES_SRC = 10`).
  The offset changes from printed = PDF + 7 to **printed = PDF + 8**;
  printed p.362 is absent and PDF p.365 / printed p.373 begins Topic 29
  “Software” by Jonas Berge. No page is missing inside the unit span.
- Coverage: 6 topic highlights, 15 numbered sections 28.1–28.15 plus the
  author bio (16 `h4` per language), 10 vector figures (database structures,
  an entity-relationship diagram, an SQL query and report screen, compression
  deadband, transaction/master files, sort results, data-quality aspects and
  common data problems), no tables, no equations and no footnotes, seven
  bibliography entries in one list and one author bio. Figure 28-9 has a
  table-like body but remains a printed figure, so no HTML table was emitted.
- Printed quirks kept or documented include the SQL expansion “Standard
  Query Language”, curly quotes around `%Coriolis` and `%Acid`, the unclosed
  parenthesis and `< 10000;` in the query, `such are Oracle` in 28.11,
  `“expiry date”`, the 10-minute sampling / 10%-volume values, the four
  data-quality categories and all their dimensions, the `28295`–`31110`
  record keys, and every year/volume/issue/page detail in the seven
  references. Running heads and the new +8 offset are recorded in the
  bilingual source note.
- New files: `build/abok_ch28.py`, `abok_ch28a.py`, `abok_ch28b.py`,
  `abok_ch28c.py`, `abokfig28.py`, `work/extract_render_abok28.py`,
  `work/abok_ch28_text.txt`, `work/abok_ch28_brief.md`,
  `work/qa_abok_fig28.py` and `work/qa_abok_unit28.py`.
- QA: `work/qa_abok_fig28.py` PASS (10/10 XML-valid, in-bounds,
  non-overlapping figures); `work/qa_abok_unit28.py` PASS EN/VI — 10 figures,
  0 tables, 0 equations, 16 `h4`, 6 highlights, 1 reference list / 7 items,
  0 CJK / bare `&` / Spanish / VI-in-EN, badge 28/39 and 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,382 URLs. TOC rows 39, done rows 28.
  The Spanish guard initially flagged the bibliography author “S. H. Son”;
  the QA gate now whitelists that proper name without altering the source.
  **Next unit: 29 “Software”; survey PDF p.365 / printed p.373 onward before
  writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 29, 2026-12-01

- Unit 29 “Software” by Jonas Berge was published in
  `5849a164`: PDF pp. 365–374 / printed pp. 373–382 (`PAGES_SRC = 10`).
  The offset stays at **printed = PDF + 8**; PDF p.375 / printed p.383
  begins Topic 30 “Custom Software” by Dick Caro. No page is missing
  inside the unit span.
- Coverage: 7 topic highlights, 35 numbered headings 29.1–29.9 including
  subsections plus the author bio (36 `h4` per language), 6 vector figures
  (the open information architecture and software backplane diagrams,
  an ICONICS Modbus OPC server configurator, SMAR OPC diagnostics,
  ExperTune auto-tuning and a GE Fanuc iFix electronic-signature dialog),
  no tables, no equations and no footnotes, two bibliography entries in
  one list and one author bio.
- Printed quirks kept or documented include `Benefits, Savings &amp;
  Doubts`, `OLE_DB`, `OPC-A&amp;E`, `OPC-Data eXchange (DX)`,
  `OPC-Unified Architecture (UA)`, `Open DataBase Connectivity`,
  `eXtensible Markup Language (XML)`, `De-Militarized Zone (DMZ)`,
  `21CFR11`, `FOUNDATION™ Fieldbus`, `PLC+HMI`, `OPC “software
  backplane”`, `fault-tolerant servers` in 29.2.4 versus `fault tolerant
  server` in 29.8.1, the OPC-A&amp;E severity/condition/occurrence
  terminology, the lowercase `marketing society` and award wording in
  this unit's bio, and all four source credits (`Screenshot: ICONICS
  Modbus OPC server`, `Screenshot: SMAR SYSTEM302`, `Courtesy ExperTune`
  without a colon, `Screenshot: GE Fanuc iFix`).
- New files: `build/abok_ch29.py`, `abok_ch29a.py`, `abok_ch29b.py`,
  `abok_ch29c.py`, `abokfig29.py`, `work/extract_render_abok29.py`,
  `work/abok_ch29_text.txt`, `work/abok_ch29_brief.md`,
  `work/qa_abok_fig29.py` and `work/qa_abok_unit29.py`.
- QA: `work/qa_abok_fig29.py` PASS (6/6 XML-valid, in-bounds,
  non-overlapping figures); `work/qa_abok_unit29.py` PASS EN/VI — 6
  figures, 0 tables, 0 equations, 36 `h4`, 7 highlights, 1 reference
  list / 2 items, 0 CJK / bare `&` / Spanish / VI-in-EN, badge 29/39 and
  8 sitemap entries. `check_links.py` broken 0; sitemap 1,384 URLs. TOC
  rows 39, done rows 29. The figure writer's first draft briefly had a
  malformed helper definition, which was corrected before the build.
  **Next unit: 30 “Custom Software”; survey PDF p.375 / printed p.383
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 30, 2026-12-01

- Unit 30 “Custom Software” by Richard “Dick” Caro was published in
  `3b152112`: PDF pp. 375–379 / printed pp. 383–387 (`PAGES_SRC = 5`).
  The offset is printed = PDF + 8 inside the unit, but the supplied PDF
  then jumps to printed p.391 at PDF p.380: **printed pp.388–390 are
  absent from the source**. Unit 30 ends cleanly on printed p.387 with
  references and the author bio, so no MISSING PAGE placeholder was
  emitted; the gap is documented in the bilingual source note.
- Coverage: 5 topic highlights, 7 numbered sections 30.1–30.7 with no
  numbered subsections plus the author bio (8 `h4` per language), no
  figures, one table (Table 30-1, 8 language rows), no equations and no
  footnotes, one W3C reference and one author bio.
- Printed quirks kept or documented include the broken cross-reference
  `paragraph 30.2.1`, `Java Script` in the table versus `JavaScript` in
  prose, `Visual Basic.net` versus `Visual Basic.NET`, `C# (C-Sharp)`,
  `see-sharp`, `XHTML (extended HTML.)`, `Microsoft Window’s platforms`,
  `Macromedia DreamWeaver`, `Sun Microsystems`, the quoted `“outsourcing.”`
  and `“independent”`, the `“5.25.aa”` revision example, and the bio's
  `BS ChE`, `MS ChE`, `ISA SP50`, `ISA/ANSI-50.02`, `IEC 61158` and
  `Life-Fellow`.
- New files: `build/abok_ch30.py`, `abok_ch30a.py`, `abok_ch30b.py`,
  `abok_tbl301.py`, `work/extract_render_abok30.py`,
  `work/abok_ch30_text.txt`, `work/abok_ch30_brief.md` and
  `work/qa_abok_unit30.py`. No figure module or figure QA was needed.
- QA: `work/qa_abok_unit30.py` PASS EN/VI — 0 figures, 1 table / 9 `<tr>`,
  0 equations, 8 `h4`, 5 highlights, 1 reference list / 1 item, 0 CJK /
  bare `&` / Spanish / VI-in-EN, badge 30/39 and 8 sitemap entries.
  `check_links.py` broken 0; sitemap 1,386 URLs. TOC rows 39, done rows
  30. The QA gate was narrowed so the source note's explanatory
  “no MISSING PAGE placeholder is emitted” sentence is not mistaken for
  a real placeholder.
  **Next unit: 31 “Operator Training”; survey PDF p.380 / printed p.391
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 31, 2026-12-01

- Unit 31 “Operator Training” by Joseph A. Ruder was published in
  `63052902`: PDF pp. 380–385 / printed pp. 391–396 (`PAGES_SRC = 6`).
  The offset changes from printed = PDF + 8 to **printed = PDF + 11**;
  the three printed pages missing from the previous unit are absorbed
  here. PDF p.386 / printed p.397 begins Topic 32 “Checkout, System
  Testing, and Startup” by Michael Cable. No page is missing inside
  the unit span.
- Coverage: 4 topic highlights, 16 numbered headings 31.1–31.6 with
  subsections plus the author bio (17 `h4` per language), no figures,
  one table (Table 31-1, 7 operating modes), no equations and no
  footnotes, four bibliography entries in one list and one author bio.
- Printed quirks kept or documented include the table's full ARC credit
  with `ARC Insight # 2005 –21MPH` versus `#2005-21MPH` in reference 1,
  the OJT/CBT/CR legend, the space before every `%`, the en-dash Startup
  and hyphenated Shutdown labels, `Both can to be used`, `help students
  retained`, `hard to put hard numbers`, the six adult-memory
  percentages, the quoted `“train the trainer”`, `“Click and Drag”`,
  `“unlearning”`, `“human touch”`, `“virtual plant”`, `“tie back”`,
  `“what if”` and `“steady state”`, and the bio's `Nestlé Purina
  PetCare`, `E&amp;I engineer`, `Fisher-Provox`, `advance control
  workshops` and `Principal Control engineer`.
- New files: `build/abok_ch31.py`, `abok_ch31a.py`, `abok_ch31b.py`,
  `abok_tbl311.py`, `work/extract_render_abok31.py`,
  `work/abok_ch31_text.txt`, `work/abok_ch31_brief.md` and
  `work/qa_abok_unit31.py`. No figure module or figure QA was needed.
- QA: `work/qa_abok_unit31.py` PASS EN/VI — 0 figures, 1 table / 8
  `<tr>`, 0 equations, 17 `h4`, 4 highlights, 1 reference list / 4
  items, 0 CJK / bare `&` / Spanish / VI-in-EN, badge 31/39 and 8
  sitemap entries. `check_links.py` broken 0; sitemap 1,388 URLs. TOC
  rows 39, done rows 31. The VI-leakage gate was taught to whitelist
  the company proper name `Nestlé`. Module A initially had unescaped
  quotation marks and was corrected before the build.
  **Next unit: 32 “Checkout, System Testing, and Startup”; survey PDF
  p.386 / printed p.397 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 32, 2026-12-02

- Unit 32 “Checkout, System Testing, and Startup” by Michael Cable was
  published in `7aab18ff`: PDF pp. 386–397 / printed pp. 397–408
  (`PAGES_SRC = 12`). The offset stays **printed = PDF + 11**; PDF
  p.398 / printed p.409 opens Topic 33 “Troubleshooting” by William L.
  Mostia, Jr. No page is missing inside the unit span.
- Coverage: 6 topic highlights, 17 numbered headings 32.1–32.8 with
  subsections plus the author bio (18 `h4` per language), Figure 32-1
  redrawn as a bilingual four-lane vector flowchart, Table 32-1 with
  eight columns and 27 instrument rows across two printed pages, no
  equations or footnotes, six bibliography entries in one list and one
  author bio.
- The partial production left over from an interrupted run was completed:
  `build/abokfig32.py`, `abok_tbl321.py` and `abok_ch32a.py` were
  validated and reused; the figure module needed a `FIGS` registry and
  decorator before QA. New files: `build/abok_ch32.py`,
  `build/abok_ch32b.py`, `work/qa_abok_fig32.py` and
  `work/qa_abok_unit32.py`.
- Printed quirks kept or documented include `should be testing using
  simulations`, `such a fingerprint`, `the loops components are
  communicating`, `The most efficient use of resources for is to
  verify`, the FAT bullet `•P&amp;IDs` with no space after the bullet,
  `Taken adequate precautions`, `breech system integrity`,
  `Calibration procedure exist?`, `topics 32-1 and 32-2`,
  `A Technicians Guide` in reference 5 against `A Technician Guide`
  in reference 1 and in the bio, `N/A (unless alarmed)`, `B, F`,
  the lowercase `valve` in `Compressed Air Relief valve`, and all
  temperature/current values (`0-100°C`, `4-20 mA`, `0-150°C`, `40ºC`,
  `80ºC`, `0 psig`, `30 volts`).
- QA: `work/qa_abok_fig32.py` PASS (1 XML-valid in-bounds figure,
  52 labels, no overlaps); `work/qa_abok_unit32.py` PASS EN/VI — 1
  figure, 1 table / 28 `<tr>`, 0 equations, 18 `h4`, 6 highlights,
  1 reference list / 6 items, 0 CJK / bare `&` / Spanish /
  VI-in-EN, badge 32/39 and 8 sitemap entries. The Spanish gate
  whitelists the submarine proper name `USS Los Angeles`.
  `check_links.py` broken 0; sitemap 1,390 URLs. TOC rows 39, done
  rows 32.
  **Next unit: 33 “Troubleshooting”; survey PDF p.398 / printed p.409
  onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 33, 2026-12-02

- Unit 33 “Troubleshooting” by William L. Mostia, Jr. was published in
  `d9d3365e`: PDF pp. 398–408 / printed pp. 409–419 (`PAGES_SRC = 11`).
  The offset stays **printed = PDF + 11**; PDF p.409 / printed p.421
  opens Topic 34 “Maintenance, Long-Term Support and System Management”
  by Joseph D. Patton, Jr., which is outside the unit. No page is
  missing inside the span.
- Coverage: 4 topic highlights, 25 numbered headings 33.1–33.7 with
  subsections plus the author bio (26 `h4` per language), six vector
  redraws (transmitter flowchart, seven-step framework, linear
  troubleshooting P&ID, “Divide and Conquer”, and two “Circle the
  Wagons” diagrams), no tables, equations or footnotes, three
  bibliography entries in one list and one author bio. Bold run-in
  labels such as `Communication`, `Symptoms`, `The Manual` and
  `Logical Methods` remain `<b>` labels rather than headings.
- New files: `work/extract_render_abok33.py`, `work/abok_ch33_text.txt`,
  `work/abok_ch33_survey.md`, `work/abok_ch33_brief.md`,
  `work/abok_ch33_writer_contract.md`, `build/abokfig33a.py`,
  `build/abokfig33b.py`, `build/abok_ch33a.py`, `build/abok_ch33b.py`,
  `build/abok_ch33.py`, `work/qa_abok_fig33.py`,
  `work/qa_abok_fig33_labels.py` and `work/qa_abok_unit33.py`.
  Writer B initially imported Figure 33-3 from the wrong figure module
  and was corrected before the build.
- Printed quirks kept or documented include the uppercase `STEP 3`
  heading, `Test The Proposed Solution`, `A troubleshooter must be able
  speak`, `troubleshooting actions that involved on-line systems`,
  `such the linear approach`, `Divide that in two`, `somewhat like akin
  to`, `that that has similarities`, the reversed-quote
  `”out-of-the-box thinking”`, `POWER TRANSMITTER WITH 100%`,
  `0% / 4 mA`, `100%, 25%, 50%, 75%`, `I/O timeout`, `RS-485`, `MMS`,
  `SP84`, `SP91`, `SP12`, `pp. 65 – 69` and `Texas A&amp;M`.
- QA: `work/qa_abok_fig33.py` PASS (6 XML-valid in-bounds figures,
  89/19/19/7/8/12 labels, no overlaps); `work/qa_abok_fig33_labels.py`
  PASS (all 71 required printed labels present); `work/qa_abok_unit33.py`
  PASS EN/VI — 6 figures, 0 tables, 0 equations, 26 `h4`, 4 highlights,
  1 reference list / 3 items, 0 CJK / bare `&` / Spanish / VI-in-EN,
  badge 33/39 and 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,392 URLs. TOC rows 39, done rows 33.
  **Next unit: 34 “Maintenance, Long-Term Support and System
  Management”; survey PDF p.409 / printed p.421 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 34, 2026-12-02

- Unit 34 “Maintenance, Long-Term Support and System Management” by
  Joseph D. Patton, Jr. was published in `23bf5293`: PDF pp. 409–426 /
  printed pp. 421–438 (`PAGES_SRC = 18`). The offset stays **printed =
  PDF + 11**; PDF p.427 / printed p.441 opens Topic 35 “Automation
  Benefits and Project Justifications” by Peter G. Martin. Printed
  pp.439–440 are absent from the supplied PDF, but no page is missing
  inside the unit span.
- Coverage: 8 topic highlights, 9 numbered headings 34.1–34.6 with
  subsections plus the author bio (10 `h4` per language), four vector
  redraws (cost iceberg, three-legged support stool, maintenance
  branch tree, maintenance sequence timeline), Table 34-1 with 21
  equipment-data elements, 43 displayed metric equations (42
  definitions and one worked availability calculation), four
  bibliography entries, an `Author’s note` paragraph and one bio.
- New files: `work/extract_render_abok34.py`, `work/abok_ch34_text.txt`,
  `work/abok_ch34_survey.md`, `work/abok_ch34_brief.md`,
  `work/abok_ch34_writer_contract.md`, `work/abok_ch34_metrics.md`,
  `build/abokfig34a.py`, `abokfig34b.py`, `abok_tbl341.py`,
  `abok_ch34a.py`, `abok_ch34b.py`, `abok_ch34c.py`, `abok_ch34.py`,
  `work/qa_abok_fig34.py` and `work/qa_abok_unit34.py`.
- Printed quirks kept or documented include `Cl.` and `El.` with a
  lowercase l, the missing `H10`, `A11` at the top of printed p.432,
  `referred to a benchmarks`, `Information is replacing inventory.`,
  `Granger or The Home Depot`, `controlled Automat`, `Go/no go
  indications`, `Center zero and increase clockwise`, `Plugs cold,
  receptacles hot`, `Materials &amp; labels resist anticipated solvents
  &amp; water`, `General &amp; Administrative (G&amp;A) $`, `trestore`,
  `8,760`, `8,738`, `0.9975` and `99.75% Uptime`. The 43 equations were
  compared byte-for-byte against `work/abok_ch34_metrics.md`.
- QA: `work/qa_abok_fig34.py` PASS (4 XML-valid in-bounds figures,
  3/4/14/18 labels, all required labels present, zero overlaps);
  `work/qa_abok_unit34.py` PASS EN/VI — 4 figures, 1 table / 22 `<tr>`,
  43 equations, 10 `h4`, 8 highlights, 1 reference list / 4 items,
  0 CJK / bare `&` / Spanish / VI-in-EN, badge 34/39, 8 sitemap
  entries. The Spanish gate whitelists the printed `El.` metric prefix.
  `check_links.py` broken 0; sitemap 1,394 URLs. TOC rows 39, done
  rows 34.
  **Next unit: 35 “Automation Benefits and Project Justifications”;
  survey PDF p.427 / printed p.441 onward before writing.**

## Book 16 (A Guide to the Automation Body of Knowledge) — Unit 39, 2026-12-02
- Published `0120517c`: the complete book Index, **PDF pp.476–498 = printed
  pp.497–519** (`PAGES_SRC = 23`), with offset **printed = PDF + 21**. The PDF
  physically stores the Index before Appendix A; the printed TOC places
  Appendix A first. Units 35–38 are recorded in `HANDOFF.md` and
  `TRANSLATION-STATUS.md`.
- New files: `work/abok_ch39_survey.md`, `abok_ch39_writer_contract.md`,
  `abok_ch39_text.txt`, page renders `abok_p476.png`–`abok_p498.png`,
  `build/abok_idx39_common.py`, five writer modules `abok_ch39a.py`–`e.py`,
  shell `abok_ch39.py`, `work/qa_abok_unit39.py` and
  `work/check_abok39_terms.py`.
- Content: 1,004 bilingual index entries across 23 printed-page paragraphs;
  0 figures, 0 HTML tables, 0 equations, 0 footnotes, 0 references. Three-point
  registration added `ch39-index`; catalog badge flipped to `full` 39/39.
- Fidelity: all entry order, subentries, page numbers and printed dash styles
  retained; printed typo `fevelopment 404` kept on printed p.516; standards,
  acronyms, registered marks and `(P&ID)` / `(P&IDs)` forms preserved. One
  text-layer artifact (`communications hardware`) was removed after the page
  render confirmed it was absent.
- QA: `work/qa_abok_unit39.py` PASS EN/VI — 23 page headings, 1,004/1,004
  English and Vietnamese entries present, 0 CJK / bare `&` / Spanish /
  VI-in-EN, 39 TOC rows all done, 8 sitemap entries. `check_links.py` broken 0;
  sitemap 1,404 URLs, 1,389 with language siblings.
- Live: deep URLs initially 404 while Pages served Unit 38, then both HTTP 200
  after propagation; live EN/VI pages show `Printed p. 497` / `Trang in 497`,
  `fevelopment 404`, TOC rows, EN `Fully translated · 39 of 39` and VI
  `Đã dịch đầy đủ · 39/39` badges. **ABOK is 39/39 🟢 and the whole campaign
  was complete at that point; no further units were queued.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 1, 2026-12-02
- Registered the previously surveyed 348-page Wiley India textbook as `fii`
  (work id 299, 24 editorial units). Three-point registration added
  `BOOKS["fii"]` in `reader_book.py`, `books_site.py` badge
  `("progress", 24, 1)` plus the book slug map, and `build/fii_common.py`.
- Source: `work/fii_survey.md`, `work/fii_raw.txt`, `work/fii_ch01_text.txt`;
  printed p.1 = PDF p.21, so **printed = PDF − 20**. Unit 1 is
  **PDF pp.21–26 = printed pp.1–6** with `PAGES_SRC = 6`.
- New files: `build/fii_common.py`, `build/reader_fii.py`,
  `build/fiifig01.py` (4 bilingual vector figures), `build/fii_ch01.py`,
  `work/qa_fii_unit01.py`. Content: 9 highlights, 20 `h4`, 4 XML-valid SVGs,
  11 displayed equations, 0 tables, 0 references. Preserved printed values
  `3–15 psi`, `4–20 mA`, `30°C`, `29°C`, `31°C`, `0.5°C`, `± 1%`, `100 Ω`,
  `5%`, `95 Ω`, `105 Ω`, `0.2°C`, `1 V`, `30 V`, `31 V`, `Volts/°C` and
  the caption `Figure 1.2 Measured quantity.`
- Survey correction: the power-drain relation `pi,d = xi1² / zi` is inline in
  its sentence on printed p.5 (confirmed from the page render), not a
  displayed block. The chapter therefore has 11 displayed equations and
  20 `h4` headings, including section 1.3; the QA gate and source note were
  corrected from the earlier 12/19 estimate.
- Navigation fix: `fii_common.SLUGS` initially held all 24 editorial slugs,
  so Unit 1 generated broken “next chapter” links to unbuilt Unit 2. It was
  reduced to the one built unit; after rebuilding, `check_links.py` reported
  broken 0. `work/qa_fii_unit01.py` PASS EN/VI — figs 1–4, 4 valid SVGs,
  11 equations, 20 `h4`, 9 highlights, 2 notes, book-wide progress badge, 8
  sitemap entries, 0 CJK / bare `&` / Spanish / VI-in-EN.
- Published `24c66858` (534 files, 1,551 insertions, 529 deletions). Live
  deep-URL checking was blocked by the environment after the push; local
  build, registration, link and QA gates all passed.

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 2, 2026-12-02
- Published `3b95a9a0`: “Dynamic Characteristics”, **PDF pp.27–38 = printed
  pp.7–18** (`PAGES_SRC = 12`), offset **printed = PDF − 20**. PDF p.27 is the
  chapter opener carrying chapter number 2; PDF p.28 carries printed p.8.
- New files: `work/fii_ch02_survey.md`, `work/fii_ch02_text.txt`,
  `build/fiifig02.py` (8 bilingual vector figures), `build/fii_ch02.py` and
  `work/qa_fii_unit02.py`. Registration added the Unit 2 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 2)`. All built FII units were
  regenerated so Unit 1 now links forward to Unit 2.
- Content: 5 learning objectives, 13 `h4`, 8 XML-valid SVGs, **50 displayed
  equation groups**, 6 translated end-of-chapter problems, 0 tables and
  0 references. Figures 2.5 and 2.8 each keep both printed panels under one
  figure number. Curves for step, ramp and frequency responses are computed
  from their governing relations.
- Fidelity: high-resolution page crops resolved two ambiguous transcriptions —
  the ramp term is `τ e^(−t/τ)` rather than `t e^(−t/τ)`, and dynamic error is
  printed as `dₑ = (y/K)/x − 1`. The over-damped step and ramp exponent signs,
  three damping cases and all printed numerical problem values were preserved.
- QA: `python build/reader_fii.py` (both built units), `reader_book.py fii`,
  `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_unit02.py` and `work/qa_fii_unit01.py` all PASS — broken 0;
  Unit 2 figs 1–8, 8 valid SVGs, 50 equations, 13 `h4`, 5 goals, 6 problems,
  2 notes, 2/24 progress badge, 8 sitemap entries, 0 CJK / bare `&` /
  Spanish / VI-in-EN; sitemap 1,412 URLs and 1,397 language siblings.
- Live deep-URL verification remains blocked by the environment. **FII reached
  2/24 🟠; next unit was 3 “Strain, Load, and Torque Measurement”, PDF
  pp.39–58 / printed pp.19–38.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 3, 2026-12-02
- Published `bc4c81ae`: “Strain, Load, and Torque Measurement”, **PDF pp.39–58 =
  printed pp.19–38** (`PAGES_SRC = 20`), offset **printed = PDF − 20**. PDF p.39
  is the chapter opener carrying chapter number 3.
- New files: `work/fii_ch03_survey.md`, `work/fii_ch03_text.txt`,
  `build/fiifig03.py` (14 bilingual vector figures), `build/fii_ch03.py` and
  `work/qa_fii_unit03.py`. Registration added the Unit 3 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 3)`. All built FII units were
  regenerated so Unit 2 now links forward to Unit 3.
- Content: 9 learning objectives, 31 `h4`, 14 XML-valid SVGs, **72 displayed
  equation groups**, 1 composition table with 8 material rows, 1 translated
  problem and 0 references. Figure 3A.1 is kept in printed order between
  Figs. 3.7 and 3.8.
- Fidelity: page images and high-resolution crops preserved the printed
  `Wheastone` caption, `Measurement of reaction force is cradled shaft bearing`,
  `45º`, the cantilever `b²` versus figure `h` inconsistency, `10¹⁶`,
  `10²⁰ atoms/cm³`, `500 μΩm`, `3.47 mV/V`, `5.2 mV/V`, `5 KHz`, `10 MHz`,
  `100 to 150 KHz` and all problem values. The appendix denominator
  `(1+r)[1+(1/r)]` was confirmed from a crop.
- QA: `python build/reader_fii.py` rebuilt all three built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_unit03.py`, `work/qa_fii_unit02.py` and `work/qa_fii_unit01.py`
  all PASS — broken 0; Unit 3 figs 1–14, 14 valid SVGs, 13 `Figure 3.*`
  captions plus 1 `Figure 3A.1`, 72 equations, 31 `h4`, 9 goals, 1 table /
  9 rows, 1 problem, 2 notes, 3/24 progress badge, 8 sitemap entries,
  0 CJK / bare `&` / Spanish / VI-in-EN; sitemap 1,414 URLs and 1,399
  language siblings.
- Live deep-URL verification remains blocked by the environment. **FII reached
  3/24 🟠; next unit was 4 “Temperature Sensors”, PDF pp.59–80 /
  printed pp.39–60.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 4, 2026-12-02
- Published `29d980f5`: “Temperature Sensors”, **PDF pp.59–80 = printed pp.39–60**
  (`PAGES_SRC = 22`), offset **printed = PDF − 20**. PDF p.59 is the chapter opener
  carrying chapter number 4.
- New files: `work/fii_ch04_survey.md`, `work/fii_ch04_text.txt`,
  `build/fiifig04.py` (20 bilingual vector figures), `build/fii_ch04.py` and
  `work/qa_fii_unit04.py`. Registration added the Unit 4 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 4)`. All built FII units were
  regenerated so Unit 3 now links forward to Unit 4.
- Content: 9 learning objectives, 30 `h4`, 20 XML-valid SVGs, **50 displayed
  equation lines**, 4 tables with 25 `<tr>` including headers, 5 numbered
  problems and 0 references. Figures 4.6/4.7 and 4.13/4.14 keep printed numeric
  order despite text-layer reversals; Fig. 4.17 stays before §4.4.6 as printed.
- Fidelity: page images and high-resolution crops preserved `Thompson effect`,
  `AD580` beside `AD590`, `218 μA ≤ T ≤ 423 μA`, type-B `38°C to 1800°C`,
  `75; Highest sensitivity`, the `⇒` arrow, the sign reversal between Eq. (4.5)
  and the potentiometer result, all Table 4.1 alloy percentages, the grouped
  nickel/copper corrosion note in Table 4.4, and all problem values. The
  text-layer `ºC` artifact was corrected to `°C`.
- QA: `python build/reader_fii.py` rebuilt all four built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_unit04.py`, `work/qa_fii_unit03.py`, `work/qa_fii_unit02.py`
  and `work/qa_fii_unit01.py` all PASS — broken 0; Unit 4 figs 1–20, 20 valid
  SVGs, 50 equations, 30 `h4`, 9 goals, 4 tables / 25 rows, 5 problems,
  2 notes, 4/24 progress badge, 8 sitemap entries, 0 CJK / bare `&` / Spanish /
  VI-in-EN; sitemap 1,416 URLs and 1,401 language siblings.
- Live deep-URL verification remains blocked by the environment. **FII is
  4/24 🟠; next unit is 5 “Displacement Measurement”, PDF pp.81–96 /
  printed pp.61–76.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 5, 2026-12-02
- Published `0bbc260a`: “Displacement Measurement”, **PDF pp.81–96 = printed pp.61–76**
  (`PAGES_SRC = 16`), offset **printed = PDF − 20**. PDF p.81 is the chapter opener
  carrying chapter number 5.
- New files: `work/fii_ch05_survey.md`, `work/fii_ch05_text.txt`,
  `build/fiifig05_common.py`, `build/fiifig05a.py`, `build/fiifig05b.py`,
  `build/fiifig05.py` (27 bilingual vector figures), `build/fii_ch05.py` and
  `work/qa_fii_unit05.py`. Registration added the Unit 5 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 5)`. All built FII units were
  regenerated so Unit 4 now links forward to Unit 5.
- Content: 3 learning objectives, 12 `h4`, 27 XML-valid SVGs, **24 displayed
  equation lines**, 0 tables, 3 problems and 0 references. Figures 5.16 and 5.17
  each keep their two printed panels within one numbered figure.
- Fidelity: page images and high-resolution crops preserved the LVDT KVL and
  mutual-inductance relations, Eqs. (5.1)–(5.6), the printed `Φ = (π/2) − tan⁻¹ ωτp`,
  `τp = Lp/Rp`, `ω = 1/τ`, `−20 dB/decade`, the design relations
  `p = xmax/√(2ε)` and `s = p + xmax`, the permittivity constants, the capacitor
  microphone transfer functions, the four extreme-condition bullets and all
  problem values. Text-layer `∈` was corrected to ε, εo and εr; the printed
  `106 Ω` was read from the page image as 10<sup>6</sup> Ω. Source wording such
  as `in between`, `will never be a zero`, `in series opposition`, `on the either
  side` and `then do single capacitor types` was retained in English.
- QA: `python build/reader_fii.py` rebuilt all five built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_unit05.py`, `work/qa_fii_unit04.py`, `work/qa_fii_unit03.py`,
  `work/qa_fii_unit02.py` and `work/qa_fii_unit01.py` all PASS — broken 0;
  Unit 5 figs 1–27, 27 valid SVGs, 27 captions, 24 equations, 12 `h4`, 3 goals,
  3 problems, 2 notes, 5/24 progress badge, 8 sitemap entries, 0 CJK / bare `&` /
  Spanish / VI-in-EN; sitemap 1,418 URLs and 1,403 language siblings. Full EN/VI
  pages and the figure sheet were visually checked via local HTTP server.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 4
  build; after one propagation check both returned HTTP 200. Live pages contain
  27 unique `fig-N` figures with localized captions, both TOCs list Unit 5,
  catalog badges show `5 of 24` / `5/24`, and the live sitemap has 2 `<loc>`
  entries plus 6 hreflang alternates for Unit 5. The only live bare ampersands
  are the two pre-existing Google Fonts URL separators in the shell.
  **FII is 5/24 🟠; next unit is 6 “Pressure Sensors”, PDF pp.97–110 /
  printed pp.77–90.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 9, 2026-12-03
- Published `12ddc184`: “Signal Conditioning Circuits”, **PDF pp.155–180 = printed
  pp.135–160** (`PAGES_SRC = 26`), offset **printed = PDF − 20**. PDF p.155 is the
  chapter opener carrying chapter number 9.
- New files: `work/fii_ch09_brief.md`, `build/fiifig09_common.py`, three figure
  suppliers `build/fiifig09_a/b/c.py` merged by `build/fiifig09.py`, four prose
  modules `build/fii_ch09a…d.py`, shared data `build/fii_ch09_data.py`, integrator
  `build/fii_ch09.py` and built-page gate `work/qa_fii_unit09.py`. Registration added
  the Unit 9 slug to `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved
  the `books_site.py` badge to `("progress", 24, 9)`. All built FII units were
  regenerated so Unit 8 links forward to Unit 9.
- Content: 4 learning objectives, 33 `h4`, 22 XML-valid vector figures, **127 displayed
  equation lines**, 1 transcribed table (Table 9.1), 0 problems and 0 references. The
  text layer scrambles the learning objectives, nearly every equation and all circuit
  labels; printed order and notation were restored from rendered pages.
- Fidelity: printed caption `Mixed feedback topology` for Fig. 9.3 is retained despite
  the §9.2.3 heading `Enhanced Negative Feedback Topology`; Figs 9.10/9.11 keep captions
  preceding their prose; Table 9.1's spaced caption, five parameter→resistor rows and
  the relation `R₆ = 1/(K√b)` are retained. Printed symbols `ωz`, `ωp`, `Qp`, `Qz`,
  `√b`, `de-multiplexing`, `Sallen-and-Key`, `MOSFET-C` and all `R1`–`R8` / `C1`–`C4`
  designators are preserved.
- QA: `python build/reader_fii.py` rebuilt all nine built units; `reader_book.py fii`,
  `books_site.py`, `make_sitemap.py`, `check_links.py` and `work/qa_fii_unit09.py`
  all PASS — broken 0; Unit 9 figs 1–22, 22 valid SVGs with localized captions, 127
  equations, 33 `h4`, 4 goals, 1 table, 9/24 progress badge, 8 sitemap entries,
  0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap 1,426 URLs and 1,411
  language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 8 build;
  after propagation both returned HTTP 200 with 22 correctly captioned figures each,
  127 equations, 1 table, TOC rows, `9 of 24` / `9/24` catalog badges and 8 live
  sitemap entries. **FII is 9/24 🟠; next unit is 10 “Piezoelectric Sensors”, PDF
  pp.181–192 / printed pp.161–172.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 10, 2026-12-03
- Published `b789afcf`: “Piezoelectric Sensors”, **PDF pp.181–192 = printed
  pp.161–172** (`PAGES_SRC = 12`), offset **printed = PDF − 20**. PDF p.181 is the
  chapter opener carrying chapter number 10.
- New files: `work/fii_ch10_brief.md`, two figure suppliers
  `build/fiifig10_a/b.py` merged by `build/fiifig10.py`, three prose modules
  `build/fii_ch10a…c.py`, shared data `build/fii_ch10_data.py`, integrator
  `build/fii_ch10.py` and built-page gate `work/qa_fii_unit10.py`. Registration added
  the Unit 10 slug to `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved
  the `books_site.py` badge to `("progress", 24, 10)`. All built FII units were
  regenerated so Unit 9 links forward to Unit 10.
- Content: 3 learning objectives, 17 `h4`, 17 XML-valid vector figures and **20
  displayed equation lines**; 0 tables, 0 problems and 0 references. Covers
  piezoelectricity and materials, transducers and equivalent circuits, charge
  amplifiers, acceleration and force measurement, response characteristics and
  pyroelectric/actuator applications.
- Fidelity: the raw text layer reverses the Fig. 10.4/10.5 caption order; printed order
  was restored as Fig. 10.4 axes then Fig. 10.5 electrode transducer. The printed typo
  `sensorine` was corrected to `seismic pickup` in the source note. Page renders were
  used for all circuit labels and equations.
- QA: `python build/reader_fii.py` rebuilt all ten built units; `reader_book.py fii`,
  `books_site.py`, `make_sitemap.py`, `check_links.py` and `work/qa_fii_unit10.py`
  all PASS — broken 0; Unit 10 figs 1–17, 17 valid SVGs with localized captions, 20
  equations, 17 `h4`, 3 goals, 0 tables, 10/24 progress badge, 8 sitemap entries,
  0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap 1,428 URLs and 1,413
  language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 9 build;
  after propagation both returned HTTP 200 with 17 correctly captioned figures each,
  20 equations, 17 `h4`, TOC rows, `10 of 24` / `10/24` catalog badges and 8 live
  sitemap entries. **FII is 10/24 🟠; next unit is 11 “Ultrasonic Sensors”, PDF
  pp.193–202 / printed pp.173–182.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 11, 2026-12-03
- Published `b176e97c`: “Ultrasonic Sensors”, **PDF pp.193–202 = printed
  pp.173–182** (`PAGES_SRC = 10`), offset **printed = PDF − 20**. PDF p.193 is the
  chapter opener carrying chapter number 11.
- New files: `work/fii_ch11_brief.md`, two figure suppliers
  `build/fiifig11_a/b.py` merged by `build/fiifig11.py`, three prose modules
  `build/fii_ch11a…c.py`, shared data `build/fii_ch11_data.py`, integrator
  `build/fii_ch11.py` and built-page gate `work/qa_fii_unit11.py`. Registration added
  the Unit 11 slug to `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved
  the `books_site.py` badge to `("progress", 24, 11)`. All built FII units were
  regenerated so Unit 10 links forward to Unit 11.
- Content: 3 learning objectives, 12 `h4`, 14 XML-valid vector figures, **23 displayed
  equation lines** and 1 transcribed table (11.1); 0 problems and 0 references.
  Coverage runs from the transmitter equivalent circuit and resonant frequencies
  through ultrasound transmission, pulse-echo measurement, level/crack detection
  and Doppler blood-pressure and blood-flow applications.
- Fidelity: the printed `8.0 MHz ± Δf` annotation in Fig. 11.12 was kept against the
  raw-text duplicate; p.182 keeps `as c ≫ u`; Table 11.1 retains the printed
  Quartz/Air values `1.00` and `1.1 × 10−4` even though they do not sum to one.
  The velocity notation `ẋ = u = x`, `ZᴹIN`, `αR`, `αT` and `TR` are retained.
  All circuit labels and equations were transcribed from rendered pages.
- QA: `python build/reader_fii.py` rebuilt all eleven built units; `reader_book.py fii`,
  `books_site.py`, `make_sitemap.py`, `check_links.py` and `work/qa_fii_unit11.py`
  all PASS — broken 0; Unit 11 figs 1–14, 14 valid SVGs with localized captions, 23
  equations, 12 `h4`, 3 goals, 1 table, 11/24 progress badge, 8 sitemap entries,
  0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap 1,430 URLs and 1,415
  language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 10 build;
  after propagation both returned HTTP 200 with 14 correctly captioned figures each,
  23 equations, 12 `h4`, 1 table, TOC rows, `11 of 24` / `11/24` catalog badges and
  8 live sitemap entries. **FII is 11/24 🟠; next unit is 12 “Measurement of Magnetic
  Field”, PDF pp.203–208 / printed pp.183–188.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 12, 2026-12-03
- Published `e2f4b668`: “Measurement of Magnetic Field”, **PDF pp.203–208 = printed
  pp.183–188** (`PAGES_SRC = 6`), offset **printed = PDF − 20**. PDF p.203 is the
  chapter opener carrying chapter number 12.
- New files: `work/fii_ch12_brief.md`, one figure supplier `build/fiifig12.py`,
  two prose modules `build/fii_ch12a/b.py`, shared data `build/fii_ch12_data.py`,
  integrator `build/fii_ch12.py` and built-page gate `work/qa_fii_unit12.py`.
  Registration added the Unit 12 slug to `fii_common.SLUGS`, its `done` entry in
  `reader_book.py`, and moved the `books_site.py` badge to `("progress", 24, 12)`.
  All built FII units were regenerated so Unit 11 links forward to Unit 12.
- Content: 2 learning objectives, 12 `h4` (11 numbered sections plus `Problems`),
  5 XML-valid vector figures and **6 displayed equation lines**; 0 tables,
  3 end-of-chapter problems and 0 references. Coverage runs from search-coil
  magnetometry and rotating-coil rms output to Hall-effect transducers, current
  measurement and Hall sensor applications.
- Fidelity: the printed permeability value `4Ω × 10−7 H/m` is retained, as are
  `φ = A cosα B`, `(1/√2)NABω`, `E_H = K_H IB/t`, the lowercase `hall co-efficient`
  and problem 3's sign and unit separator. Equations were transcribed from page
  renders because the text layer flattens every displayed expression.
- QA: `python build/reader_fii.py` rebuilt all twelve built units; `reader_book.py fii`,
  `books_site.py`, `make_sitemap.py`, `check_links.py` and `work/qa_fii_unit12.py`
  all PASS — broken 0; Unit 12 figs 1–5, 5 valid SVGs with localized captions, 6
  equations, 12 `h4`, 2 goals, 3 problem labels, 0 tables, 12/24 progress badge,
  8 sitemap entries, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN;
  sitemap 1,432 URLs and 1,417 language siblings. A first built-page QA caught
  Vietnamese text in four EN `h4` bilingual spans; those calls were corrected.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 11 build;
  after propagation both returned HTTP 200 with 5 correctly captioned figures each,
  6 equations, 12 `h4`, 3 problems, TOC rows, `12 of 24` / `12/24` catalog badges and
  8 live sitemap entries. **FII is 12/24 🟠; next unit is 13 “Optoelectronic Sensors”,
  PDF pp.209–222 / printed pp.189–202.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 13, 2026-12-03
- Published `dd9d490a`: “Optoelectronic Sensors”, **PDF pp.209–222 = printed
  pp.189–202** (`PAGES_SRC = 14`), offset **printed = PDF − 20**. PDF p.209 is the
  chapter opener carrying chapter number 13.
- New files: `build/fii_ch13a…d.py`, shared data `build/fii_ch13_data.py`,
  figure suppliers `build/fiifig13_a.py` / `fiifig13_b.py` merged by
  `build/fiifig13.py`, integrator `build/fii_ch13.py`, and QA gates
  `work/qa_fii_fig13.py` / `work/qa_fii_unit13.py`. Registration added the Unit 13
  slug to `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 13)`. All built FII units were
  regenerated so Unit 12 links forward to Unit 13.
- Content: 6 learning objectives, 15 `h4`, 15 XML-valid vector figures, **16
  displayed equation lines** (only the first Snell-law line carries printed
  number `(13.1)`), 0 tables, 0 problems and 0 references. Coverage runs from
  photoconductivity and photodiode circuits through photocurrent applications,
  fibre transmission and total internal reflection, fibre optic switches, and
  intrinsic/extrinsic fibre sensors.
- Fidelity: retained printed `C = 10 pF`, `R = 50 MΩ`, `r = 100 Ω`, the odd label
  `Dart current`, `Cds (cadmium sulphide)`, the heading `Fiber Optic Transmitter`,
  the double equality `sin αc = sin α0 = (n1/n0) sin α1`, `over distances of up
  to 1 m`, and the accuracy/resolution values `±0.02g` at `±5g`, `±2%` up to
  `100g`, and `20 μm` from eight strain-gauged cantilever beams. Figure 13.6's
  printed caption had no period; our caption adds one by house style.
- QA: `python build/reader_fii.py` rebuilt all thirteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_fig13.py` and `work/qa_fii_unit13.py` all PASS — broken 0; Unit 13
  figs 1–15, 15 valid SVGs with localized captions, 16 equations, one `(13.1)`
  equation number, 15 `h4`, 6 goals, 0 tables, 13/24 badge, 8 sitemap entries,
  0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap 1,434 URLs and
  1,419 language siblings. A first page-QA run flagged `Eq. (13.1)` prose
  mentions as equation numbers; the gate was narrowed to the rendered
  `<span class="n">(13.1)</span>` marker.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 12
  build; after propagation both returned HTTP 200 with 15 correctly captioned
  figures each, 16 equations, TOC rows, `13 of 24` / `13/24` catalog badges and
  8 live sitemap entries. **FII is 13/24 🟠; next unit is 14 “pH and Viscosity
  Measurement”, PDF pp.223–232 / printed pp.203–212.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 14, 2026-12-03
- Published `f0e4fa14`: “pH and Viscosity Measurement”, **PDF pp.223–232 =
  printed pp.203–212** (`PAGES_SRC = 10`), offset **printed = PDF − 20**. PDF
  p.223 is the chapter opener carrying chapter number 14; Chapter 15 starts at
  PDF p.233 / printed p.213.
- New files: `build/fii_ch14a.py` / `fii_ch14b.py`, shared data
  `build/fii_ch14_data.py`, figure supplier `build/fiifig14.py`, integrator
  `build/fii_ch14.py`, and QA gates `work/qa_fii_fig14.py` /
  `work/qa_fii_unit14.py`. Registration added the Unit 14 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 14)`. All built FII units were
  regenerated so Unit 13 links forward to Unit 14.
- Content: 3 learning objectives, 16 `h4`, 10 vector figures, **19 displayed
  equation lines** (`(14.1)`–`(14.11)` numbered plus eight unnumbered),
  Table 14.1 with 11 pH values, and one end-of-chapter problem. Coverage runs
  from pH definition and glass/calomel/combined electrodes through viscosity,
  rotating concentric cylinders, capillary flow and the Saybolt viscosimeter.
- Fidelity: retained printed `R = 8314 J/kgmolK`, `F = 9.647 × 10⁷ C/kgmol`,
  `C_R = 1.0 for 1 N HCl`, `V₀ = −1.98 × 10⁻⁴ T in pH units`, the `dV/dy`
  against `dv/dy` distinction, `Analog device AD 5449 op-amp`, the spelling
  `Saybolt viscosimeter`, the Fig. 14.9 dimensions (`8.65 cm for 60 ml`,
  `2.975`, `8.8 cm`, `0.9 cm`, `2.46 cm`), and the singular `Problem` heading.
- QA: `python build/reader_fii.py` rebuilt all fourteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_fig14.py` and `work/qa_fii_unit14.py` all PASS — broken 0;
  Unit 14 figs 1–10, 10 valid SVGs with localized captions, 19 equations,
  11 equation numbers, 16 `h4`, 3 goals, 1 table / 12 `<tr>`, 1 problem label,
  14/24 badge, 8 sitemap entries, 0 CJK / bare `&` / named entities /
  Spanish / VI-in-EN; sitemap 1,436 URLs and 1,421 language siblings. A first
  page-QA run counted the Figure 14.10 caption as a second `Problem 1.` label;
  the gate was narrowed to prose outside captions.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 13
  build; after propagation both returned HTTP 200 with 10 correctly captioned
  figures, 19 equations, 1 table, TOC rows, `14 of 24` / `14/24` catalog
  badges and 8 live sitemap entries. **FII is 14/24 🟠; next unit is 15
  “Dissolved Oxygen Sensors”, PDF pp.233–248 / printed pp.213–228.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 15, 2026-12-03
- Published `eca447a5`: “Dissolved Oxygen Sensors”, **PDF pp.233–248 =
  printed pp.213–228** (`PAGES_SRC = 16`), offset **printed = PDF − 20**. PDF
  p.233 is the chapter opener carrying chapter number 15; Chapter 16 starts at
  PDF p.249 / printed p.229.
- New files: `build/fiifig15_a.py` / `fiifig15_b.py`, merged registry
  `build/fiifig15.py`, prose modules `build/fii_ch15a.py` / `fii_ch15b.py` /
  `fii_ch15c.py`, shared data `build/fii_ch15_data.py`, integrator
  `build/fii_ch15.py`, and QA gates `work/qa_fii_fig15.py` /
  `work/qa_fii_unit15.py`. Registration added the Unit 15 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 15)`. All built FII units were
  regenerated so Unit 14 links forward to Unit 15.
- Content: 7 learning objectives, 21 `h4`, 10 vector figures, **31 displayed
  equation lines** (20 numbered `(15.1)`–`(15.20)` plus 11 unnumbered reaction
  and calibration expressions), 0 tables, 0 problems and 0 references. Coverage
  runs from polarographic and galvanic electrodes through one-/three-layer
  diffusion models, Clark, Mancy, Mackereth and Borkowski–Johnson electrodes,
  instrumentation and calibration.
- Fidelity: retained printed `DO₂`, capital `I_S` in `(15.10)`, the four-line
  chain under one number `(15.12)`, `≫` in `(15.15)`–`(15.16)`, barred `P` and
  `T` symbols in `(15.17)`–`(15.20)`, `0.6–0.8 V`, `25 μm Teflon`,
  `50 μm Teflon`, `0.2–1 μm`, `15% NH₄OH`, `±0.1°C`, `1 × 10⁻¹¹ A`,
  `7 × 10¹⁰ Ω`, `72 hours`, `22,414(760)/(1000a)`, and the `one-layer` text
  against the `Single-Layer` heading in §15.5.
- QA: `python build/reader_fii.py` rebuilt all fifteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_fig15.py` and `work/qa_fii_unit15.py` all PASS — broken 0;
  Unit 15 figs 1–10, 10 valid SVGs with localized captions, 31 equations,
  20 equation numbers, 21 `h4`, 7 goals, 0 tables, 15/24 badge, 8 sitemap
  entries, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap
  1,438 URLs and 1,423 language siblings. Figure QA initially caught label
  overlap in Fig. 15.1; axis and panel labels were moved lower, and unsupported
  subscript markup in SVG labels was replaced with plain `T_m`/`P_e`/`P_m`.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 14
  build; after propagation both returned HTTP 200 with 10 correctly captioned
  figures, 31 equations, TOC rows, `15 of 24` / `15/24` catalog badges and 8
  live sitemap entries. **FII is 15/24 🟠; next unit is 16 “Gas
  Chromatography”, PDF pp.249–254 / printed pp.229–234.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 16, 2026-12-03
- Published `ff3552c0`: “Gas Chromatography”, **PDF pp.249–254 =
  printed pp.229–234** (`PAGES_SRC = 6`), offset **printed = PDF − 20**. PDF
  p.249 is the chapter opener carrying chapter number 16; Chapter 17 starts at
  PDF p.255 / printed p.235.
- New files: `build/fiifig16.py`, prose modules `build/fii_ch16a.py` /
  `fii_ch16b.py`, shared data `build/fii_ch16_data.py`, integrator
  `build/fii_ch16.py`, and QA gates `work/qa_fii_fig16.py` /
  `work/qa_fii_unit16.py`. Registration added the Unit 16 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 16)`. All built FII units were
  regenerated so Unit 15 links forward to Unit 16.
- Content: 6 learning objectives, 12 `h4`, 3 vector figures, **4 displayed
  equation lines**, all unnumbered (partition co-efficient, speed inequality,
  retention factor and selectivity factor), 0 tables, 0 problems and 0
  references. Coverage runs from column types and injection through detector
  classification, separation and chromatogram behaviour, quantitative peak
  analysis, and liquid chromatography solvent delivery.
- Fidelity: page images corrected the OCR-only “stationery phase” to printed
  `stationary phase`. Retained `pressurised`, `ionisation`, `co-efficient`,
  `gas–solid`, `Gas–liquid`, `Diatomaceous Earth`, `equipments`,
  `competitors products`, `delectability`, `quantisation`, the values
  `1.6–9.5 mm`, `50–150 m`, `0.25 mm`, `1 micron`, `1–10 μl`, `0.5–10 ml`,
  `20 μl`, `20%`, and the notation `K′`, `t<sub>R</sub>`, `t<sub>M</sub>`
  and `α`.
- QA: `python build/reader_fii.py` rebuilt all sixteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_fig16.py` and `work/qa_fii_unit16.py` all PASS — broken 0;
  Unit 16 figs 1–3, 3 valid SVGs with localized captions, 4 equations, no
  equation numbers, 12 `h4`, 6 goals, 0 tables, 16/24 badge, 8 sitemap
  entries, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap
  1,440 URLs and 1,425 language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 15
  build; after propagation both returned HTTP 200 with 3 correctly captioned
  figures, 4 equations, TOC rows, `16 of 24` / `16/24` catalog badges and 8
  live sitemap entries. **FII is 16/24 🟠; next unit is 17 “Pollution
  Measurement”, PDF pp.255–260 / printed pp.235–240.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 17, 2026-12-03
- Published `8e394c55`: “Pollution Measurement”, **PDF pp.255–260 =
  printed pp.235–240** (`PAGES_SRC = 6`), offset **printed = PDF − 20**. PDF
  p.255 is the chapter opener carrying chapter number 17; Chapter 18 starts at
  PDF p.261 / printed p.241.
- New files: prose modules `build/fii_ch17a.py` / `fii_ch17b.py`, shared data
  `build/fii_ch17_data.py`, integrator `build/fii_ch17.py`, and page gate
  `work/qa_fii_unit17.py`. No figure supplier was needed: the chapter has zero
  figures. Registration added the Unit 17 slug to `fii_common.SLUGS`, its
  `done` entry in `reader_book.py`, and moved the `books_site.py` badge to
  `("progress", 24, 17)`. All built FII units were regenerated so Unit 16
  links forward to Unit 17.
- Content: 4 learning objectives, 12 `h4`, **0 figures**, 4 unnumbered
  displayed equations (two NOx chemiluminescence reactions, the flame
  ionisation reaction and the AQI index fraction), **3 tables / 14 `<tr>`**,
  0 problems and 0 references. Coverage runs from air sampling and aerosol /
  gas collection through CO, NOx, SO₂, ozone and hydrocarbon detectors, then
  AQI calculation and interpretation.
- Fidelity: retained printed `photospectrometry`, `non-dispersive infra-red`,
  `re-liberate`, `electro chemical analysis`, `self-reproducing–type`,
  `co-existent`, `exited state`, `analyzer’s separate`, `colour`, the values
  `10–70 mg/m³`, `120 mg/m³`, `0.003 to 0.03 m³/min`, `3–15 μm`, `4.67 μm`,
  `253.7 nm`, `235 Mm⁻¹`, `20 km`, `PM 10`, `50 μg/m³`, and the notation
  `NO<sub>x</sub>`, `NO<sub>2</sub><sup>*</sup>`, `CH<sup>*</sup>` and
  `e<sup>−</sup>`. Both source inconsistencies were preserved: “four major
  pollutants” versus “five pollutants”, and Table 17.3’s `Marginal` versus
  the prose’s `moderate` for 51–100.
- QA: `python build/reader_fii.py` rebuilt all seventeen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`
  and `work/qa_fii_unit17.py` all PASS — broken 0; Unit 17 has 0 figures,
  4 equations, no equation numbers, 12 `h4`, 4 goals, 3 tables / 14 `<tr>`,
  17/24 badge, 8 sitemap entries, 0 CJK / bare `&` / named entities /
  Spanish / VI-in-EN; sitemap 1,442 URLs and 1,427 language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 16
  build; after propagation both returned HTTP 200 with 4 equations, 3 tables,
  TOC rows, `17 of 24` / `17/24` catalog badges and 8 live sitemap entries.
  **FII is 17/24 🟠; next unit is 18 “Smart Sensors”, PDF pp.261–266 /
  printed pp.241–246.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 18, 2026-12-03
- Published `d93c1b95`: “Smart Sensors”, **PDF pp.261–266 =
  printed pp.241–246** (`PAGES_SRC = 6`), offset **printed = PDF − 20**. PDF
  p.261 is the chapter opener carrying chapter number 18; the book-wide
  bibliography begins at PDF p.267 / printed p.247.
- New files: figure supplier `build/fiifig18.py` with four vector diagrams,
  prose modules `build/fii_ch18a.py` / `fii_ch18b.py`, shared data
  `build/fii_ch18_data.py`, integrator `build/fii_ch18.py`, figure gate
  `work/qa_fii_fig18.py` and page gate `work/qa_fii_unit18.py`. The authoritative
  source survey is `work/fii_ch18_brief.md`; rendered source pages are in
  `work/fii_unit18_pages/`. Registration added the Unit 18 slug to
  `fii_common.SLUGS`, its `done` entry in `reader_book.py`, and moved the
  `books_site.py` badge to `("progress", 24, 18)`. All built FII units were
  regenerated so Unit 17 links forward to Unit 18.
- Content: 3 learning objectives, 8 `h4`, **4 vector figures** (18.1–18.4),
  **1 unnumbered displayed equation**, 0 tables, 0 problems and 0 chapter
  references. Coverage runs from integrated/smart/intelligent sensor
  definitions through logical functions, on-chip signal processing,
  self-calibration, BIST self-testing, multisensing, communication and
  application fields.
- Fidelity: retained printed `senor system`, `digitalised`, `femto farads`,
  `application specific integrated circuit (ASIC)`, `system-on-chip (SOC)`,
  `Built-in Self-Test (BIST)`, `device under test (DUT)`, `4 to 20 mA`,
  `Charge-coupled device (CCD)`, `Bulk CMOS`, `Silicon-on-insulator (SOI)`,
  `null voltage`, `common bus`, `crisp or fuzzy data`, and the equation
  `V<sub>ref</sub> = V<sub>0</sub>[1 + α<sub>v</sub>(T − T<sub>0</sub>)]`.
  The Brekenbridge and Husson definition is reproduced as a block quotation
  in both languages. The book-wide bibliography beginning at PDF p.267 was
  excluded from the unit because it belongs to the whole book.
- QA: `python build/reader_fii.py` rebuilt all eighteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`,
  `work/qa_fii_fig18.py` and `work/qa_fii_unit18.py` all PASS — broken 0;
  all four figures are XML-valid with `viewBox="0 0 680 H"`, localized
  captions, complete aria labels and no CJK / bare `&` / named entities /
  off-canvas or overlapping text. The built page has 4 figures, 1 equation,
  no equation numbers, 8 `h4`, 3 goals, 0 tables, 18/24 badge, 8 sitemap
  entries, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN; sitemap
  1,444 URLs and 1,429 language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 17
  build; after propagation both returned HTTP 200 with 4 correctly captioned
  figures, 1 equation, TOC rows, `18 of 24` / `18/24 chương` catalog badges
  and 8 live sitemap entries. **FII is 18/24 🟠; next unit is 19
  “Bibliography”, PDF pp.267–268 / printed pp.247–248.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 19, 2026-12-03
- Published `8453c3e2`: “Bibliography”, **PDF pp.267–268 =
  printed pp.247–248** (`PAGES_SRC = 2`), offset **printed = PDF − 20**. PDF
  p.267 carries the large “Bibliography” heading and entries 1–21; PDF p.268
  carries the running header `248 • BIBLIOGRAPHY` and entries 22–35. The next
  editorial unit, “Solutions to Problems”, begins at PDF p.269 / printed p.249.
- New files: shared data `build/fii_ch19_data.py`, bilingual integrator
  `build/fii_ch19.py`, and page gate `work/qa_fii_unit19.py`. The authoritative
  survey is `work/fii_ch19_brief.md`; rendered source pages are in
  `work/fii_unit19_pages/`. No figure supplier was needed: the unit has zero
  figures. Registration added the Unit 19 slug to `fii_common.SLUGS`, its
  `done` entry in `reader_book.py`, and moved the `books_site.py` badge to
  `("progress", 24, 19)`. All built FII units were regenerated so Unit 18
  links forward to Unit 19.
- Content: **35 numbered references**, 0 learning objectives, 0 `h4`, 0
  figures, 0 equations, 0 tables, 0 problems and 0 chapter-specific notes.
  Entries remain in printed English in both views because author names,
  titles, journals, publishers, URLs and years are bibliographic metadata;
  the Vietnamese view localizes the heading, introduction, key-term note,
  source note and copyright line. Book and article titles are italicized.
- Fidelity: corrected the OCR-only `Mesaurement` to the printed `Measurement`
  in entry 18; preserved the printed `Breckenbridge` in entry 32 alongside
  Chapter 18’s `Brekenbridge`; retained `critical component`, `fibre and
  electro optics`, `in ed. T. K. Ghose, A. K. Fiechter, and N. Blakebrough`,
  `O2 tensions`, `Thomson Brooks`, `Kogakusha`, `Addison-Wesley Publishing
  Company`, `R. Ohba (edited)`, `N. Zuech (edited)`, both URLs exactly as
  printed, and every ampersand as `&amp;`.
- QA: `python build/reader_fii.py` rebuilt all nineteen built units;
  `reader_book.py fii`, `books_site.py`, `make_sitemap.py`, `check_links.py`
  and `work/qa_fii_unit19.py` all PASS — broken 0; the unit has 1 reference
  list with 35 `<li>`, 0 figures, 0 equations, 0 `h4`, 0 tables, 19/24 badge,
  8 sitemap entries, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN;
  sitemap 1,446 URLs and 1,431 language siblings.
- Live: deep EN/VI URLs initially returned 404 while Pages served the Unit 18
  build; after propagation both returned HTTP 200 with 35 references, TOC
  rows, `19 of 24` / `19/24 chương` catalog badges and 8 live sitemap entries.
  **FII is 19/24 🟠; next unit is 20 “Solutions to Problems”, PDF pp.269–314 /
  printed pp.249–294.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 20, 2026-12-03
- Published `4a9bf36c`: “Solutions to Problems”, **PDF pp.269–314 = printed
  pp.249–294** (`PAGES_SRC = 46`), offset **printed = PDF − 20**. “Objective
  Type Questions and Answers” starts at PDF p.315 / printed p.295.
- New files: shared data `build/fii_ch20_data.py`, eight split prose modules
  `build/fii_ch20a.py`–`fii_ch20h.py`, integrator `build/fii_ch20.py`, figure
  supplier `build/fiifig20.py`, and gates `work/qa_fii_fig20.py` /
  `work/qa_fii_unit20.py`. Registration: Unit 20 slug in `fii_common.SLUGS`,
  `done` entry in `reader_book.py`, badge `("progress", 24, 20)` in
  `books_site.py`. All built FII units were regenerated for forward navigation.
- Content: 8 chapter headings, **32 problems**, 11 redrawn vector figures
  (3.13, 4.18, 4.19, 4.22, 5.26, 5.27, 6.17, 7.35, 7.36, 7.37, 14.20),
  350 displayed equations, 37 `(Answer)` markers, 0 tables, 0 refs. Problem
  numbers restart by chapter in the source and are retained. One duplicated
  “Chapter 7” heading at the split between modules E/F was removed so the
  printed eight chapter headings are preserved.
- Fidelity: retained values and notation including `100°C`, `5 sec`,
  `τ = 1.66 sec`, `−89%`, `730 rad/sec`, `20 kN`, `120 Ω`,
  `2 × 10^8 kN/m²`, `A0 = 10^5`, `Ri = 10^6 Ω`, `RF = 2 kΩ`,
  `R1 = 1 kΩ`, `225 mV`, `10^8 Ω` and `2 × 10^8 Ω`; source spellings
  `constantan`, `galvanometer`, `Doppler shift ultrasonic flowmeter`,
  `shielded cable` and `open-loop gain` remain in both views.
- QA: figure gate PASS for all 11 SVGs (XML valid, in-bounds, non-overlapping
  bilingual labels); page gate PASS EN/VI — 11 figures, 8 `h4`, 350 equations,
  32 problems, 0 numbered equations/tables/refs, 0 CJK / bare `&` / named
  entities / Spanish / VI-in-EN. Build: 24 TOC rows with 20 done, 20/24 badge,
  sitemap 1,448 URLs, `check_links.py` broken 0, 8 sitemap entries for the unit.
- Live: deep EN/VI URLs initially negative-cached 404 immediately after push;
  rechecked after propagation. **FII is 20/24 🟠; next unit is 21 “Objective
  Type Questions and Answers”, PDF pp.315–334 / printed pp.295–314.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 21, 2026-12-03
- Published `21a674cb`: “Objective Type Questions and Answers”, **PDF
  pp.315–334 = printed pp.295–314** (`PAGES_SRC = 20`), offset **printed =
  PDF − 20**. PDF p.335 opens Appendix I.
- New files: data `build/fii_ch21_data.py`, five question modules
  `build/fii_ch21a.py`–`e.py`, shell `build/fii_ch21.py`, vector figures
  `build/fiifig21_a.py` / `build/fiifig21_b.py`, survey `work/fii_ch21_survey.md`,
  brief `work/fii_ch21_brief.md`, extraction helper
  `work/extract_render_fii21.py`, and gates `work/qa_fii_fig21.py` /
  `work/qa_fii_unit21.py`. Registration: slug `ch21-objective-type-questions`,
  TOC done entry and badge `("progress", 24, 21)`.
- Content: **100 questions with four (A)–(D) options each (400 options)**,
  **17 redrawn vector figures**, and the complete **100-entry answer key** on
  the final printed page. No tables, numbered equations, objectives or
  subheadings. The printed `Answer` heading is the sole `h4`.
- Fidelity: corrected OCR `l`→`1` confusions (`l2-bit`, `+l0k`, `Ql00`,
  `I/(l + τs)`, `8 × l0–3`, `l.l`) against rendered pages, while retaining the
  printed `(0) 5` option marker in Q90. Preserved `G(s) = K/(s² + √2 s + 1)`,
  `S = K1ε + K2ε²`, `I = I0e−μd`, `e−2jwH(jw)`, `τd`, and source values such as
  2 A, 10 Ω, 40 V, 1 μF, ±50 V, 30 V and 1350 rpm.
- QA: figure gate PASS 17/17; page gate PASS EN/VI — 17 figures with sequential
  IDs, 100 questions, 400 options, 1 `h4`, 0 tables/equations/refs, 0 CJK /
  bare `&` / named entities / Spanish / VI-in-EN. Build: 24 TOC rows with 21
  done, 21/24 badge, sitemap 1,450 URLs, `check_links.py` broken 0, 8 sitemap
  entries for the unit.
- Live: deep EN/VI URLs initially negative-cached 404 after push; rechecked
  after propagation. **FII is 21/24 🟠; next unit is 22 “Appendix I: Tables
  for Orifice Meter and Venturimeter”, PDF pp.335–336 / printed pp.315–316.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 22, 2026-12-03
- Published `c9c7dc12`: “Appendix I: Tables for Orifice Meter and
  Venturimeter”, **PDF pp.335–336 = printed pp.315–316** (`PAGES_SRC = 2`),
  offset **printed = PDF − 20**. PDF p.335 carries all content; p.336 is
  blank; Appendix II begins on PDF p.337 / printed p.317. **The earlier
  handoff's 20-page estimate for Unit 22 was wrong** — the verified editorial
  map in `work/fii_survey.md` gives two pages.
- New files: `build/fii_ch22.py`, `work/fii_ch22_survey.md`,
  `work/fii_ch22_brief.md`, the two rendered source pages in
  `work/fii_unit22_pages/`, and gate `work/qa_fii_unit22.py`. Registration:
  slug `ch22-appendix-i-orifice-venturi-tables`, TOC done entry, badge
  `("progress", 24, 22)`.
- Content: **3 coefficient tables / 13 `<tr>`** and **1 unnumbered displayed
  equation**, `K = Cd/√(1 − β⁴)`. Tables: orifice meter 10 cm pipe (`β =
  0.5`; K = 0.6631 at 10⁴, 0.6271 at 10⁵), venturimeter discharge
  coefficients for 2.54/1.27 cm and 5.01/2.54 cm pipe/throat pairs, and
  orifice meter coefficients for a 0.05m pipe across β = 0.1–0.7. No figures,
  numbered equations, subsections or refs.
- Fidelity: corrected OCR `Orifi ce` / `Coeffi cient` to the printed
  `Orifice` / `Coefficient`; retained `0.05m` with no space, trailing-zero
  values such as `0.9725`, `0.7630` and `0.6046`, and the printed `Cd`
  numerator without a subscript.
- QA: page gate PASS EN/VI — 3 tables, 13 rows, 1 equation, 0 figures/`h4`/
  refs, 0 CJK / bare `&` / named entities / Spanish / VI-in-EN. Build: 24 TOC
  rows with 22 done, 22/24 badge, sitemap 1,452 URLs, `check_links.py`
  broken 0, 8 sitemap entries for the unit.
- Live: deep EN/VI URLs initially negative-cached 404 after push; rechecked
  after propagation. **FII is 22/24 🟠; next unit is 23 “Appendix II:
  Thermocouple Tables”, PDF pp.337–342 / printed pp.317–322.**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 23, 2026-12-03
- Published `f59cf092`: “Appendix II: Thermocouple Tables”, **PDF pp.337–342
  = printed pp.317–322** (`PAGES_SRC = 6`), offset **printed = PDF − 20**.
  The Index begins on PDF p.343 / printed p.323.
- New files: `build/fii_ch23_data.py` (generated by
  `work/gen_fii_ch23_data.py` from `work/fii_ch23_rows.json`),
  `build/fii_ch23.py`, the survey/brief, six rendered pages in
  `work/fii_unit23_pages/`, and `work/qa_fii_unit23.py`. Registration: slug
  `ch23-appendix-ii-thermocouple-tables`, TOC done entry, badge
  `("progress", 24, 23)`.
- Content: the six thermocouple type definitions (E/J/K/N/S/T) and **one
  seven-column table with 204 temperature rows** from −270 °C to 1760 °C in
  10 °C steps. Blank cells are retained where a type is invalid; validity
  ranges E −270…1000, J −210…1200, K −270…1370, N −270…1300, S −50…1760,
  T −240…400 were verified against rendered pages. All values were extracted
  from the text layer with **0 row/column mismatches** and normalized to the
  U+2212 minus sign. No figures, equations or refs.
- Fidelity: retained `Nicrosil–nisil`, `Platinum/10% rhodium–platinum`, three
  decimal places and the repeated `(Continued)` headers. The source's
  missing blank cells were reconstructed from the printed column alignment
  rather than inferred from external tables.
- QA: page gate PASS EN/VI — 1 table / 205 `<tr>`, 6 type-definition `<li>`,
  0 figures/equations/`h4`/refs, 0 CJK / bare `&` / named entities / Spanish /
  VI-in-EN. Build: 24 TOC rows with 23 done, 23/24 badge, sitemap 1,454 URLs,
  `check_links.py` broken 0, 8 sitemap entries for the unit.
- Live: deep EN/VI URLs initially negative-cached 404 after push; rechecked
  after propagation. **FII is 23/24 🟠; next unit is 24 “Index”, PDF
  pp.343–348 / printed pp.323–328 (final unit).**

## Book 17 (Fundamentals of Industrial Instrumentation) — Unit 24, 2026-12-03
- Published `1c207f93`: “Index”, **PDF pp.343–348 = printed pp.323–328**
  (`PAGES_SRC = 6`), offset **printed = PDF − 20**. This is the final FII
  unit; the reader is **24/24 🟢**.
- New files: `work/fii_unit24_pages/p343.png`–`p348.png`,
  `work/fii_ch24_entries.json`, `work/fii_ch24_survey.md`,
  `work/fii_ch24_brief.md`, `work/gen_fii_ch24_data.py`,
  `build/fii_ch24_data.py`, `build/fii_ch24.py` and
  `work/qa_fii_unit24.py`. Three-point registration: slug `ch24-index` in
  `fii_common.SLUGS` and `BOOKS["fii"]["done"]`, badge `("full", 24, 24)`.
- Content: **294 index entries** under **24 letter headings**
  `A B C D E F G H I J K L M N O P Q R S T U V W Z`; the stray running
  header `Index` was removed, leaving 294 from 295 extracted lines. OCR
  splits such as `fi lter`, `amplifi er`, `coeffi cient`, `fl ow`, `fi rst`,
  `fl apper`, `fl ange`, `fi bre` and `refl ection` were repaired. Printed
  quirks retained: en-dash page ranges, `219f`, `(I/P)`, `see`
  cross-references and British spellings. Terms and page numbers remain in
  printed English in both views; only headings, intro, key-term note, source
  note and copyright line are localized in Vietnamese.
- QA: page gate PASS EN/VI — 1 `h2`, 25 `h3` (Index subtitle plus 24
  letters), 294 `<li>`, 0 `h4`/figures/tables/equations/refs, 0 CJK / bare
  `&` / named entities / Spanish / VI-in-EN; TOC row, 24-of-24 badge, 8
  sitemap entries. `check_links.py` broken 0; sitemap 1,456 URLs with
  1,441 language siblings.
- Live: raw GitHub EN/VI copies returned HTTP 200 immediately; deep Pages
  EN/VI URLs were negative-cached 404 while the catalog showed `23 of 24`,
  then returned HTTP 200 after the status-doc push. Both live pages contain
  1 `h2`, 25 `h3` and 294 `<li>` with the correct first/last entries; live
  catalogs show `Fully translated · 24 of 24` / `Đã dịch đầy đủ · 24/24`.

See `HANDOFF.md` for the step-by-step continuation recipe and QA gates.
