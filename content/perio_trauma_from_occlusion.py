# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 6 Section II, Periodontal Disease
Chapter 29 Periodontal Response to External Forces (CCP Reference, PDF pages 507-519)
merged with Chapter 9 Trauma from Occlusion (ECP Reference, PDF pages 135-143)

Essay topics:

1. Trauma from Occlusion: Adaptive Capacity, Definition, Terminology, Types (Acute and Chronic, Primary and Secondary) and Clinical Signs
2. Stages of Tissue Response to Increased Occlusal Forces: Injury, Repair, Adaptive Remodeling; Insufficient Force, Reversibility and the Pulp
3. Role of Trauma from Occlusion in the Progression of Periodontitis: Glickman versus Waerhaug, Experimental Studies, Radiographic Signs and Management Goals
4. Pathologic Tooth Migration
"""

CHAPTERS = [
    {
        "id": "perio_ch29_tfo_definition_types_signs",
        "title": "Trauma from Occlusion: Adaptive Capacity, Definition, Terminology, Types (Acute vs Chronic, Primary vs Secondary) & Clinical Signs",
        "badge": "15-Mark Essay Model",
        "category": "Periodontal Diseases",
        "reading_time": "13 min read",
        "key_points": [
            "The periodontium accommodates the forces exerted on the crown: this is its adaptive capacity; it varies between persons and in the same person at different times (CCP Reference, p507; ECP Reference, p135).",
            "Four factors decide the effect of occlusal force: magnitude, direction, duration and frequency (CCP p507; ECP p135).",
            "Lateral (horizontal) and torque (rotational) forces are more likely to injure the periodontium; constant pressure is more injurious than intermittent force (CCP p507; ECP p135).",
            "Trauma from occlusion (TFO) is the tissue injury, not the occlusal force; an occlusion that produces the injury is a traumatic occlusion (CCP p507; ECP p136).",
            "Acute TFO: abrupt impact (biting a hard object, faulty restoration); chronic TFO: gradual change (wear, drifting, extrusion plus bruxism, clenching), more common and of greater significance (CCP p508; ECP p136).",
            "Primary TFO: altered forces on a periodontium of normal height; secondary TFO: reduced capacity of a periodontium with bone loss (CCP p508-p509; ECP p136).",
            "Primary TFO does not change the connective tissue attachment level and does not start pockets, because supracrestal gingival fibers are unaffected (CCP p508; ECP p136).",
            "Most common clinical sign: increased tooth mobility; radiographic signs: wider PDL space, thicker lamina dura, vertical septal destruction (CCP p514; ECP p137)."
        ],
        "clinical_pearl": "The test of a traumatic occlusion is whether it produces periodontal injury, not how the teeth meet: malocclusion is not necessary, a normal-looking occlusion can be injurious, and an increased force is not traumatic if the periodontium can accommodate it (CCP p508; ECP p137). Increased mobility from the adaptation stage is not pathologic unless it becomes progressively worse (CCP p514).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted and Repeated)",
                "content": """No past question papers are staged in `materials/Periodontology/question_papers/`. **ECP Reference** prints its own repeat-count asterisks (number of times asked in examinations); they are quoted below, and the remainder are predicted.

### Long Essay (10-15 marks)

1. Describe occlusal traumatism. Give its clinical, histopathology, radiographic features and describe its role in pathogenesis of periodontal disease. `******` `[ECP p142]`
2. Classify trauma from occlusion (TFO). Discuss the role of trauma from occlusion in initiation, progression and management of chronic inflammatory periodontal disease. `*` `[ECP p142]`

### Short Notes (5 marks)

1. Write a short note on trauma from occlusion. `*` `[ECP p142]`
2. Write a short note on primary trauma from occlusion. `*` `[ECP p142]`
3. Write a short note on radiographic changes in trauma from occlusion. `*` `[ECP p142]`
4. Adaptive capacity of the periodontium to occlusal forces. (Predicted)
5. Primary versus secondary trauma from occlusion. (Predicted)
6. Acute versus chronic trauma from occlusion. (Predicted)

### Brief Answers (2-3 marks)

1. Define trauma from occlusion; what is a traumatic occlusion? `[ECP p136]`
2. Common sign of occlusal trauma? `[ECP p142 MCQ 4]`
3. Trauma from occlusion refers to what? `[ECP p142 MCQ 6]`
4. Type of load on teeth most destructive to the periodontium? `[ECP p142 MCQ 10]`
5. Which structures does trauma from occlusion not affect? `[ECP p142 MCQ 3]`
6. Where is the fulcrum of a single-rooted tooth? (Predicted)"""
            },
            {
                "title": "2. Definitions (Verbatim)",
                "content": """**Adaptive capacity (CCP)** `[CCP p507]`
> "The periodontium attempts to accommodate to the forces exerted on the crown. This adaptive capacity varies in different persons and in the same person at different times."

**Adaptive capacity (ECP)** `[ECP p135]`
> "One must appreciate the dynamics of the periodontium to accommodate the forces exerted on the crown, which is called adaptive capacity."

**Trauma from occlusion (CCP)** `[CCP p507]`
> "However, when occlusal forces exceed the adaptive capacity of the tissues, tissue injury results. The resultant injury is termed trauma from occlusion."

**Trauma from occlusion, tissue versus force (CCP)** `[CCP p507]`
> "Thus, trauma from occlusion refers to the tissue injury, not the occlusal force. An occlusion that produces such injury is called a traumatic occlusion."

**Footnote (CCP)** `[CCP p507]`
> "This term is used to designate periodontal tissue injury produced by occlusal forces. It is also known as traumatism and occlusal trauma."

**Trauma from occlusion (ECP; Orban and Glickman et al., 1968)** `[ECP p136]`
> "According to Orban and Glickman et al. (1968) trauma from occlusion (TFO) is defined as, when occlusal forces exceed the adaptive capacity of the periodontal tissues, the tissue injury results. This resultant injury is termed as "trauma from occlusion"."

**Trauma from occlusion (WHO, 1978)** `[ECP p136]`
> "World Health Organization, in 1978, defined trauma from occlusion as "Damage in the periodontium caused by stress on the teeth produced directly or indirectly by the teeth of the opposing jaw.""

**Criterion of a traumatic occlusion (CCP)** `[CCP p508]`
> "The criterion that determines if an occlusion is traumatic is whether it produces periodontal injury, not how the teeth occlude. Any occlusion that produces periodontal injury is traumatic."

**Primary trauma from occlusion (CCP)** `[CCP p508]`
> "When trauma from occlusion is the result of alterations in occlusal forces, it is called "primary trauma from occlusion.""

**Secondary trauma from occlusion (CCP)** `[CCP p508]`
> "When it results from reduced ability of the tissues to resist the occlusal forces, it is known as "secondary trauma from occlusion.""

**Primary TFO (ECP, Table 9.1)** `[ECP p136]`
> "It is a tissue injury, which is elicited around a tooth with normal height of periodontium."

**Secondary TFO (ECP, Table 9.1)** `[ECP p136]`
> "It is related to situations in which occlusal forces cause injury in a periodontium of reduced height."

**Combined occlusal trauma (ECP)** `[ECP p137]`
> "Combined occlusal trauma is the type of tissue trauma occurring due to reduced periodontium combined with abnormal occlusal forces on the tooth/teeth." """
            },
            {
                "title": "3. Adaptive Capacity and the Four Factors (Magnitude, Direction, Duration, Frequency)",
                "content": """**Four factors that influence the effect of occlusal force** `[CCP p507; ECP p135]`

| Factor | Effect on the periodontium |
|---|---|
| **Magnitude** (the amount) | When increased, the periodontium responds with a **widening (thickening) of the PDL space**, an **increase in the number and width of PDL fibers** and an **increase in the density of alveolar bone** |
| **Direction** | Changing it **reorients the stresses and strains**; PDL principal fibers are arranged to best accommodate force **along the long axis of the tooth**; **lateral (horizontal) and torque (rotational) forces** are more likely to injure `[CCP Figure 29-1]` |
| **Duration** | **Constant pressure** on the bone is more injurious than **intermittent** forces |
| **Frequency** | The **more frequent** an intermittent force, the more injurious to the periodontium |

- **Margin of safety:** an inherent "margin of safety" common to all tissues permits some variation in occlusion without adverse effect; when forces exceed the adaptive capacity, tissue injury results `[CCP p507]`.
- **Photoelastic study (CCP Figure 29-1)** `[CCP p507-p508]`: ivorine molar under an **axial force** shows internal stress at the **root apices**; under a **mesial tilting force** the stress is along the **mesial surface and at the apex of the mesial root** (Glickman et al.).
- **Other effects of excessive force** `[CCP p507]`: painful spasm of the masticatory musculature, injury to the temporomandibular joints, excessive tooth wear; but the term TFO is generally used for injury in the periodontium.

**Types of occlusal forces (ECP)** `[ECP p135-p136]`

| Type | Description |
|---|---|
| Normal or physiological forces | Rarely exceed **5 N**; required to give a positive stimulus that maintains the periodontium |
| Continuous or very low forces | For example orthodontic forces |
| Impact forces | High force of short duration; if beyond adaptive capacity may cause **tooth fracture** |
| Jiggling forces | Considered **most traumatic**; for example **high fillings, premature contacts on crowns and fillings** |

- **Science Transfer (CCP)** `[CCP p509]`: in the absence of inflammation or past periodontal disease the response is mediated through forces exerted on the PDL fibers; **tension through the fibers to the bone initiates bone formation; decreased tension gives resorption**. Inflammation and a history of bone loss modify the adaptive ability. Mechanisms are likely mediated through the **extracellular matrix and the attachment apparatus between matrix and resident cells**."""
            },
            {
                "title": "4. Classification: Acute vs Chronic, Primary vs Secondary (and Combined)",
                "content": """**By onset and duration** `[CCP p508; ECP p136]`

- **Acute TFO:** abrupt occlusal impact, such as **biting on a hard object (for example an olive pit)**; restorations or prosthetic appliances that interfere with or alter the direction of occlusal forces (ECP: iatrogenic factors, faulty restorations or prosthesis). **Acute trauma gives tooth pain, sensitivity to percussion and increased mobility.** If the force is dissipated (shift in tooth position, wear or correction of the restoration) the injury heals; otherwise it may worsen to **necrosis with periodontal abscess formation** or persist as a symptom-free chronic condition. Acute trauma can produce **cementum tears** (CCP Figure 29-2, human autopsy specimen with bone deposited on the displaced torn cementum and a re-created PDL).
- **Chronic TFO:** more common than the acute form and of greater clinical significance. Develops from **gradual changes in occlusion produced by tooth wear, drifting movement and extrusion of teeth, combined with parafunctional habits such as bruxism and clenching**, rather than as a sequela of acute trauma.

**By nature of the cause** `[CCP p508-p509; ECP p136]`

| Feature | Primary TFO | Secondary TFO |
|---|---|---|
| **Cause** | **Alteration in occlusal forces** | **Reduced capacity** of the periodontium to resist forces (ECP: related to a periodontium of reduced height) |
| **Periodontium** | Previously **healthy, normal height of bone** | **Bone loss from marginal inflammation**; reduces attachment area and alters leverage on the remaining tissues |
| **Local alteration** | Occlusion is the **only** local alteration and the primary etiologic factor | Previously well tolerated forces become traumatic |
| **Examples** | (1) **High filling**; (2) **prosthesis creating excessive forces** on abutment and antagonist teeth; (3) **drifting or extrusion** into spaces of unreplaced missing teeth; (4) **orthodontic movement** into functionally unacceptable positions | Periodontitis; **systemic disorders** reducing tissue resistance (experimental animals) |
| **Attachment and pockets** | **No change in connective tissue attachment level; no pocket formation** (supracrestal gingival fibers unaffected, preventing apical migration of the junctional epithelium) | Marginal periodontitis already present |
| **Reversibility (ECP)** | Usually reversible | -- |
| **CCP Figure 29-3 situation** | A: normal periodontium, normal bone height | B: normal periodontium with **reduced** bone height; C: **marginal periodontitis** with reduced bone height |

- **Combined occlusal trauma (ECP):** reduced periodontium combined with abnormal occlusal forces `[ECP p137]`.
- Most animal studies of TFO examined the **primary** type `[CCP p508]`.
- **Terminology** `[CCP p508; ECP p136]`: occlusal disharmony, functional imbalance, occlusal dystrophy (refer to the effect of occlusion on the periodontium, not tooth position); traumatism, occlusal trauma (CCP); traumatizing occlusion, occlusal overload, periodontal traumatism (ECP).
- **Summary points** `[CCP p508; ECP p137]`: the criterion is injury, not how the teeth occlude; any occlusion producing injury is traumatic; **malocclusion is not necessary**; not every malocclusion is injurious; the dentition may be anatomically and aesthetically acceptable but functionally injurious."""
            },
            {
                "title": "5. Clinical Presentation and Radiographic Signs",
                "content": """**Clinical indicators (ECP)** `[ECP p137]`: **mobility**; **positive fremitus test**; **malocclusion**; **wear facets**; **tooth migration**; **fractured tooth or teeth**; **thermal sensitivity**; **muscle hypertonicity**.

**Acute situations** `[ECP p137; CCP p508]`: excessive tooth pain, tenderness on percussion, increased mobility (hypermobility); in severe cases **periodontal abscess formation and cemental tears**; other features that may be present (ECP): **infrabony pockets, furcation involvement, attrition and pathologic migration**.

**Mobility** `[CCP p514]`

- **Most common clinical sign** of trauma to the periodontium is **increased tooth mobility**. In the injury stage, destruction of PDL fibers increases mobility; in the final stage, accommodation by **widening of the PDL** also gives increased mobility.
- This mobility is greater than so-called normal mobility but **cannot be considered pathologic** because it is an adaptation, not a disease process; when it becomes **progressively worse**, it can be considered pathologic.
- **Other causes of increased mobility:** advanced bone loss, inflammation of the PDL of periodontal or periapical origin, systemic causes (for example pregnancy), destruction of surrounding bone (osteomyelitis, jaw tumors).
- ECP: when the effect of the applied forces has been compensated by the widened PDL space, the ligament no longer shows progressive signs, but the tooth remains hypermobile and the mobility is no longer of the progressive type `[ECP p138]`.

**Radiographic signs** `[CCP p514; ECP p137]`

1. **Increased width of the periodontal space**, often with **thickening of the lamina dura** along the lateral aspect of the root, in the apical region and in bifurcation areas. This does not necessarily indicate destruction: it may be thickening and strengthening of the PDL and alveolar bone, a **favorable response** to increased forces (CCP Figure 29-11).
2. **"Vertical" rather than "horizontal" destruction** of the interdental septum.
3. **Radiolucency and condensation** of the alveolar bone.
4. **Root resorption**.

**Other changes proposed by Box (1930) (ECP)** `[ECP p137]`: formation of **McCall's festoons and Stillman's clefts**; **gingival recession**; **wedge-shaped defects** at the buccal cementoenamel junction; **gingival crescent** formation.

**What TFO does not do** `[CCP p513; ECP p141]`: it does not affect the supracrestal gingival tissue, does not cause gingivitis or pockets, and does not increase gingival fluid flow; bone resorption and increased mobility in the absence of pockets can be associated with TFO."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- TFO = **tissue injury**, not the force; the occlusion causing it is a **traumatic occlusion** `[CCP p507]`.
- Four factors: **magnitude, direction, duration, frequency** `[CCP p507]`.
- Physiological forces rarely exceed **5 N**; jiggling forces most traumatic `[ECP p135-p136]`.
- Lateral and torque forces injure; **constant** pressure worse than intermittent `[CCP p507]`.
- Acute: olive pit, high filling; pain, percussion tenderness, mobility, cemental tear `[CCP p508]`.
- Chronic: wear, drifting, extrusion plus bruxism or clenching; **more common and more significant** `[CCP p508]`.
- Primary: normal bone height, **no attachment loss, no pocket**; secondary: reduced bone height `[CCP p508-p509]`.
- Examples of primary: high filling, prosthesis, drifting or extrusion, orthodontic movement `[CCP p508]`.
- Most common sign: **mobility**; radiographic: wide PDL, thick lamina dura, **vertical** septal loss `[CCP p514]`.
- WHO 1978 definition quoted exactly in the definition bank `[ECP p136]`.
- ECP MCQ answers as printed: coronoplasty with signs of TFO (c); infrabony pocket from TFO (a); TFO does not affect epithelial attachment and gingiva (c); TFO refers to changes in the periodontium due to occlusal forces (c); most destructive load is horizontal (c); bone loss is vertical (b) `[ECP p142-p143]`.
- **Printed-key conflict:** ECP MCQ 4 ("common sign of occlusal trauma") key reads (c) resorption of alveolar ridge, whereas CCP p514 names increased mobility as the most common sign (option a); recorded, not resolved `[ECP p142-p143; CCP p514]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Primary vs Secondary Trauma from Occlusion",
                "content": "Draw three tooth and bone situations: (A) normal periodontium with normal bone height (primary TFO), (B) normal periodontium with reduced bone height (secondary TFO), (C) marginal periodontitis with reduced bone height (secondary TFO), each with a bold arrow for the excessive occlusal force `[CCP p509 Figure 29-3]`. Add the four force factors as a side box. View the vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Primary vs Secondary Trauma from Occlusion",
                "headers": ["Feature", "Primary TFO", "Secondary TFO"],
                "rows": [
                    ["**Cause**", "Altered (excessive) occlusal force", "Reduced resistance of the periodontium"],
                    ["**Bone height**", "Normal", "Reduced by marginal inflammation"],
                    ["**Attachment level and pockets**", "No change; no pocket", "Periodontitis already present"],
                    ["**Examples**", "High filling, prosthesis, drifting, orthodontic movement", "Periodontitis; systemic disorders (experimental)"],
                    ["**Source**", "CCP p508; ECP p136", "CCP p508-p509; ECP p136"]
                ]
            },
            {
                "title": "Acute vs Chronic Trauma from Occlusion",
                "headers": ["Feature", "Acute TFO", "Chronic TFO"],
                "rows": [
                    ["**Onset**", "Abrupt impact", "Gradual change in occlusion"],
                    ["**Causes**", "Hard object, faulty restoration or prosthesis", "Wear, drifting, extrusion with bruxism and clenching"],
                    ["**Features**", "Pain, percussion tenderness, mobility, cemental tear, abscess", "Often symptom-free; mobility, wide PDL, angular defects"],
                    ["**Outcome**", "Heals if force removed; else necrosis, abscess or chronic", "More common, greater clinical significance"],
                    ["**Source**", "CCP p508; ECP p136", "CCP p508; ECP p136"]
                ]
            }
        ],
        "must_draw": "Primary and secondary TFO: normal bone height, reduced bone height with healthy periodontium, and periodontitis with reduced bone height, each loaded by an excessive force.",
        "viva_questions": [
            "Define trauma from occlusion. (Answer: When occlusal forces exceed the adaptive capacity of the tissues, tissue injury results; this injury is trauma from occlusion [CCP p507; ECP p136].)",
            "Does TFO mean the force or the injury? (Answer: The tissue injury, not the occlusal force; the occlusion producing it is a traumatic occlusion [CCP p507].)",
            "WHO 1978 definition? (Answer: Damage in the periodontium caused by stress on the teeth produced directly or indirectly by the teeth of the opposing jaw [ECP p136].)",
            "Four factors that determine the effect of occlusal force? (Answer: Magnitude, direction, duration, frequency [CCP p507; ECP p135].)",
            "Which forces are most likely to injure the periodontium? (Answer: Lateral (horizontal) and torque (rotational) forces [CCP p507].)",
            "Constant or intermittent pressure is more injurious? (Answer: Constant pressure; and the more frequent an intermittent force, the more injurious [CCP p507].)",
            "Response of the periodontium to increased magnitude of force? (Answer: Widened PDL space, more and wider PDL fibers, denser alveolar bone [CCP p507; ECP p135].)",
            "Physiological occlusal force limit? (Answer: Rarely exceeds 5 N [ECP p135].)",
            "Which occlusal forces are most traumatic? (Answer: Jiggling forces, for example high fillings and premature contacts [ECP p136].)",
            "What is acute TFO? (Answer: Abrupt occlusal impact such as biting a hard object, or a restoration or prosthesis that alters force direction [CCP p508].)",
            "Symptoms of acute TFO? (Answer: Tooth pain, sensitivity to percussion, increased mobility; possible cemental tear or abscess [CCP p508; ECP p137].)",
            "Why is chronic TFO more important? (Answer: More common and of greater clinical significance; from wear, drifting, extrusion plus bruxism or clenching [CCP p508].)",
            "Define primary TFO. (Answer: TFO from altered occlusal forces on a periodontium of normal height; occlusion is the only local alteration [CCP p508; ECP p136].)",
            "Define secondary TFO. (Answer: TFO from reduced ability of tissues to resist force because of bone loss from marginal inflammation [CCP p508-p509].)",
            "Why does primary TFO not cause pockets? (Answer: Supracrestal gingival fibers are unaffected, preventing apical migration of junctional epithelium [CCP p508; ECP p136].)",
            "Examples of primary TFO? (Answer: High filling, prosthesis overloading abutments and antagonists, drifting into unreplaced missing teeth, orthodontic movement to unacceptable positions [CCP p508].)",
            "Is malocclusion necessary for TFO? (Answer: No; a normal-looking occlusion can injure, and not all malocclusions injure [CCP p508; ECP p137].)",
            "Most common clinical sign of TFO? (Answer: Increased tooth mobility [CCP p514].)",
            "When is mobility pathologic? (Answer: When it becomes progressively worse; adapted mobility is not a disease process [CCP p514].)",
            "Radiographic signs of TFO? (Answer: Wider PDL space with thicker lamina dura, vertical septal destruction, radiolucency and condensation of bone, root resorption [CCP p514; ECP p137].)",
            "Clinical indicators listed in ECP? (Answer: Mobility, positive fremitus, malocclusion, wear facets, migration, fractured teeth, thermal sensitivity, muscle hypertonicity [ECP p137].)",
            "Changes proposed by Box (1930) in ECP? (Answer: McCall's festoons, Stillman's clefts, recession, wedge-shaped defects, gingival crescent [ECP p137].)",
            "Where is the axis of rotation of a single-rooted tooth? (Answer: Junction of the middle and apical thirds of the clinical root; ECP places the multirooted fulcrum at the furcation [CCP p509; ECP p138].)",
            "ECP MCQ: type of load most destructive to the periodontium? (Answer: Horizontal [ECP p142-p143].)",
            "Give radiographic signs of trauma from occlusion. (Printed case question, ECP Ch 55.) (Answer: Wide periodontal ligament, thick lamina dura, vertical bone loss, bone condensation, root resorption [ECP p563].)"
        ]
    },
    {
        "id": "perio_ch29_tissue_response_stages",
        "title": "Stages of Tissue Response to Increased Occlusal Forces (Injury, Repair, Adaptive Remodeling), Insufficient Force, Reversibility & the Pulp",
        "badge": "15-Mark Essay Model",
        "category": "Periodontal Diseases",
        "reading_time": "13 min read",
        "key_points": [
            "Tissue response occurs in three stages: injury, repair, adaptive remodeling of the periodontium (CCP Reference, p509; ECP Reference, p137).",
            "A tooth rotates around a fulcrum, at the junction of the middle and apical thirds of the clinical root in a single-rooted tooth, creating pressure and tension zones (CCP p509).",
            "Slight pressure gives resorption and a widened PDL; slight tension gives PDL fiber elongation and bone apposition (CCP p509; ECP p138).",
            "Greater pressure: compression, hyalinization, necrosis; vascular stasis within 30 minutes; undermining resorption if the root is forced against bone (CCP p509-p510).",
            "Furcations are the areas most susceptible to injury from excessive occlusal force (CCP p510; ECP p138).",
            "Repair: buttressing bone formation, central and peripheral, with lipping of the margin (CCP p511; ECP p137).",
            "Adaptive remodeling: thickened, funnel-shaped PDL at the crest, angular bone defects without pockets, loose teeth (CCP p511; ECP p138).",
            "Insufficient force causes PDL thinning, fiber atrophy, osteoporosis and bone height loss; trauma from occlusion is reversible once the force is relieved (CCP p511-p512)."
        ],
        "clinical_pearl": "Forces remain traumatic only as long as the damage exceeds the reparative capacity of the tissues; the injurious force must be relieved for repair to occur, and plaque inflammation may impair reversibility, so inflammation is treated together with the occlusion (CCP p511-p512). In adaptation the widened ligament is an effect of the force, and the tooth stays mobile, though no longer progressively (CCP p511; ECP p138).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted and Repeated)",
                "content": """No past question papers are staged. The only repeated ECP stem here is "Write a short note on stages in trauma from occlusion" `*` `[ECP p142]`; the remainder are predicted.

### Long Essay (10-15 marks)

1. Describe the histologic stages of tissue response to increased occlusal forces. (Predicted; part of the six-star essay in `[ECP p142]`)

### Short Notes (5 marks)

1. Write a short note on stages in trauma from occlusion. `*` `[ECP p142]`
2. Buttressing bone formation. (Predicted)
3. Effects of pressure and tension zones on the PDL. (Predicted)
4. Effects of insufficient occlusal force. (Predicted)
5. Reversibility of traumatic lesions. (Predicted)

### Brief Answers (2-3 marks)

1. What is undermining resorption? (Predicted)
2. What is lipping? (Predicted)
3. Early effect of primary trauma from occlusion? `[ECP p142 MCQ 5]`
4. Radiograph of a tooth that has lost its antagonist? `[ECP p142 MCQ 9]`
5. Occlusal forces increased: cancellous trabeculae? `[ECP p142 MCQ 7]`"""
            },
            {
                "title": "2. Definitions (Verbatim)",
                "content": """**Buttressing bone formation (CCP)** `[CCP p511]`
> "This attempt to compensate for lost bone is called buttressing bone formation and is an important feature of the reparative process associated with trauma from occlusion."

**Buttressing bone formation (ECP)** `[ECP p137]`
> "When bone is resorbed by excessive occlusal forces, the body attempts to reinforce the thin-bony trabeculae with new bone. This attempt to compensate for lost bone is called "buttressing bone formation", which is an important feature of reparative process associated with TFO (also occurs during inflammation or tumors)."

**Central buttressing (CCP)** `[CCP p511]`
> "In central buttressing the endosteal cells deposit new bone, which restores the bony trabeculae and reduces the size of the marrow spaces."

**Peripheral buttressing and lipping (CCP)** `[CCP p511]`
> "Peripheral buttressing occurs on the facial and lingual surfaces of the alveolar plate. Depending on its severity, peripheral buttressing may produce a shelflike thickening of the alveolar margin, referred to as "lipping" (Figure 29-8; see also Figure 29-5), or a pronounced bulge in the contour of the facial and lingual bone."

**Undermining resorption (CCP)** `[CCP p510]`
> "The bone is resorbed from viable periodontal ligament adjacent to necrotic areas and from marrow spaces, a process called undermining resorption."

**Undermining resorption (ECP)** `[ECP p138]`
> "...a process called "undermining resorption" or "indirect bone resorption" takes place. The furcation is the most susceptible area to injury due to excessive occlusal forces."

**Direct bone resorption (ECP, Table 9.2)** `[ECP p138]`: "Resorption of alveolar bone called "direct bone resorption"" (slightly excessive pressure).

**Reversibility (CCP)** `[CCP p511]`
> "Trauma from occlusion is reversible."

**Reversibility (ECP)** `[ECP p138]`
> "Trauma from occlusion is reversible. When the injurious force is removed, the repair occurs. The presence of inflammation in the periodontium as a result of plaque accumulation may impair the reversibility of traumatic lesions."

**Effect of insufficient force (CCP)** `[CCP p511]`
> "Insufficient stimulation causes thinning of the periodontal ligament, atrophy of the fibers, osteoporosis of the alveolar bone, and reduction in bone height." """
            },
            {
                "title": "3. Stage I: Injury (Pressure and Tension Zones)",
                "content": """**Concept** `[CCP p509; ECP p137-p138]`

- The tissue injury is produced by excessive occlusal force; the body then attempts to repair it and restore the periodontium. This can occur if forces diminish or the tooth drifts away; if the force is **chronic**, the periodontium is remodeled to cushion it: the ligament is widened **at the expense of the bone**, giving **angular bone defects without periodontal pockets**, and the tooth becomes loose.
- Under occlusal force a tooth **rotates around a fulcrum (axis of rotation)**: in single-rooted teeth at the **junction of the middle third and apical third of the clinical root** (CCP Figure 29-4); ECP adds that in **multirooted teeth the fulcrum is at the furcation area** `[ECP p138]`. This creates areas of **pressure and tension on opposite sides of the fulcrum**; if **jiggling forces** are exerted, different lesions may coexist in the same area.
- **Horizontal forces (ECP):** the tooth rotates or tilts in the direction of the force, producing pressure and tension zones in the marginal and apical parts; in humans forces act alternately in opposite directions ("jiggling forces"): unilateral horizontal force gives pressure and tension zones in the **coronal and apical** parts; jiggling forces give pressure and tension zones on **both sides** of the jiggled tooth `[ECP p138]`.
- **In response (ECP)** `[ECP p138]`: the PDL gradually widens on both sides, with **inflammatory changes in the ligament, active bone resorption and progressive mobility**; once compensated by the wider space the ligament no longer shows these signs, though the tooth stays hypermobile, no longer progressive.

**Histologic changes after injury (CCP p509-p510; ECP Table 9.2, p138)**

| Degree | Pressure side | Tension side |
|---|---|---|
| **Slightly excessive** | **Widening of the PDL**; **resorption of alveolar bone** ("direct bone resorption", ECP); blood vessels **numerous but reduced in size** | **Elongation of PDL fibers**; **apposition of alveolar bone**; blood vessels **enlarged** (ECP: enlarged and less) |
| **Greater (severe)** | **Compression of fibers with areas of hyalinization**; injury to fibroblasts and other connective tissue cells leading to **necrosis of areas of the ligament**; vascular changes; increased resorption of alveolar bone and **resorption of the tooth surface** | **Widening of the PDL, thrombosis, hemorrhage, tearing of the PDL**; **resorption of alveolar bone** |
| **Pressure severe enough to force the root against bone** | **Necrosis of PDL and bone**; bone resorbed from viable PDL adjacent to necrotic areas and from marrow spaces: **undermining resorption** (ECP: indirect bone resorption) | -- |

**Vascular timeline with greater pressure (CCP)** `[CCP p509-p510]`: within **30 minutes** impairment and stasis of blood flow; at **2 to 3 hours** vessels appear packed with erythrocytes, which start to fragment; between **1 and 7 days** disintegration of vessel walls and release of contents into the surrounding tissue; plus increased resorption of alveolar bone and of the tooth surface (CCP Figure 29-5, accommodation to lateral forces).

- **Susceptible sites:** the **furcations** are the areas of the periodontium most susceptible to injury from excessive occlusal forces `[CCP p510; ECP p138]`.
- **Biologic effect:** injury produces a **temporary depression** in mitotic activity, proliferation and differentiation of fibroblasts, collagen formation and bone formation, returning to normal after the forces dissipate `[CCP p510]`.
- **Science Transfer** `[CCP p509]`: TFO causes **vascular changes within 30 minutes**; stasis and vasodilation with pain, sometimes pulpal pain and hypersensitivity; later loss of bone lining the socket, widened PDL and increased mobility; it is unlikely that TFO initiates pockets, but with plaque-induced bone loss the widened PDL space and **hyalinization of PDL fibers** can accentuate loss of support."""
            },
            {
                "title": "4. Stage II: Repair and Stage III: Adaptive Remodeling",
                "content": """**Stage II: Repair** `[CCP p510-p511; ECP p137]`

- Repair is constantly occurring in the normal periodontium; TFO **stimulates increased reparative activity**. Damaged tissues are removed and new connective tissue cells and fibers, bone and cementum are formed to restore the injured periodontium (CCP Figure 29-6: experimental occlusal trauma in rats, necrosis of marginal PDL with remodeling more apically).
- Forces remain traumatic **only as long as the damage exceeds the reparative capacity** of the tissues.
- **Buttressing bone formation:** thinned trabeculae are reinforced with new bone; it also occurs when bone is destroyed by **inflammation or osteolytic tumors** (CCP Figure 29-7: dog premolar intruded, necrosis in the apical PDL, new bone on the outer aspect).

| Type | Where | What it does |
|---|---|---|
| **Central buttressing** | Within the jaw | **Endosteal cells** deposit new bone, restoring trabeculae and **reducing marrow spaces** |
| **Peripheral buttressing** | **Facial and lingual surfaces** of the alveolar plate | Produces a **shelflike thickening ("lipping")** of the margin or a pronounced **bulge** in the contour of facial and lingual bone (CCP Figure 29-8, widened cervical PDL and changed marginal shape in rat and human autopsy) |

- **Other repair findings (CCP):** **cartilage-like material** sometimes develops in the PDL space as an aftermath of trauma; **crystals from erythrocytes** have also been shown `[CCP p510-p511]`.

**Stage III: Adaptive remodeling of the periodontium** `[CCP p511; ECP p138]`

- If repair cannot keep pace with the destruction caused by the occlusion, the periodontium is **remodeled** to create a structural relationship in which the forces are no longer injurious.
- Result: a **thickened PDL, funnel shaped at the crest**; **angular bone defects with no pocket formation**; **loose teeth**; (CCP, ECP) **increased vascularization**.
- **Histometric differentiation (CCP Figure 29-9; ECP summary)** `[CCP p511-p512; ECP p138]`: the **injury phase** shows an **increase in areas of resorption and a decrease in bone formation**; the **repair phase** shows **decreased resorption and increased bone formation**; after **adaptive remodeling**, resorption and formation **return to normal**. (The graph in CCP Figure 29-9 plots the percentage of periodontal bone surface undergoing resorption or formation against days after the start of the traumatic interference in rats; its printed day labels read "1714 28 60 120" in the extraction and the graph page image was faint, so the exact days are recorded as unsure.)

**Summary table of the three stages**

| Stage | Main events | Bone activity (histometric) |
|---|---|---|
| **I Injury** | Pressure and tension zones; PDL compression, hyalinization, necrosis; vascular stasis; undermining resorption; mitotic depression | Resorption up, formation down |
| **II Repair** | Removal of damaged tissue, new cells, fibers, bone, cementum; buttressing bone | Resorption down, formation up |
| **III Adaptive remodeling** | Funnel-shaped thickened PDL, angular defects without pockets, mobility, more vessels | Both return to normal |"""
            },
            {
                "title": "5. Insufficient Force, Reversibility and Effect on the Pulp",
                "content": """**Effects of insufficient occlusal force** `[CCP p511; ECP p138]`

- Insufficient force (**hypofunction**) can also be injurious: **thinning of the PDL, atrophy of the fibers, osteoporosis of the alveolar bone and reduction in bone height**.
- Causes: **open-bite relationship**, **absence of functional antagonists**, **unilateral chewing habits** that neglect one side of the mouth.
- ECP MCQ key (as printed): a tooth that has lost its antagonist shows **narrowing of the PDL space** on radiograph (option b) `[ECP p142-p143]`.

**Reversibility of traumatic lesions** `[CCP p511-p512; ECP p138]`

- TFO is **reversible**. In experimental animals the teeth move away or intrude into the jaw; when the force is relieved, the tissues repair.
- It does **not always correct itself**, so it is **not always temporary or of limited clinical significance**: the **injurious force must be relieved** for repair to occur; if teeth cannot escape from or adapt to excessive force in humans, damage **persists and worsens**.
- **Plaque-induced inflammation** may impair the reversibility of traumatic lesions.

**Effect of excessive forces on the dental pulp** `[CCP p512; ECP p138]`

- Not established. Some clinicians report that **pulpal symptoms disappear** after correction of excessive occlusal forces.
- **Pulpal reactions** were noted in animals subjected to increased occlusal forces, but **not when forces were minimal and acted over short periods**.
- ECP: "The effects on the pulp have not been established" `[ECP p138]`."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- Three stages: **injury, repair, adaptive remodeling** `[CCP p509]`.
- Fulcrum: junction of **middle and apical thirds** of the clinical root (single-rooted); ECP: **furcation** in multirooted teeth `[CCP p509; ECP p138]`.
- Slight pressure: bone **resorption**, wide PDL; slight tension: fiber **elongation**, bone **apposition** `[CCP p509]`.
- Greater pressure: **hyalinization**, necrosis; **30 min** stasis, **2-3 h** packed vessels, **1-7 days** wall breakdown `[CCP p509-p510]`.
- **Undermining (indirect) resorption** when the root is forced against bone `[CCP p510]`.
- **Furcations** most susceptible `[CCP p510]`.
- Buttressing: **central** (endosteal, fewer marrow spaces) and **peripheral** (lipping, bulge) `[CCP p511]`.
- Adaptive remodeling: **funnel-shaped** PDL, **angular defects without pockets**, loose teeth `[CCP p511]`.
- Injury: resorption up, formation down; repair: opposite; remodeling: normal `[CCP p511]`.
- Hypofunction: thin PDL, fiber atrophy, **osteoporosis** `[CCP p511]`.
- Pulp effects: **not established** `[CCP p512]`.
- ECP MCQ answers: early effect of primary TFO (d) hemorrhage and thrombosis of PDL vessels; increased force gives increase in number and thickness of trabeculae (a) `[ECP p142-p143]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Pressure and Tension Zones and the Three Stages",
                "content": "Draw a tooth tilting about a fulcrum at the junction of the middle and apical thirds of the root, label the pressure side (PDL compressed, hyalinization, bone resorption) and the tension side (fibers elongated, bone apposition), and add the three stages with bone resorption and formation arrows `[CCP p510 Figure 29-4; p512 Figure 29-9; ECP p138 Table 9.2]`. View the vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Pressure Side vs Tension Side of the PDL",
                "headers": ["Feature", "Pressure side", "Tension side"],
                "rows": [
                    ["**Slight force**", "PDL widened; bone resorbed; vessels numerous but small", "PDL fibers elongated; bone apposed; vessels enlarged"],
                    ["**Severe force**", "Compression, hyalinization, necrosis; surface resorption", "Widening, thrombosis, hemorrhage, tearing; bone resorption"],
                    ["**Extreme**", "Root forced on bone: necrosis, undermining resorption", "--"],
                    ["**Source**", "CCP p509-p510; ECP p138", "CCP p509-p510; ECP p138"]
                ]
            },
            {
                "title": "Central vs Peripheral Buttressing Bone",
                "headers": ["Feature", "Central", "Peripheral"],
                "rows": [
                    ["**Site**", "Within the jaw, endosteal", "Facial and lingual alveolar plate surface"],
                    ["**Result**", "Restores trabeculae; smaller marrow spaces", "Shelflike lipping or bulge in contour"],
                    ["**Source**", "CCP p511; ECP p137", "CCP p511; ECP p137"]
                ]
            }
        ],
        "must_draw": "Tooth rotating about a fulcrum: pressure and tension zones with the changes on each side, and the three stages with resorption and formation arrows.",
        "viva_questions": [
            "Name the three stages of tissue response to increased occlusal force. (Answer: Injury, repair, adaptive remodeling of the periodontium [CCP p509; ECP p137].)",
            "Where is the fulcrum of a single-rooted tooth? (Answer: Junction of the middle and apical thirds of the clinical root [CCP p509].)",
            "Where is the fulcrum in multirooted teeth? (Answer: At the furcation area, per ECP [ECP p138].)",
            "Effect of slightly excessive pressure? (Answer: PDL widening, alveolar bone resorption, many small vessels [CCP p509].)",
            "Effect of slightly excessive tension? (Answer: Elongation of PDL fibers, apposition of bone, enlarged vessels [CCP p509].)",
            "What does greater pressure produce? (Answer: Compression and hyalinization, then fibroblast injury and necrosis of ligament areas [CCP p509].)",
            "Vascular timeline under greater pressure? (Answer: 30 min stasis; 2-3 h packed fragmenting erythrocytes; 1-7 days vessel wall disintegration [CCP p509-p510].)",
            "Effect of severe tension? (Answer: Widening, thrombosis, hemorrhage, tearing of PDL and bone resorption [CCP p510].)",
            "What is undermining resorption? (Answer: Bone resorbed from viable PDL next to necrotic areas and from marrow spaces when the root is forced against bone [CCP p510].)",
            "Which area is most susceptible to excessive occlusal force? (Answer: The furcation [CCP p510; ECP p138].)",
            "What happens to fibroblast activity after injury? (Answer: Temporary depression of mitosis, proliferation, collagen and bone formation, returning to normal [CCP p510].)",
            "What is buttressing bone formation? (Answer: New bone reinforcing thinned trabeculae, an important feature of repair [CCP p511].)",
            "Difference between central and peripheral buttressing? (Answer: Central is endosteal within the jaw, peripheral is on the facial and lingual plates [CCP p511].)",
            "What is lipping? (Answer: Shelflike thickening of the alveolar margin from peripheral buttressing [CCP p511].)",
            "Other repair findings? (Answer: Cartilage-like material in the PDL space; crystals from erythrocytes [CCP p511].)",
            "When does a force stay traumatic? (Answer: Only while the damage exceeds the reparative capacity of the tissues [CCP p511].)",
            "What is stage III? (Answer: Remodeling into a funnel-shaped thickened PDL with angular defects and no pockets, with loose teeth [CCP p511].)",
            "Histometric picture of injury versus repair? (Answer: Injury: more resorption, less formation; repair: less resorption, more formation [CCP p511].)",
            "Effects of insufficient occlusal force? (Answer: PDL thinning, fiber atrophy, osteoporosis, reduced bone height [CCP p511].)",
            "Causes of hypofunction? (Answer: Open bite, no functional antagonists, unilateral chewing [CCP p511].)",
            "Is TFO reversible? (Answer: Yes, if the injurious force is relieved; inflammation may impair reversibility [CCP p511-p512; ECP p138].)",
            "Effect of excessive force on the pulp? (Answer: Not established; some symptoms vanish after correction, animal reactions with heavy forces [CCP p512].)",
            "ECP MCQ: early effect of primary TFO? (Answer: Hemorrhage and thrombosis of PDL vessels (d) [ECP p142-p143].)"
        ]
    },
    {
        "id": "perio_ch29_tfo_and_periodontitis",
        "title": "Role of Trauma from Occlusion in the Progression of Periodontitis: Glickman vs Waerhaug, Experimental Studies, Zone of Co-destruction & Management Goals",
        "badge": "15-Mark Essay Model",
        "category": "Periodontal Diseases",
        "reading_time": "14 min read",
        "key_points": [
            "Trauma from occlusion does not cause pockets or gingivitis and does not increase gingival fluid flow; the marginal gingiva is unaffected because its blood supply is not affected (CCP Reference, p513).",
            "While inflammation is confined to the gingiva it is not affected by occlusal forces; once it extends into the supporting tissues it enters the zone of co-destruction (Glickman) (CCP p513; ECP Reference, p139).",
            "Glickman: TFO alters the pathway of inflammation into the PDL, giving angular defects and infrabony pockets; Waerhaug refuted this (ECP p139-p140).",
            "Eastman group (squirrel monkeys) found no extra attachment loss; Gothenburg group (beagle dogs, severe inflammation, 1 year) found increased destruction (CCP p513).",
            "Removing TFO reverses bone loss substantially except in the presence of periodontitis; inflammation inhibits regeneration (CCP p513).",
            "TFO changes the shape of the alveolar crest: wider marginal PDL, narrowed septum, shelflike margin; pockets may become intrabony (CCP p513).",
            "TFO is an additional risk factor for progression and severity but does not initiate gingivitis or pockets (CCP p514).",
            "Management goals (ECP): occlusal adjustment, bite guards, splinting, orthodontic movement, occlusal reconstruction, extraction in extreme cases (ECP p141)."
        ],
        "clinical_pearl": "Eliminate the marginal inflammation in cases of TFO, because inflammation affects bone regeneration after the traumatizing contacts are removed; in the absence of inflammation the response to TFO is limited to adaptation, but with inflammation the crest-shape change may favor angular loss and turn existing pockets intrabony (CCP p513). Clinicians should evaluate and treat TFO as part of the overall approach to periodontal therapy (CCP p509 Science Transfer).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted and Repeated)",
                "content": """No past question papers are staged. ECP's repeated essay stems cover this role `[ECP p142]`; the remainder are predicted.

### Long Essay (10-15 marks)

1. Discuss the role of trauma from occlusion in initiation, progression and management of chronic inflammatory periodontal disease. `*` `[ECP p142]`
2. Compare the concepts of Glickman and Waerhaug on the role of trauma from occlusion. (Predicted)

### Short Notes (5 marks)

1. Zone of irritation and zone of co-destruction. (Predicted)
2. Waerhaug's concept. (Predicted)
3. Radiographic changes in trauma from occlusion. `*` `[ECP p142]`
4. Effect of trauma from occlusion on the alveolar crest. (Predicted)
5. Therapeutic goals in trauma from occlusion. (Predicted)

### Brief Answers (2-3 marks)

1. Which pocket results from trauma from occlusion? `[ECP p142 MCQ 2]`
2. Occlusal correction after periodontal therapy in which condition? `[ECP p142 MCQ 8]`
3. Vertical or angular defects are found in which pockets? `[ECP p143 MCQ 15]`
4. Coronoplasty is carried out in which patients? `[ECP p142 MCQ 1]`
5. TFO and peri-implant tissue? (Predicted)"""
            },
            {
                "title": "2. Definitions (Verbatim)",
                "content": """**Zone of co-destruction (CCP)** `[CCP p513]`
> "When inflammation extends from the gingiva into the supporting periodontal tissues (i.e., when gingivitis becomes periodontitis), plaque-induced inflammation enters the zone influenced by occlusion, which Glickman has called the zone of co-destruction."

**Zone of irritation (ECP)** `[ECP p139]`
> "The zone of irritation includes the marginal and interdental gingiva, which is affected only by microbial plaque."

**Zone of codestruction (ECP)** `[ECP p139]`
> "The zone of codestruction includes the periodontal ligament, the root cementum and the alveolar bone, which are coronally demarcated by the transseptal and the dentoalveolar collagen fibers. The tissue in this region becomes the seat of a lesion caused by the TFO."

**Summary of Glickman's concept (ECP)** `[ECP p139]`
> "The summary of this concept is that TFO is a codestructive factor of importance especially in situations where angular defects combined with infrabony pockets are found in one or several teeth."

**Summary of TFO and the progression of disease (CCP)** `[CCP p514]`
> "In summary, trauma from occlusion does not initiate gingivitis or periodontal pockets, but it may constitute an additional risk factor for the progression and severity of the disease."

**Absence of inflammation versus presence (CCP)** `[CCP p513]`
> "Thus, in the absence of inflammation, the response to trauma from occlusion is limited to adaptation to the increased forces. In the presence of inflammation, however, the changes in the shape of the alveolar crest may be conducive to angular bone loss, and existing pockets may become intrabony."

**Primary goal of treatment (ECP)** `[ECP p141]`
> "The primary goal in the treatment of occlusal traumatism should be to maintain the periodontium in comfort and function." """
            },
            {
                "title": "3. Experimental Studies: What Was Learned",
                "content": """**Early experiments** `[CCP p513]`

- Initial studies placed **high crowns or restorations** on teeth of dogs or monkeys, giving a continuous or intermittent force in **one direction** (an orthodontic type of force); they gave clear descriptions of **pressure and tension zones** and usually ended with **tooth displacement and consolidation in a new, nontraumatized position**.
- In humans, force acts **alternately in opposing directions**: analysed in animals with **"jiggling forces"** (high crown plus an orthodontic appliance returning the tooth, or interproximal **wooden or elastic wedges** displacing a tooth to one side for **48 hours** then removed and repeated on the other side). ECP notes the unilateral-force studies drew criticism `[ECP p138]`.
- Result: pressure and tension on both sides, **wider ligament, increased mobility**; **no gingival inflammation or pocket formation**; these represented different degrees of **functional adaptation to increased forces**.

**Jiggling trauma plus plaque inflammation** `[CCP p513-p514]`

- Plaque initiates **gingivitis** and pocket formation in the **marginal gingiva**, whereas TFO occurs in the **supporting tissues** (CCP Figure 29-10). The marginal gingiva is unaffected because its **blood supply is not affected**, even when PDL vessels are obliterated.
- Repeatedly proved: TFO **does not cause pockets or gingivitis**, nor does it **increase gingival fluid flow**; experimental trauma in dogs does not influence **bacterial repopulation** of pockets after scaling and root planing. However, **mobile teeth in humans harbor significantly higher proportions of *Campylobacter rectus* and *Peptostreptococcus micros*** than nonmobile teeth.
- As long as inflammation is **confined to the gingiva**, it is not affected by occlusal forces.

| Group | Animal, trauma, inflammation, duration | Finding |
|---|---|---|
| **Eastman Dental Center, Rochester NY** | Squirrel monkeys; **repetitive interdental wedging**; mild to moderate gingival inflammation; **up to 10 weeks** | Trauma **did not increase** the loss of attachment induced by periodontitis |
| **University of Gothenburg, Sweden** | **Beagle dogs**; **cap splints and orthodontic appliances**; severe gingival inflammation; **up to 1 year** | **Occlusal stresses increased** the periodontal destruction induced by periodontitis |

The conflicting results are probably due to the different methods used `[CCP p513]`.

**Reversal of bone loss** `[CCP p513]`: when TFO is eliminated, a substantial reversal of bone loss occurs **except in the presence of periodontitis**, indicating that **inflammation inhibits bone regeneration**; so the marginal inflammatory component must be eliminated in TFO cases. Experimentally, TFO does **not induce progressive destruction** in regions kept healthy after elimination of preexisting periodontitis.

**Alveolar crest shape** `[CCP p513]`: TFO **widens the marginal PDL space, narrows the interproximal alveolar bone and thickens the alveolar margin in a shelflike manner**; it does not alter the inflammatory process, but changes the **architecture** around the inflamed site."""
            },
            {
                "title": "4. Glickman's Concept vs Waerhaug's Concept",
                "content": """**Glickman's concept (1965, 1967) (ECP)** `[ECP p139]`

- The pathway of spread of a plaque-associated gingival lesion **can be changed** if forces of abnormal magnitude act on teeth harboring subgingival plaque. Non-traumatized teeth show **suprabony pockets and horizontal bone loss**; traumatized teeth show **angular bony defects and infrabony pockets**.
- Periodontal structures are divided into two zones (ECP Figures 9.1 and 9.2):
  - **Zone of irritation:** marginal and interdental gingiva, affected only by microbial plaque; in a plaque lesion at a non-traumatized tooth inflammation spreads **apically, first to the alveolar bone and later to the PDL**, so there is **even (horizontal) bone loss**.
  - **Zone of co-destruction:** PDL, root cementum and alveolar bone, **coronally demarcated by the transseptal and dentoalveolar collagen fibers**; the seat of the TFO lesion; inflammation spreads **from the zone of irritation directly into the PDL**, giving **angular defects with infrabony pockets**.
- CCP calls the same zone influenced by occlusion the **zone of co-destruction (Glickman)** `[CCP p513]`.

**Waerhaug's concept (ECP)** `[ECP p139-p140]`

- From similar studies he concluded that **angular defects and infrabony pockets occur often at sites of teeth not affected by TFO**; he **refuted** the hypothesis that TFO plays a role in spreading a gingival lesion into the zone of co-destruction.
- Loss of periodontium results from **inflammatory lesions associated with subgingival plaque**. **Angular defects occur when the subgingival plaque of one tooth has reached a more apical level than the microbiota of the neighboring tooth, and when the volume of the alveolar bone surrounding the roots is comparatively large.**
- Supported by **Prichard (1965)** and **Manson (1976)**.

| Feature | Glickman | Waerhaug |
|---|---|---|
| **Role of TFO** | Co-destructive factor; alters the pathway of inflammation | No role in spread of gingival lesion |
| **Angular defects and infrabony pockets** | Seen where TFO acts | Occur often at teeth **not** affected by TFO |
| **Explanation** | Zones of irritation and co-destruction | Plaque level on neighboring teeth; volume of bone around the roots |
| **Source** | `[ECP p139]` | `[ECP p139-p140]` |

**Four possibilities when a tooth with gingival inflammation is exposed to trauma (ECP; CCP bullet list)** `[ECP p140; CCP p514]`

1. TFO may **alter the pathway of extension** of gingival inflammation: reduced collagen density and more leukocytes, osteoclasts and blood vessels in the coronal part of increasingly mobile teeth (CCP); inflammation may go to the **PDL rather than bone**, giving **angular loss with intrabony pockets**.
2. **Trauma-induced areas of root resorption** uncovered by apical migration of the inflamed attachment may offer a favorable environment for **plaque and calculus** attachment and deeper lesions (CCP); ECP words it as TFO favoring the environment for formation and attachment of plaque and calculus.
3. **Supragingival plaque becomes subgingival** if the tooth is tilted orthodontically or migrates into an edentulous area: a **suprabony pocket becomes intrabony**.
4. **Increased mobility** may have a **pumping effect** on plaque metabolites, increasing their diffusion.

**Summary points of ECP** `[ECP p141]`: TFO has no effect on supracrestal gingival tissue; neither unilateral nor jiggling force results in pockets; bone resorption and increased mobility in the absence of pockets can accompany TFO; in diseased teeth TFO may **aggravate the rate of progression** and act as a **cofactor** in tissue destruction."""
            },
            {
                "title": "5. Radiographic Signs, Peri-implant Tissue and Therapeutic Goals",
                "content": """**Radiographic signs** `[CCP p514; ECP p137]` (full list in the earlier topic): increased PDL width with thicker lamina dura (lateral root, apical, bifurcation; may be a favorable response, CCP Figure 29-11), **vertical** septal destruction, radiolucency and condensation of bone, root resorption. CCP Figure 29-11 shows widening from two tissue responses: **mesial** widening from pressure-related bone resorption and **distal** widening from PDL thickening (favorable response to tension), with a thinned PDL at the axis of rotation one-third the distance from the apex.

**Trauma from occlusion and peri-implant tissue (ECP)** `[ECP p141]`

- Not well established whether excessive occlusal load negatively affects **osseointegration**.
- A few studies show that with **adequate plaque control** occlusal load seems to **increase bone density (buttressing effect)** around implants; however, **occlusal overload may play a key role in peri-implant breakdown when plaque accumulation is present**.

**Therapeutic goals and treatment considerations (ECP)** `[ECP p141]`

- Primary goal: maintain the periodontium **in comfort and function**.
- Options to consider: **occlusal adjustment or selective grinding**; management of **parafunctional habits with bite guards**; **splinting**; **orthodontic tooth movement**; **occlusal reconstruction**; **extraction of selected teeth** in extreme situations.
- CCP (Science Transfer): evaluate and treat TFO as part of the overall periodontal therapy; eliminate the marginal inflammatory component `[CCP p509, p513]`.
- ECP MCQ answers as printed: occlusal correction is done after periodontal therapy in **trauma from occlusion** (c); coronoplasty for occlusal prematurities, parafunctional habits and signs of TFO (printed key c) `[ECP p142-p143]`. (The stem lists "all of the above" as option d while the printed key reads c; recorded.)"""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- TFO **does not cause** gingivitis, pockets or increased gingival fluid; marginal gingiva keeps its blood supply `[CCP p513]`.
- **Zone of co-destruction** (Glickman) = PDL, cementum, bone, demarcated coronally by transseptal and dentoalveolar fibers `[ECP p139; CCP p513]`.
- Glickman: **angular defects + infrabony pockets**; Waerhaug: they occur at **non-traumatized** teeth `[ECP p139-p140]`.
- Waerhaug's conditions: plaque of one tooth more apical than its neighbor; large volume of bone around roots `[ECP p139-p140]`.
- Eastman: no effect (10 weeks, squirrel monkeys); Gothenburg: increased destruction (1 year, beagle dogs) `[CCP p513]`.
- Mobile teeth harbor more *C. rectus* and *P. micros* `[CCP p513]`.
- Bone loss reverses after TFO removal except with periodontitis `[CCP p513]`.
- Crest shape: wide marginal PDL, narrow septum, shelflike margin `[CCP p513]`.
- Four mechanisms: pathway altered, root resorption niche, supragingival becomes subgingival, pumping effect `[CCP p514]`.
- Goals: occlusal adjustment, bite guard, splint, orthodontics, reconstruction, extraction `[ECP p141]`.
- MCQ answers: infrabony pocket from TFO (a); vertical or angular defects in infrabony and intrabony pockets (d); bone loss in TFO is vertical (b) `[ECP p142-p143]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Zones of Irritation and Co-destruction",
                "content": "Draw a tooth, alveolar bone and gingiva; mark the **zone of irritation** (marginal and interdental gingiva) coronal to the transseptal fibers and the **zone of co-destruction** (PDL, cementum, bone) below them, with arrows showing the pathway of inflammation to bone (horizontal loss) or directly into the PDL (angular defect) `[ECP p139 Figures 9.1 and 9.2; CCP p513]`. View the vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Glickman vs Waerhaug on the Role of Trauma from Occlusion",
                "headers": ["Feature", "Glickman (1965, 1967)", "Waerhaug"],
                "rows": [
                    ["**Role of TFO**", "Co-destructive; alters the pathway of inflammation", "No role in the spread of the gingival lesion"],
                    ["**Angular defects and infrabony pockets**", "Seen at traumatized teeth", "Often at teeth not affected by TFO"],
                    ["**Explanation**", "Zone of irritation and zone of co-destruction", "Subgingival plaque level of neighbor teeth; bone volume around roots"],
                    ["**Support**", "--", "Prichard (1965), Manson (1976)"],
                    ["**Source**", "ECP p139", "ECP p139-p140"]
                ]
            },
            {
                "title": "Eastman vs Gothenburg Experimental Groups (CCP)",
                "headers": ["Feature", "Eastman Dental Center", "University of Gothenburg"],
                "rows": [
                    ["**Animal**", "Squirrel monkeys", "Beagle dogs"],
                    ["**Trauma**", "Repetitive interdental wedging", "Cap splints and orthodontic appliances"],
                    ["**Inflammation**", "Mild to moderate", "Severe"],
                    ["**Duration**", "Up to 10 weeks", "Up to 1 year"],
                    ["**Finding**", "No increase in attachment loss", "Increased periodontal destruction"],
                    ["**Source**", "CCP p513", "CCP p513"]
                ]
            }
        ],
        "must_draw": "Zone of irritation (gingiva) and zone of co-destruction (PDL, cementum, bone) with the two pathways of inflammation: to bone giving horizontal loss, and directly into the PDL giving an angular defect.",
        "viva_questions": [
            "Does TFO cause gingivitis or pockets? (Answer: No; and it does not increase gingival fluid flow [CCP p513].)",
            "Why is the marginal gingiva unaffected by TFO? (Answer: Its blood supply is not affected, even when PDL vessels are obliterated [CCP p513].)",
            "Who named the zone of co-destruction? (Answer: Glickman [CCP p513].)",
            "What does the zone of irritation include? (Answer: Marginal and interdental gingiva, affected only by plaque [ECP p139].)",
            "What does the zone of co-destruction include? (Answer: PDL, root cementum and alveolar bone, demarcated coronally by transseptal and dentoalveolar fibers [ECP p139].)",
            "Glickman's view on the pathway of inflammation? (Answer: Abnormal force changes it so inflammation enters the PDL, giving angular defects with infrabony pockets [ECP p139].)",
            "Waerhaug's view? (Answer: Angular defects and infrabony pockets occur often at teeth not affected by TFO [ECP p139].)",
            "When do angular defects occur per Waerhaug? (Answer: Plaque of one tooth is more apical than its neighbor and bone volume around the roots is large [ECP p139-p140].)",
            "Who supported Waerhaug? (Answer: Prichard (1965) and Manson (1976) [ECP p140].)",
            "Finding of the Eastman group? (Answer: Squirrel monkeys, wedging, up to 10 weeks: no increase in attachment loss [CCP p513].)",
            "Finding of the Gothenburg group? (Answer: Beagle dogs, splints, severe inflammation up to 1 year: increased destruction [CCP p513].)",
            "What happens to bone loss when TFO is eliminated? (Answer: Substantial reversal, except in the presence of periodontitis [CCP p513].)",
            "Why must marginal inflammation be eliminated in TFO cases? (Answer: Inflammation inhibits bone regeneration after the traumatizing contacts are removed [CCP p513].)",
            "How does TFO change the alveolar crest? (Answer: Wider marginal PDL, narrower interproximal bone, shelflike thickened margin [CCP p513].)",
            "Which bacteria are higher on mobile teeth? (Answer: Campylobacter rectus and Peptostreptococcus micros [CCP p513].)",
            "How can TFO alter the pathway of inflammation? (Answer: Reduced collagen, more leukocytes, osteoclasts and vessels coronally in mobile teeth; inflammation goes to the PDL, giving angular loss [CCP p514].)",
            "How can supragingival plaque become subgingival? (Answer: Orthodontic tilting or migration into an edentulous area; a suprabony pocket becomes intrabony [CCP p514].)",
            "Pumping effect? (Answer: Mobility of loosened teeth pumps plaque metabolites, increasing their diffusion [CCP p514].)",
            "Bottom line on TFO and periodontitis? (Answer: Does not initiate gingivitis or pockets but is an additional risk factor for progression and severity [CCP p514].)",
            "TFO and peri-implant tissue? (Answer: Not established; load may raise bone density with good plaque control but overload may break down tissue with plaque [ECP p141].)",
            "Primary goal of TFO treatment? (Answer: Maintain the periodontium in comfort and function [ECP p141].)",
            "Treatment options for TFO? (Answer: Occlusal adjustment, bite guard, splinting, orthodontics, occlusal reconstruction, selective extraction [ECP p141].)",
            "ECP MCQ: occlusal correction after periodontal therapy is done in? (Answer: Trauma from occlusion (c) [ECP p142-p143].)"
        ]
    },
    {
        "id": "perio_ch29_pathologic_tooth_migration",
        "title": "Pathologic Tooth Migration: Pathogenesis, Weakened Support, Unreplaced Missing Teeth, Failure to Replace First Molars & Other Causes",
        "badge": "15-Mark Essay Model",
        "category": "Periodontal Diseases",
        "reading_time": "11 min read",
        "key_points": [
            "Pathologic migration is tooth displacement when the balance of factors that maintain physiologic tooth position is disturbed by periodontal disease (CCP Reference, p514; ECP Reference, p140).",
            "It is common, may be an early sign of disease, and occurs most frequently in the anterior region; teeth move in any direction with mobility and rotation (CCP p514; ECP p140).",
            "Migration in the occlusal or incisal direction is termed extrusion (CCP p514; ECP p140).",
            "Two major factors maintain tooth position: health and height of the periodontium, and the forces on the teeth, including lips, cheeks and tongue (CCP p514; ECP p140).",
            "The abnormality rests in the weakened periodontium; the force itself is not necessarily abnormal (CCP p516; ECP p141).",
            "Drifting differs from pathologic migration: it does not result from destruction of periodontal tissue (CCP p516; ECP p141).",
            "Failure to replace first molars gives a characteristic pattern: molar tilt, premolar distal drift, increased overbite, labial flaring and diastemata (CCP p516-p517; ECP p141).",
            "Pathologic migration is an early sign of localized aggressive periodontitis: incisors drift labially, extrude and form diastemata (CCP p516)."
        ],
        "clinical_pearl": "It is important to detect migration in its early stages and prevent more serious involvement by eliminating the causative factors; even in the early stage some degree of bone loss occurs (CCP p514). Disturbed proximal contacts lead to food impaction, gingival inflammation, pocket formation, bone loss and mobility, and the occlusal disharmony then traumatizes the supporting tissues and aggravates destruction (CCP p517).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted and Repeated)",
                "content": """No past question papers are staged. ECP prints "Write a short note on pathologic migration" `***` (three repeats) `[ECP p142]`; the remainder are predicted.

### Long Essay (10-15 marks)

1. Define pathologic tooth migration. Describe its pathogenesis and the factors responsible. (Predicted)

### Short Notes (5 marks)

1. Write a short note on pathologic migration. `***` `[ECP p142]`
2. Effects of failure to replace the first molar. (Predicted)
3. Drifting versus pathologic migration. (Predicted)
4. Pathologic migration in aggressive periodontitis. (Predicted)

### Brief Answers (2-3 marks)

1. Define extrusion. (Predicted)
2. Two major factors maintaining normal tooth position. (Predicted)
3. Which forces besides occlusion affect tooth position? (Predicted)
4. Do missing teeth always lead to drifting? (Predicted)
5. Where does migration occur most frequently? (Predicted)"""
            },
            {
                "title": "2. Definitions (Verbatim)",
                "content": """**Pathologic migration (CCP)** `[CCP p514]`
> "Pathologic migration refers to tooth displacement that results when the balance among the factors that maintain physiologic tooth position is disturbed by periodontal disease."

**Pathologic migration (ECP)** `[ECP p140]`
> "Refers to tooth displacement that results when the balance among the factors that maintain physiologic tooth position is disturbed by periodontal disease."

**Extrusion (CCP)** `[CCP p514]`
> "Pathologic migration in the occlusal or incisal direction is termed extrusion."

**Extrusion (ECP)** `[ECP p140]`
> "Pathologic migration in occlusal or incisal direction is called "extrusion"."

**Drifting (CCP)** `[CCP p516]`
> "Drifting differs from pathologic migration in that it does not result from destruction of the periodontal tissues."

**Abnormality of migration (CCP)** `[CCP p516]`
> "It is important to understand that the abnormality in pathologic migration rests with the weakened periodontium; the force itself is not necessarily abnormal." """
            },
            {
                "title": "3. Clinical Presentation and Pathogenesis",
                "content": """**Presentation** `[CCP p514; ECP p140]`

- Relatively **common**; may be an **early sign** of disease or occur with gingival inflammation and pocket formation as the disease progresses.
- Most frequent in the **anterior region**; posterior teeth may also be affected. Teeth may move in **any direction**; migration is usually accompanied by **mobility and rotation**.
- **All degrees** are seen and one or more teeth may be affected (CCP Figure 29-12: labial migration of maxillary central incisors, especially the right; ECP Figures 9.3 and 9.4, one associated with tongue thrusting).
- Detect early and eliminate causative factors; even early, **some bone loss** occurs.

**Pathogenesis: two major factors** `[CCP p514; ECP p140]`

1. **Health and normal height of the periodontium.**
2. **Forces exerted on the teeth:** occlusal forces plus **pressure from the lips, cheeks and tongue**.

**Factors related to occlusal forces (CCP)** `[CCP p514]`: (1) tooth morphologic features and **cuspal inclination**; (2) presence of a **full complement of teeth**; (3) physiologic tendency toward **mesial migration**; (4) nature and location of **contact point relationships**; (5) **proximal, incisal and occlusal attrition**; (6) **axial inclination** of the teeth. Alteration in any starts an interrelated sequence of changes in a tooth or group of teeth, resulting in migration. Pathologic migration therefore occurs under conditions that **weaken periodontal support, increase or modify the forces on teeth, or both**.

**Weakened periodontal support** `[CCP p514-p516; ECP p141]`

- Inflammatory destruction creates an **imbalance** between the forces maintaining position and the occlusal and muscular forces the tooth must bear; a tooth with weakened support cannot maintain its normal position and **moves away from the opposing force** unless restrained by proximal contact. The moving force may come from **occlusal contacts or tongue pressure**.
- Forces acceptable to an intact periodontium become injurious when support is reduced, as in a tooth with abnormal proximal contacts: **abnormally located proximal contacts convert the normal anterior component of force to a wedging force that moves the tooth occlusally or incisally**; the intact periodontium withstands this, but the weakened one allows **extrusion**. As the position changes, abnormal occlusal forces **aggravate periodontal destruction and migration**.
- Migration may continue **after a tooth no longer contacts its antagonist**: pressures from the **tongue, the food bolus during mastication and proliferating granulation tissue** provide the force.
- **Aggressive periodontitis** `[CCP p516]`: migration is an **early sign of localized aggressive periodontitis**: weakened by loss of support, maxillary and mandibular incisors **drift labially and extrude, creating diastemata**."""
            },
            {
                "title": "4. Changes in the Forces: Missing Teeth, First Molars and Other Causes",
                "content": """**Changes in magnitude, direction or frequency of force** `[CCP p516; ECP p141]`: forces do not have to be abnormal to cause migration if the periodontium is sufficiently weakened; causes include unreplaced missing teeth, failure to replace first molars and others.

**Unreplaced missing teeth** `[CCP p516; ECP p141]`

- Teeth **drift into the spaces** created by unreplaced missing teeth. Drifting differs from pathologic migration (no periodontal destruction) but creates conditions leading to periodontal disease, so the initial movement is aggravated by loss of support (CCP Figure 29-13: calculus and bone loss on the mesial surface of a canine that drifted distally).
- Direction: generally **mesial**, combined with **tilting or extrusion beyond the occlusal plane**; **premolars frequently drift distally** (CCP Figure 29-14, maxillary first molar tilted and extruded into a space).
- Drifting is common but **not invariable** (CCP Figure 29-15: no drifting after 4 years' absence of mandibular teeth).

**Failure to replace first molars (extreme case)** `[CCP p516-p517; ECP p141]`

| # | Change |
|---|---|
| 1 | **Second and third molars tilt**, decreasing the **vertical dimension** |
| 2 | **Premolars move distally** and mandibular incisors **tilt or drift lingually**; drifting mandibular premolars lose their intercuspation with maxillary teeth and may tilt distally |
| 3 | **Anterior overbite is increased**; mandibular incisors strike the maxillary incisors near the gingiva or **traumatize the gingiva** |
| 4 | **Maxillary incisors pushed labially and laterally** (CCP Figure 29-17) |
| 5 | **Anterior teeth extrude** because incisal apposition has largely disappeared |
| 6 | **Diastemata** created by separation of the anterior teeth |

- Sequence that follows: **disturbed proximal contacts lead to food impaction, gingival inflammation and pocket formation, then bone loss and mobility**; occlusal disharmonies from the altered positions traumatize the supporting tissues and aggravate destruction; reduced support leads to further migration and **mutilation of the occlusion** (CCP Figure 29-16) `[CCP p517]`.

**Other causes** `[CCP p517; ECP p141]`

- **Trauma from occlusion** may shift tooth position alone or combined with inflammatory disease; direction depends on the occlusal force.
- **Pressure from the tongue** may cause drifting without periodontal disease or contribute to migration of teeth with reduced support (CCP Figure 29-18; ECP Figure 9.3, tongue thrusting).
- **Pressure from granulation tissue of periodontal pockets** contributes in weakened support: teeth may return to original positions after the pockets are eliminated, but if destruction is greater on one side of a tooth, the **healing tissues tend to pull the tooth in the direction of the lesser destruction**.

**Source note:** CCP calls the support "weakened periodontal support" and lists the six occlusal-force factors; ECP gives the two major factors and the same drifting and first-molar lists in shorter form `[CCP p514; ECP p140-p141]`."""
            },
            {
                "title": "5. Viva Pearls & Rapid Review",
                "content": """- Pathologic migration: displacement when the balance maintaining tooth position is disturbed **by periodontal disease** `[CCP p514]`.
- Most frequent: **anterior region**; with mobility and rotation `[CCP p514]`.
- **Extrusion** = migration in occlusal or incisal direction `[CCP p514]`.
- Two factors: **periodontal health and height**; **forces** (occlusion, lips, cheeks, tongue) `[CCP p514]`.
- Abnormality is in the **weakened periodontium**, not necessarily the force `[CCP p516]`.
- **Drifting** needs no periodontal destruction; direction usually **mesial**, premolars **distal** `[CCP p516]`.
- First molar not replaced: molars tilt, premolars distal, incisors lingual, overbite up, maxillary incisors labial, anterior extrusion, diastemata `[CCP p516-p517]`.
- Early sign of **localized aggressive periodontitis** `[CCP p516]`.
- Migration may continue without an antagonist: tongue, food bolus, granulation tissue `[CCP p516]`.
- After pocket elimination, teeth may return, or be pulled to the side of lesser destruction `[CCP p517]`."""
            },
            {
                "title": "6. Must-Draw Diagram: Consequences of an Unreplaced Lower First Molar",
                "content": "Draw a lateral arch view showing the missing mandibular first molar, mesial tilt of the second and third molars, distal drift of the premolars, lingual drift of the lower incisors, labial flaring and extrusion of the upper incisors with diastemata and a deep overbite `[CCP p516-p517 Figures 29-16, 29-17]`. View the vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Drifting vs Pathologic Migration",
                "headers": ["Feature", "Drifting", "Pathologic migration"],
                "rows": [
                    ["**Periodontal destruction**", "Not the cause", "Caused by periodontal disease (weakened support)"],
                    ["**Typical trigger**", "Unreplaced missing teeth", "Imbalance of the factors maintaining position"],
                    ["**Typical direction**", "Mesial, tilting or extrusion; premolars distal", "Any direction, with mobility and rotation; extrusion"],
                    ["**Consequence**", "Creates conditions for periodontal disease", "Aggravated by further loss of support"],
                    ["**Source**", "CCP p516; ECP p141", "CCP p514; ECP p140"]
                ]
            }
        ],
        "must_draw": "Consequences of failure to replace a mandibular first molar: tilted second and third molars, distally drifted premolars, lingually tilted lower incisors, labially pushed and extruded upper incisors with diastemata and deep overbite.",
        "viva_questions": [
            "Define pathologic migration. (Answer: Tooth displacement when the balance among factors maintaining physiologic position is disturbed by periodontal disease [CCP p514; ECP p140].)",
            "Where does it occur most frequently? (Answer: The anterior region, though posterior teeth may be affected [CCP p514].)",
            "What accompanies migration? (Answer: Mobility and rotation; teeth may move in any direction [CCP p514].)",
            "Define extrusion. (Answer: Pathologic migration in the occlusal or incisal direction [CCP p514].)",
            "Two major factors keeping tooth position? (Answer: Health and normal height of the periodontium, and forces on the teeth [CCP p514].)",
            "Forces other than occlusion? (Answer: Pressure from the lips, cheeks and tongue [CCP p514].)",
            "Occlusal factors related to position? (Answer: Tooth morphology and cusp inclination, full complement of teeth, mesial migration tendency, contact relationships, attrition, axial inclination [CCP p514].)",
            "Where does the abnormality rest? (Answer: In the weakened periodontium; the force is not necessarily abnormal [CCP p516].)",
            "How do abnormal proximal contacts cause extrusion? (Answer: They convert the anterior component of force into an occlusal or incisal wedging force [CCP p516].)",
            "Can migration continue without an antagonist? (Answer: Yes, from tongue pressure, food bolus and granulation tissue [CCP p516].)",
            "Which periodontitis shows migration early? (Answer: Localized aggressive periodontitis: labial drift, extrusion, diastemata of incisors [CCP p516].)",
            "Difference between drifting and pathologic migration? (Answer: Drifting does not result from destruction of periodontal tissues [CCP p516].)",
            "Direction of drifting into a gap? (Answer: Generally mesial with tilting or extrusion; premolars frequently drift distally [CCP p516].)",
            "Does drifting always follow missing teeth? (Answer: No, not always [CCP p516].)",
            "What follows failure to replace a first molar? (Answer: Second and third molar tilt, distal premolar drift, lingual lower incisor tilt, increased overbite, labial upper incisors, extrusion, diastemata [CCP p516-p517].)",
            "What effect does molar tilting have on vertical dimension? (Answer: It decreases [CCP p516].)",
            "What happens to mandibular premolars when they drift distally? (Answer: They lose intercuspation with maxillary teeth and may tilt distally [CCP p516].)",
            "Sequence after disturbed proximal contacts? (Answer: Food impaction, gingival inflammation, pocket formation, bone loss, mobility [CCP p517].)",
            "Role of tongue pressure? (Answer: May cause drifting without disease or add to migration with reduced support [CCP p517].)",
            "Role of pocket granulation tissue? (Answer: Pushes weakly supported teeth; after pocket elimination teeth may return or be pulled toward the lesser destruction [CCP p517].)",
            "Why detect migration early? (Answer: To prevent more serious involvement by eliminating causative factors; some bone loss exists even early [CCP p514].)",
            "ECP repeat count for the pathologic migration short note? (Answer: Three asterisks [ECP p142].)",
            "How is pathologic migration identified? (Printed case question, ECP Ch 55.) (Answer: Commonest in front, with mobility, rotation and extrusion; incisors drift labially and open a diastema [ECP p562].)",
            "What causes pathologic migration? (Printed case question, ECP Ch 55.) (Answer: Weakened periodontal support and changed forces, such as unreplaced teeth, tongue pressure and granulation tissue in pockets [ECP p562].)"
        ]
    }
]
