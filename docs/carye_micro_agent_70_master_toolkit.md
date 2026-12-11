# CARYE-SMCFBP-CBEYEEA v1.0 — Micro-Agent 70 Master Toolkit

**Initiative:** Community Affordable Rural Youth Agricultural Sustainable Mushroom Cultivation, Fungi-Based Food Production, Circular Bioeconomy & Rural Enterprise Employment Agent  
**License:** Open Knowledge Commons (CC BY-SA 4.0 / MIT for code)  
**Digital Stack:** GitHub Free · Python 3 · LibreOffice Calc · SQLite · OpenStreetMap · Google Forms / KoBoToolbox  

> **Evidence & Integrity Rule:** All bracketed fields (`[FIELD_INPUT]`, `[VERIFIED_QUOTE]`, `[ASSUMPTION]`) must be populated from verified local surveys, supplier quotes, or controlled pilot trials. Never substitute unverified estimates for observed field data.

---

## 1. Rural Mushroom Opportunity Assessment (Workstream A)

| Assessment Dimension | Guiding Questions | Data Source / Tool | Field Entry |
| :--- | :--- | :--- | :--- |
| Target Location | Province, Regency (*Kabupaten*), District (*Kecamatan*), Village (*Desa*) | BPS / Village Office | `[PROVINCE / KABUPATEN / DESA]` |
| Local Demand & Price | Current fresh/processed mushroom retail & wholesale price (IDR/kg) | Market Survey (3+ vendors) | `[MIN–MAX IDR/kg]` |
| Nutritional & Food Gap | Local protein affordability, stunting/food-security priority status | Puskesmas / Posyandu / BKKBN | `[STATUS / NOTES]` |
| Market Concentration | Number of existing producers, middleman (*tengkulak*) margin (%) | Trader & Farmer Interviews | `[PRODUCER_COUNT / MARGIN_%]` |
| Agricultural Residues | Dominant lignocellulosic waste, current disposal (burned/dumped/sold) | Village Residue Audit | `[RESIDUE_TYPES / TONS_YR]` |
| Youth & Women Cohort | Unemployed youth (18–30), women's groups (PKK/KWT), vulnerable households | Village Registry / Survey | `[PARTICIPANT_COUNT]` |
| Climate & Utilities | Ambient temp (°C), RH (%), water reliability, electricity stability, road access | Local Weather / Site Visit | `[TEMP_C / RH_% / ACCESS]` |
| Institutional Buyers | Local markets, *warung*, catering, schools/MBG kitchens, cooperatives (KUD/BUMDes) | Direct Buyer Outreach | `[BUYER_LIST]` |

---

## 2. Agricultural Residue Resource Inventory (Workstream C)

| Residue Type | Local Source | Peak Season (Months) | Current Use / Disposal | Collection & Transport Cost (IDR/kg) | Moisture Retention | Contamination Risk | Target Species Compatibility | Trial Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rice straw (*jerami padi*) | Rice mills / fields | `[MONTHS]` | `[BURNED / FEED]` | `[IDR/kg]` | Moderate–High | High (soil/mold spores) | *Pleurotus* spp., *Volvariella* | `[UNVALIDATED / TRIALED]` |
| Untreated sawdust (*serbuk gergaji*) | Local sawmills | `[MONTHS]` | `[WASTE / FUEL]` | `[IDR/kg]` | High | Low–Moderate (check wood type) | *Pleurotus* spp., *Lentinula* | `[UNVALIDATED / TRIALED]` |
| Corn cobs (*tongkol jagung*) | Corn shellers | `[MONTHS]` | `[BURNED / WASTE]` | `[IDR/kg]` | Moderate | Moderate (must crush & dry) | *Pleurotus* spp., *Calocybe* | `[UNVALIDATED / TRIALED]` |
| Sugarcane bagasse (*ampas tebu*) | Sugar mills / vendors | `[MONTHS]` | `[WASTE / FUEL]` | `[IDR/kg]` | High | High (residual sugar ferments fast) | *Pleurotus* spp. | `[UNVALIDATED / TRIALED]` |
| Coffee husk / spent grounds | Coffee processors | `[MONTHS]` | `[COMPOST / WASTE]` | `[IDR/kg]` | High | High (nitrogen-rich) | *Pleurotus* spp. (supplement only) | `[UNVALIDATED / TRIALED]` |
| Coconut coir / *sabut kelapa* | Copra / coconut processors | `[MONTHS]` | `[WASTE / FIBER]` | `[IDR/kg]` | Very High | Low (requires leaching/washing) | *Pleurotus* spp., *Calocybe* | `[UNVALIDATED / TRIALED]` |
| Banana pseudostem (*batang pisang*) | Banana farms | `[MONTHS]` | `[LEFT IN FIELD]` | `[IDR/kg]` | Very High | High (must chop & dry first) | *Pleurotus* spp. | `[UNVALIDATED / TRIALED]` |

---

## 3. Sustainable Mushroom Cultivation Technical Manual (Workstream B)

### Species Prioritization Matrix

| Species | Optimal Temp / RH | Cycle to First Harvest | Capital Barrier | Priority Tier |
| :--- | :--- | :--- | :--- | :--- |
| White/Grey Oyster (*Pleurotus ostreatus* / *P. pulmonarius*) | 22–28 °C / 80–90% | 21–30 days | Low (Zero-cost-first) | **Tier 1 (Default Pilot)** |
| Milky Mushroom (*Calocybe indica*) | 28–35 °C / 80–85% | 25–35 days | Low–Moderate (casing needed) | **Tier 2 (Hot lowlands)** |
| Shiitake (*Lentinula edodes*) | 14–22 °C / 75–85% | 60–90 days | Moderate–High (highland/cooling) | **Tier 3 (Highland only)** |

### 10-Step Plain-Language Cultivation SOP (Oyster Mushroom Pilot)

1. **Site Selection:** Shaded, well-ventilated, flood-free location away from livestock pens and open trash; concrete, compacted earth, or raised bamboo floor.
2. **Growing Room (*Kumbung*) Preparation:** Bamboo/recycled timber frame, woven bamboo (*gedek*) or paranet walls, thatch/tarpaulin roof, misting access, insect mesh on vents.
3. **Substrate Preparation:** Clean, dry base residue (e.g., untreated hardwood sawdust + rice bran + agricultural lime $\text{CaCO}_3$); target moisture 60–65% (squeeze test: damp, 1–2 drops max).
4. **Bagging & Pasteurisation:** Pack into heat-resistant PP bags (1.0–1.2 kg), fit ring & cotton/paper plug; steam-pasteurise in drum steamer at 95–100 °C for `[HOURS_BY_TRIAL]` hours; cool 12–24 hours in clean area.
5. **Inoculation:** Clean hands/tools with 70% alcohol; open plug briefly near flame/clean zone; add 1–2% verified grain/sawdust spawn; reseal plug.
6. **Incubation:** Dark/low-light clean rack at 24–28 °C until full white mycelium colonization (18–25 days). Quarantine any green/black/orange mold bags immediately.
7. **Fruiting Management:** Move colonized bags to fruiting area, open/slit bags, maintain 80–90% RH via manual misting 2–3x/day, indirect light, and gentle air exchange.
8. **Harvesting:** Pick whole clusters before cap edges curl upward or drop spores; twist gently at base; clean stump residue.
9. **Post-Harvest Handling:** Sort by grade, trim base, pack in perforated food-grade bags/crates; keep cool and shaded; sell fresh within 24 hours or route immediately to processing.
10. **Sanitation & Records:** Log batch ID, substrate formula, spawn lot, date, contamination count, and harvest weight (kg) per flush in the batch ledger.

---

## 4. Low-Cost Substrate Production Manual (Workstream C)

- **Validation Rule:** Never scale a new local residue mix without a 30-bag controlled trial (10 control bags + 20 test-formula bags) measuring colonization speed, contamination rate (%), and Biological Efficiency ($\text{BE}\% = \frac{\text{Fresh Mushroom Weight}}{\text{Dry Substrate Weight}} \times 100$).
- **Zero-Cost Preprocessing:** Solar-dry wet residues (rice straw, banana pseudostem, corn cobs) on clean tarps to <15% moisture before storage to prevent mycotoxin and *Trichoderma* growth.

---

## 5. Community Spawn Supply Strategy (Workstream D)

| Stage | Scope | Quality & Safety Gate |
| :--- | :--- | :--- |
| **Stage 1: Verified External Sourcing** | Purchase F2/F3 spawn from certified/reputable regional labs | Inspect for pure white mycelium, zero sour odor, zero green/black spots, batch date |
| **Stage 2: Cooperative Bulk Distribution** | Aggregate micro-producer orders to cut transport cost per bag | Insulated transport box, FIFO storage (<14 days), batch traceability log |
| **Stage 3: Youth Technician Training** | Train 2–4 youth in sterile technique, agar/grain prep, contamination ID | Practical competency exam + 0% contamination across 3 supervised test batches |
| **Stage 4: Community Spawn Lab** | Small-scale local lab (laminar flow / glovebox, pressure cooker/autoclave) | **Requires explicit human approval**, verified SOPs, and regulatory check |

---

## 6. Food Safety, Quality Assurance & Indonesian Regulatory Inclusion (Workstream F)

### Non-Negotiable Safety Rules
- **No unidentified wild mushrooms:** Cultivate only verified, approved edible strains from traceable spawn.
- **Zero contaminated/spoiled sales:** Any batch showing *Trichoderma* (green), *Aspergillus* (black), *Neurospora* (orange), sliminess, or ammonia odor is rejected from food channels.
- **Traceability:** Every harvest crate and processed package carries `BATCH_ID` (`YYYYMMDD-UNIT-SPEC`).

### Indonesian Compliance Pathway (Micro & Cooperative Enterprises)

| Requirement | Issuing Portal / Agency | Applicability | Action Status |
| :--- | :--- | :--- | :--- |
| **NIB (Nomor Induk Berusaha)** | OSS-RBA (`oss.go.id`) | All micro-enterprises (UMK) & cooperatives (KBLI 01139 / 10799) | `[PENDING / COMPLETED]` |
| **Koperasi Legal Entity** | Kemenkumham (AHU) / Dinas Koperasi | Youth Mushroom Production Cooperative (Model 2 & Hub) | `[PENDING / COMPLETED]` |
| **SPP-IRT (PIRT)** | OSS-RBA + Dinas Kesehatan Kabupaten | Shelf-stable packaged foods (dried mushrooms, chips, seasoning) | `[PENDING / COMPLETED]` |
| **BPOM MD** | BPOM (`e-reg.pom.go.id`) | High-risk / retort / institutional-scale processed foods | `[IF_APPLICABLE]` |
| **Sertifikat Halal (Self-Declare)** | BPJPH (`ptsp.halal.go.id`) | Micro/small processed food products (free quota via Pendamping PPH) | `[PENDING / COMPLETED]` |

---

## 7. Mushroom Food Processing Guide (Workstream G)

| Product | Processing Method | Shelf Life Target | Packaging | Primary Channel |
| :--- | :--- | :--- | :--- | :--- |
| **Fresh Graded Oyster** | Trim, grade A/B, cool storage | 1–3 days (ambient/chilled) | Perforated food-grade PP/crate | Traditional markets, *warung*, catering |
| **Solar-Dried Mushrooms** | Blanch/slice, solar cabinet dryer (<10% moisture) | 3–6 months | Heat-sealed PP/standing pouch + silica | Dry goods, wholesale, online |
| **Crispy Mushroom Chips** | Wash, shred, season, vacuum/spin-oil fry | 2–4 months | Foil/metallized pouch (PIRT label) | Retail *oleh-oleh*, minimarkets, online |
| **Mushroom Seasoning (*Kaldu Jamur*)** | Dry, mill to powder, blend with salt/spices | 6–12 months | Glass jar / foil sachet | Households, *warung*, institutional kitchens |

> **Labeling Rule:** No unverified health or medicinal claims. Use standard nutrition/ingredient labeling per BPOM/PIRT rules.

---

## 8. Circular Bioeconomy Implementation Framework (Workstream H)

```
[Local Farms / Mills] --(Agricultural Residues)--> [Substrate Prep & Pasteurisation]
         ^                                                       |
         |                                                       v
[Soil Amendment / Compost] <--(Verified Safe SMS)-- [Mushroom Cultivation (Fruiting)]
         ^                                                       |
         |                                                       v
[Local Crop Production] <--(Organic Fertilizer)-- [Fresh Sales + Value-Add Processing]
```

- **Spent Mushroom Substrate (SMS) Gate:** Test SMS for mold/pathogen load and C:N ratio before recommending as compost or soil amendment. Never route contaminated SMS directly to animal feed.

---

## 9. Youth Mushroom Entrepreneurship Curriculum (Workstream I)

| Module | Core Competencies | Duration | Assessment |
| :--- | :--- | :--- | :--- |
| **M1: Economic Justice & Cooperatives** | Open-book accounting, surplus sharing, anti-elite-capture governance | 4 hours | Group charter draft |
| **M2: Cultivation & Hygiene SOPs** | Substrate prep, inoculation, misting, contamination ID, sanitation | 12 hours | Practical bag-prep & QC check |
| **M3: Food Safety & Licensing** | Traceability, PIRT/Halal hygiene, safe harvesting & packaging | 4 hours | Mock audit checklist |
| **M4: Financial Literacy & Digital Records** | Cost-per-bag, break-even, Python/Calc ledger, buyer pitching | 6 hours | Complete 1-month mock ledger |

---

## 10. Community Mushroom Cooperative Business Model (Workstream E & I)

Three capital-tiered models (explicitly separating **Donated/Recycled**, **Already-Owned**, and **Newly Purchased** assets):

1. **Model 1 — Household Micro-Farm:** 100–300 baglog capacity; bamboo/recycled *kumbung*; family/youth labor; zero-debt entry.
2. **Model 2 — Youth Cooperative Mushroom Unit:** 1,000–3,000 baglog capacity; shared steamer, substrate mixer, and collective marketing; pooled risk.
3. **Model 3 — Rural Mushroom Enterprise Hub:** 5,000+ baglog capacity; centralized substrate/baglog production, processing kitchen (chips/seasoning/dryer), QC lab (Stage 4), and training center.

**Cooperative Surplus Rule (Example Governance Template — Subject to Member Vote):**  
`[X]%` Member Patronage Dividend (based on kg delivered/hours worked) · `[Y]%` Cooperative Working-Capital Reserve · `[Z]%` Youth Training & Community Fund.

---

## 11. Five Enterprise Financial Models (Section 5)

Implemented in the companion script `carye_financial_models.py` (UTF-8 CSV export, zero-imputation, strict `ASSUMPTION` vs. `VERIFIED_ACTUAL` tagging):
1. Household Mushroom Micro-Enterprise
2. Youth-Owned Mushroom Production Cooperative
3. Agricultural Substrate Production Enterprise
4. Mushroom Food-Processing Micro-Enterprise
5. Integrated Rural Mushroom Circular-Bioeconomy Hub

---

## 12. Rural Mushroom Market Access Strategy (Workstream J)

- **Channel Diversification:** Direct household/village sales (cash flow) + *pasar tradisional* & *warung* (volume) + catering/schools/restaurants (contracted Grade A) + processed shelf-stable goods (margin retention).
- **Anti-Oversupply Rule:** Do not expand baglog capacity until ≥70% of projected harvest has pre-identified buyer demand or processing capacity.

---

## 13. 90-Day Pilot Implementation Plan (Section 7)

| Phase | Days | Key Activities | Gate Deliverable |
| :--- | :--- | :--- | :--- |
| **1. Community Assessment** | 1–15 | Village survey, residue audit, buyer mapping, species selection | Community Mushroom Opportunity Assessment |
| **2. Pilot Design** | 16–30 | Select Model 1/2, design *kumbung*, source spawn, draft SOPs & budget | Rural Mushroom Pilot Implementation Plan *(Human Approval)* |
| **3. Technical Training** | 31–45 | Train youth cohort, build demo unit, launch digital batch ledger | Youth Mushroom Cultivation Training Programme |
| **4. Production Pilot** | 46–75 | Inoculate test batches, track contamination %, weigh harvests, log unit cost | Mushroom Production Pilot Report |
| **5. Market Testing** | 76–90 | Test pricing & channels, secure recurring buyers, validate unit economics | Rural Mushroom Enterprise Business Validation Report |

---

## 14. Monitoring, Evaluation and Learning (MEL) Framework (Section 8)

| Indicator | Metric Definition | Baseline | Target | Verified Actual |
| :--- | :--- | :--- | :--- | :--- |
| Youth Participation | Trained youth (disaggregated: women / low-income) | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Paid Employment | Paid positions created (distinct from unpaid trainees) | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Active Enterprises | Commercially active youth enterprises/cooperatives | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Production & Yield | Total kg harvested & avg g/baglog | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Contamination Rate | % of inoculated bags lost to mold/bacteria | `[BASE]` | `< 5%` | `[ACTUAL]` |
| Waste Recovery | kg of agricultural residue diverted from burning/waste | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Food Safety Compliance | % of batches passing hygiene & traceability checks | `[BASE]` | `100%` | `[ACTUAL]` |
| Market Access | Number of recurring buyers | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Participant Income | Verified net monthly earnings (IDR) | `[BASE]` | `[TARGET]` | `[ACTUAL]` |
| Circular Economy | % of SMS safely recovered/composted | `[BASE]` | `[TARGET]` | `[ACTUAL]` |

---

## 15. Risk Management Register (Section 9)

| Risk | Prob. | Impact | Preventive Mitigation | Owner | Frequency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Spawn contamination | Med | High | Stage 1–2 verified suppliers; visual/odor QC before inoculation | QC Assistant | Every delivery |
| Incorrect species ID | Low | Crit | Zero wild foraging; labeled spawn batches only | Trainer / Lead | Every batch |
| Substrate contamination | High | High | Solar-dry raw waste; full 95–100 °C steam pasteurisation | Substrate Tech | Every batch |
| Inadequate sanitation | Med | High | Daily *kumbung* sweep, footbath, 70% alcohol tools | Cultivation Lead | Daily |
| Temp / humidity swings | High | Med | Shade netting, misting schedule, ventilation flaps | Cultivation Asst | 3x Daily |
| Water / residue shortage | Med | High | Rainwater barrel storage; 2-month dry residue buffer | Coop Coord | Monthly |
| Market oversupply / spoilage | Med | High | Staggered inoculation; solar-dryer & chips fallback | Processing Lead | Weekly |
| Working-capital shortage | High | High | Zero-cost-first assets; cooperative revolving fund | Treasurer | Monthly |
| Weak coop governance | Med | High | Open-book Calc ledger; monthly member audit | Coop Board | Monthly |
| Unsafe processing | Low | Crit | PIRT hygiene SOPs, clean oil/moisture testing, batch recall log | Processing Lead | Every batch |

---

## 16. Community Mushroom Enterprise Scaling Strategy (Section 12)

- **Horizontal Replication:** Once a Model 2 Youth Cooperative achieves ≥3 consecutive profitable cycles with <5% contamination, replicate via *desa-to-desa* peer trainers using the open-source toolkit.
- **Hub-and-Spoke Federation:** Connect 5–10 village micro-farms/cooperatives to one Model 3 Hub for bulk spawn, centralized drying/seasoning, PIRT/Halal compliance, and institutional buyer contracts—keeping ownership and surplus distribution anchored in the village cooperatives.
