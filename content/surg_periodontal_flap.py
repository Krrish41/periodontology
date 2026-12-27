# -*- coding: utf-8 -*-
"""
Periodontology: Part 7 section IV, Surgical Therapy
Chapter 64 The Periodontal Flap (CCP Reference, PDF pages 966-976)
Merged with ECP Reference Chapter 41 Periodontal Flap (PDF pages 401-417; flap techniques are in the Chapter 65 module)
and the suturing section of ECP Reference Chapter 38 (PDF pages 378-385)

Essay topics:

1. Periodontal Flap: Definition, Indications, Classification and Design
2. Incisions and Elevation of the Flap
3. Suturing
4. Healing After Flap Surgery
"""

_NO_PAPERS = """No past question papers were available for this topic. Questions printed at the end of the **ECP Reference** chapter are listed with their page; its asterisks show how often a question was repeated in examinations. The remainder are predicted."""

CHAPTERS = [
    {
        "id": "surg_ch64_flap_classification",
        "title": "The Periodontal Flap: Definition, Indications, Classification & Flap Design",
        "badge": "15-Mark Essay Model",
        "category": "Surgical Therapy",
        "reading_time": "11 min read",
        "key_points": [
            "A flap is a section of gingiva and/or mucosa surgically separated from underlying tissue to give visibility of and access to bone and root (CCP Reference, p966; ECP Reference, p402).",
            "Three bases of classification: bone exposure, placement after surgery, management of the papilla (CCP p966; ECP p402-p403).",
            "Full-thickness (mucoperiosteal) flap includes the periosteum; used when resective osseous surgery is planned (CCP p966; ECP p402-p403).",
            "Partial-thickness (mucosal, split-thickness) flap leaves connective tissue and periosteum on the bone (CCP p966; ECP p402).",
            "Use partial thickness for thin crestal bone, dehiscence and fenestration (CCP p966; ECP p403).",
            "Palatal flaps cannot be displaced: the palate has no unattached gingiva (CCP p966; ECP p403).",
            "Conventional flap splits the papilla; papilla preservation flap keeps it whole in one flap (CCP p967; ECP p403).",
            "Good blood supply is an important consideration in design (CCP p967)."
        ],
        "clinical_pearl": "Plan every detail before the first cut: type of flap, exact place and type of incisions, bone management, closure and sutures (CCP p967).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Define and classify the periodontal flaps. Describe the step-by-step procedure of modified Widman flap. `[ECP p416 Long Essay 1, two asterisks]` (technique is in the Chapter 65 topic)
2. What are the indications of flap surgery? `[ECP p416 Long Essay 2, two asterisks]`

### Short Essay (5 marks)

1. Define and classify periodontal flaps. `[ECP p416 Short Essay 1, two asterisks]`
2. Write short note on types of periodontal flaps. `[ECP p416 Short Essay 2, one asterisk]`

### Brief Answers (2-3 marks)

1. In periodontal flap most important factor to be considered is: `[ECP p416-p417 MCQ 3, key (c) amount of attached gingiva]`
2. Lateral repositioning flap is done for: `[ECP p417 MCQ 6, key (a) gingival recession]`
3. Mucoperiosteal versus mucosal flap. (Predicted)
4. Why can a palatal flap not be displaced? (Predicted)"""
            },
            {
                "title": "2. Definitions",
                "content": """> **Periodontal flap:** "A periodontal flap is a section of gingiva and/or mucosa surgically separated from the underlying tissues to provide visibility of and access to the bone and root surface." `[CCP p966]`

> **Periodontal flap:** "A periodontal flap is a section of gingiva and/or mucosa, surgically elevated from the underlying tissues to provide visibility and access to the bone and root surface." `[ECP p402]`

- The flap also lets gingiva be **displaced** to another location in patients with **mucogingival involvement** `[CCP p966]`.

**Surgery** `[ECP p401]`

> "the art, practice or work of treating diseases, injuries or deformities by manual operation or instrumental application"

**Periodontal surgery (open)** `[ECP p401]`

> "intentional severing or incising of gingival tissue with the purpose of controlling or eliminating periodontal disease"

- Scaling and root planing (**blind or closed**) are therefore not included `[ECP p401]`."""
            },
            {
                "title": "3. When and Why: Indications and Objectives",
                "content": """**When to consider surgical pocket therapy** `[ECP p401]`

- To **open the pocket area** and remove all irritants from the tooth surface.
- To **eliminate or reduce** the pocket.
- The deeper the pocket, the harder the access: more surface to scale, root irregularities and furcation involvement. Resecting (gingivectomy) or displacing (flap) the soft tissue wall solves this `[ECP p401-p402]`.

**Indications and objectives of flap surgery** `[ECP p402]`

1. **Access** for root debridement
2. **Reduction or elimination** of pocket depth, so the patient can keep the root free of plaque
3. **Reshaping** soft and hard tissues to a harmonious, physiologic architecture
4. **Regeneration** of alveolar bone, periodontal ligament and cementum"""
            },
            {
                "title": "4. Classification by Bone Exposure",
                "content": """| Point | Full-thickness (mucoperiosteal) | Partial-thickness (mucosal, split-thickness) |
|---|---|---|
| **What is reflected** | All soft tissue **including the periosteum** | Only **epithelium and a layer of connective tissue** |
| **Bone** | Exposed | Covered by connective tissue and periosteum |
| **Indication** | **Resective osseous surgery** | Flap to be placed **apically**; bone not to be exposed; thin crestal bone; **dehiscence, fenestration** |
| **Source** | `[CCP p966]`, `[ECP p402-p403]` | `[CCP p966]`, `[ECP p402-p403]` |

**Is it wise to uncover bone?** `[CCP p966]`

- Data conflict. Bone stripped of periosteum **loses marginal bone**; leaving the periosteum prevents this.
- The difference is **usually not clinically significant**, but may matter in some cases. A reentry at **6 months** showed marginal loss facial to a premolar `[CCP p967]`.
- Periosteum left on bone can also **hold sutures** when the flap is displaced apically `[CCP p966]`."""
            },
            {
                "title": "5. Full versus Partial Thickness: The Printed Table",
                "content": """`[ECP p402, Table 41.1]`

| No. | Characteristic | Full thickness | Partial thickness |
|---|---|---|---|
| 1 | Dissection | Blunt | Sharp |
| 2 | Healing | Primary | Secondary |
| 3 | Technical difficulty | Relatively easy | Difficult |
| 4 | Bone defect treatment | Possible | Difficult |
| 5 | Blood supply to flap | Significant | Decreased |
| 6 | Elimination or reduction of pocket | Possible | Possible |
| 7 | Use with mucogingival surgery | Impossible | Possible |
| 8 | Bleeding | Less | Much |
| 9 | Postoperative swelling | Less | More |
| 10 | Postoperative pain and discomfort | Less | Much |
| 11 | Fixation of flaps | Not stated | Firm, with periosteal suture |
| 12 | Possibility of flap penetration | Less | Much |
| 13 | Thin flap by primary incision | Difficult | Easy |
| 14 | Augmentation of attached gingiva | Possible | Possible |

- **Compare:** CCP says **both** types can be displaced, which is mucogingival use `[CCP p966]`; ECP row 7 calls it impossible for full thickness. Both are kept."""
            },
            {
                "title": "6. Classification by Placement",
                "content": """| Type | Meaning | Source |
|---|---|---|
| **Nondisplaced** | Returned and sutured in its **original position** | `[CCP p966]`, `[ECP p403]` |
| **Displaced** | Placed **apically, coronally or laterally** to its original position | `[CCP p966]`, `[ECP p403]` |

- To displace a flap, the **attached gingiva must be totally separated** from the bone so that the unattached portion can move `[CCP p966]`.
- **Palatal flaps cannot be displaced**: there is no unattached gingiva `[CCP p966]`, `[ECP p403]`.
- **Apically displaced flap:** keeps the outer part of the pocket wall and turns it into **attached gingiva**. It both eliminates the pocket and **widens attached gingiva** `[CCP p966-p967]`."""
            },
            {
                "title": "7. Classification by Papilla, and Flap Design",
                "content": """| Point | Conventional flap | Papilla preservation flap |
|---|---|---|
| **Papilla** | **Split** beneath the contact point into facial and lingual or palatal halves; incision usually **scalloped** | **Entire papilla** stays in one flap |
| **Incisions** | Reach the tip of the papilla or near it | Crevicular interdental incisions, and a horizontal incision at the **base of the papilla** |
| **Used when** | Interdental space **too narrow**; flap is **to be displaced** | **Esthetics** matter; **bone regeneration** is attempted `[ECP p403]` |
| **Examples** | Modified Widman, undisplaced, apically displaced, flap for reconstructive procedures `[CCP p967]` | Papilla preservation flap |
| **Source** | `[CCP p967]`, `[ECP p403]` | `[CCP p967]`, `[ECP p403]` |

**Design depends on** `[CCP p967]`

1. Surgical judgment and **objectives**
2. **Access** needed to bone and roots
3. **Final position** of the flap
4. **Blood supply** to the flap"""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- **Three B-P-P bases:** Bone exposure, Placement, Papilla `[CCP p966]`.
- **Mucoperiosteal** equals full thickness; **mucosal** equals partial `[CCP p966]`.
- Tissue remodels remarkably: a junctional epithelium removed at surgery **re-forms from oral epithelium**, and a replaced full-thickness flap forms attached tissue again `[CCP p975, Science Transfer]`.
- Choose the flap by the outcome wanted; design, bone technique and suturing must be specific to each procedure `[CCP p975]`."""
            },
            {
                "title": "9. Must-Draw Diagram: Full- and Partial-Thickness Flaps",
                "content": "Draw two sections side by side: periosteum lifted with the flap, and periosteum left on the bone `[CCP p967, Figure 64-1]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Full-Thickness vs Partial-Thickness Flap",
                "headers": ["Feature", "Full thickness", "Partial thickness"],
                "rows": [
                    ["**Other name**", "Mucoperiosteal", "Mucosal, split-thickness"],
                    ["**Periosteum**", "Lifted with the flap", "Left on the bone"],
                    ["**Dissection**", "Blunt, periosteal elevator", "Sharp, scalpel"],
                    ["**Main use**", "Resective osseous surgery", "Apical placement, dehiscence, fenestration"],
                    ["**Blood supply to flap**", "Significant", "Decreased"],
                    ["**Source**", "`[CCP p966, p970; ECP p402-p403]`", "`[CCP p966, p970; ECP p402-p403]`"]
                ]
            },
            {
                "title": "Conventional vs Papilla Preservation Flap",
                "headers": ["Feature", "Conventional", "Papilla preservation"],
                "rows": [
                    ["**Papilla**", "Split", "Kept whole in one flap"],
                    ["**Interdental space**", "Narrow", "Must be adequate"],
                    ["**Displacement**", "Suitable", "Not the aim"],
                    ["**Best for**", "Pocket reduction, displaced flaps", "Esthetics, regeneration"],
                    ["**Source**", "`[CCP p967; ECP p403]`", "`[CCP p967, p985; ECP p403]`"]
                ]
            }
        ],
        "must_draw": "Full-thickness flap with periosteum lifted, beside a partial-thickness flap with periosteum left on bone.",
        "viva_questions": [
            "Define a periodontal flap. (Answer: A section of gingiva and/or mucosa surgically separated from the underlying tissues to provide visibility of and access to the bone and root surface [CCP p966; ECP p402].)",
            "Name the three bases of flap classification. (Answer: Bone exposure, placement after surgery and management of the papilla [CCP p966; ECP p402-p403].)",
            "What does a full-thickness flap contain? (Answer: All the soft tissue, including the periosteum [CCP p966; ECP p402].)",
            "What does a partial-thickness flap contain? (Answer: Epithelium and a layer of connective tissue only [CCP p966; ECP p402].)",
            "When is a full-thickness flap indicated? (Answer: When resective osseous surgery is planned [CCP p966; ECP p403].)",
            "When is a partial-thickness flap necessary? (Answer: With thin crestal bone, dehiscence or fenestration [CCP p966; ECP p403].)",
            "What happens to marginal bone stripped of periosteum? (Answer: Some marginal bone is lost [CCP p966].)",
            "Why can palatal flaps not be displaced? (Answer: There is no unattached gingiva in the palate [CCP p966; ECP p403].)",
            "In which directions can a flap be displaced? (Answer: Apically, coronally or laterally [CCP p966; ECP p403].)",
            "What is the double benefit of the apically displaced flap? (Answer: It eliminates the pocket and widens the attached gingiva [CCP p967].)",
            "What is a conventional flap? (Answer: One that splits the papilla into facial and lingual or palatal halves [CCP p967; ECP p403].)",
            "When is a conventional flap used? (Answer: When interdental spaces are too narrow, or the flap is to be displaced [CCP p967; ECP p403].)",
            "When is a papilla preservation flap indicated? (Answer: When esthetics matter or regeneration is attempted [ECP p403].)",
            "Give the four objectives of flap surgery. (Answer: Access, pocket reduction, reshaping of tissues and regeneration [ECP p402].)",
            "Which flap has blunt dissection? (Answer: Full thickness [CCP p970; ECP p402].)",
            "Which flap has the better blood supply? (Answer: Full thickness [ECP p402].)"
        ]
    },
    {
        "id": "surg_ch64_flap_incisions",
        "title": "Incisions in Periodontal Flap Surgery & Elevation of the Flap",
        "badge": "5-Mark Short Note Model",
        "category": "Surgical Therapy",
        "reading_time": "9 min read",
        "key_points": [
            "Horizontal incisions: internal bevel (first), crevicular (second) and interdental (third) (CCP Reference, p968-p969; ECP Reference, p403-p404).",
            "The internal bevel incision removes the pocket lining, conserves the outer gingiva and leaves a thin flap margin (CCP p968; ECP p404).",
            "It is also called the first incision or reverse bevel incision (CCP p969; ECP p404).",
            "First and second incisions form a V-shaped wedge of inflamed tissue ending at or near the crest (CCP p969; ECP p404).",
            "The Orban knife usually makes the third incision (CCP p969; ECP p404).",
            "A flap without vertical incisions is an envelope flap (CCP p970; ECP p404).",
            "Vertical incisions go at the line angles and beyond the mucogingival junction (CCP p970; ECP p404).",
            "Blunt dissection raises a full-thickness flap; sharp dissection raises a partial-thickness flap (CCP p970; ECP p405)."
        ],
        "clinical_pearl": "Never place a vertical incision through the center of a papilla or over a root surface. Place it at the line angle, taking in the papilla or avoiding it completely (CCP p970; ECP p404).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Short Essay (5 marks)

1. Write short note on incisions in periodontal flap surgery. `[ECP p416 Short Essay 3, one asterisk]`
2. Internal bevel incision. (Predicted)
3. Vertical incisions: rules and where to avoid them. (Predicted)

### Brief Answers (2-3 marks)

1. The internal bevel incision of a periodontal flap: `[ECP p417 MCQ 7, key (d) removes the lining of the pocket wall]`
2. The reverse bevel incision is made to: `[ECP p417 MCQ 9, key (b) remove the infected tissue]`
3. Envelope flap. (Predicted)
4. Interdental denudation procedure. (Predicted)"""
            },
            {
                "title": "2. Overview of Incisions",
                "content": """| Flap | Incisions | Source |
|---|---|---|
| **Conventional** | Horizontal: internal bevel, crevicular, interdental. Vertical: oblique releasing | `[CCP p968-p970]`, `[ECP p403]` |
| **Papilla preservation** | Crevicular, with **no incisions across the interdental papilla** | `[ECP p403]` |

- **Horizontal incisions** run along the gingival margin in a mesial or distal direction `[CCP p968]`."""
            },
            {
                "title": "3. Internal Bevel Incision (First Incision)",
                "content": """- Starts at a **distance from the gingival margin** and is aimed at the **bone crest** `[CCP p968]`; ECP gives the distance as **1 to 2 mm** `[ECP p404]`.
- It is **basic to most flap procedures**: the flap is reflected from it.

**Three objectives** `[CCP p968]`, `[ECP p404]`

1. Removes the **pocket lining**.
2. Conserves the relatively uninvolved **outer surface** of the gingiva, which becomes attached gingiva if placed apically.
3. Produces a **sharp, thin flap margin** to adapt to the bone-tooth junction.

**Names** `[CCP p969]`

- **First incision:** the initial one.
- **Reverse bevel incision:** its bevel is opposite to that of the gingivectomy incision.

**Other facts**

- Starting point depends on whether the flap will be **apically displaced or not** `[CCP p969]`.
- The collar of gingiva left around the tooth holds the pocket epithelium and granulomatous tissue; it is discarded after the next two incisions `[CCP p969]`.

| Blade | CCP Reference | ECP Reference |
|---|---|---|
| **Internal bevel** | #11 or #15 `[CCP p969]` | No. 15 and No. 12 `[ECP p404]` |
| **Crevicular** | Beak-shaped #12D `[CCP p969]` | No. 12B `[ECP p404]` |"""
            },
            {
                "title": "4. Crevicular (Second) Incision",
                "content": """- From the **base of the pocket to the crest of the bone**, carried around the **entire tooth** `[CCP p969]`, `[ECP p404]`.
- With the first incision it forms a **V-shaped wedge** ending at or near the crest.

**The wedge contains** `[CCP p969]`, `[ECP p404]`

- Inflamed, granulomatous **lateral pocket wall**
- **Junctional epithelium**
- **Connective tissue fibers** between the pocket base and the crest"""
            },
            {
                "title": "5. Interdental (Third) Incision",
                "content": """1. A **periosteal elevator** enters the internal bevel incision and separates the flap from bone. This exposes the apical end of the first incision `[CCP p969]`.
2. The **Orban knife** separates the **collar of gingiva**, facially, lingually and **interdentally**, joining the facial and lingual segments `[CCP p969]`, `[ECP p404]`.
3. A **curette or large scaler (U15/30)** removes the freed tissue `[CCP p969]`, `[ECP p404]`.
4. Curette the remaining connective tissue in the osseous lesion so that the **whole root and adjacent bone** can be seen `[CCP p969-p970]`."""
            },
            {
                "title": "6. Vertical (Oblique Releasing) Incisions",
                "content": """- **Envelope flap:** only horizontal incisions; enough if access is good and **no displacement** is planned `[CCP p970]`, `[ECP p404]`.
- Vertical incisions may be at **one or both ends**. **Both ends** are necessary for an apically displaced flap `[CCP p970]`; ECP also uses one for **isolated deep pockets** `[ECP p404]`.
- Extend **beyond the mucogingival line** into alveolar mucosa, to release the flap.

**Avoid** `[CCP p970]`, `[ECP p404]`

1. **Lingual and palatal** areas
2. The **center of a papilla**
3. The **radicular surface** of a tooth
4. **Short flaps** (mesiodistally) with **long apical incisions**: they endanger the blood supply

- **Place at the line angles**, to include or completely avoid the papilla. ECP names the **#11 or #15** blade `[ECP p404]`."""
            },
            {
                "title": "7. Other Incisions",
                "content": """| Incision | Description | Source |
|---|---|---|
| **Thinning** | Mostly **palatal flap** and **distal wedge**; from the coronal gingiva toward the base of the flap | `[ECP p404]` |
| **Periosteal releasing** | When **displacing** the flap; at the base of the flap, to sever the periosteum; No. 11 or 15 blade | `[ECP p404]` |
| **Interdental denudation** | Horizontal, internal bevel, **nonscalloped** incisions remove the papillae and denude the interdental space | `[CCP p970]` |

- **Interdental denudation** completely removes the inflamed interdental area. It heals by **secondary intention** with excellent contour. **Contraindicated with bone grafts** `[CCP p970]`."""
            },
            {
                "title": "8. Elevation of the Flap",
                "content": """| Flap | Dissection | Instrument | Source |
|---|---|---|---|
| **Full thickness** | **Blunt** | Periosteal elevator, moved mesially, distally and apically | `[CCP p970]`, `[ECP p405]` |
| **Partial thickness** | **Sharp** | Surgical scalpel, #11 or #15 | `[CCP p970]`, `[ECP p405]` |

- **Combination:** start as full thickness, then partial at the **apical** part. The coronal bone that needs remodeling is exposed, while the rest stays protected by periosteum `[CCP p970]`."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- Order: **Internal bevel, Crevicular, Interdental** `[CCP p969]`.
- The wedge is **V-shaped** `[CCP p969]`.
- No vertical incision equals **envelope** flap `[CCP p970]`.
- MCQ 9 at `[ECP p417]` keys only "remove the infected tissue", although the text lists access and a thin margin as well `[ECP p404]`."""
            },
            {
                "title": "10. Must-Draw Diagram: The Three Incisions",
                "content": "Draw a tooth, pocket and crest with the first, second and third incisions numbered, and correct and incorrect vertical incisions `[CCP p969-p970]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "The Three Horizontal Incisions",
                "headers": ["Feature", "Internal bevel", "Crevicular", "Interdental"],
                "rows": [
                    ["**Order**", "First", "Second", "Third"],
                    ["**Start**", "Distance from the margin", "Base of the pocket", "After the flap is raised"],
                    ["**Ends at**", "At or near the crest", "Crest of the bone", "Frees the collar between teeth"],
                    ["**Blade (CCP)**", "#11 or #15", "#12D", "Orban knife"],
                    ["**Blade (ECP)**", "No. 15 and No. 12", "No. 12B", "Orban knife"],
                    ["**Source**", "`[CCP p968-p969; ECP p404]`", "`[CCP p969; ECP p404]`", "`[CCP p969; ECP p404]`"]
                ]
            }
        ],
        "must_draw": "Three numbered horizontal incisions on a tooth section, with correct and incorrect vertical incisions.",
        "viva_questions": [
            "Name the three horizontal incisions in order. (Answer: Internal bevel, crevicular and interdental [CCP p968-p969; ECP p403].)",
            "Give two other names for the internal bevel incision. (Answer: First incision and reverse bevel incision [CCP p969; ECP p404].)",
            "Why is it called reverse bevel? (Answer: Its bevel is opposite to the gingivectomy incision [CCP p969].)",
            "List the three objectives of the internal bevel incision. (Answer: Removes the pocket lining, conserves the outer gingiva and gives a sharp, thin margin [CCP p968; ECP p404].)",
            "How far from the margin does it start in the ECP text? (Answer: 1 to 2 mm [ECP p404].)",
            "Where does the crevicular incision run? (Answer: From the base of the pocket to the crest of the bone [CCP p969; ECP p404].)",
            "What shape of tissue do the first two incisions form? (Answer: A V-shaped wedge [CCP p969; ECP p404].)",
            "What does the wedge contain? (Answer: Inflamed pocket wall, junctional epithelium and connective tissue fibers [CCP p969; ECP p404].)",
            "Which blade makes the crevicular incision? (Answer: #12D in CCP, No. 12B in ECP [CCP p969; ECP p404].)",
            "Which knife makes the interdental incision? (Answer: The Orban knife [CCP p969; ECP p404].)",
            "What is an envelope flap? (Answer: A flap raised with no vertical incisions [CCP p970; ECP p404].)",
            "Where are vertical incisions placed? (Answer: At the line angles of the tooth [CCP p970; ECP p404].)",
            "Where are vertical incisions avoided? (Answer: Lingual and palatal areas, the center of the papilla and the radicular surface [CCP p970; ECP p404].)",
            "Why avoid short flaps with long apical incisions? (Answer: They endanger the blood supply [CCP p970; ECP p404].)",
            "When is interdental denudation contraindicated? (Answer: When bone grafts are used [CCP p970].)",
            "How is a full-thickness flap raised? (Answer: By blunt dissection with a periosteal elevator [CCP p970; ECP p405].)",
            "What is a periosteal releasing incision for? (Answer: To sever the periosteum at the flap base when displacing the flap [ECP p404].)"
        ]
    },
    {
        "id": "surg_ch64_suturing",
        "title": "Suturing in Periodontal Surgery: Principles, Materials, Needles, Knots & Techniques",
        "badge": "15-Mark Essay Model",
        "category": "Surgical Therapy",
        "reading_time": "13 min read",
        "key_points": [
            "Sutures hold the flap in position until healing no longer needs them (CCP Reference, p971).",
            "Use the smallest needle and suture, take an adequate bite, stay in keratinized tissue, use the fewest sutures (ECP Reference, p378).",
            "Monofilament avoids the wicking effect of braided sutures (CCP p971).",
            "Plain gut lasts 30 days, chromic gut 45 to 60 days (CCP p971).",
            "The needle enters at right angles, at least 2 to 3 mm from the incision; the knot never lies over the incision (CCP p971).",
            "Direct loop gives better closure; figure-eight is for flaps not in close apposition (CCP p972).",
            "The continuous independent sling uses teeth as anchors, so the two flaps do not pull on each other (CCP p973).",
            "Periosteal sutures hold apically displaced partial-thickness flaps: holding and closing sutures (CCP p973)."
        ],
        "clinical_pearl": "If the tissue blanches, the suture is too tight. Tension causes necrosis and loss of the suture (ECP p379).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss suture materials and suturing techniques in periodontal surgery. (Predicted)

### Short Essay (5 marks)

1. Types of sutures. `[ECP p387 Short Essay 3, one asterisk]`
2. Suturing techniques. `[ECP p387 Short Essay 5, two asterisks]`
3. Periosteal suture. (Predicted)

### Brief Answers (2-3 marks)

1. Which statement is false regarding the principle of suturing? `[ECP p388 MCQ 3, key (d); see Points to Watch]`
2. Sling suture versus direct loop suture. (Predicted)
3. Parts of a surgical needle. (Predicted)
4. Wicking effect. (Predicted)"""
            },
            {
                "title": "2. Purpose, Goals and Principles",
                "content": """> **Purpose of suturing:** "The purpose of suturing is to maintain the flap in the desired position until healing has progressed to the point where sutures are no longer needed." `[CCP p971]`

- First reexamine and cleanse the area. Place the flap **without tension** and hold it with light gauze pressure so a clot forms `[CCP p971]`.

| Goals `[ECP p378]` | Principles `[ECP p378]` |
|---|---|
| Maintains **hemostasis** | **Smallest** needle and suture |
| Healing by **primary intention** | **Adequate bite** of tissue |
| Reduces postoperative **pain** | Place in **keratinized** tissue |
| Permits proper **flap position** | **Minimum number** of sutures |
| Prevents **bone exposure**, delayed healing and unnecessary resorption | **Obliterate dead space** between flap and bone |
| | Knot **not too tight** |

- **Cardinal rule:** no tension to the point of **blanching**; it causes necrosis and loss of the suture `[ECP p379]`."""
            },
            {
                "title": "3. Suture Materials",
                "content": """**CCP classification** `[CCP p971, Box 64-1]`

| Group | Material | Structure | Time given |
|---|---|---|---|
| **Nonabsorbable** | Silk | Braided | |
| | Nylon (Ethilon) | Monofilament | |
| | ePTFE (Gore-Tex) | Monofilament | |
| | Polyester (Ethibond) | Braided | |
| **Absorbable, surgical gut** | Plain gut | Monofilament | **30 days** |
| | Chromic gut | Monofilament | **45-60 days** |
| **Absorbable, synthetic** | Polyglycolic (Vicryl, Dexon) | Braided | **16-20 days** |
| | Polyglecaprone (Monocryl) | Monofilament | **90-120 days** |
| | Polyglyconate (Maxon) | Monofilament | Not given |

**ECP classification** `[ECP p378]`

| Basis | Types |
|---|---|
| **Filaments** | Monofilament: steel, nylon. Multifilament: silk, cotton |
| **Resorbability** | Absorbable, nonabsorbable |
| **Natural** | Absorbable: plain gut, chromic gut, collagen. Nonabsorbable: silk, cotton, linen |
| **Synthetic** | Absorbable: polyglactin, polyglycolic, polyglyconate. Nonabsorbable: nylon, polyester, "decron" (as printed), polypropylene |

**Key facts** `[CCP p971]`

- **Resorbable** sutures add comfort and remove the need for a suture removal visit.
- **Wicking effect:** braided sutures can draw oral bacteria into deeper wound areas; monofilament lessens this.
- **Braided silk** was the usual nonresorbable suture: easy to use, low cost. **ePTFE** is an excellent nonresorbable monofilament in wide use.
- **Gut** is purified collagen from **sheep or cattle intestine**. **Chromic salts** make it resist enzymes and last longer."""
            },
            {
                "title": "4. Needles and Knots",
                "content": """**Parts of the needle** `[ECP p378]`

1. **Eye**
2. **Body:** widest point, the "grasping area"
3. **Point:** conventional or reverse cutting

| Needle basis | Types `[ECP p378]` |
|---|---|
| **Shape** | Straight; curved 1/4, 3/4, 1/2, 5/8 |
| **Eye** | Eyed (suture tied on); **eyeless or swaged** (metal compressed around the suture) |
| **Function** | Tapered; cutting, conventional or reverse |

**Parts of a knot** `[ECP p378]`: the **loop**, the **knot** itself, and the **ears** (cut ends).

| Knot | How it is tied | Source |
|---|---|---|
| **Square** | One throw clockwise, second anticlockwise | `[ECP p378]` |
| **Granny's** | Two or three ties in the **same** direction | `[ECP p378]` |
| **Surgeon's 1** | First throw **twice** clockwise, second in the opposite direction | `[ECP p379]` |
| **Surgeon's 2** | First tie double, second also double in the opposite direction | `[ECP p379]` |"""
            },
            {
                "title": "5. Placement Rules",
                "content": """`[CCP p971]`

1. Enter at **right angles**, no less than **2 to 3 mm** from the incision.
2. Follow the **curve of the needle**.
3. Keep the **knot off the incision**.
4. In the papilla, enter and exit **below the imaginary line** at the base of the papillary triangle.
5. **Palatal flap:** the palate is divided into **four quadrants**. Slight or moderate elevation: suture in the quadrant **closest to the teeth**. Substantial elevation: suture in the **central** quadrants.

- **Dressing** is not needed when the flap is not apically displaced, except for comfort `[CCP p971]`."""
            },
            {
                "title": "6. Interrupted Techniques",
                "content": """**List** `[ECP p379]`: direct or loop, figure-eight, horizontal mattress, vertical mattress, distal wedge or anchor, periosteal.

| Suture | Steps | Use | Source |
|---|---|---|---|
| **Direct loop** | Outer surface of first flap, **undersurface** of the opposite flap, back, tie | Better papillary closure; **bone grafts**; close apposition of scalloped incisions | `[CCP p972]`, `[ECP p380]` |
| **Figure-eight** | Outer surface of first flap, **outer surface** of the opposite flap, back, tie. **Thread lies between the flaps** | Flaps **not in close apposition**: apical position or nonscalloped incisions. Simpler | `[CCP p972]`, `[ECP p380]` |
| **Sling** | Engage the flap, encircle the tooth, engage the next interdental area of the same flap, return, tie | Flap on **one surface** of a tooth, two interdental spaces | `[CCP p972-p973]` |
| **Horizontal mattress** | In **7-8 mm** apical at the mesiobuccal line angle, out **4-5 mm** through the epithelialized surface at the distobuccal line angle; repeat lingually; tie buccally | **Diastemata, wide** interdental spaces; holds the papilla snugly on bone | `[CCP p973]`, `[ECP p381]` |
| **Vertical mattress** | In about **7 mm** apical to the papilla tip, out **2-3 mm** from the tip; repeat lingually; tie buccally | Listed as an interrupted type | `[ECP p381]` |

- Two horizontal mattress sutures are often necessary; do not let them come close together at the **midpoint of the papilla base** `[CCP p973]`."""
            },
            {
                "title": "7. Anchor and Periosteal Sutures",
                "content": """| Suture | Steps | Use | Source |
|---|---|---|---|
| **Anchor (distal wedge)** | Needle at the **line angle** of one flap, around the tooth, **beneath the opposite flap**, tie | Flap mesial or distal to a tooth; lone-standing tooth | `[CCP p973, p975]`, `[ECP p382]` |
| **Closed anchor** | **Direct suture** closes the proximal flap; one thread goes round the tooth; tie the two threads | Edentulous area mesial or distal to a tooth | `[CCP p973]` |
| **Periosteal** | Needle point **perpendicular to bone**; move along bone **below the periosteum**; rotate and exit | Apically displaced **partial-thickness** flaps | `[CCP p973]`, `[ECP p382]` |

**Two periosteal sutures** `[CCP p973, p975]`

1. **Holding suture:** a horizontal mattress at the **base** of the displaced flap. Done **first**.
2. **Closing suture:** fixes the **flap edges** to the periosteum."""
            },
            {
                "title": "8. Continuous Techniques",
                "content": """**List** `[ECP p379]`: papillary sling, horizontal mattress, vertical mattress.

**Continuous, independent sling suture** `[CCP p973]`, `[ECP p383]`

1. Start at the facial papilla **closest to the midline**, where the final knot is easiest.
2. Sling around each tooth and engage **each facial papilla**.
3. **Anchor around the last tooth**, so the lingual sutures do not pull the facial flap.
4. Suture the lingual or palatal flap in the same way.
5. **Anchor again** around the last tooth, then tie the final knot.

- **Use:** both facial and lingual flaps over **many teeth**. Especially apt in the **maxilla**: palatal gingiva is attached and fibrous, facial tissue thinner and mobile `[CCP p973]`.
- **Advantage:** flaps are tied to the **teeth, not to each other**. They buckle less and the forces are better distributed `[CCP p971, p973]`.
- **Continuous mattress** (horizontal or vertical): the same path, with a mattress bite at each papilla `[ECP p384-p385]`; CCP uses it for diastemata and wide spaces `[CCP p973-p974]`."""
            },
            {
                "title": "9. Points to Watch",
                "content": """| Point | CCP Reference | ECP Reference |
|---|---|---|
| **Gut** | Monofilament `[CCP p971]` | Listed as natural absorbable; filament type not stated `[ECP p378]` |
| **Absorbable list** | Adds polyglecaprone `[CCP p971]` | Adds collagen and polyglactin `[ECP p378]` |
| **Vicryl** | Placed under polyglycolic `[CCP p971]` | Polyglactin listed separately `[ECP p378]` |
| **Sling suture** | Single interrupted sling described `[CCP p972-p973]` | Only continuous papillary sling listed `[ECP p379]` |

- **MCQ 3** `[ECP p388]` asks for the false statement and keys **(d)**, needle grasped two-thirds from the swaged area to the tip. Option (a), "knot tied tightly", also disagrees with the text, which says the knot should not be too tight `[ECP p378]`."""
            },
            {
                "title": "10. Viva Pearls & Rapid Review",
                "content": """- **Loop:** undersurface of the opposite flap. **Figure-eight:** outer surface `[CCP p972]`.
- **Grafts** need the direct loop `[CCP p972]`.
- **Split flap** needs the periosteal suture `[CCP p973]`.
- **Distal wedge** needs the anchor suture `[CCP p973]`."""
            },
            {
                "title": "11. Must-Draw Diagram: Loop, Figure-Eight, Sling and Periosteal Sutures",
                "content": "Draw the direct loop and figure-eight in section, and the sling and mattress from the facial side `[CCP p972-p975]`, `[ECP p380-p385]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Direct Loop vs Figure-Eight Suture",
                "headers": ["Feature", "Direct loop", "Figure-eight"],
                "rows": [
                    ["**Opposite flap entered from**", "Undersurface", "Outer surface"],
                    ["**Thread between the flap edges**", "Not described", "Yes"],
                    ["**Papillary closure**", "Better", "Less close"],
                    ["**Use**", "Bone grafts, scalloped incisions", "Apical position, nonscalloped incisions"],
                    ["**Ease**", "Less simple", "Simpler"],
                    ["**Source**", "`[CCP p972; ECP p380]`", "`[CCP p972; ECP p380]`"]
                ]
            },
            {
                "title": "Resorbable vs Nonresorbable Sutures",
                "headers": ["Feature", "Resorbable", "Nonresorbable"],
                "rows": [
                    ["**Examples**", "Plain gut, chromic gut, polyglycolic", "Silk, nylon, ePTFE, polyester"],
                    ["**Removal visit**", "Not needed", "Needed"],
                    ["**Most common**", "Plain and chromic gut", "Braided silk in the past; ePTFE widely used today"],
                    ["**Source**", "`[CCP p971; ECP p378]`", "`[CCP p971; ECP p378]`"]
                ]
            }
        ],
        "must_draw": "Direct loop and figure-eight in section; sling and horizontal mattress from the facial side.",
        "viva_questions": [
            "What is the purpose of suturing? (Answer: To maintain the flap in the desired position until sutures are no longer needed [CCP p971].)",
            "Name four principles of suturing. (Answer: Smallest needle and suture, adequate bite, keratinized tissue, minimum number of sutures [ECP p378].)",
            "What sign shows a suture is too tight? (Answer: Blanching of the tissue [ECP p379].)",
            "What is the wicking effect? (Answer: Braided sutures let oral bacteria be drawn into the deeper wound [CCP p971].)",
            "How long does plain gut last? (Answer: 30 days [CCP p971].)",
            "How long does chromic gut last? (Answer: 45 to 60 days [CCP p971].)",
            "What do chromic salts do to gut? (Answer: Make it resist enzymatic resorption [CCP p971].)",
            "How far from the incision does the needle enter? (Answer: No less than 2 to 3 mm [CCP p971].)",
            "Where is the grasping area of a needle? (Answer: The body, its widest point [ECP p378].)",
            "What is a swaged needle? (Answer: An eyeless needle whose metal is compressed around the suture [ECP p378].)",
            "What are the three parts of a knot? (Answer: Loop, knot and ears [ECP p378].)",
            "How is a square knot tied? (Answer: One throw clockwise, the second anticlockwise [ECP p378].)",
            "Which suture is preferred over bone grafts? (Answer: The direct loop suture [CCP p972].)",
            "When is a figure-eight suture used? (Answer: When the flaps are not in close apposition [CCP p972].)",
            "Which suture suits a diastema? (Answer: The horizontal mattress suture [CCP p973].)",
            "Which suture closes a distal wedge? (Answer: The anchor suture [CCP p973; ECP p379].)",
            "Which suture holds an apically displaced split flap? (Answer: The periosteal suture [CCP p973].)",
            "Name the two periosteal sutures. (Answer: Holding suture and closing suture [CCP p973].)",
            "Why is the continuous independent sling useful in the maxilla? (Answer: Palatal gingiva is fibrous and attached while the facial tissue is thin and mobile [CCP p973].)",
            "Where does the continuous sling start? (Answer: At the facial papilla closest to the midline [CCP p973].)"
        ]
    },
    {
        "id": "surg_ch64_flap_healing",
        "title": "Healing After Periodontal Flap Surgery",
        "badge": "5-Mark Short Note Model",
        "category": "Surgical Therapy",
        "reading_time": "6 min read",
        "key_points": [
            "Up to 24 hours: a blood clot joins the flap to tooth or bone (CCP Reference, p975; ECP Reference, p414-p416).",
            "1 to 3 days: the space thins and epithelial cells migrate over the flap border (CCP p975; ECP p415).",
            "1 week: epithelial attachment by hemidesmosomes and a basal lamina; clot replaced by granulation tissue (CCP p975; ECP p416).",
            "2 weeks: collagen fibers appear parallel to the tooth; union still weak (CCP p975; ECP p416).",
            "1 month: fully epithelialized crevice with a well-defined epithelial attachment (CCP p976; ECP p416).",
            "Full-thickness flap: superficial bone necrosis at 1 to 3 days, peak resorption at 4 to 6 days, about 1 mm of bone lost (CCP p976; ECP p416).",
            "Bone repair peaks at 3 to 4 weeks (CCP p976).",
            "Interdental cancellous bone is fully restored; thin radicular bone loses marginal height (CCP p976)."
        ],
        "clinical_pearl": "At 2 weeks the gingiva may look almost normal, but its union with the tooth is still weak because the collagen is immature (CCP p975-p976; ECP p416).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe healing following flap surgery. `[ECP p416 Long Essay 3, one asterisk]`

### Short Essay (5 marks)

1. Healing after a full-thickness flap. (Predicted)

### Brief Answers (2-3 marks)

1. Following periodontal surgery, the epithelium attachment healing is completed in: `[ECP p417 MCQ 8, key (b) 4 weeks]`
2. Which of the following has greatest impact on success of periodontal flap procedures? `[ECP p417 MCQ 4, key (a) level of postoperative plaque control]`
3. Bone loss after a full-thickness flap. (Predicted)"""
            },
            {
                "title": "2. Timeline of Healing",
                "content": """`[CCP p975-p976]`, `[ECP p414-p416]`

| Time | Events |
|---|---|
| **Immediately, up to 24 hours** | **Blood clot** connects flap to tooth or bone: fibrin reticulum, many polymorphonuclear leukocytes, erythrocytes, debris of injured cells, and capillaries at the wound edge. Bacteria and an exudate or transudate are present |
| **1 to 3 days** | Space becomes **thinner**. **Epithelial cells migrate** over the flap border, usually contacting the tooth. Close adaptation keeps inflammation minimal |
| **1 week** | **Epithelial attachment** to the root by **hemidesmosomes and a basal lamina**. Clot replaced by **granulation tissue** from gingival connective tissue, bone marrow and periodontal ligament |
| **2 weeks** | **Collagen fibers** appear **parallel** to the tooth. Union is still **weak**; clinical look almost normal |
| **1 month** | **Fully epithelialized crevice** with a well-defined epithelial attachment. Supracrestal fibers begin a **functional arrangement** |"""
            },
            {
                "title": "3. Bone After a Full-Thickness Flap",
                "content": """`[CCP p976]`, `[ECP p416]`

1. **1 to 3 days:** superficial **bone necrosis**.
2. **4 to 6 days:** **osteoclastic resorption** reaches its **peak**, then declines.
3. **Result:** bone loss of about **1 mm**, more if the bone is **thin**.
4. **3 to 4 weeks:** bone **repair** peaks `[CCP p976]`."""
            },
            {
                "title": "4. Osteoplasty and Site Differences",
                "content": """- **Osteoplasty** (thinning buccal bone) with diamond burs causes areas of **necrosis and loss of height**, later remodeled by new bone. The final crest is shaped **more by remodeling than by the surgeon** `[CCP p976]`.
- This may not hold when remodeling does not include excessive thinning of the **radicular bone** `[CCP p976]`.

| Site | Early loss | Final result |
|---|---|---|
| **Interdental**, cancellous | Yes | **Total restitution**, no loss of bone |
| **Radicular**, thin, without cancellous support | Yes | **Loss of marginal bone** |

`[CCP p976]`"""
            },
            {
                "title": "5. When Is Epithelial Healing Complete? At One Month",
                "content": """- Text in both books: epithelial **attachment is established at 1 week** `[CCP p975]`, `[ECP p416]`.
- Text in both books: **fully epithelialized** crevice with a **well-defined** attachment at **1 month** `[CCP p976]`, `[ECP p416]`.
- MCQ 8 key: **4 weeks** `[ECP p417]`, which matches the 1 month stage."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- **Day, week, month:** clot, attachment, crevice `[CCP p975-p976]`.
- Resorption peaks at **4 to 6 days**; repair peaks at **3 to 4 weeks** `[CCP p976]`.
- Success depends most on **postoperative plaque control** `[ECP p417 MCQ 4]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Healing Timeline",
                "content": "Draw two parallel timelines, soft tissue above and bone below, from day 0 to 1 month `[CCP p975-p976]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Interdental vs Radicular Bone After Flap Surgery",
                "headers": ["Feature", "Interdental bone", "Radicular bone"],
                "rows": [
                    ["**Structure**", "Cancellous", "Often thin, unsupported by cancellous bone"],
                    ["**Initial loss**", "Present", "Present"],
                    ["**Repair**", "Total restitution", "Marginal bone is lost"],
                    ["**Source**", "`[CCP p976]`", "`[CCP p976]`"]
                ]
            }
        ],
        "must_draw": "Two parallel timelines, soft tissue and bone, from day 0 to 1 month.",
        "viva_questions": [
            "What joins the flap to the tooth in the first 24 hours? (Answer: A blood clot [CCP p975; ECP p414].)",
            "What is in the clot? (Answer: Fibrin, polymorphonuclear leukocytes, erythrocytes and cell debris [CCP p975; ECP p414-p415].)",
            "When do epithelial cells reach the tooth? (Answer: 1 to 3 days [CCP p975].)",
            "What is the epithelial attachment at 1 week made of? (Answer: Hemidesmosomes and a basal lamina [CCP p975; ECP p416].)",
            "From where does the granulation tissue come? (Answer: Gingival connective tissue, bone marrow and periodontal ligament [CCP p975; ECP p416].)",
            "How do collagen fibers lie at 2 weeks? (Answer: Parallel to the tooth surface [CCP p975; ECP p416].)",
            "Why is union weak at 2 weeks? (Answer: The collagen fibers are immature [CCP p975-p976; ECP p416].)",
            "When is the crevice fully epithelialized? (Answer: 1 month [CCP p976; ECP p416].)",
            "When does superficial bone necrosis occur? (Answer: 1 to 3 days [CCP p976; ECP p416].)",
            "When does osteoclastic resorption peak? (Answer: 4 to 6 days [CCP p976; ECP p416].)",
            "How much bone is lost after a full-thickness flap? (Answer: About 1 mm [CCP p976; ECP p416].)",
            "When does bone repair peak? (Answer: 3 to 4 weeks [CCP p976].)",
            "Which bone recovers completely? (Answer: Interdental cancellous bone [CCP p976].)",
            "What has the greatest impact on flap success? (Answer: Postoperative plaque control [ECP p417].)"
        ]
    }
]
