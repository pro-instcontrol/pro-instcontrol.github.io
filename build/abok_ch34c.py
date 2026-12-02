# -*- coding: utf-8 -*-
"""ABOK Unit 34 - final prose module C.

Sections 34.5 (Performance Metrics and Benchmarks) and 34.6 (References)
plus the Author's note, in Vietnamese and English. This module owns all 43
performance-metric equations, the 20 supportability design guideline groups,
the four-item reference list and the Author's note. The integration shell
supplies the h2/h3, the earlier sections, the author bio, source note and
copyright. Each language body has exactly two h4 headings.
"""
from abok_common import h4, p, ul, eq, refs

REFS = [
    "1. Patton, Joseph D., Jr., and William H. Bleuel. After the Sale: How "
    "to Manage Product Service for Customer Satisfaction and Profit. "
    "Solomon Press, 2000.",
    "2. Patton, Joseph D., Jr. Maintainability &amp; Maintenance Management. "
    "Fourth Edition. ISA, 2005.",
    "3. Patton, Joseph D., Jr. Preventive Maintenance. Third Edition. ISA, 2004.",
    "4. Patton, Joseph D., Jr. and Roy J. Steele. Service Parts Handbook. "
    "Second Edition. ISA, 2003.",
]

# Authoritative, ordered transcription from work/abok_ch34_metrics.md.
# Identical in both language bodies: the printed metric definitions are
# reproduced verbatim, with no equation numbers.
EQ = [
    "A1. Support Level = Total Quantity Issued / Total Quantity Demanded",
    "A2. Demand Accommodation = SKUs (Stock-keeping Units) on Authorized "
    "Stock List (ASL) / SKUs Demanded",
    "A3. Demand Satisfaction = Total Quantity of ASL Parts Issued / Total "
    "Quantity of ASL Parts Demanded",
    "A4. Turnover = Quantity (or Value) Issued per Year / Average Quantity "
    "(or Value) on Hand per Year",
    "A5. Emergency Rate = Quantity (or Value) Expended / Total Quantity "
    "(or Value) Demanded",
    "A6. Assets % = $ Book Value of Assets / $ Value of Work, Revenue, "
    "Total Costs, or Profits",
    "A8. Parts per Unit Repair = Sum of All Costs of Parts Used / Number of "
    "Repairs",
    "A9. Repair Cost Ratio = Cost to Repair Defective Unit / Cost of a New Unit",
    "A10. No Trouble Found (NTF) = Count of Units with No Defects Found / "
    "Total Alleged Failures",
    "A11. Dead on Arrival (DOA) Rate = Quantity Defective for All Causes / "
    "Total Quantity Processed",
    "Cl. Total Maintenance Costs = Sum of Labor $ + Parts $ + Travel $ + "
    "- - - + Direct $ + Indirect $ + General &amp; Administrative (G&amp;A) $",
    "C2. Labor Costs = Labor Hours x Loaded Cost per Hour",
    "C3. Parts and Materials Cost = Parts, Expendables, and Consumables "
    "Direct + Indirect Costs",
    "C4. Production Loss (Revenue Loss) = $ Foregone Revenues and/or Cost to "
    "Obtain Substitute Capability",
    "C5. Actual versus Estimated = Actual $, Time, Events / Estimated $, "
    "Time, Events",
    "C6. Revenue per Person = $ Total Revenue / Number of People",
    "C7. Expense to Revenue Ratio = $ Expenses / $ Revenue",
    "C8. Break-Even Quantity: Revenue = Fixed Costs + Variable Costs",
    "C9. Return on Investment (ROI) = Net Payback / $ Invested",
    "Ai (Inherent Availability) = MTBF (Mean Time Between Failures) / MTBF "
    "+ MTTR (Mean Time To Repair)",
    "Aa (Achieved Availability) = MTBM (Mean Time Between Maintenance) / "
    "MTBM + M (Mean Maintenance Time)",
    "Ao (Operational Availability) = Uptime (Operational Time) / Total Time",
    "E2. Mean Down Time (MDT) = Sum of All Down Time / Number of Failure "
    "Occurrences",
    "E3. Mean Time Between Failures = Total Time / Number of Failure "
    "Occurrences",
    "E4. Mean Time Between Maintenance = Total Time / Total of Corrective + "
    "Preventive Occurrences",
    "Mean Install Time (MIT) = Total of All Installation Times / Number of "
    "Installations",
    "P1. PM Rate = PM Events, Time / Total Events, Time",
    "P2. PM Completion Ratio = PM Events Completed / PM Events Due",
    "P3. Mean Preventive Time = Sum of All PM Times / Number of PM Occurrences",
    "P4. Minimize Total Costs = Sum of Preventive Costs + Corrective Costs + "
    "Lost Revenue",
    "P5. Defect Detection Rate = Total Number of Defects Reported / Number "
    "of Inspections",
    "H3. First Call Fix Rate = Quantity Satisfied at First Attempt / Total "
    "Requests",
    "H4. Callback Rate = Number of Repeat Attempts / Total Attempts",
    "H5. Attempts per Incident = Total Attempts / Number of Incidents",
    "H6. Maintenance Hour per Operating Hour (MH/OH) = Total Support Hours / "
    "Total Equipment Operating Hours",
    "H7. Administration and Support Ratio = Support People Number or Costs / "
    "Total People Number or Costs",
    "H8. Overtime % = Overtime Hours or costs / Total Labor Hours or costs",
    "H9. Emergency versus Planned Calls and Time = Repair Work Number, Time, "
    "Costs / Total Work Number, Time, Costs",
    "H11. Backlog Days = Demand Total Work Hours / Supply Work Hours per Day",
    "H12. Operational Productivity = Utilized Time / Total (Paid) Time",
    "H13. Achieved Productivity = Standard Units Output / Total (Paid) Time",
    "H14. Effectiveness = Standard Units Output / Utilized Time",
    "Ao = Uptime (Operational Time) / Total Time = (8,760 \u2212 22) / 8,760 "
    "= 8,738 / 8,760 = 0.9975 = 99.75% Uptime",
]

# The 20 numbered supportability design guideline groups, printed order.
GUIDELINES_EN = [
    ("1. Minimize the need for maintenance by:", [
        "Lifetime components",
        "High reliability",
        "Fault tolerant design",
        "Broad wear tolerances",
        "Stable designs with clear yes/no indications",
    ]),
    ("2. Access:", [
        "Openings of adequate size",
        "Fasteners few and easy to operate",
        "Adequate illumination",
        "Work space for large hands",
        "Entry without moving heavy equipment",
        "Frequent maintenance areas have best access",
        "Ability to work on any FRU (field replaceable unit) without "
        "disturbing others",
    ]),
    ("3. Adjustments:", [
        "Positive success indication",
        "No interaction effects",
        "Factory/warranty adjustments sealed",
        "Center zero and increase clockwise",
        "Fine adjustments with large movements",
        "Protection against accidental movement",
        "Automatic compensation for drift and wear",
        "Control limits",
        "Issued drawings show field adjustments and tolerances",
        "Routine adjustment controls and measurement points in one service area",
    ]),
    ("4. Cables:", [
        "Fabricated in removable sections",
        "Each wire identified",
        "Avoids pinches, sharp bends and abrasions",
        "Adequate clamping",
        "Long enough to remove connected components for test",
        "Spare wires at least 10% of total used",
        "Wiring provisions for all accessories and proposed changes",
    ]),
    ("5. Connectors:", [
        "Quick disconnect",
        "Keyed alignment",
        "Spare pins",
        "Plugs cold, receptacles hot",
        "No possible misconnection",
        "Moisture prevention, if needed",
        "Spacing provided for work area and to avoid shorts",
        "Labeled; same color marks at related ends",
    ]),
    ("6. Covers and panels:", [
        "Sealed against foreign objects",
        "Independently removable with staggered hinges",
        "Practical material finishes and colors",
        "Moves considered\u2014castors, handles, and rigidity",
        "Related controls together",
        "Withstand pushing, sitting, strapping and move stress",
        "Easily removed and replaced",
        "No protruding handles or knobs except on control panel",
    ]),
    ("7. Consumables:", [
        "Need detected before completely expended",
        "Automatic shutoff to avoid overflow",
        "Toxic exposure under thresholds",
    ]),
    ("8. Diagnostics:", [
        "Every fault detected and isolated",
        "Troubleshooting can not damage",
        "Self-Tests preferred",
        "Go/no go indications",
        "Isolation to field replaceable unit",
        "Never more than two signals observed simultaneously",
        "Condition monitoring on all major inputs and outputs",
        "Ability for partial operation of critical assemblies",
    ]),
    ("9. Environment\u2014equipment protected from:", [
        "Hot and cold temperatures",
        "High and low humidity",
        "Airborne contaminants",
        "Liquids",
        "Corrosives",
        "Pressure",
        "Electrical static, surges and transients",
    ]),
    ("10. Fasteners and hardware:", [
        "Few in number",
        "Single turn",
        "Captive",
        "Fit multiple common tools",
        "Non-clog",
        "Common Metric",
    ]),
    ("11. Lubrication:", [
        "Disassembly not required",
        "Need detectable before damage",
        "Sealed bearings and motors",
    ]),
    ("12. Operations tasks:", [
        "Positive feedback",
        "Related controls together",
        "Decisions logical",
        "Self-guiding",
        "Check lists built-in",
        "Fail-safe",
    ]),
    ("13. Packaging:", [
        "Stacking components avoided",
        "Ease of access guides replacement need",
        "Functional groups",
        "Hot items high and outside near vents",
        "Improper installation impossible",
        "Plug-in replaceable components",
    ]),
    ("14. Parts and components:", [
        "Labeled with part number and revision level",
        "Breakable knobs and buttons replaceable separate from switch",
        "Delicate parts protected",
        "Stored on equipment if user replaceable",
        "Standard, common, proven",
        "Not vulnerable to excessive heat",
        "Mean time between maintenance known",
        "Wear-in/wear-out considered",
    ]),
    ("15. Personnel involvement:", [
        "Weight for portable items 35 lb. (16 kg.) maximum",
        "Lowest ability expected to do all tasks",
        "Male or female",
        "Clothing considered",
        "Single-person tasks",
    ]),
    ("16. Refurbish, rejuvenate and rebuild:", [
        "Materials &amp; labels resist anticipated solvents &amp; water",
        "Drain holes",
        "Configuration record easy to see and understand",
        "Aluminum avoided in cosmetic areas",
    ]),
    ("17. Safety:", [
        "Interlocks",
        "Electrical shut off near equipment",
        "Circuit breaker and fuses adequate",
        "Protection from high voltages",
        "Corners and edges round",
        "Protrusions eliminated",
        "Electrical grounding or double insulation",
        "Warning labels",
        "Hot areas shielded and labeled",
        "Controls not near hazards",
        "Bleeder and current limiting resistors on power supplies",
        "Guards on moving parts",
        "Hot leads not exposed",
        "Hazardous substances not emitted",
        "Radiation given special considerations",
    ]),
    ("18. Test points:", [
        "Functionally grouped",
        "Clearly labeled",
        "Accessible with common test equipment",
        "Illuminated",
        "Protected from physical damage",
        "Close to applicable adjustment or control",
        "Extender boards or cables",
    ]),
    ("19. Tools and test equipment:", [
        "Standardized",
        "Minimum number",
        "Special tools built into equipment",
        "Metric compatible",
    ]),
    ("20. Transport and storage:", [
        "Integrated moving devices, if service needs to move",
        "Captive fluids and powders",
        "Delivery and removal methods practical",
        "Components with short life easily removed",
        "Ship ready to use",
    ]),
]

GUIDELINES_VI = [
    ("1. Gi\u1ea3m thi\u1ec3u nhu c\u1ea7u b\u1ea3o tr\u00ec b\u1eb1ng c\u00e1ch:", [
        "Linh ki\u1ec7n c\u00f3 tu\u1ed5i th\u1ecd tr\u1ecdn \u0111\u1eddi",
        "\u0110\u1ed9 tin c\u1eady cao",
        "Thi\u1ebft k\u1ebf ch\u1ecbu l\u1ed7i",
        "Dung sai m\u00f2n r\u1ed9ng",
        "Thi\u1ebft k\u1ebf \u1ed5n \u0111\u1ecbnh v\u1edbi ch\u1ec9 b\u00e1o r\u00f5 r\u00e0ng c\u00f3/kh\u00f4ng",
    ]),
    ("2. Kh\u1ea3 n\u0103ng ti\u1ebfp c\u1eadn:", [
        "L\u1ed7 m\u1edf c\u00f3 k\u00edch th\u01b0\u1edbc ph\u00f9 h\u1ee3p",
        "\u00edt v\u00edt c\u1ed1 \u0111\u1ecbnh v\u00e0 d\u1ec5 thao t\u00e1c",
        "\u00c1nh s\u00e1ng \u0111\u1ea7y \u0111\u1ee7",
        "Kh\u00f4ng gian l\u00e0m vi\u1ec7c cho b\u00e0n tay l\u1edbn",
        "Ti\u1ebfp c\u1eadn m\u00e0 kh\u00f4ng ph\u1ea3i di d\u1eddi thi\u1ebft b\u1ecb n\u1eb7ng",
        "Khu v\u1ef1c b\u1ea3o tr\u00ec th\u01b0\u1eddng xuy\u00ean c\u00f3 kh\u1ea3 n\u0103ng "
        "ti\u1ebfp c\u1eadn t\u1ed1t nh\u1ea5t",
        "C\u00f3 th\u1ec3 l\u00e0m vi\u1ec7c tr\u00ean b\u1ea5t k\u1ef3 FRU (linh ki\u1ec7n "
        "thay th\u1ebf t\u1ea1i hi\u1ec7n tr\u01b0\u1eddng) m\u00e0 kh\u00f4ng \u1ea3nh "
        "h\u01b0\u1edfng \u0111\u1ebfn c\u00e1c linh ki\u1ec7n kh\u00e1c",
    ]),
    ("3. \u0110i\u1ec1u ch\u1ec9nh:", [
        "Ch\u1ec9 b\u00e1o x\u00e1c nh\u1eadn th\u00e0nh c\u00f4ng",
        "Kh\u00f4ng c\u00f3 hi\u1ec7u \u1ee9ng t\u01b0\u01a1ng t\u00e1c",
        "C\u00e1c \u0111i\u1ec3m \u0111i\u1ec1u ch\u1ec9nh c\u1ee7a nh\u00e0 m\u00e1y/b\u1ea3o "
        "h\u00e0nh \u0111\u01b0\u1ee3c ni\u00eam phong",
        "\u0110\u1eb7t s\u1edf kh\u00f4ng \u1edf gi\u1eefa v\u00e0 t\u0103ng theo chi\u1ec1u "
        "kim \u0111\u1ed3ng h\u1ed3",
        "\u0110i\u1ec1u ch\u1ec9nh tinh v\u1edbi chuy\u1ec3n \u0111\u1ed9ng l\u1edbn",
        "B\u1ea3o v\u1ec7 ch\u1ed1ng l\u1ea1i chuy\u1ec3n \u0111\u1ed9ng ngo\u00e0i \u00fd "
        "mu\u1ed1n",
        "T\u1ef1 \u0111\u1ed9ng b\u00f9 tr\u01b0 tr\u00f4i v\u00e0 m\u00f2n",
        "Gi\u1edbi h\u1ea1n \u0111i\u1ec1u khi\u1ec3n",
        "B\u1ea3n v\u1ebd ph\u00e1t h\u00e0nh th\u1ec3 hi\u1ec7n c\u00e1c \u0111i\u1ec3m "
        "\u0111i\u1ec1u ch\u1ec9nh t\u1ea1i hi\u1ec7n tr\u01b0\u1eddng v\u00e0 dung sai",
        "C\u00e1c \u0111i\u1ec1u khi\u1ec3n \u0111i\u1ec1u ch\u1ec9nh th\u01b0\u1eddng quy "
        "v\u00e0 \u0111i\u1ec3m \u0111o n\u1eb1m trong m\u1ed9t khu v\u1ef1c b\u1ea3o tr\u00ec",
    ]),
    ("4. C\u00e1p:", [
        "Ch\u1ebf t\u1ea1o th\u00e0nh c\u00e1c \u0111o\u1ea1n c\u00f3 th\u1ec3 th\u00e1o r\u1eddi",
        "M\u1ed7i s\u1ee3i d\u00e2y \u0111\u01b0\u1ee3c g\u1eafn nh\u00e3n nh\u1eadn di\u1ec7n",
        "Tr\u00e1nh b\u1ecb k\u1eb9p, g\u1eadp g\u00f3c s\u1eafc v\u00e0 m\u00e0i m\u00f2n",
        "K\u1eb9p gi\u1eef ch\u1eafc ch\u1eafn",
        "\u0110\u1ee7 d\u00e0i \u0111\u1ec3 th\u00e1o linh ki\u1ec7n k\u1ebft n\u1ed1i ra "
        "ki\u1ec3m tra",
        "D\u00e2y d\u1ef1 ph\u00f2ng \u00edt nh\u1ea5t 10% t\u1ed5ng s\u1edf d\u00e2y \u0111\u00e3 d\u00f9ng",
        "Chu\u1ea9n b\u1ecb d\u00e2y d\u1eabn cho m\u1ecdi ph\u1ee5 ki\u1ec7n v\u00e0 c\u00e1c "
        "thay \u0111\u1ed5i d\u1ef1 ki\u1ebfn",
    ]),
    ("5. \u0110\u1ea7u n\u1ed1i:", [
        "Th\u00e1o n\u1ed1i nhanh",
        "C\u0103n ch\u1ec9nh b\u1eb1ng ch\u1ed1t \u0111\u1ecbnh v\u1ecb",
        "Ch\u00e2n d\u1ef1 ph\u00f2ng",
        "Ph\u00edch c\u1eafm ngu\u1ed9i, \u1ed5 c\u1eafm n\u00f3ng",
        "Kh\u00f4ng th\u1ec3 c\u1eafm nh\u1ea7m",
        "Ng\u0103n \u1ea9m, n\u1ebfu c\u1ea7n",
        "Ch\u1eeba kho\u1ea3ng cho khu v\u1ef1c thao t\u00e1c v\u00e0 tr\u00e1nh ch\u1eadp m\u1ea1ch",
        "C\u00f3 nh\u00e3n; c\u00f9ng m\u00e0u \u0111\u00e1nh d\u1ea5u \u1edf hai \u0111\u1ea7u "
        "t\u01b0\u01a1ng \u1ee9ng",
    ]),
    ("6. N\u1eafp v\u00e0 t\u1ea5m che:", [
        "Ni\u00eam phong ch\u1ed1ng v\u1eadt l\u1ea1 x\u00e2m nh\u1eadp",
        "Th\u00e1o r\u1eddi \u0111\u1ed9c l\u1eadp v\u1edbi b\u1ea3n l\u1ec1 so le",
        "V\u1eadt li\u1ec7u ho\u00e0n thi\u1ec7n v\u00e0 m\u00e0u s\u1eafc th\u1ef1c ti\u1ec5n",
        "Xem x\u00e9t vi\u1ec7c di chuy\u1ec3n\u2014b\u00e1nh xe, tay c\u1ea7m v\u00e0 \u0111\u1ed9 "
        "c\u1ee9ng v\u1ee3ng",
        "C\u00e1c \u0111i\u1ec1u khi\u1ec3n li\u00ean quan b\u1ed1 tr\u00ed c\u00f9ng nhau",
        "Ch\u1ecbu \u0111\u01b0\u1ee3c \u0111\u1ea9y, ng\u1ed3i, bu\u1ed9c d\u00e2y v\u00e0 "
        "\u1ee9ng su\u1ea5t khi di chuy\u1ec3n",
        "D\u1ec5 th\u00e1o v\u00e0 l\u1eafp l\u1ea1i",
        "Kh\u00f4ng c\u00f3 tay c\u1ea7m ho\u1eb7c n\u00fam nh\u00f4 ra, tr\u1eeb tr\u00ean "
        "b\u1ea3ng \u0111i\u1ec1u khi\u1ec3n",
    ]),
    ("7. V\u1eadt t\u01b0 ti\u00eau hao:", [
        "Ph\u00e1t hi\u1ec7n nhu c\u1ea7u tr\u01b0\u1edbc khi c\u1ea1n ki\u1ec7t ho\u00e0n to\u00e0n",
        "T\u1ef1 \u0111\u1ed9ng ng\u1eaft \u0111\u1ec3 tr\u00e1nh tr\u00e0n",
        "M\u1ee9c ph\u01a1i nhi\u1ec5m \u0111\u1ed9c h\u1ea1i d\u01b0\u1edbi ng\u01b0\u1ee1ng "
        "cho ph\u00e9p",
    ]),
    ("8. Ch\u1ea9n \u0111o\u00e1n:", [
        "M\u1ecdi l\u1ed7i \u0111\u01b0\u1ee3c ph\u00e1t hi\u1ec7n v\u00e0 c\u00f4 l\u1eadp",
        "Vi\u1ec7c t\u00ecm l\u1ed7i kh\u00f4ng g\u00e2y h\u01b0 h\u1ed5ng",
        "\u01afu ti\u00ean t\u1ef1 ki\u1ec3m tra",
        "Ch\u1ec9 b\u00e1o \u0111\u1ea1t/kh\u00f4ng \u0111\u1ea1t",
        "C\u00f4 l\u1eadp \u0111\u1ebfn linh ki\u1ec7n thay th\u1ebf t\u1ea1i hi\u1ec7n tr\u01b0\u1eddng",
        "Kh\u00f4ng bao gi\u1edd quan s\u00e1t qu\u00e1 hai t\u00edn hi\u1ec7u c\u00f9ng l\u00fac",
        "Gi\u00e1m s\u00e1t t\u00ecnh tr\u1ea1ng tr\u00ean m\u1ecdi \u0111\u1ea7u v\u00e0o v\u00e0 "
        "\u0111\u1ea7u ra ch\u00ednh",
        "Kh\u1ea3 n\u0103ng v\u1eadn h\u00e0nh m\u1ed9t ph\u1ea7n c\u1ee7a c\u00e1c c\u1ee5m "
        "quan tr\u1ecdng",
    ]),
    ("9. M\u00f4i tr\u01b0\u1eddng\u2014thi\u1ebft b\u1ecb \u0111\u01b0\u1ee3c b\u1ea3o v\u1ec7 kh\u1ecdi:", [
        "Nhi\u1ec7t \u0111\u1ed9 n\u00f3ng v\u00e0 l\u1ea1nh",
        "\u0110\u1ed9 \u1ea9m cao v\u00e0 th\u1ea5p",
        "Ch\u1ea5t \u00f4 nhi\u1ec5m trong kh\u00f4ng kh\u00ed",
        "Ch\u1ea5t l\u1ecfng",
        "Ch\u1ea5t \u0103n m\u00f2n",
        "\u00c1p su\u1ea5t",
        "T\u0129nh \u0111i\u1ec7n, qu\u00e1 \u0111i\u1ec7n \u00e1p v\u00e0 xung \u0111i\u1ec7n",
    ]),
    ("10. V\u00edt c\u1ed1 \u0111\u1ecbnh v\u00e0 ph\u1ea7n c\u1ee9ng:", [
        "S\u1edf l\u01b0\u1ee3ng \u00edt",
        "M\u1ed9t v\u00f2ng v\u1eb7n",
        "Kh\u00f4ng r\u01a1i r\u1ee5ng",
        "Ph\u00f9 h\u1ee3p v\u1edbi nhi\u1ec1u d\u1ee5ng c\u1ee5 th\u00f4ng th\u01b0\u1eddng",
        "Kh\u00f4ng b\u1ecb t\u1eafc",
        "H\u1ec7 m\u00e9t th\u00f4ng d\u1ee5ng",
    ]),
    ("11. B\u00f4i tr\u01a1n:", [
        "Kh\u00f4ng c\u1ea7n th\u00e1o r\u1eddi",
        "Ph\u00e1t hi\u1ec7n nhu c\u1ea7u tr\u01b0\u1edbc khi h\u01b0 h\u1ed5ng",
        "\u1ede bi v\u00e0 m\u00f4-t\u01a1 ni\u00eam phong",
    ]),
    ("12. Nhi\u1ec7m v\u1ee5 v\u1eadn h\u00e0nh:", [
        "Ph\u1ea3n h\u1ed3i x\u00e1c nh\u1eadn",
        "C\u00e1c \u0111i\u1ec1u khi\u1ec3n li\u00ean quan b\u1ed1 tr\u00ed c\u00f9ng nhau",
        "Quy\u1ebft \u0111\u1ecbnh h\u1ee3p l\u00fd",
        "T\u1ef1 h\u01b0\u1edbng d\u1eabn",
        "Danh m\u1ee5c ki\u1ec3m tra t\u00edch h\u1ee3p s\u1eabn",
        "An to\u00e0n khi l\u1ed7i",
    ]),
    ("13. \u0110\u00f3ng g\u00f3i:", [
        "Tr\u00e1nh x\u1ebfp ch\u1ed3ng linh ki\u1ec7n",
        "D\u1ec5 ti\u1ebfp c\u1eadn gi\u00fap x\u00e1c \u0111\u1ecbnh nhu c\u1ea7u thay th\u1ebf",
        "Nh\u00f3m theo ch\u1ee9c n\u0103ng",
        "\u0110\u1eb7t v\u1eadt n\u00f3ng \u1edf v\u1ecb tr\u00ed cao, b\u00ean ngo\u00e0i v\u00e0 "
        "g\u1ea7n khe th\u00f4ng gi\u00f3",
        "Kh\u00f4ng th\u1ec3 l\u1eafp \u0111\u1eb7t sai c\u00e1ch",
        "Linh ki\u1ec7n thay th\u1ebf d\u1ea1ng c\u1eafm",
    ]),
    ("14. Linh ki\u1ec7n v\u00e0 b\u1ed9 ph\u1eadn:", [
        "C\u00f3 nh\u00e3n s\u1edf linh ki\u1ec7n v\u00e0 m\u1ee9c s\u1eeda \u0111\u1ed5i",
        "N\u00fam v\u00e0 n\u00fat d\u1ec5 g\u00e3y c\u00f3 th\u1ec3 thay ri\u1ec7ng v\u1edbi "
        "c\u00f4ng t\u1eafc",
        "B\u1ea3o v\u1ec7 linh ki\u1ec7n mong manh",
        "C\u1ea5t tr\u00ean thi\u1ebft b\u1ecb n\u1ebfu ng\u01b0\u1eddi d\u00f9ng c\u00f3 th\u1ec3 "
        "t\u1ef1 thay",
        "Ti\u00eau chu\u1ea9n, ph\u1ed5 bi\u1ebfn, \u0111\u00e3 \u0111\u01b0\u1ee3c ki\u1ec3m ch\u1ee9ng",
        "Kh\u00f4ng b\u1ecb \u1ea3nh h\u01b0\u1edfng b\u1edfi nhi\u1ec7t qu\u00e1 cao",
        "Bi\u1ebft th\u1eddi gian trung b\u00ecnh gi\u1eefa c\u00e1c l\u1ea7n b\u1ea3o tr\u00ec",
        "Xem x\u00e9t m\u00f2n ch\u1ea1y ho\u1eb7c m\u00f2n h\u1ebft tu\u1ed5i th\u1ecd",
    ]),
    ("15. S\u1ef1 tham gia c\u1ee7a con ng\u01b0\u1eddi:", [
        "Tr\u1ecdng l\u01b0\u1ee3ng thi\u1ebft b\u1ecb mang theo t\u1ed1i \u0111a 35 lb. (16 kg.)",
        "Ng\u01b0\u1eddi c\u00f3 n\u0103ng l\u1ef1c th\u1ea5p nh\u1ea5t c\u0169ng c\u00f3 th\u1ec3 "
        "th\u1ef1c hi\u1ec7n m\u1ecdi nhi\u1ec7m v\u1ee5",
        "Nam ho\u1eb7c n\u1eef",
        "Xem x\u00e9t trang ph\u1ee5c",
        "Nhi\u1ec7m v\u1ee5 m\u1ed9t ng\u01b0\u1eddi th\u1ef1c hi\u1ec7n",
    ]),
    ("16. T\u00e2n trang, ph\u1ee5c h\u1ed3i v\u00e0 t\u00e1i t\u1ea1o:", [
        "V\u1eadt li\u1ec7u &amp; nh\u00e3n ch\u1ecbu \u0111\u01b0\u1ee3c dung m\u00f4i "
        "&amp; n\u01b0\u1edbc d\u1ef1 ki\u1ebfn",
        "L\u1ed7 tho\u00e1t n\u01b0\u1edbc",
        "H\u1ed3 s\u01a1 c\u1ea5u h\u00ecnh d\u1ec5 nh\u00ecn v\u00e0 d\u1ec5 hi\u1ec3u",
        "Tr\u00e1nh d\u00f9ng nh\u00f4m \u1edf khu v\u1ef1c th\u1ea9m m\u1ef9",
    ]),
    ("17. An to\u00e0n:", [
        "Li\u00ean k\u1ebft an to\u00e0n",
        "C\u00f4ng t\u1eafc ng\u1eaft \u0111i\u1ec7n g\u1ea7n thi\u1ebft b\u1ecb",
        "C\u1ea7u dao v\u00e0 c\u1ea7u ch\u00ec ph\u00f9 h\u1ee3p",
        "B\u1ea3o v\u1ec7 kh\u1ecdi \u0111i\u1ec7n \u00e1p cao",
        "G\u00f3c v\u00e0 c\u1ea1nh bo tr\u00f2n",
        "Lo\u1ea1i b\u1ecf c\u00e1c ph\u1ea7n nh\u00f4 ra",
        "N\u1ed1i \u0111\u1ea5t \u0111i\u1ec7n ho\u1eb7c c\u00e1ch \u0111i\u1ec7n k\u00e9p",
        "Nh\u00e3n c\u1ea3nh b\u00e1o",
        "Khu v\u1ef1c n\u00f3ng \u0111\u01b0\u1ee3c che ch\u1eafn v\u00e0 d\u00e1n nh\u00e3n",
        "\u0110i\u1ec1u khi\u1ec3n kh\u00f4ng \u0111\u1eb7t g\u1ea7n nguy hi\u1ec3m",
        "\u0110i\u1ec7n tr\u1edf x\u1ea3 v\u00e0 \u0111i\u1ec7n tr\u1edf h\u1ea1n d\u00f2ng tr\u00ean "
        "b\u1ed9 ngu\u1ed3n",
        "L\u1ed3ng b\u1ea3o v\u1ec7 b\u1ed9 ph\u1eadn chuy\u1ec3n \u0111\u1ed9ng",
        "D\u00e2y d\u1eabn n\u00f3ng kh\u00f4ng h\u1edf ra ngo\u00e0i",
        "Kh\u00f4ng ph\u00e1t th\u1ea3i ch\u1ea5t nguy h\u1ea1i",
        "B\u1ee9c x\u1ea1 \u0111\u01b0\u1ee3c xem x\u00e9t \u0111\u1eb7c bi\u1ec7t",
    ]),
    ("18. \u0110i\u1ec3m th\u1eed:", [
        "Nh\u00f3m theo ch\u1ee9c n\u0103ng",
        "D\u00e1n nh\u00e3n r\u00f5 r\u00e0ng",
        "Ti\u1ebfp c\u1eadn \u0111\u01b0\u1ee3c b\u1eb1ng thi\u1ebft b\u1ecb th\u1eed "
        "th\u00f4ng th\u01b0\u1eddng",
        "C\u00f3 chi\u1ebfu s\u00e1ng",
        "B\u1ea3o v\u1ec7 kh\u1ecdi h\u01b0 h\u1ed5ng v\u1eadt l\u00fd",
        "G\u1ea7n \u0111i\u1ec3m \u0111i\u1ec1u ch\u1ec9nh ho\u1eb7c \u0111i\u1ec1u "
        "khi\u1ec3n t\u01b0\u01a1ng \u1ee9ng",
        "Bo m\u1ea1ch ho\u1eb7c c\u00e1p k\u00e9o d\u00e0i",
    ]),
    ("19. D\u1ee5ng c\u1ee5 v\u00e0 thi\u1ebft b\u1ecb th\u1eed:", [
        "Ti\u00eau chu\u1ea9n h\u00f3a",
        "S\u1edf l\u01b0\u1ee3ng \u00edt nh\u1ea5t",
        "D\u1ee5ng c\u1ee5 \u0111\u1eb7c bi\u1ec7t t\u00edch h\u1ee3p trong thi\u1ebft b\u1ecb",
        "T\u01b0\u01a1ng th\u00edch h\u1ec7 m\u00e9t",
    ]),
    ("20. V\u1eadn chuy\u1ec3n v\u00e0 l\u01b0u tr\u1eef:", [
        "Thi\u1ebft b\u1ecb di chuy\u1ec3n t\u00edch h\u1ee3p, n\u1ebfu c\u1ea7n di d\u1eddi "
        "\u0111\u1ec3 b\u1ea3o tr\u00ec",
        "Ch\u1ea5t l\u1ecfng v\u00e0 b\u1ed9t \u0111\u01b0\u1ee3c gi\u1eef k\u00edn",
        "Ph\u01b0\u01a1ng ph\u00e1p \u0111\u01b0a v\u00e0o v\u00e0 l\u1ea5y ra th\u1ef1c ti\u1ec5n",
        "Linh ki\u1ec7n tu\u1ed5i th\u1ecd ng\u1eafn d\u1ec5 th\u00e1o",
        "Giao h\u00e0ng \u1edf tr\u1ea1ng th\u00e1i s\u1eabn s\u00e0ng s\u1eed d\u1ee5ng",
    ]),
]


def _guidelines(groups):
    """Render one numbered supportability guideline group list."""
    b = []
    for title, bullets in groups:
        b.append(p("<b>" + title + "</b>"))
        b.append(ul(bullets))
    return b


def body_vi():
    b = []

    b.append(h4("34.5 C\u00e1c ch\u1ec9 s\u1ed1 hi\u1ec7u n\u0103ng v\u00e0 chu\u1ea9n "
                "\u0111\u00e1nh gi\u00e1",
                "34.5 Performance Metrics and Benchmarks"))
    b.append(p("Tr\u00e1i tim c\u1ee7a b\u1ea5t k\u1ef3 h\u1ec7 th\u1ed1ng qu\u1ea3n l\u00fd "
               "n\u00e0o l\u00e0 thi\u1ebft l\u1eadp c\u00e1c m\u1ee5c ti\u00eau c\u1ea7n "
               "\u0111\u1ea1t \u0111\u01b0\u1ee3c. Khi c\u00e1c nh\u00e0 qu\u1ea3n l\u00fd "
               "\u0111\u00e3 x\u00e1c \u0111\u1ecbnh m\u1ee5c ti\u00eau, c\u00e1c k\u1ebf "
               "ho\u1ea1ch, ng\u00e2n s\u00e1ch v\u00e0 nh\u1eefng ph\u1ea7n kh\u00e1c c\u1ee7a "
               "quy tr\u00ecnh qu\u1ea3n l\u00fd m\u1edbi c\u00f3 th\u1ec3 \u0111\u01b0\u1ee3c "
               "\u0111\u01b0a v\u00e0o ho\u1ea1t \u0111\u1ed9ng. Th\u01b0\u1eddng th\u00ec "
               "qu\u1ea3n l\u00fd d\u1ecbch v\u1ee5 kh\u00f4ng d\u00e0nh th\u1eddi gian "
               "thi\u1ebft l\u1eadp m\u1ee5c ti\u00eau r\u00f5 r\u00e0ng v\u00e0 v\u1eadn "
               "h\u00e0nh m\u00e0 kh\u00f4ng c\u00f3 k\u1ebf ho\u1ea1ch. V\u00ec d\u1ecbch "
               "v\u1ee5 c\u00f3 th\u1ec3 \u0111\u00f3ng g\u00f3p ph\u1ea7n l\u1edbn doanh "
               "thu v\u00e0 l\u1ee3i nhu\u1eadn c\u1ee7a m\u1ed9t c\u00f4ng ty, \u0111\u00f3 "
               "c\u00f3 th\u1ec3 l\u00e0 m\u1ed9t sai l\u1ea7m r\u1ea5t t\u1ed1n k\u00e9m."))
    b.append(p("C\u00e1c m\u1ee5c ti\u00eau n\u00ean:"))
    b.append(ul([
        "\u0110\u01b0\u1ee3c vi\u1ebft ra",
        "D\u1ec5 hi\u1ec3u",
        "\u0110\u1ea7y th\u00e1ch th\u1ee9c",
        "C\u00f3 th\u1ec3 \u0111\u1ea1t \u0111\u01b0\u1ee3c",
        "C\u00f3 th\u1ec3 \u0111o l\u01b0\u1eddng",
    ]))
    b.append(p("M\u1ed7i c\u00f4ng ty ph\u1ea3i t\u1ef1 ph\u00e1t tri\u1ec3n c\u00e1c "
               "th\u01b0\u1edbc \u0111o hi\u1ec7u n\u0103ng c\u1ee7a m\u00ecnh. C\u00e1c "
               "th\u01b0\u1edbc \u0111o hi\u1ec7u n\u0103ng h\u1eefu \u00edch, th\u01b0\u1eddng "
               "\u0111\u01b0\u1ee3c g\u1ecDi l\u00e0 chu\u1ea9n \u0111\u00e1nh gi\u00e1 ho\u1eb7c "
               "c\u00e1c ch\u1ec9 s\u1ed1 hi\u1ec7u n\u0103ng ch\u00ednh (KPI), bao g\u1ed3m "
               "nh\u1eefng n\u1ed9i dung sau:"))

    b.append(p("<b>C\u00e1c th\u01b0\u1edbc \u0111o t\u00e0i s\u1ea3n\u2014Thi\u1ebft b\u1ecb, "
               "Linh ki\u1ec7n v\u00e0 D\u1ee5ng c\u1ee5</b>"))
    b.append(p("<b>A7. Chu k\u1ef3 s\u1eeda ch\u1eec = S\u1edf ng\u00e0y t\u1eeb l\u00fac "
               "h\u1ecfng \u0111\u1ebfn l\u00fac c\u00f3 s\u1eabn \u0111\u1ec3 s\u1eed "
               "d\u1ee5ng. (L\u01b0u \u00fd r\u1eb1ng c\u00f3 th\u1ec3 chia th\u00e0nh a) "
               "s\u1edf ng\u00e0y k\u1ef3 thu\u1eadt vi\u00ean quay l\u1ea1i v\u00e0 b) "
               "th\u1eddi gian s\u1eeda ch\u1eec sau khi quy\u1ebft \u0111\u1ecbnh s\u1eeda "
               "linh ki\u1ec7n h\u1ecfng.)</b>"))
    b.append(eq(EQ[0]))
    b.append(eq(EQ[1]))
    b.append(eq(EQ[2]))
    b.append(eq(EQ[3]))
    b.append(eq(EQ[4]))
    b.append(eq(EQ[5]))
    b.append(eq(EQ[6]))
    b.append(eq(EQ[7]))
    b.append(eq(EQ[8]))
    b.append(eq(EQ[9]))

    b.append(p("<b>C\u00e1c th\u01b0\u1edbc \u0111o chi ph\u00ed</b>"))
    b.append(eq(EQ[10]))
    b.append(eq(EQ[11]))
    b.append(eq(EQ[12]))
    b.append(eq(EQ[13]))
    b.append(eq(EQ[14]))
    b.append(eq(EQ[15]))
    b.append(eq(EQ[16]))
    b.append(eq(EQ[17]))
    b.append(eq(EQ[18]))

    b.append(p("<b>C\u00e1c th\u01b0\u1edbc \u0111o thi\u1ebft b\u1ecb</b>"))
    b.append(p("<b>E5. Th\u1eddi gian l\u1eafp \u0111\u1eb7t = S\u1edf gi\u1edd v\u00e0 "
               "s\u1edf ph\u00fat t\u1eeb l\u00fac b\u1eafn \u0111\u1ea7u l\u1eafp \u0111\u1eb7t "
               "\u0111\u1ebfn l\u00fac c\u00f3 th\u1ec3 s\u1eed d\u1ee5ng. C\u00f3 th\u1ec3 "
               "t\u00ednh</b>"))
    b.append(p("<b>E1. Kh\u1ea3 n\u0103ng s\u1eabn c\u00f3 (Th\u1eddi gian ho\u1ea1t "
               "\u0111\u1ed9ng):</b>"))
    b.append(eq(EQ[19]))
    b.append(eq(EQ[20]))
    b.append(eq(EQ[21]))
    b.append(eq(EQ[22]))
    b.append(eq(EQ[23]))
    b.append(eq(EQ[24]))
    b.append(eq(EQ[25]))

    b.append(p("<b>C\u00e1c th\u01b0\u1edbc \u0111o ph\u00f2ng ng\u1eeba</b>"))
    b.append(eq(EQ[26]))
    b.append(eq(EQ[27]))
    b.append(eq(EQ[28]))
    b.append(eq(EQ[29]))
    b.append(eq(EQ[30]))

    b.append(p("<b>C\u00e1c th\u01b0\u1edbc \u0111o con ng\u01b0\u1eddi</b>"))
    b.append(p("<b>H1. Th\u1eddi gian ph\u1ea3n h\u1ed3i = S\u1edf gi\u1edd v\u00e0 "
               "s\u1edf ph\u00fat t\u1eeb l\u00fac y\u00eau c\u1ea7u h\u1ed7 tr\u1ee3 \u0111\u1ebfn "
               "l\u00fac b\u1eaft \u0111\u1ea7u c\u00f4ng vi\u1ec7c d\u1ef1 ki\u1ebfn.</b>"))
    b.append(p("<b>H2. Th\u1eddi gian kh\u00f4i ph\u1ee5c = Th\u1eddi gian t\u1eeb l\u00fac "
               "th\u00f4ng b\u00e1o h\u1ecfng \u0111\u1ebfn l\u00fac h\u1ec7 th\u1ed1ng "
               "v\u1eadn h\u00e0nh \u0111\u01b0\u1ee3c.</b>"))
    b.append(eq(EQ[31]))
    b.append(eq(EQ[32]))
    b.append(eq(EQ[33]))
    b.append(eq(EQ[34]))
    b.append(eq(EQ[35]))
    b.append(eq(EQ[36]))
    b.append(eq(EQ[37]))
    b.append(eq(EQ[38]))
    b.append(eq(EQ[39]))
    b.append(eq(EQ[40]))
    b.append(eq(EQ[41]))

    b.append(p("<b>V\u00ed d\u1ee5 t\u00ednh to\u00e1n:</b>"))
    b.append(p("Th\u01b0\u1edbc \u0111o quan tr\u1ecdng nh\u1ea5t cho vi\u1ec7c h\u1ed7 tr\u1ee3 "
               "thi\u1ebft b\u1ecb s\u1ea3n xu\u1ea5t l\u00e0 kh\u1ea3 n\u0103ng s\u1eabn c\u00f3 "
               "v\u1eadn h\u00e0nh, m\u00e0 ch\u00fang ta c\u0169ng g\u1ecDi l\u00e0 "
               "\u201cth\u1eddi gian ho\u1ea1t \u0111\u1ed9ng\u201d. \u0110\u00e2y l\u00e0 m\u1ee5c "
               "E1 v\u00e0 \u0111\u1ecbnh ngh\u012ba AO \u1edf tr\u00ean. \u0110\u00e2y l\u00e0 "
               "th\u01b0\u1edbc \u0111o \u201cth\u1ef1c t\u1ebf\u201d v\u1ec1 t\u1ef7 l\u1ec7 "
               "ph\u1ea7n tr\u0103m th\u1eddi gian thi\u1ebft b\u1ecb s\u1eabn c\u00f3 cho "
               "s\u1ea3n xu\u1ea5t. Trong v\u00ed d\u1ee5 sau, ch\u00fang ta \u0111\u00e1nh "
               "gi\u00e1 m\u1ed9t thi\u1ebft b\u1ecb t\u1ef1 \u0111\u1ed9ng h\u00f3a trong "
               "m\u1ed9t n\u0103m, t\u1ee9c 365 ng\u00e0y x 24 gi\u1edd m\u1ed7i ng\u00e0y = "
               "8,760 gi\u1edd \u201cho\u1ea1t \u0111\u1ed9ng\u201d t\u1ed1i \u0111a c\u00f3 "
               "th\u1ec3. Thi\u1ebft b\u1ecb c\u1ee7a ch\u00fang ta \u0111\u01b0\u1ee3c b\u1ea3o "
               "tr\u00ec ph\u00f2ng ng\u1eeba m\u1ed9t gi\u1edd m\u1ed7i th\u00e1ng (12 gi\u1edd "
               "m\u1ed7i n\u0103m), c\u00f9ng th\u00eam PM theo qu\u00fd l\u00e0 m\u1ed9t gi\u1edd "
               "n\u1eefa m\u1ed7i qu\u00fd (th\u00eam b\u1ed1n (4) gi\u1edd m\u1ed7i n\u0103m). "
               "\u0110\u00e3 x\u1ea3y ra m\u1ed9t l\u1ea7n h\u1ecfng g\u00e2y s\u00e1u gi\u1edd "
               "ng\u1eebng m\u00e1y. Nh\u01b0 v\u1eady, t\u1ed5ng th\u1eddi gian ng\u1eebng m\u00e1y "
               "cho to\u00e0n b\u1ed9 c\u00f4ng t\u00e1c b\u1ea3o tr\u00ec l\u00e0 12 + 4 + 6 = "
               "22 gi\u1edd."))
    b.append(eq(EQ[42]))
    b.append(p("\u0110i\u1ec1u \u0111\u00f3 s\u1ebd \u0111\u01b0\u1ee3c coi l\u00e0 hi\u1ec7u n\u0103ng "
               "ch\u1ea5p nh\u1eadn \u0111\u01b0\u1ee3c trong h\u1ea7u h\u1ebft c\u00e1c "
               "ho\u1ea1t \u0111\u1ed9ng, \u0111\u1eb7c bi\u1ec7t n\u1ebfu c\u00f4ng vi\u1ec7c "
               "PM c\u00f3 th\u1ec3 th\u1ef1c hi\u1ec7n v\u00e0o nh\u1eefng th\u1eddi \u0111i\u1ec3m "
               "kh\u00f4ng c\u1ea3n tr\u1edf s\u1ea3n xu\u1ea5t. Th\u00e1ch th\u1ee9c c\u1ee7a "
               "b\u1ea3o tr\u00ec l\u00e0 tr\u00e1nh c\u00e1c h\u1ecfng h\u00f3c \u1ea3nh h\u01b0\u1edfng "
               "x\u1ea5u \u0111\u1ebfn ho\u1ea1t \u0111\u1ed9ng s\u1ea3n xu\u1ea5t."))
    b.append(p("C\u00e1c chuy\u00ean gia t\u1ef1 \u0111\u1ed9ng h\u00f3a n\u00ean xem x\u00e9t "
               "chi ph\u00ed v\u00f2ng \u0111\u1eddi khi thi\u1ebft k\u1ebf ho\u1eb7c mua s\u1eafm "
               "m\u1ed9t h\u1ec7 th\u1ed1ng t\u1ef1 \u0111\u1ed9ng h\u00f3a. C\u00e1c nguy\u00ean "
               "t\u1eafc thi\u1ebft k\u1ebf nh\u1eb1m d\u1ec5 h\u1ed7 tr\u1ee3 bao g\u1ed3m:"))
    b.extend(_guidelines(GUIDELINES_VI))
    b.append(p("C\u00e1c quy t\u1eafc \u01b0u ti\u00ean cho b\u1ea3o tr\u00ec hi\u1ec7n \u0111\u1ea1i "
               "l\u00e0 coi an to\u00e0n l\u00e0 tr\u00ean h\u1ebft, nh\u1ea5n m\u1ea1nh ph\u00f2ng "
               "ng\u1eeba d\u1ef1 b\u00e1o, s\u1eeda ch\u1eec m\u1ecdi khuy\u1ebft t\u1ea1t ho\u1eb7c "
               "h\u1ecfng h\u00f3c v\u00e0, n\u1ebfu h\u1ec7 th\u1ed1ng ho\u1ea1t \u0111\u1ed9ng "
               "t\u1ed1t, n\u1ed7 l\u1ef1c l\u00e0m cho n\u00f3 ho\u1ea1t \u0111\u1ed9ng t\u1ed1t "
               "h\u01a1n."))

    b.append(h4("34.6 T\u00e0i li\u1ec7u tham kh\u1ea3o", "34.6 References"))
    b.append(refs(REFS))
    b.append(p("Ghi ch\u00fa c\u1ee7a t\u00e1c gi\u1ea3: V\u1edbi Internet s\u1eabn c\u00f3 \u0111\u1ec3 "
               "d\u1ec5 d\u00e0ng t\u00ecm ki\u1ebfm c\u00e1c \u1ea5n ph\u1ea9m v\u00e0 hi\u1ec7p "
               "h\u1ed9i chuy\u00ean m\u00f4n, vi\u1ec7c d\u00f9ng c\u00f4ng c\u1ee5 t\u00ecm "
               "ki\u1ebfm v\u1edbi c\u00e1c t\u1eeb kh\u00f3a s\u1ebd hi\u1ec7u qu\u1ea3 h\u01a1n "
               "m\u1ed9t danh s\u00e1ch in. T\u00ecm ki\u1ebfm tr\u00ean Internet theo c\u00e1c "
               "ch\u1ee7 \u0111\u1ec3 c\u1ee5 th\u1ec3 s\u1ebd lu\u00f4n \u0111\u01b0\u1ee3c c\u1eadp "
               "nh\u1eadt, trong khi t\u00e0i li\u1ec7u trong s\u00e1ch ch\u1ec9 c\u00f3 th\u1ec3 "
               "c\u1eadp nh\u1eadt \u0111\u1ebfn th\u1eddi \u0111i\u1ec3m in. T\u00ecm ki\u1ebfm "
               "v\u1edbi c\u00e1c t\u1eeb nh\u01b0 b\u1ea3o tr\u00ec, b\u1ea3o tr\u00ec ph\u00f2ng "
               "ng\u1eeba, \u0111\u1ed9 tin c\u1eady, th\u1eddi gian ho\u1ea1t \u0111\u1ed9ng "
               "(t\u00ecm \u0111\u01b0\u1ee3c t\u00e0i li\u1ec7u tham kh\u1ea3o t\u1ed1t h\u01a1n so "
               "v\u1edbi t\u1eeb kh\u1ea3 n\u0103ng s\u1eabn c\u00f3), kh\u1ea3 n\u0103ng b\u1ea3o "
               "tr\u00ec, kh\u1ea3 n\u0103ng h\u1ed7 tr\u1ee3, qu\u1ea3n l\u00fd d\u1ecbch v\u1ee5 "
               "v\u00e0 t\u1ef1 \u0111\u1ed9ng h\u00f3a b\u1ea3o tr\u00ec s\u1ebd mang l\u1ea1i "
               "r\u1ea5t nhi\u1ec1u th\u00f4ng tin, t\u1eeb \u0111\u00f3 b\u1ea1n c\u00f3 th\u1ec3 "
               "ch\u1ecdn nh\u1eefng g\u00ec m\u00ecnh c\u1ea7n."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("34.5 Performance Metrics and Benchmarks",
                "34.5 Performance Metrics and Benchmarks"))
    b.append(p("The heart of any management system is establishing the "
               "objectives that must be met. Once managers determine the "
               "objectives, then plans, budgets, and other parts of the "
               "management process can be brought into play. Too often "
               "service management fails to take the time to establish clear "
               "objectives and operates without a plan. As service may "
               "contribute a majority of a company\u2019s revenues and "
               "profits, that can be a very expensive mistake."))
    b.append(p("Objectives should be:"))
    b.append(ul([
        "Written",
        "Understandable",
        "Challenging",
        "Achievable",
        "Measurable",
    ]))
    b.append(p("Each company must develop its own performance measures. "
               "Useful performance measures, often referred to a benchmarks "
               "or key performance indicators (KPIs), include the following:"))

    b.append(p("<b>Asset Measures\u2014Equipment, Parts, and Tools</b>"))
    b.append(p("<b>A7. Repair Cycle = Days from failure until usable on hand. "
               "(Note that this may be divided into a) the technician\u2019s "
               "days to return and b) the repair time once the decision is "
               "made to repair the defective part.)</b>"))
    b.append(eq(EQ[0]))
    b.append(eq(EQ[1]))
    b.append(eq(EQ[2]))
    b.append(eq(EQ[3]))
    b.append(eq(EQ[4]))
    b.append(eq(EQ[5]))
    b.append(eq(EQ[6]))
    b.append(eq(EQ[7]))
    b.append(eq(EQ[8]))
    b.append(eq(EQ[9]))

    b.append(p("<b>Cost Measures</b>"))
    b.append(eq(EQ[10]))
    b.append(eq(EQ[11]))
    b.append(eq(EQ[12]))
    b.append(eq(EQ[13]))
    b.append(eq(EQ[14]))
    b.append(eq(EQ[15]))
    b.append(eq(EQ[16]))
    b.append(eq(EQ[17]))
    b.append(eq(EQ[18]))

    b.append(p("<b>Equipment Measures</b>"))
    b.append(p("<b>E5. Installation Time = Hours and minutes from "
               "installation start until usable. May calculate</b>"))
    b.append(p("<b>E1. Availability (Uptime):</b>"))
    b.append(eq(EQ[19]))
    b.append(eq(EQ[20]))
    b.append(eq(EQ[21]))
    b.append(eq(EQ[22]))
    b.append(eq(EQ[23]))
    b.append(eq(EQ[24]))
    b.append(eq(EQ[25]))

    b.append(p("<b>Preventive Measures</b>"))
    b.append(eq(EQ[26]))
    b.append(eq(EQ[27]))
    b.append(eq(EQ[28]))
    b.append(eq(EQ[29]))
    b.append(eq(EQ[30]))

    b.append(p("<b>Human Measures</b>"))
    b.append(p("<b>H1. Response Time = Hours and minutes from request for "
               "assistance until expected effort is started.</b>"))
    b.append(p("<b>H2. Restore Time = Time from notification of failure "
               "until system is operable.</b>"))
    b.append(eq(EQ[31]))
    b.append(eq(EQ[32]))
    b.append(eq(EQ[33]))
    b.append(eq(EQ[34]))
    b.append(eq(EQ[35]))
    b.append(eq(EQ[36]))
    b.append(eq(EQ[37]))
    b.append(eq(EQ[38]))
    b.append(eq(EQ[39]))
    b.append(eq(EQ[40]))
    b.append(eq(EQ[41]))

    b.append(p("<b>Example Calculation:</b>"))
    b.append(p("The most important measure for production equipment support "
               "is operational availability, which we also term "
               "\u201cuptime.\u201d This is item E1 and definition AO above. "
               "This is the \u201creal world\u201d measure of what percent of "
               "time equipment is available for production. In the following "
               "example, we evaluate an item of automation equipment for one "
               "year, which is 365 days x 24 hours per day = 8,760 total "
               "possible \u201cup\u201d hours. Our equipment gets preventive "
               "maintenance for one hour every month (12 hours per year) plus "
               "additional quarterly PM of another hour each quarter (four "
               "(4) more hours per year). There was one failure that resulted "
               "in six hours of downtime. Thus, total downtime for all "
               "maintenance was 12 + 4 + 6 = 22 hours."))
    b.append(eq(EQ[42]))
    b.append(p("That would be considered acceptable performance in most "
               "operations, especially if the PM work can be done at times "
               "that will not interfere with production. The maintenance "
               "challenge is to avoid failures that adversely affect "
               "production operations."))
    b.append(p("Automation professionals should consider life cycle cost when "
               "designing or acquiring an automation system. Design "
               "guidelines for supportability include:"))
    b.extend(_guidelines(GUIDELINES_EN))
    b.append(p("The preferred rules for modern maintenance are to regard "
               "safety as paramount, emphasize predictive prevention, repair "
               "any defect or malfunction, and, if the system works well, "
               "strive to make it work better."))

    b.append(h4("34.6 References", "34.6 References"))
    b.append(refs(REFS))
    b.append(p("Author\u2019s note: With the Internet available to easily "
               "search for publications and professional societies, using a "
               "search engine with key words will be more effective than a "
               "printed list. Internet search on specific topics will be "
               "continually up-to-date, whereas materials in a book can only "
               "be current as of the time of printing. Search with words like "
               "maintenance, preventive maintenance, reliability, uptime "
               "(finds better references than does the word availability), "
               "maintainability, supportability, service management, and "
               "maintenance automation will bring forth considerable "
               "information, from which you can select what you want."))

    return "".join(b)
