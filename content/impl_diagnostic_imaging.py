# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 8, Oral Implantology
Chapter 75 Diagnostic Imaging for the Implant Patient (CCP Reference, PDF pages 1145-1159)
Tables 75-1 and 75-2 were read from the page image (PDF page 1146).

Essay topics:

1. Standard Projections: Periapical, Occlusal, Panoramic, Lateral Cephalometric
2. Cross-Sectional Imaging: Conventional Tomography, CT, CBCT and Simulation Software
3. Radiographic Evaluation, Guides and Selection of Imaging
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. Questions marked with an ECP page are printed in that book; the rest are predicted."""

CHAPTERS = [
    {
        "id": "impl_ch75_standard_projections",
        "title": "Implant Imaging I: Periapical, Occlusal, Panoramic & Cephalometric Radiographs",
        "badge": "10-Mark Essay Model",
        "category": "Implants",
        "reading_time": "9 min read",
        "key_points": [
            "No single modality gives all the information; combinations are used (CCP p1145).",
            "Periapical films have the highest detail and spatial resolution of all modalities (CCP p1146).",
            "Their main fault is unpredictable magnification, worst in edentulous areas (CCP p1146).",
            "Cross-sectional occlusal films show the buccolingual width of the mandible (CCP p1147).",
            "Panoramic films average 25% magnification, with a range of 10% to 30% in one film (CCP p1148).",
            "Panoramic films are for screening, not for detailed measurement (CCP p1148).",
            "Lateral cephalometric films have predictable magnification but serve only the midline (CCP p1148).",
            "Effective dose: panoramic 5 to 30, full-mouth series 34 to 144 microsieverts (CCP p1146)."
        ],
        "clinical_pearl": "Do not measure distance to the mandibular canal on a panoramic film with a 25% overlay and trust it. The magnification varies from 10% to 30% within the same film (CCP p1148).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss the diagnostic imaging techniques used for the implant patient. (Predicted)

### Short Essay (5 marks)

1. Panoramic radiography in implant planning. (Predicted)
2. Periapical radiographs for the implant patient. (Predicted)

### Brief Answers (2-3 marks)

1. Magnification in panoramic radiographs. (Predicted)
2. Use of lateral cephalometric radiographs in implant cases. (Predicted)"""
            },
            {
                "title": "2. Overview",
                "content": """`[CCP p1145]`

- **Standard projections:** intraoral (**periapical, occlusal**) and extraoral (**panoramic, lateral cephalometric**).
- **Cross-sectional:** conventional x-ray **tomography**, **CT**, **CBCT**; CT and CBCT data can be used in simulation software.
- **Choice depends on:** cost, availability, radiation exposure and case type, balanced against the risk of complications. Always interpret with a **clinical examination**."""
            },
            {
                "title": "3. Table 75-1: All Modalities",
                "content": """| Modality | Advantages | Disadvantages (CCP p1146) |
|---|---|---|
| **Periapical and occlusal** | High resolution and detail, easy, low exposure, inexpensive | Unpredictable magnification, small area, 2D |
| **Panoramic** | Easy, images whole ridge, low exposure, inexpensive | Unpredictable magnification, 2D, not detailed |
| **Lateral cephalometric** | Easy, **predictable** magnification, low exposure, inexpensive | Use limited to the **midline**, 2D |
| **Conventional tomography** | 3D, predictable magnification, sufficient detail, low exposure, images **area of interest only** | Special equipment; lengthy for multiple sites (repositioning); blurring from adjacent structures; expensive |
| **CT** | 3D, predictable magnification, sufficient detail, digital, whole arch | Special equipment, expensive, **high dose**, images whole arch |
| **CBCT** | 3D, predictable magnification, sufficient detail, digital, whole arch, **low dose** | Special equipment, expensive, images whole arch |"""
            },
            {
                "title": "4. Table 75-2: Effective Dose",
                "content": """| Modality | Effective dose in microsieverts (CCP p1146) |
|---|---|
| **Full-mouth series (FMX)** | 34 to 144 |
| **Panoramic** | 5 to 30 |
| **Conventional tomography** | 26 to 187 |
| **CT of the head** | **1202 to 3324** |
| **CBCT** | **19.9 to 42.1** |"""
            },
            {
                "title": "5. Periapical Radiographs",
                "content": """`[CCP p1146-p1147]`

**Advantages**

1. Overall view of quantity and quality of the ridge and adjacent teeth; easy, cheap, low radiation.
2. No intensifying screens, so **highest detail and spatial resolution of all modalities**. Choice for **subtle pathology**, such as a retained root tip.
3. **During surgery:** sequential films with **guide pins** show direction, depth and nearness to roots. Digital images appear almost at once.

**Disadvantages**

1. **Unpredictable magnification:** no reliable measurement. The **paralleling technique** reduces foreshortening and elongation, but a resorbed ridge forces the film to an angle.
2. **Two-dimensional:** no buccolingual information; structures overlap.
3. **Film size:** the whole ridge height may not fit; long spans need several films."""
            },
            {
                "title": "6. Occlusal Radiographs",
                "content": """`[CCP p1147]`

- Easy, economic, low dose, high resolution; **larger area** than periapical films.
- According to film position and tube angle: a **cross-sectional image of the mandible**, measuring **buccolingual** width (important in the severely resorbed mandible), or an extended view of the ridge.
- Same distortion and overlap as periapical films."""
            },
            {
                "title": "7. Panoramic Radiographs",
                "content": """`[CCP p1147-p1148]`

- **Shows:** both arches, long edentulous areas, tooth angulation, occlusal plane, **maxillary sinus, nasal cavity, mental foramen, mandibular canal**. Low dose, widely available.
- **Limits:** no buccolingual width; **ghost shadows**; unpredictable horizontal and vertical magnification; distortion outside the **focal trough**; negative vertical beam angulation; positioning errors.
- **Magnification:** average **25%**, actual **10% to 30%** in different areas of one film. Manufacturers' transparent sheets with 25% outlines are only an **estimate**.
- **Use:** screening and approximate relations. Use more precise imaging near the sinus or canal."""
            },
            {
                "title": "8. Lateral Cephalometric Radiographs",
                "content": """`[CCP p1148]`

- Shows **cortical thickness, height and width of the ridge at the midline**, skeletal relation of the jaws and facial profile.
- Low cost, easy to read, predictable magnification. **Little use away from the midline**, so limited in implant planning. A template of the same magnification can be overlaid."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- Predictable magnification: cephalometric, tomography, CT and CBCT. Unpredictable: periapical, occlusal, panoramic `[CCP p1146]`."""
            },
            {
                "title": "10. Must-Draw Diagram: Standard Films and What They Show",
                "content": """Draw a mandible with a small rectangle (periapical), a band along the whole arch (panoramic), a buccolingual slice from below (occlusal) and a midline section (cephalometric)."""
            }
        ],
        "comparisons": [
            {
                "title": "Periapical vs Panoramic Radiograph for Implants",
                "headers": ["Feature", "Periapical", "Panoramic"],
                "rows": [
                    ["**Detail**", "Highest of all", "Not detailed"],
                    ["**Area**", "Small", "Both arches"],
                    ["**Magnification**", "Unpredictable", "Average 25%, range 10% to 30%"],
                    ["**Buccolingual width**", "No", "No"],
                    ["**Best use**", "Subtle pathology, during surgery", "Screening"],
                    ["**Source**", "CCP p1146-p1147", "CCP p1147-p1148"]
                ]
            },
            {
                "title": "Occlusal vs Lateral Cephalometric Radiograph",
                "headers": ["Feature", "Occlusal", "Lateral cephalometric"],
                "rows": [
                    ["**Shows**", "Buccolingual width of the mandible", "Height and width at the midline"],
                    ["**Magnification**", "Unpredictable", "Predictable"],
                    ["**Type**", "Intraoral", "Extraoral"],
                    ["**Source**", "CCP p1146-p1147", "CCP p1146, p1148"]
                ]
            }
        ],
        "must_draw": "Mandible with the field of each standard film: periapical, panoramic, occlusal and lateral cephalometric.",
        "viva_questions": [
            "Name the standard projections. (Answer: Periapical, occlusal, panoramic, lateral cephalometric [CCP p1145].)",
            "Which modality has the highest detail? (Answer: Periapical radiography [CCP p1146].)",
            "Why is its detail so high? (Answer: Direct exposure without intensifying screens [CCP p1146].)",
            "Main disadvantage of periapical films? (Answer: Unpredictable magnification [CCP p1146].)",
            "How is periapical distortion reduced? (Answer: By the paralleling technique [CCP p1146].)",
            "Which film shows the buccolingual width of the mandible? (Answer: Cross-sectional occlusal [CCP p1147].)",
            "Average panoramic magnification? (Answer: 25% [CCP p1148].)",
            "Range of panoramic magnification? (Answer: 10% to 30% within the same film [CCP p1148].)",
            "What causes distortion in panoramic films? (Answer: Structures outside the focal trough and positioning errors [CCP p1148].)",
            "Can panoramic films be used for exact measurement? (Answer: No, only for screening and estimates [CCP p1148].)",
            "Where is a cephalometric film useful? (Answer: At the midline [CCP p1148].)",
            "Dose of a panoramic film? (Answer: 5 to 30 microsieverts [CCP p1146].)",
            "Dose of a full-mouth series? (Answer: 34 to 144 microsieverts [CCP p1146].)",
            "How do periapical films help during surgery? (Answer: Guide pins show direction, depth and nearness to roots [CCP p1146-p1147].)"
        ]
    },
    {
        "id": "impl_ch75_cross_sectional_imaging",
        "title": "Implant Imaging II: Conventional Tomography, CT, CBCT & Simulation Software",
        "badge": "15-Mark Essay Model",
        "category": "Implants",
        "reading_time": "10 min read",
        "key_points": [
            "Tomography: structures in the focal plane stay sharp, others blur (CCP p1148).",
            "Tomographic magnification is uniform and predictable, read with matching overlays (CCP p1149).",
            "CT: fan-shaped beam, axial slices 0.5 to 1.0 mm thick (CCP p1150).",
            "CT cross sections are made every 1 to 2 mm, without magnification (CCP p1151).",
            "CT problems: high dose and ring artifacts from metal (CCP p1151).",
            "CBCT: cone-shaped beam, one 360-degree turn, 360 images (CCP p1151).",
            "CBCT dose is about a full-mouth series, 50 to 100 times less than CT (CCP p1151).",
            "CT has better contrast resolution; this matters little for implants (CCP p1151)."
        ],
        "clinical_pearl": "CBCT loses only soft tissue contrast. Bone is so much denser than its surroundings that both methods show its shape clearly, so the lower dose decides (CCP p1151).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe cross-sectional imaging in implant treatment planning. (Predicted)

### Short Essay (5 marks)

1. Cone-beam computed tomography. (Predicted)
2. Computed tomography for the implant patient. (Predicted)

### Brief Answers (2-3 marks)

1. CT versus CBCT. (Predicted)
2. Ring artifacts. (Predicted)
3. Implant simulation software. (Predicted)"""
            },
            {
                "title": "2. Conventional X-Ray Tomography",
                "content": """`[CCP p1148-p1150]`

- **Principle:** the x-ray source and film are connected and **rotate around a fixed point (fulcrum)**, in **simple (linear)** or **complex (elliptic or hypocycloidal)** motion. Structures in the plane of rotation are sharp; others blur with distance.
- **Image:** a **true cross section** perpendicular to the beam. Positioning is essential; ridge curvature is taken from **submentovertex or occlusal scout films** or models.
- Thickness of the image depends on the angle of rotation and type of motion.

| Advantages | Disadvantages |
|---|---|
| True cross sections: cortical thickness, trabecular density, height, width, vital structures | Special equipment, hard to interpret in altered jaws |
| **Uniform, predictable** magnification; matching **overlay templates** | **Blurring**; opaque structures cast **ghost shadows**, worst beside teeth and restorations |
| Limited area, so **limited dose** | One slice at a time, patient **repositioned** each time |
| Useful for a single or few implants | Costs more than standard films |

- Complex motion and a suitable section width reduce the blurring `[CCP p1150]`."""
            },
            {
                "title": "3. Computed Tomography",
                "content": """`[CCP p1150-p1151]`

1. A thin **fan-beam** rotates round the patient; each turn makes an axial slice **0.5 to 1.0 mm** wide.
2. Overlapping slices are combined by computer into a **digital volume**.
3. An axial scout slice is chosen and the **ridge curve drawn** on it; **panoramic** views follow the curve.
4. **Cross sections every 1 to 2 mm**, perpendicular to the curve. **3D surface** views show defects simply.

**Advantages:** precise height and width; **no magnification** (ordinary ruler on the print); digital enhancement, copies and communication; structures located on **three axes**; whole arch in one examination; excellent contrast and resolution.

**Disadvantages:** special equipment and trained staff; **much higher dose**, given to the whole arch even for one site; **ring artifacts** from metallic restorations; significantly higher cost."""
            },
            {
                "title": "4. Cone-Beam Computed Tomography",
                "content": """`[CCP p1151]`

- Introduced to dentistry in the **late 1990s**. Source and detector face each other and make a **360-degree** rotation with a **cone-shaped beam**, imaging a larger area.
- One image per **1 degree**: **360 images**, from which a 3D map and axial, coronal, sagittal or oblique sections are made.
- Same general advantages and disadvantages as CT. **Less contrast resolution:** poor separation of muscle, fat and connective tissue.
- **Dose** about equal to a **full-mouth series**, **50 to 100 times less** than a typical CT. Cost to the patient is comparable."""
            },
            {
                "title": "5. Interactive Simulation Software",
                "content": """`[CCP p1151-p1153]`

- Uses CT or CBCT data on a personal computer, for example **SIM/Plant**. Measures bone **height, width, density and volume**.
- Implants from a database are placed virtually: **length, width, angulation, position**.
- The volume needed for **ridge or sinus augmentation** is measured; the restoration and **force distribution** can be simulated.
- The data can also produce **CAD-CAM surgical guides** `[CCP p1154]`."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- Fan is CT, cone is CBCT, fulcrum is conventional tomography `[CCP p1148-p1151]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Fan Beam vs Cone Beam",
                "content": """Draw a head from above with a thin fan of x-rays and stacked slices for CT, and a head in side view with a cone reaching a flat detector and one circular arrow for CBCT."""
            }
        ],
        "comparisons": [
            {
                "title": "CT vs CBCT",
                "headers": ["Feature", "CT", "CBCT"],
                "rows": [
                    ["**Beam**", "Thin fan", "Cone"],
                    ["**Acquisition**", "Several turns, overlapping slices", "One 360-degree turn, 360 images"],
                    ["**Dose in microsieverts**", "1202 to 3324", "19.9 to 42.1"],
                    ["**Contrast resolution**", "Greater", "Limited for soft tissue"],
                    ["**Bone shape**", "Clear", "Clear"],
                    ["**Cost to patient**", "Comparable", "Comparable"],
                    ["**Source**", "CCP p1146, p1150-p1151", "CCP p1146, p1151"]
                ]
            },
            {
                "title": "Conventional Tomography vs CT",
                "headers": ["Feature", "Conventional tomography", "CT"],
                "rows": [
                    ["**Area**", "One site at a time", "Whole arch"],
                    ["**Magnification**", "Uniform, needs overlay", "None on adjusted prints"],
                    ["**Artifact**", "Blurring, ghost shadows", "Ring artifacts from metal"],
                    ["**Dose**", "Limited", "High"],
                    ["**Best for**", "One or few sites", "Several sites"],
                    ["**Source**", "CCP p1149-p1150", "CCP p1151"]
                ]
            }
        ],
        "must_draw": "Fan-shaped CT beam with stacked slices, beside a cone-shaped CBCT beam reaching a flat detector in one turn.",
        "viva_questions": [
            "What is the fulcrum in tomography? (Answer: The fixed point round which source and film rotate [CCP p1148].)",
            "Name the complex tomographic motions. (Answer: Elliptic and hypocycloidal [CCP p1148].)",
            "How is tomographic magnification managed? (Answer: Overlay templates of the same magnification [CCP p1149].)",
            "What spoils tomograms beside restored teeth? (Answer: Ghost shadows and blurring [CCP p1150].)",
            "What shape is the CT beam? (Answer: A thin fan [CCP p1150].)",
            "How thick is an axial CT slice? (Answer: 0.5 to 1.0 mm [CCP p1150].)",
            "How far apart are the cross sections? (Answer: Every 1 to 2 mm [CCP p1151].)",
            "What causes ring artifacts? (Answer: Metallic restorations [CCP p1151].)",
            "When did CBCT enter dentistry? (Answer: In the late 1990s [CCP p1151].)",
            "How many images does one CBCT turn give? (Answer: 360, one per degree [CCP p1151].)",
            "How does CBCT dose compare with CT? (Answer: 50 to 100 times less [CCP p1151].)",
            "In what is CT better than CBCT? (Answer: Contrast resolution [CCP p1151].)",
            "What can simulation software measure? (Answer: Bone height, width, density and volume [CCP p1153].)"
        ]
    },
    {
        "id": "impl_ch75_evaluation_guides_selection",
        "title": "Radiographic Evaluation of Implant Sites, Radiographic Guides & Choice of Imaging",
        "badge": "10-Mark Essay Model",
        "category": "Implants",
        "reading_time": "9 min read",
        "key_points": [
            "Three objectives: exclude pathology, identify anatomic structures, assess bone (CCP p1154).",
            "Remove root fragments, cysts and residual disease first; treat sinusitis before posterior maxillary implants (CCP p1154).",
            "Mandible: canal, anterior loop, mental foramen, submandibular fossa, lingual inclination (CCP p1154).",
            "Good bone: continuous cortex and lacy, well-defined trabeculae (CCP p1156).",
            "A panoramic film can hide a narrow or lingually inclined ridge (CCP p1156-p1157).",
            "Tooth-shaped radiopaque markers are better than balls or tubes (CCP p1157).",
            "No metallic markers if CT may be used (CCP p1157).",
            "Sections must be perpendicular to the jaw curvature and parallel to the planned implant (CCP p1158)."
        ],
        "clinical_pearl": "A wrong section angle always flatters the ridge: it overestimates height and width. If the angulation looks wrong, ask for new images (CCP p1158).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. How will you evaluate an implant site radiographically? (Predicted)

### Short Essay (5 marks)

1. Radiographic guides for implants. (Predicted)
2. Anatomic structures important in implant planning. (Predicted)

### Brief Answers (2-3 marks)

1. Objectives of radiographic evaluation. (Predicted)
2. ALARA. (Predicted)"""
            },
            {
                "title": "2. Step 1: Exclude Pathology",
                "content": """`[CCP p1154]`

- Healthy bone is a prerequisite for osseointegration. Resolve **retained root fragments, residual periodontal disease, cysts and tumors**.
- **Systemic:** **osteoporosis** and **hyperparathyroidism** alter bone metabolism.
- **Posterior maxilla:** diagnose and treat **sinusitis, polyps** or other sinus disease, especially before sinus augmentation."""
            },
            {
                "title": "3. Step 2: Identify Anatomic Structures (Box 75-1)",
                "content": """| Maxilla | Mandible (CCP p1154) |
|---|---|
| **Maxillary sinus** (floor, anterior wall) | **Mandibular canal** |
| **Nasal cavity** (floor, lateral wall) | **Anterior loop** of the canal |
| **Incisive foramen** | **Anterior extension** of the canal |
| **Canine fossa** | **Mental foramen** |
| | **Submandibular fossa** |
| | **Lingual inclination** of the ridge |

- **Variants:** incompletely healed socket, sinus loculation, **double mandibular canal**, canal without a clear cortex.
- Damage to the **inferior alveolar nerve** region: profuse bleeding at once, then paresthesia or anesthesia `[CCP p1155]`."""
            },
            {
                "title": "4. Step 3: Bone Quantity, Quality and Volume",
                "content": """`[CCP p1155-p1156]`

- Measure **coronoapical height, buccolingual width, mesiodistal spacing**. Resorption, defects and recent extractions make this harder. Too little bone: **augment**, or implants may not be possible.
- A ridge may look adequate on a panoramic film yet be **less than 4 mm** wide in section.
- **Good quality:** uniform, continuous **cortex**; lacy, well-defined **trabecular core**.
- **Poor quality:** thin or broken cortex, sparse trabeculae, large marrow spaces. Expect poor stabilization; **wait longer** before loading."""
            },
            {
                "title": "5. Step 4: Relation to Teeth and Planned Implant",
                "content": """`[CCP p1156-p1157]`

- Tooth loss leads to **ridge atrophy** and, in the maxilla, **pneumatization of the sinus**. Traumatic extraction damages the buccal or lingual cortex.
- **Lingual inclination** may be missed on a panoramic film.
- Angled or custom abutments correct only **slight** deviations.
- Plan the **prosthetically driven** position with models, wax-up and markers."""
            },
            {
                "title": "6. Radiographic Guides and Markers",
                "content": """`[CCP p1157]`

1. After health is established, take **casts** and decide number and position of implants.
2. Make a guide, usually in **clear acrylic**, with radiopaque markers.

| Marker | Value |
|---|---|
| **Nonanatomic:** steel balls, brass tubes, rods, gutta percha | Height and width at a point; do **not** show tooth contour or emergence |
| **Tooth-shaped radiopaque** | Bone judged against the whole planned tooth; best for **anterior esthetic** cases |

- **Avoid metal** if CT may be used. Patients should **always** be imaged with guides."""
            },
            {
                "title": "7. Choosing the Images",
                "content": """`[CCP p1157-p1158]`

1. **Clinical examination:** cause and duration of tooth loss, traumatic extraction, old records; mucosa, teeth, occlusal plane, joint function, opening.
2. **Screening films:** periapical; for long spans panoramic, cephalometric and occlusal.
3. **Casts and guide.**
4. **Cross-sectional imaging** before implants in **any site** of the jaws. Plain films might suffice in select cases, such as a **single anterior maxillary site** with good space and bone and no structure at risk.
5. Dose: **as low as reasonably achievable (ALARA)**.

- The Science Transfer box: in **almost all** cases three-dimensional radiographs with a stent are necessary `[CCP p1154]`."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- Neither imaging alone nor clinical examination alone is enough `[CCP p1157]`."""
            },
            {
                "title": "9. Must-Draw Diagram: The Hidden Ridge",
                "content": """Draw a panoramic view with good height above the canal, and beside it a cross section of the same site showing a lingually inclined ridge, the submandibular fossa, the canal and a tooth-shaped marker."""
            }
        ],
        "comparisons": [
            {
                "title": "Tooth-Shaped vs Nonanatomic Markers",
                "headers": ["Feature", "Tooth-shaped", "Nonanatomic (balls, tubes)"],
                "rows": [
                    ["**Shows**", "Whole planned tooth and emergence", "One point"],
                    ["**Bone height and width**", "Yes", "Yes"],
                    ["**Angulation planning**", "Yes", "No"],
                    ["**Best use**", "Esthetic cases", "Simple measurement"],
                    ["**Source**", "CCP p1157", "CCP p1157"]
                ]
            },
            {
                "title": "Good vs Poor Bone on Radiographs",
                "headers": ["Feature", "Good", "Poor"],
                "rows": [
                    ["**Cortex**", "Uniform, continuous", "Thin or discontinuous"],
                    ["**Trabeculae**", "Lacy, well defined", "Sparse, altered"],
                    ["**Marrow spaces**", "Normal", "Large"],
                    ["**Plan**", "Usual", "Longer healing before loading"],
                    ["**Source**", "CCP p1156", "CCP p1156"]
                ]
            }
        ],
        "must_draw": "Panoramic view with adequate height beside a cross section showing lingual inclination, the canal, the submandibular fossa and a tooth-shaped marker.",
        "viva_questions": [
            "State the three objectives of radiographic evaluation. (Answer: Exclude pathology, identify anatomic structures, assess available bone [CCP p1154].)",
            "Which systemic diseases alter bone metabolism? (Answer: Osteoporosis and hyperparathyroidism [CCP p1154].)",
            "What must be treated before posterior maxillary implants? (Answer: Sinusitis, polyps or other sinus disease [CCP p1154].)",
            "Name maxillary structures to identify. (Answer: Sinus, nasal cavity, incisive foramen, canine fossa [CCP p1154].)",
            "Name mandibular structures to identify. (Answer: Canal, anterior loop, mental foramen, submandibular fossa [CCP p1154].)",
            "What may injury to the inferior alveolar nerve cause? (Answer: Bleeding, paresthesia or anesthesia [CCP p1155].)",
            "How does healthy bone look? (Answer: Continuous cortex with lacy trabeculae [CCP p1156].)",
            "How does poor bone change the plan? (Answer: Longer healing before loading [CCP p1156].)",
            "What happens to the sinus after tooth loss? (Answer: It pneumatizes toward the crest [CCP p1156].)",
            "Which markers are best? (Answer: Radiopaque tooth-shaped markers [CCP p1157].)",
            "Which markers are avoided for CT? (Answer: Metallic markers [CCP p1157].)",
            "How should cross sections be oriented? (Answer: Perpendicular to the jaw curve, parallel to the implant [CCP p1158].)",
            "What does a wrong angle do? (Answer: It overestimates height and width [CCP p1158].)",
            "What does ALARA mean? (Answer: As low as reasonably achievable [CCP p1158].)"
        ]
    }
]
