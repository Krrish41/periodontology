# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 7, Treatment of Periodontal Disease, Section I Diagnosis, Prognosis and Treatment Plan
Chapter 37 Advanced Diagnostic Techniques (CCP Reference, PDF pages 619-638)
merged with ECP Reference Chapter 32 Various Aids Including Advanced Diagnostic Techniques (PDF pages 321-332).
The plain radiographic part of ECP Chapter 32 (periapical, bite-wing, OPG, xeroradiography) is with CCP Chapter 36.

Essay topics:

1. Limits of Conventional Diagnosis, Bleeding, Temperature and Periodontal Probes
2. Advances in Radiographic Assessment
3. Microbiologic Analysis: Sampling, Culture, Microscopy, Immunologic and Enzymatic Tests
4. Molecular Techniques: Nucleic Acid Probes, Checkerboard, PCR
5. Characterizing the Host Response: GCF, Mediators, Enzymes, Chairside Kits
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. Questions marked (ECP p331) are printed at the end of the ECP chapter (each asterisk there means one repetition in examinations); the rest are predicted."""

CHAPTERS = [
    {
        "id": "dx_ch37_clinical_advances_probes",
        "title": "Limits of Conventional Diagnosis, Gingival Bleeding, Gingival Temperature & Generations of Periodontal Probes",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis and Treatment Planning",
        "reading_time": "14 min read",
        "key_points": [
            "One examination shows inflammation and past damage, not ongoing destruction, cause, susceptibility or likely response (CCP p619).",
            "Susceptibility belongs to the whole person; the disease process is site specific and multifactorial (CCP p619).",
            "Force above 0.25 N may make healthy sites bleed (CCP p621).",
            "Absence of bleeding means stability with high probability, but not reliably in heavy smokers (CCP p621).",
            "PerioTemp senses 0.1 C differences between pocket and subgingival temperature (CCP p621; ECP p330).",
            "Probe generations: conventional, pressure sensitive, computerized, three-dimensional, ultrasonic (ECP p322).",
            "Tip stays in junctional epithelium up to 30 g; 50 g is needed to diagnose osseous defects (CCP p622; ECP p322).",
            "Florida Probe: 0.4 mm tip, constant force by coil springs, electronic reading to computer (CCP p623)."
        ],
        "clinical_pearl": "Smokers can look healthier than they are: they bleed less. After quitting, bleeding on probing doubled in one study even though plaque had fallen (CCP p621).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe in detail various advanced diagnostic aids. (ECP p331, repeated once)

### Short Essay (5 marks)

1. Generations of periodontal probes. (Predicted)
2. Florida Probe. (Predicted)

### Brief Answers (2-3 marks)

1. Periotemp probe. (Predicted)
2. Limitations of conventional probes. (Predicted)

### Printed Multiple Choice Questions (ECP p331-p332)

- **MCQ 4:** Mobility of the tooth is measured using a **periodontometer** (key a).
- **MCQ 5:** PERIOTEST detects **tooth mobility** (key b).
- **MCQ 11:** Computed periodontal probe: **Florida probe** (key a).
- **MCQ 13:** The Foster-Miller probe detects **CEJ and pocket depth** (key c).
- **MCQ 16:** Oral malodor is detected by **gas chromatography** (key a)."""
            },
            {
                "title": "2. Limits of Conventional Diagnosis",
                "content": """`[CCP p619-p620]`

- **Gingivitis:** inflammation without tissue destruction. **Periodontitis:** both; loss of connective tissue attachment starting at or just apical to the cementoenamel junction. Measured as **clinical attachment loss** or **radiographic bone loss**.
- A single evaluation **cannot** reliably identify sites with ongoing destruction, nor the **cause**, the patient's **susceptibility**, whether disease is progressing or in remission, or whether therapy will succeed.
- **Current view:** susceptibility relates to the **whole person**; the disease process is **site specific**, from pathogens, host response, and genetic, systemic and behavioral risk factors. So assess all of these.
- **Why a single marker is hard to find:** disease can occur anywhere around any tooth; many bacteria can cause it; the host reaction is **not unique** to periodontal infection. Inflammation and evidence of past breakdown remain the standard."""
            },
            {
                "title": "3. Gingival Bleeding as a Diagnostic Sign",
                "content": """`[CCP p621]`

- Earliest clinical signs of gingivitis are **color and texture** changes, but bleeding is **more objective**. Without hygiene, bleeding rises as gingivitis develops over **2 to 3 weeks**.
- It signals an inflammatory lesion in connective tissue at the **base of the sulcus**; severity rises with the size of the infiltrate.
- **Disease activity:** Lang (retrospective): sites bleeding at **several visits** more often lost attachment. Controlled longitudinal studies found **no significant correlation**.
- **Healthy sites** may bleed with force over **0.25 N** (Lang).
- **Absence** means stability with high probability, but perhaps not in **heavy smokers**. Smoking **masks** bleeding; after quitting, bleeding on probing rose **twofold** although plaque fell. Reason: long-standing influence on vasculature and cellular metabolism, **not** nicotine vasoconstriction."""
            },
            {
                "title": "4. Gingival Temperature",
                "content": """- **PerioTemp probe (Abiodent):** calculates the temperature **difference**, sensitivity **0.1 C**, between pocket and subgingival temperature; allows for core temperature. Hotter pockets light a **red diode** `[CCP p621; ECP p321, p330]`.
- Diseased sites are **warmer**. Natural gradient: **posterior** warmer than anterior, **mandibular** warmer than maxillary `[CCP p621]`.
- Rises with probing depth, perhaps from greater cellular activity. **Haffajee:** related to attachment loss in **shallow** pockets and to higher proportions of P. intermedia, P. micros, P. gingivalis, T. forsythia and A. actinomycetemcomitans. Cause or effect is unclear `[CCP p621-p622]`.
- Consider **smoking and probing depth** when using it `[CCP p622]`.

**Other clinical aids** `[ECP p321, p330]`: filter paper or **Periotron** (gingival fluid); **olfactometer** (odor); **mobilometer/periodontometer**, **Periotest** (tooth or implant mobility); PSR (see Ch 35)."""
            },
            {
                "title": "5. Periodontal Probing: Value and Errors",
                "content": """- Increased depth and attachment loss are **pathognomonic** for periodontitis. **Gold standard** for change: longitudinal **clinical attachment level** from the cementoenamel junction, or a relative level from a fixed point `[CCP p622]`.
- Clinical depth does **not** equal histologic depth. **Inflamed** tissue lets the tip reach or pass the connective tissue attachment; **healed** gingiva resists. In **smokers** there is less penetration, so readings may be closer to the true depth `[CCP p622]`.
- **Error sources:** technique, force, probe size, angle, calibration precision; calculus and overhangs. Standard deviation **0.5 to 1.3 mm** `[CCP p622]`. ECP adds intraexaminer and interexaminer reliability, discomfort, tooth contour `[ECP p322]`.
- **Remedies:** pressure-sensitive probes; tips **under 1 mm**; **registration stents** (time-consuming, impractical) `[CCP p622]`.

**Uses of probes** `[ECP p321-p322]`: pocket depth; plaque and inflammation; mucogingival relationship; recession; calculus; tooth irregularities; tissue characteristics; bleeding tendency; bone support in furcations; subgingival temperature.

**Table 37-1: conventional probing against NIDCR criteria** `[CCP p623]`

| Limitation | Conventional probing | NIDCR criteria |
|---|---|---|
| **Precision** | 1 mm | 0.1 mm |
| **Range** | 12 mm | 10 mm |
| **Probing force** | Nonstandardized | Constant and standardized |
| **Applicability** | Noninvasive, easy to use | Noninvasive, lightweight, easy to use |
| **Reach** | Easy access around all teeth | Easy access around all teeth |
| **Angulation** | Subjective | Guidance system for proper angulation |
| **Security** | Easily sterilized; simple stainless steel | Complete sterilization of parts entering the mouth; no biohazard or electric shock |
| **Readout** | Voice dictation and writing | Direct electronic reading and digital output |

- The text speaks of **nine** criteria; the table prints these eight rows, the security row holding two `[CCP p623]`."""
            },
            {
                "title": "6. Generations of Probes",
                "content": """`[ECP p322]`

| Generation | Type | Examples |
|---|---|---|
| **First** | Conventional, handheld | Marquis, UNC-15, Michigan "O", WHO |
| **Second** | **Pressure sensitive** | Pressure probe (Van der Velden, printed "Vander Volden"), PSP, Borodontic, Hunton (disposable), Yeaple (dentinal hypersensitivity) |
| **Third** | **Computerized** | Florida (Gibbs), Foster-Miller, Toronto automated, Interprobe, Periprobe |
| **Fourth** (Watts, 2000) | **Three-dimensional**, sequential positions along the sulcus | Under development |
| **Fifth** (Watts, 2000) | Fourth plus **ultrasound**; the only **noninvasive** one | Not named |

**Conventional probes** `[ECP p322]`

| Probe | Markings |
|---|---|
| **Marquis** | Color coded in 3 mm sections |
| **UNC-15** | 15 mm long, every 1 mm; color at 5, 10 and 15 |
| **Michigan "O" with Williams markings** | 1, 2, 3, 5, 7, 8, 9 as printed; 4 and 6 missing |
| **Michigan "O"** | 3, 6 and 8 mm |
| **WHO** | 0.5 mm ball; 3.5, 8.5, 11.5 mm; color 3.5 to 5.5 mm |
| **Nabers** | Curved, blunt; furcations |

- **Forces:** up to **30 g** the tip stays in junctional epithelium; up to **50 g** for osseous defects `[CCP p622; ECP p322]`.
- **Limits of controlled-force probes:** less tactile sense, more discomfort, inaccurate with varying inflammation `[ECP p322]`."""
            },
            {
                "title": "7. Florida Probe and Other Electronic Systems",
                "content": """**Florida Probe System** `[CCP p623]`

1. **Parts:** handpiece, digital readout, foot switch, computer interface, computer.
2. **Tip 0.4 mm** in diameter, moving through a **sleeve** whose edge is the reference.
3. **Coil springs** give constant force. The foot switch sends the reading to the computer; no assistant needed.

- **Problems:** no tactile sensitivity; fixed force everywhere; **underestimates deep** pockets.
- **Precision:** with trained operators and the **double-pass** method, about **0.3 mm** against **0.82 mm** (0.52-1.30) by manual probing (Haffajee).
- **Relative attachment level:** from occlusal surface (**disk probe**) or stent (**stent probe**); no information at a single visit; the reference may change `[CCP p625]`.
- **Florida PASHA probe:** sleeve with a **0.125 mm edge** that catches the cementoenamel junction; long-term studies lacking `[CCP p625]`.

**Others** `[CCP p623-p624]`: **Interprobe, Periprobe**: constant force, only slightly more reproducible. **Foster-Miller:** couples depth with **detection of the cementoenamel junction**. **Toronto Automated:** occlusal reference, **0.5 mm nickel-titanium wire** under air pressure, mercury-tilt sensor within **30 degrees**; needs reproducible head position, poor for second and third molars. ECP prints that both Foster-Miller and Toronto probes detect the cementoenamel junction `[ECP p322]`; CCP gives this only to Foster-Miller. ECP also lists the **Birek** probe and Florida disk probe, using the occlusal surface or incisal edge `[ECP p322]`.

- **Implants:** plastic or titanium tips; Florida with titanium tip, Interprobe with disposable plastic tips `[ECP p323]`.
- **Threshold of attachment loss** `[CCP p624]`: regression analysis, running medians, **tolerance method**, endpoint analysis, cumulative sum. Reported disease activity depends on the threshold chosen. The text states no commercially available automated probe measures the true clinical attachment level `[CCP p624-p625]`."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- **0.25 N**: more may make health bleed `[CCP p621]`.
- **0.4 mm** Florida tip; **0.3 mm** precision `[CCP p623]`.
- Only **fifth** generation is noninvasive `[ECP p322]`."""
            },
            {
                "title": "9. Must-Draw Diagram: Florida Probe and the Five Generations",
                "content": """Draw the probe tip inside its sleeve on a tooth, linked to foot switch and computer, with a ladder of five generations `[CCP p623; ECP p322]`. View the original schematic in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Conventional vs Pressure-Sensitive vs Computerized Probes",
                "headers": ["Feature", "First generation", "Second generation", "Third generation"],
                "rows": [
                    ["**Force**", "Not standardized", "Controlled", "Constant"],
                    ["**Reading**", "By eye", "By eye", "Electronic, stored in computer"],
                    ["**Tactile sense**", "Good", "Reduced", "Reduced"],
                    ["**Example**", "UNC-15, WHO", "Yeaple, Hunton", "Florida, Foster-Miller"],
                    ["**Source**", "ECP p322; CCP p623", "ECP p322", "ECP p322; CCP p623"]
                ]
            },
            {
                "title": "Bleeding on Probing vs Subgingival Temperature as Signs",
                "headers": ["Feature", "Bleeding", "Temperature"],
                "rows": [
                    ["**Tool**", "Probe or wooden cleaner", "PerioTemp"],
                    ["**Main value**", "Absence means stability", "Early inflammatory change"],
                    ["**Confounder**", "Smoking, force over 0.25 N", "Smoking, depth, arch position"],
                    ["**Source**", "CCP p621", "CCP p621-p622"]
                ]
            }
        ],
        "must_draw": "Florida Probe tip and sleeve with the five generations of probes.",
        "viva_questions": [
            "Why is conventional diagnosis limited? (Answer: It records inflammation and past damage, not ongoing destruction, cause or susceptibility [CCP p619].)",
            "What force may make a healthy site bleed? (Answer: More than 0.25 N [CCP p621].)",
            "What does absence of bleeding on probing indicate? (Answer: Periodontal stability with high probability, except perhaps in heavy smokers [CCP p621].)",
            "What happens to bleeding after quitting smoking? (Answer: It increased twofold although plaque decreased [CCP p621].)",
            "What does PerioTemp detect? (Answer: Pocket temperature differences of 0.1 C [CCP p621; ECP p330].)",
            "Which sites are naturally warmer? (Answer: Posterior and mandibular sites [CCP p621].)",
            "What is the gold standard for change in periodontal status? (Answer: Longitudinal measurement of clinical attachment level [CCP p622].)",
            "Name the five generations of probes. (Answer: Conventional, pressure sensitive, computerized, three-dimensional and ultrasonic three-dimensional [ECP p322].)",
            "Give two second generation probes. (Answer: Yeaple probe and Hunton probe [ECP p322].)",
            "Who designed the Florida Probe? (Answer: Gibbs and colleagues [ECP p322].)",
            "What is the diameter of the Florida Probe tip? (Answer: 0.4 mm [CCP p623].)",
            "What gives constant force in the Florida Probe? (Answer: Coil springs inside the handpiece [CCP p623].)",
            "What is the drawback of the Florida Probe in deep pockets? (Answer: It underestimates the depth [CCP p623].)",
            "Which automated probe detects the cementoenamel junction? (Answer: Foster-Miller [CCP p624; ECP p331-p332].)",
            "What force is needed to diagnose osseous defects? (Answer: Up to 50 g [CCP p622; ECP p322].)",
            "Describe the WHO probe. (Answer: 0.5 mm ball tip, marks at 3.5, 8.5 and 11.5 mm, color band 3.5 to 5.5 mm [ECP p322].)",
            "What does the Periotest measure? (Answer: Mobility of teeth or implants [ECP p330-p331].)",
            "What precision does NIDCR require? (Answer: 0.1 mm [CCP p623].)",
            "Which probe measures dentinal hypersensitivity? (Answer: Yeaple probe [ECP p322].)",
            "Name the five generations of probes. (Printed case question, ECP Ch 55.) (Answer: Conventional, pressure sensitive, computer aided, sequential position recording, and ultrasound [ECP p571].)"
        ]
    },
    {
        "id": "dx_ch37_radiographic_advances",
        "title": "Advances in Radiographic Assessment: Digital, Subtraction, CADIA, Densitometry, CT & Bone Scan",
        "badge": "10-Mark Essay Model",
        "category": "Diagnosis and Treatment Planning",
        "reading_time": "10 min read",
        "key_points": [
            "More than 30% of crestal bone mass must be lost before a change in height is seen: specific but not sensitive (CCP p625).",
            "Digital radiography cuts the dose by one-third to half (CCP p625).",
            "Subtraction removes unchanged structures and shows only change (CCP p626; ECP p325).",
            "In subtraction, light areas mean bone gain and dark areas bone loss (CCP p625; ECP p325).",
            "Subtraction detects a lesion of 0.49 mm of compact bone; conventional film needs one at least three times larger (CCP p626).",
            "CADIA uses a video camera and gray levels; more sensitive than digital subtraction (CCP p627; ECP p325).",
            "CT shows bone in coronal, axial and sagittal planes (ECP p325).",
            "Bone scan detects metabolic change before structure alters (ECP p325)."
        ],
        "clinical_pearl": "Subtraction works only if both films are taken from almost the same position. That need for near-identical alignment is what keeps it out of everyday practice (CCP p626).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Advances in radiographic diagnosis of periodontal disease. (Predicted)

### Short Essay (5 marks)

1. Digital subtraction radiography. (Predicted)

### Brief Answers (2-3 marks)

1. CADIA. (Predicted)
2. Nuclear medicine bone scan. (Predicted)

### Printed Multiple Choice Questions (ECP p331-p332)

- **MCQ 12:** Three-dimensional view of alveolar bone defects: **spiral computed tomography** (key d).
- **MCQ 14:** CADIA is used to assess **periodontal disease progression** (key d)."""
            },
            {
                "title": "2. Limits of Conventional Radiographs",
                "content": """`[CCP p625]`

- Show interproximal bone, and what no other noninvasive method gives: **root length, root proximity, periapical lesions, remaining bone**. They do not show buccal and lingual bone shape accurately.
- **Over 30%** of crestal bone mass must be lost before height change is recognized. **Very specific, lack sensitivity.** ECP figure: **30% to 60%** of mineral `[ECP p323]`.
- Epidemiology measures cementoenamel junction to crest on **bite-wings**; threshold **1 to 3 mm**, most often **over 2 mm**.

**Sources of variability**

1. **Projection geometry**.
2. **Contrast and density:** film processing, voltage, exposure time.
3. **Masking** by other anatomic structures.

- **Remedy:** standardized **long-cone paralleling**, film holder with an impression template and extension arm attached to the tube `[CCP p625]`."""
            },
            {
                "title": "3. Digital and Subtraction Radiography",
                "content": """**Digital** `[CCP p625]`: images stored, manipulated, corrected for exposure; nearly equal to film; dose reduced by **one-third to half**; helps patient education.

**Subtraction** `[CCP p625-p626; ECP p325]`

1. Take **serial** films with a **paralleling** technique.
2. Convert them to **digital** images and **superimpose** them.
3. View on a screen: **lighter = bone gain, darker = bone loss**. Quantify by gray level.

- The legend of Figure 37-11 says new bone is the **dark** area `[CCP p629]`, against the text; follow the text, which ECP repeats.
- **Evidence:** high correlation with attachment change. **Grondahl:** near-perfect accuracy at **0.49 mm** of compact bone. **Hausmann:** crestal height difference of **0.87 mm**. **Jeffcoat:** strong relation to attachment loss by automated probe.
- **Disadvantage:** needs almost **identical projection alignment**.
- **Diagnostic subtraction radiography (DSR):** positioning device plus software that corrects **angular** discrepancy on an ordinary computer. More accurate than conventional film, **no different** from subtraction `[CCP p626-p627]`. In ECP, DSR means **digital subtraction radiography** `[ECP p325]`."""
            },
            {
                "title": "4. CADIA",
                "content": """**Computer-assisted densitometric image analysis** `[CCP p627; ECP p325]`

- A **video camera** measures light transmitted through a radiograph; signals become **gray levels**, stored and processed by computer. Parallelization errors can be corrected.
- Objective, quantitative; **more sensitive** than digital subtraction, reproducible and accurate.
- **Deas:** progressing lesions in **38%** of sites per patient, more than thought."""
            },
            {
                "title": "5. Densitometry, CT and Bone Scan",
                "content": """`[ECP p325]`

| Technique | Principle | Note |
|---|---|---|
| **Iodine-125 absorptiometry** | Nonradiographic; bone absorbs a low-energy **gamma beam** | High accuracy and precision; limited in **posterior** sites |
| **Photodensitometric analysis** | Light through the film, compared with an **aluminum scale** (mm of aluminum equivalent) | Developed for bone resorption, especially **furcations** |
| **Computed tomography** | Coronal, axial and sagittal planes | Osseous defects seen accurately |
| **Nuclear medicine bone scan** | Intravenous **diphosphonate** radiopharmaceutical; uptake measured by semiconductor probe detector | Detects **metabolic** change, the earliest stage |"""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- Light gain, dark loss `[CCP p625; ECP p325]`.
- **0.49 mm** (Grondahl), **0.87 mm** (Hausmann), **38%** (Deas) `[CCP p626-p627]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Subtraction Radiography",
                "content": """Draw a baseline film minus a follow-up film giving a gray image with one light and one dark area `[CCP p625; ECP p325]`. View the original schematic in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Digital Subtraction vs CADIA",
                "headers": ["Feature", "Digital subtraction", "CADIA"],
                "rows": [
                    ["**Input**", "Two superimposed digital images", "Video camera reading of transmitted light"],
                    ["**Output**", "Light for gain, dark for loss", "Numerical density change"],
                    ["**Sensitivity**", "High", "Higher than digital subtraction"],
                    ["**Alignment**", "Must be almost identical", "Parallelization errors can be corrected"],
                    ["**Source**", "CCP p625-p626", "CCP p627; ECP p325"]
                ]
            },
            {
                "title": "Conventional Film vs Bone Scan",
                "headers": ["Feature", "Conventional film", "Nuclear medicine bone scan"],
                "rows": [
                    ["**Shows**", "Structure", "Metabolism"],
                    ["**Earliest detection**", "After over 30% bone mass loss", "Before structural change"],
                    ["**Source**", "CCP p625", "ECP p325"]
                ]
            }
        ],
        "must_draw": "Baseline minus follow-up film giving a subtraction image.",
        "viva_questions": [
            "How much bone must be lost to be seen on film? (Answer: More than 30% of crestal bone mass; 30% to 60% of mineral in the other book [CCP p625; ECP p323].)",
            "Are conventional radiographs sensitive or specific? (Answer: Very specific but not sensitive [CCP p625; ECP p323].)",
            "What dose reduction does digital radiography give? (Answer: One-third to half [CCP p625].)",
            "What does subtraction radiography remove? (Answer: Unchanged anatomic structures [CCP p626; ECP p325].)",
            "What does a light area mean in subtraction? (Answer: Bone gain [CCP p625; ECP p325].)",
            "What lesion depth did Grondahl detect? (Answer: 0.49 mm of compact bone [CCP p626].)",
            "What is the main drawback of subtraction? (Answer: The need for almost identical projection alignment [CCP p626].)",
            "Expand CADIA. (Answer: Computer-assisted densitometric image analysis [CCP p627; ECP p325].)",
            "What does CADIA measure? (Answer: Light transmitted through a radiograph, converted to gray levels [CCP p627].)",
            "What is CADIA used for? (Answer: Periodontal disease progression [ECP p331-p332].)",
            "What is iodine-125 absorptiometry? (Answer: Measurement of bone mass by absorption of a low-energy gamma beam [ECP p325].)",
            "Which site is difficult for iodine-125 absorptiometry? (Answer: Posterior teeth [ECP p325].)",
            "Which scale is used in photodensitometry? (Answer: An aluminum scale [ECP p325].)",
            "Which agent is used in the bone scan? (Answer: A diphosphonate radiopharmaceutical [ECP p325].)",
            "Which method gives a three-dimensional view? (Answer: Computed tomography [ECP p325, p331-p332].)"
        ]
    },
    {
        "id": "dx_ch37_microbiologic_analysis",
        "title": "Microbiologic Analysis: Sampling, Culture, Microscopy, Immunodiagnostic & Enzymatic (BANA) Methods",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis and Treatment Planning",
        "reading_time": "14 min read",
        "key_points": [
            "Strong evidence of etiology: A. actinomycetemcomitans, P. gingivalis, T. forsythia (1996 workshop) (CCP p627).",
            "Presence or absence of a pathogen cannot separate aggressive from chronic periodontitis (CCP p629).",
            "Pool four samples, one from the deepest pocket of each quadrant (CCP p629).",
            "Culture is the reference method and the only in vitro one that tests antibiotic susceptibility (CCP p629).",
            "Culture grows only live bacteria; detection limit about 1,000 to 10,000 cells (CCP p629).",
            "Dark-field microscopy cannot identify nonmotile pathogens or species of Treponema (CCP p630).",
            "Immunoassays need no live bacteria; latex agglutination takes 2 to 5 minutes (CCP p631; ECP p328).",
            "BANA detects a trypsinlike enzyme; fast garnet turns the product orange red (CCP p631; ECP p329)."
        ],
        "clinical_pearl": "A negative BANA test does not clear the site. It detects only a few organisms, and it can be positive at healthy sites (CCP p632).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Microbiologic aids in the diagnosis of periodontal disease. (Predicted)

### Short Essay (5 marks)

1. BANA test. (Predicted)
2. Immunologic methods of identifying periodontal pathogens. (Predicted)

### Brief Answers (2-3 marks)

1. Latex agglutination. (Predicted)
2. Advantages of culture. (Predicted)"""
            },
            {
                "title": "2. Pathogens and Purpose of Testing",
                "content": """- Over **300** species isolated from pockets, up to **40** from one site; few are associated with disease `[CCP p627]`.
- **Strong evidence** (Socransky's criteria, world workshop **1996**): **A. actinomycetemcomitans, P. gingivalis, T. forsythia** (formerly Bacteroides forsythus). **Moderately strong:** C. rectus, E. nodatum, F. nucleatum, P. micros, P. intermedia, P. nigrescens, S. intermedius, spirochetes such as T. denticola `[CCP p627]`.
- **Possible uses:** support diagnosis, indicate initiation and progression, find sites at higher risk, monitor therapy `[CCP p628]`. ECP: tests rest on **bacterial specificity**; the **predictive treatment model** combines clinical and microbiologic findings to recommend therapy `[ECP p325]`.

**How useful are they?** `[CCP p628-p629]`

- **Mombelli** review: presence or absence **cannot** separate aggressive from chronic periodontitis.
- **Treatment planning:** one controlled study: microbial data led to **more systemic antibiotics, less surgery**; long-term outcome not reported.
- **Monitoring:** **absence** predicts health better than presence predicts disease. In some studies levels above a **critical** value raised the risk of recurrence."""
            },
            {
                "title": "3. Sampling",
                "content": """`[CCP p629-p630]`

1. Dry the tooth and remove **supragingival plaque**.
2. Place **three sterile endodontic paper points** to the base of the pocket.
3. Put them in **anaerobic** transport medium and send at once.

- **Mombelli:** pool **four** samples, each from the **deepest pocket of a quadrant**.
- Other methods: nickel-plated curettes, scalers, irrigation, surgical excision. Specimens: blood, mucosa, pockets `[ECP p326]`."""
            },
            {
                "title": "4. Culture",
                "content": """**Advantages** `[CCP p629]`: reference method (**gold standard**); relative and absolute **counts**; only in vitro method for **antibiotic susceptibility**.

**Shortcomings** `[CCP p629-p630]`: grows only **live** bacteria, so strict sampling and transport; Treponema and T. forsythia are **fastidious**; low sensitivity, limit **1,000 to 10,000** bacteria; equipment, expertise, time, cost.

**Media** `[ECP p327]`

| Medium | Use |
|---|---|
| **Supportive** | Nonfastidious organisms only |
| **Enriched** | Wide variety |
| **Nonselective** | Most oral microorganisms, no inhibitors |
| **Selective** | Dyes, antibiotics inhibit all but the one sought |

**Anaerobic techniques** `[ECP p327]`: **jar** (80%-90% nitrogen, 5%-10% hydrogen, 5%-10% carbon dioxide); **PRAS** roll tubes (medium boiled, flushed with oxygen-free gas); **anaerobic chamber**; **enzyme reduction**. **Speciation:** **gas-liquid chromatography** (metabolic products as markers), DNA homology `[ECP p326-p327]`."""
            },
            {
                "title": "5. Direct Microscopy",
                "content": """| Type | Principle `[ECP p326]` |
|---|---|
| **Light** | Stained or unstained; Gram-positive **violet**, Gram-negative **pink** |
| **Phase contrast** | Bacterium **dark** on a light background |
| **Dark field** | Bacterium **light** on a dark background; fresh, unstained |

- **Advantages:** quick, easy, inexpensive screening of morphotypes. **Disadvantages:** cannot identify species; examine at once `[ECP p326]`.
- Main pathogens (A. actinomycetemcomitans, P. gingivalis, T. forsythia, E. corrodens, Eubacterium) are **nonmotile**, and Treponema species look alike: an **unlikely** diagnostic test `[CCP p630]`."""
            },
            {
                "title": "6. Immunodiagnostic Methods",
                "content": """Antibodies recognize specific **bacterial antigens** `[CCP p631]`.

| Method | How it works | Remember |
|---|---|---|
| **Direct immunofluorescence** | Fluorescein-labeled antibody binds the antigen on a smear | Organism glows; absent, field dark `[ECP p327]` |
| **Indirect immunofluorescence** | Second labeled antibody binds the first | Two steps; also quantifies `[CCP p631; ECP p328]` |
| **Flow cytometry** | Labeled cells pass singly by **laminar flow** through a **laser** | Rapid; sophisticated, costly `[CCP p631; ECP p328-p329]` |
| **ELISA** | Enzyme **color** reaction instead of radioisotope; alkaline phosphatase or horseradish peroxidase with a chromogen | Mainly **serum antibodies** `[CCP p631; ECP p328]` |
| **Membrane assay (Evalusite)** | Membrane-bound antibody, colorimetric | Chairside; A. actinomycetemcomitans, P. gingivalis, P. intermedia; limit **100,000** for the first, **1,000,000** for P. gingivalis `[CCP p631]` |
| **Latex agglutination** | Antibody-coated beads **clump** | **2 to 5 minutes**; research only `[CCP p631; ECP p328]` |

- **Immunofluorescence accuracy** `[CCP p631]`: comparable to culture (Zambon); sensitivity **82%-100%** for A. actinomycetemcomitans, **91%-100%** for P. gingivalis; specificity **88%-92%** and **87%-89%**.
- **Overall** `[CCP p631]`: higher sensitivity and specificity than culture for target organisms; no viable cells needed. Limits: number of antibodies, no antibiotic susceptibility, need of monoclonal antibodies, few controlled studies; detection limit like culture."""
            },
            {
                "title": "7. Enzymatic Methods: BANA",
                "content": """- **T. forsythia, P. gingivalis, T. denticola, Capnocytophaga** share a **trypsinlike enzyme** `[CCP p631; ECP p329]`.
- It hydrolyzes colorless **BANA** (N-benzoyl-DL-arginine-2-naphthylamide), releasing **beta-naphthylamide**, which turns **orange red** with **fast garnet**. Kit: **Perioscan** `[CCP p631; ECP p329]`.
- **Loesche:** positive in **10%** of shallow and **80% to 90%** of deep pockets (7 mm). **Beck** used it as a risk indicator `[CCP p631]`.
- A positive test suggests **T. denticola, P. gingivalis or both**. May be positive at healthy sites; a negative result does not rule out other pathogens `[CCP p632]`.

**Filter separation enzyme immunoassay (FSEIA)** `[ECP p329]`: A. actinomycetemcomitans, P. intermedia, P. gingivalis; paper-point plaque mixed with reagent; colored reaction in **10 to 15 minutes**."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- **300** species, **40** per site, **3** strong pathogens `[CCP p627]`.
- Only **culture** tests drugs `[CCP p629]`.
- ECP lists Perioscan for A. actinomycetemcomitans, B. forsythus and P. gingivalis, and the BANA kit for B. forsythus, P. gingivalis and T. denticola `[ECP p326]`; its Table 32.2 gives P. gingivalis, T. denticola, T. forsythia and Capnocytophaga for PerioScan `[ECP p330]`."""
            },
            {
                "title": "9. Must-Draw Diagram: BANA and Immunofluorescence",
                "content": """Draw the BANA reaction ending in orange red, and direct against indirect immunofluorescence `[CCP p631-p632; ECP p327-p329]`. View the original schematic in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Culture vs Immunoassay vs BANA",
                "headers": ["Feature", "Culture", "Immunoassay", "BANA"],
                "rows": [
                    ["**Needs live bacteria**", "Yes", "No", "Not stated"],
                    ["**Antibiotic sensitivity**", "Yes, only method", "No", "No"],
                    ["**Speed**", "Slow", "Minutes for latex", "Chairside kit"],
                    ["**Detects**", "Any cultivable species", "Species with an available antibody", "Trypsinlike enzyme group"],
                    ["**Source**", "CCP p629-p630", "CCP p631", "CCP p631-p632"]
                ]
            },
            {
                "title": "Direct vs Indirect Immunofluorescence",
                "headers": ["Feature", "Direct", "Indirect"],
                "rows": [
                    ["**Steps**", "One", "Two"],
                    ["**Label on**", "Antibody to the bacterium", "Second antibody against the first"],
                    ["**Source**", "ECP p327; CCP p631", "ECP p328; CCP p631"]
                ]
            },
            {
                "title": "Phase-Contrast vs Dark-Field Microscopy",
                "headers": ["Feature", "Phase contrast", "Dark field"],
                "rows": [
                    ["**Bacterium**", "Dark", "Light"],
                    ["**Background**", "Light", "Dark"],
                    ["**Source**", "ECP p326", "ECP p326"]
                ]
            }
        ],
        "must_draw": "BANA color reaction with direct and indirect immunofluorescence.",
        "viva_questions": [
            "Name the three pathogens with strong evidence. (Answer: A. actinomycetemcomitans, P. gingivalis and T. forsythia [CCP p627].)",
            "Can bacteria separate aggressive from chronic periodontitis? (Answer: No, mere presence or absence cannot [CCP p629].)",
            "How should subgingival samples be pooled? (Answer: Four samples, one from the deepest pocket of each quadrant [CCP p629].)",
            "How is plaque sampled with paper points? (Answer: Supragingival plaque removed, three sterile points to the pocket base, then anaerobic transport [CCP p630].)",
            "What is the gold standard of microbial diagnosis? (Answer: Bacterial culture [CCP p629; ECP p326].)",
            "What can only culture assess in vitro? (Answer: Antibiotic susceptibility [CCP p629].)",
            "What is the detection limit of culture? (Answer: About 1,000 to 10,000 bacteria [CCP p629].)",
            "Why is dark-field microscopy a poor test? (Answer: Main pathogens are nonmotile and Treponema species cannot be separated [CCP p630].)",
            "What gas mixture is used in the anaerobic jar? (Answer: 80-90% nitrogen, 5-10% hydrogen and 5-10% carbon dioxide [ECP p327].)",
            "What color is a Gram-negative organism? (Answer: Pink [ECP p326].)",
            "How long does latex agglutination take? (Answer: 2 to 5 minutes [CCP p631; ECP p328].)",
            "What is the label in ELISA? (Answer: An enzyme giving a color reaction [CCP p631].)",
            "Which organisms does Evalusite detect? (Answer: A. actinomycetemcomitans, P. gingivalis and P. intermedia [CCP p631; ECP p326, p330].)",
            "Expand BANA. (Answer: N-benzoyl-DL-arginine-2-naphthylamide [CCP p631; ECP p329].)",
            "What color shows a positive BANA test? (Answer: Orange red after fast garnet [CCP p631; ECP p329].)",
            "How often are deep pockets BANA positive? (Answer: 80% to 90% [CCP p631].)",
            "What is the drawback of a negative BANA test? (Answer: Other important pathogens may be present [CCP p632].)",
            "How does flow cytometry separate cells? (Answer: By laminar flow through a narrow tube past a laser beam [CCP p631; ECP p328-p329].)"
        ]
    },
    {
        "id": "dx_ch37_molecular_techniques",
        "title": "Molecular Diagnosis: Nucleic Acid Probes, Checkerboard DNA-DNA Hybridization & Polymerase Chain Reaction",
        "badge": "10-Mark Essay Model",
        "category": "Diagnosis and Treatment Planning",
        "reading_time": "10 min read",
        "key_points": [
            "A probe is a known, labeled nucleic acid that hybridizes with its complementary sequence (CCP p632).",
            "Whole genomic probes may cross-react; most current probes are oligonucleotides of 20 to 30 nucleotides (CCP p632).",
            "16S rRNA gene probes avoid cross-reaction by using variable regions (CCP p633).",
            "Checkerboard hybridization tests up to 40 species at once, detecting 10,000 cells of each (CCP p633).",
            "PCR was developed in 1985 (CCP p634) and introduced by Kary Mullis (ECP p329).",
            "Each PCR cycle: denaturation, primer hybridization, primer extension (CCP p634).",
            "Taq polymerase, thermostable, from Thermus aquaticus, 1988 (CCP p634).",
            "Standard PCR is qualitative; real-time PCR quantifies but is expensive (CCP p635)."
        ],
        "clinical_pearl": "PCR can find 25 to 100 cells, so it will be positive where culture is negative. That is a strength in research and a trap in the clinic, since it says \"present\", not \"how many\" (CCP p635).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Short Essay (5 marks)

1. Write a short note on DNA probe. (ECP p331, repeated once)
2. Polymerase chain reaction. (Predicted)

### Brief Answers (2-3 marks)

1. Checkerboard hybridization. (Predicted)
2. Taq polymerase. (Predicted)

### Printed Multiple Choice Questions (ECP p331-p332)

- **MCQ 3:** DNA probes **identify a particular microorganism** (key b).
- **MCQ 15:** Recently advanced diagnosis of periodontal organisms: **nucleic acid probes** (key b)."""
            },
            {
                "title": "2. Principle",
                "content": """- Molecular tests analyze **DNA, RNA** or the structure and function of protein. They need extraction of bacterial DNA from plaque and specific fragments that recognize complementary target sequences `[CCP p632]`.
- **Hybridization** `[CCP p632]`
> "Hybridization refers to the pairing of complementary DNA strands to produce a double-stranded nucleic acid." """
            },
            {
                "title": "3. Nucleic Acid Probes",
                "content": """**Definition** `[CCP p632]`
> "A probe is a known nucleic acid molecule (DNA or RNA) from a specific microorganism artificially synthesized and labeled for its detection when placed with a plaque sample."

**Procedure** `[ECP p327]`

1. Denature the plaque to obtain **single-strand** bacterial DNA.
2. Fix it on a membrane such as **nitrocellulose**.
3. Incubate with the **labeled probe**, allow hybridization, wash.
4. Read the **label**.

| Probe | Features `[CCP p632-p633]` |
|---|---|
| **Whole genomic** | A. actinomycetemcomitans, P. gingivalis, P. intermedia, T. denticola (DMDx, Omnigene). Cross-reacts with homologous sequences |
| **Oligonucleotide** | 20 to 30 nucleotides; most used now |
| **16S rRNA gene** | Uses variable regions special to a species or genus |

- **Van Steenberghe** (pure isolates): sensitivity **96%**, specificity **86%** for A. actinomycetemcomitans; **60%** and **82%** for P. gingivalis; both fell in clinical samples `[CCP p632-p633]`.
- **Savitt:** **100%** for A. actinomycetemcomitans and P. intermedia, **91%** for P. gingivalis, at 1,000 cells. A. actinomycetemcomitans found in **70%** of localized aggressive samples by probe, **10%** by culture `[CCP p633]`.
- Against immunofluorescence for P. gingivalis and T. forsythia, **immunofluorescence** detected more `[CCP p633]`."""
            },
            {
                "title": "4. Checkerboard DNA-DNA Hybridization",
                "content": """`[CCP p633]`

- **Socransky:** **40** oral species in a single test, many samples at once. Whole genomic **digoxigenin-labeled** probes; limit **10,000 cells** of each species.
- **For:** epidemiologic and ecologic research; viable bacteria not needed. **Against:** sophisticated laboratory; not for routine diagnosis.
- **Papapanou:** more positives than culture for P. gingivalis, P. intermedia, P. nigrescens, F. nucleatum and T. forsythia, with reasonable agreement."""
            },
            {
                "title": "5. Polymerase Chain Reaction",
                "content": """**History:** developed in **1985** `[CCP p634]`; **Kary Mullis**, October 1985 `[ECP p329]`. A **target** sequence is amplified several million fold in a few hours `[ECP p329]`.

**Steps** `[CCP p634]`

1. **Isolate** the DNA.
2. **Denaturation:** heat splits the double strand into single-stranded templates.
3. **Primer hybridization (annealing):** two short primers bind opposite strands and flank the region.
4. **Primer extension** by **DNA polymerase**.
5. Repeat the **cycle**: exponential increase. Temperature is critical.
6. Detect by **electrophoresis** in agarose gel with ethidium bromide (printed "ethidium-bromure").

- **Taq polymerase** (1988), from **Thermus aquaticus**, is thermostable and allowed automation in **thermocyclers**.

| Type | Gives | Limitation `[CCP p634-p635]` |
|---|---|---|
| **Standard** | Presence or absence; limit **25 to 100 cells**, against 10,000 to 100,000 for culture | **Qualitative** only |
| **Endpoint quantitative** | Product at the saturated phase | Weak correlation with initial DNA |
| **Real-time** | Fluorescence related to cell number; specific, reproducible | **Expensive** |

- **Ashimoto:** eight pathogens; matched culture in **28%** (T. forsythia) to **71%** (A. actinomycetemcomitans). **Eick and Pfister:** multiplex PCR found P. gingivalis and T. forsythia more often than culture `[CCP p635]`. The culture limit here differs from the 1,000 to 10,000 given earlier `[CCP p629, p635]`.
- **Uses named by ECP:** mutations of genetic disease (insertions, deletions, point mutations); tiny amounts of **HIV** `[ECP p329]`."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- **40** species, **10,000** cells `[CCP p633]`.
- PCR **25 to 100** cells `[CCP p635]`.
- ECP says PCR gives "a copy of the entire genome" and also "a specific fraction of a genome" `[ECP p329]`; the second matches CCP."""
            },
            {
                "title": "7. Must-Draw Diagram: PCR Cycle",
                "content": """Draw one cycle: double strand, separated strands, primers bound, two double strands, with the doubling series beside it `[CCP p634]`. View the original schematic in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "DNA Probe vs PCR",
                "headers": ["Feature", "DNA probe", "PCR"],
                "rows": [
                    ["**Action**", "Binds the target sequence", "Copies the target sequence"],
                    ["**Detection limit**", "1,000 to 10,000 cells in the studies quoted", "25 to 100 cells"],
                    ["**Quantity**", "Counts in checkerboard", "Only with real-time PCR"],
                    ["**Source**", "CCP p632-p633", "CCP p634-p635"]
                ]
            },
            {
                "title": "Standard vs Real-Time PCR",
                "headers": ["Feature", "Standard", "Real-time"],
                "rows": [
                    ["**Result**", "Qualitative", "Quantitative"],
                    ["**Reading**", "Gel electrophoresis", "Fluorescent signal"],
                    ["**Cost**", "Lower", "Very expensive equipment"],
                    ["**Source**", "CCP p634-p635", "CCP p635"]
                ]
            }
        ],
        "must_draw": "One PCR cycle with primers and doubling of the target.",
        "viva_questions": [
            "Define a nucleic acid probe. (Answer: A known, labeled DNA or RNA molecule from a specific microorganism used to detect it in plaque [CCP p632].)",
            "What is hybridization? (Answer: Pairing of complementary DNA strands into a double strand [CCP p632].)",
            "Why do whole genomic probes cross-react? (Answer: Different species share homologous sequences [CCP p632].)",
            "How long are oligonucleotide probes? (Answer: 20 to 30 nucleotides [CCP p632].)",
            "Which membrane is used for DNA probes? (Answer: Nitrocellulose [ECP p327].)",
            "Which gene gives species-specific probes? (Answer: The 16S rRNA gene [CCP p633].)",
            "How many species does the checkerboard test? (Answer: 40 [CCP p633].)",
            "Who developed checkerboard hybridization? (Answer: Socransky and colleagues [CCP p633].)",
            "Who introduced PCR? (Answer: Kary Mullis in 1985 [ECP p329; CCP p634].)",
            "Name the three steps of a PCR cycle. (Answer: Denaturation, primer hybridization and primer extension [CCP p634].)",
            "What is Taq polymerase? (Answer: A thermostable DNA polymerase from Thermus aquaticus [CCP p634].)",
            "What is the detection limit of PCR? (Answer: 25 to 100 cells [CCP p635].)",
            "What is the main limit of standard PCR? (Answer: It gives only qualitative information [CCP p635].)",
            "Which PCR quantifies bacteria? (Answer: Real-time PCR [CCP p635].)",
            "How is the PCR product seen? (Answer: By electrophoresis in agarose gel with ethidium bromide [CCP p634].)"
        ]
    },
    {
        "id": "dx_ch37_host_response_markers",
        "title": "Characterizing the Host Response: Gingival Crevicular Fluid, Mediators, Host Enzymes, Tissue Breakdown Products & Chairside Kits",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis and Treatment Planning",
        "reading_time": "13 min read",
        "key_points": [
            "More than 40 GCF components fall into three groups: host enzymes, tissue breakdown products, inflammatory mediators (CCP p636).",
            "Paper strips are the commonest collection method; the Periotron reads change in capacitance (CCP p636).",
            "Cytokines IL-1, IL-6, IL-8 and TNF-alpha correlate with severity, not with progression (CCP p636-p637).",
            "PGE2 rises in active phases of untreated periodontitis (CCP p637); fivefold in active sites (ECP p329).",
            "AST: Periogard kit, color with fast red after 10 minutes; cannot tell inflammation from attachment loss (CCP p637).",
            "Elastase and neutral proteases: Periocheck (CCP p637; ECP p326, p330).",
            "MMP-8 falls after successful treatment and a chairside stick can separate gingivitis from periodontitis (CCP p638).",
            "No proven test yet predicts disease progression simply, safely and cost-effectively (CCP p638)."
        ],
        "clinical_pearl": "Most GCF markers tell you a site is inflamed, which the probe already told you. The unanswered question is whether that site will lose attachment, and no test yet has a gold standard to prove it (CCP p637-p638).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Gingival crevicular fluid as a diagnostic aid. (Predicted)

### Short Essay (5 marks)

1. Chairside diagnostic kits. (Predicted)
2. Matrix metalloproteinases as diagnostic markers. (Predicted)

### Brief Answers (2-3 marks)

1. Periotron. (Predicted)
2. Aspartate aminotransferase test. (Predicted)"""
            },
            {
                "title": "2. Purpose and Sources of Samples",
                "content": """- Host tests might show the **destructive process**, current activity, rate, pattern, future breakdown and likely response, so that treatment can be **customized** `[CCP p635]`.
- **Mediators** are specific (antibody to a pathogen) or less specific (inflammatory mediators, host enzymes, breakdown products) `[CCP p635]`.
- **Sources** `[CCP p635]`: saliva, **gingival crevicular fluid (GCF)**, crevicular cells, serum, blood cells, urine. **Urine** matters only in **hypophosphatasia** of young children: **phosphoethanolamine** is diagnostic.

**GCF** `[CCP p635-p636]`

- Flow rises with clinical and histologic gingivitis. Over **40** components: **host-derived enzymes, tissue breakdown products, inflammatory mediators**.
- **Collection:** paper strips (commonest), microcapillary tubes, micropipettes, microsyringes, plastic strips.
- **Periotron:** remove saliva, place the strip in the sulcus for a standard time, put it between the jaws; the change in **capacitance** becomes a digital reading. Periotron **6000** is easiest and quickest. ECP: models 600, 6000, 8000; the **8000** has a wider range and also serves as a **sialometer** `[ECP p330]`.

**Saliva** `[CCP p636]`: whole or from single glands, with or without stimulation; proposed markers include proteins, enzymes, host cells, **cortisol**, bacteria, volatile compounds, ions. No saliva-based test was available for practice."""
            },
            {
                "title": "3. Inflammatory Mediators",
                "content": """- **Cytokines:** TNF-alpha, IL-1 alpha, IL-1 beta, IL-6, IL-8. They stimulate metalloproteinases and bone resorption; correlate with **status and severity, not progression** `[CCP p636-p637]`.
- **PGE2:** cyclooxygenase product of arachidonic acid; resorbs bone; raised in **active** phases `[CCP p637]`. ECP: separates gingivitis from periodontitis, higher in aggressive than chronic, **fivefold** in active sites; measured by **radioisotope assay** `[ECP p329]`.
- Complement fragments (**C3, C4**) in GCF are also studied `[ECP p329]`."""
            },
            {
                "title": "4. Host-Derived Enzymes",
                "content": """Collagen is broken down by an **intracellular** route (phagocytosis; normal turnover) or **extracellular** (metalloproteinases) `[CCP p637]`.

| Enzyme | Origin | Diagnostic value `[CCP p637-p638]` |
|---|---|---|
| **Aspartate aminotransferase (AST)** | Dead cells; also raised after myocardial infarction and in hepatitis | High with severe inflammation or recent loss; **cannot** separate the two |
| **Alkaline phosphatase** | Osteoblasts, fibroblasts, neutrophils | Higher at diseased sites; one longitudinal study, not reproduced |
| **Beta-glucuronidase** | Lysosomal, **primary (azurophilic) granules** of neutrophils | May **predict** patients at risk of losing attachment |
| **Elastase** | Serine protease, primary granules | Higher in periodontitis; short-term predictive value |
| **Cathepsins** | Acidic lysosomal enzymes | Correlate with severity, fall after therapy; no longitudinal study |
| **Matrix metalloproteinases** | Zinc- and calcium-dependent; fibroblasts, macrophages | High levels with **low TIMP** in periodontitis |

**AST kit (Periogard)** `[CCP p637]`: strip in **tromethamine hydrochloride buffer**; add **L-aspartic and alpha-ketoglutaric acids**; **10 minutes**; oxaloacetate and glutamate form; **fast red** gives color in proportion to AST. Kamma: positive scores correlated with pathogens in aggressive periodontitis.

**Metalloproteinases** `[CCP p638]`: MMP-2 (gelatinase A), MMP-9 (gelatinase B), **MMP-8 (collagenase-2)**, MMP-13 (collagenase-3), MMP-3 (stromelysin-1). **MMP-8** is active in periodontitis GCF, linked to progressive loss, and falls after scaling and root planing; a **chairside stick** separates gingivitis from periodontitis.

- ECP: **collagenase** correlates with activity; studied by **SDS-polyacrylamide gel electrophoresis** `[ECP p329]`."""
            },
            {
                "title": "5. Tissue Breakdown Products",
                "content": """`[CCP p638]`

- **Hydroxyproline** (collagen breakdown) and **glycosaminoglycans** (matrix degradation) rise in periodontitis.
- **Osteocalcin** and **type I collagen peptides** correlated with bone loss in **beagle dogs**, with high positive predictive values; human longitudinal studies needed.
- Matrix parts: collagen; proteoglycans (versican, decorin, biglycan, syndecan); noncollagen proteins (elastin, fibronectin, laminin, osteocalcin, osteopontin, bone sialoprotein, osteonectin, tenascin)."""
            },
            {
                "title": "6. Kits and Devices (ECP Tables 32.1 and 32.2)",
                "content": """**For bacteria and products** `[ECP p326]`

| Assay | Kit | Detects |
|---|---|---|
| **Culture, biochemical (gold standard)** | Laboral; Prognostic | Seven species after culture; proteinase, elastase |
| **ELISA** | Evalusite | A. actinomycetemcomitans, P. intermedia, P. gingivalis |
| **Bacterial enzymes** | Perioscan; BANA periodontal test | Enzyme activity of pathogens |
| **Bacterial toxins** | TOPAS | Toxins of anaerobic metabolism, GCF protein |
| **Host enzymes** | Periocheck | Metalloproteinases, neutral proteases |
| **Nucleic acid** | Affirm DP, BTD, OMTL, Omnigene | DNA of listed pathogens |

**Chairside kits** `[ECP p330]`

| Kit | Sample | Detects |
|---|---|---|
| **OmniGene** | Plaque | DNA of seven pathogens |
| **Perio 2000** (diamond probe) | Pocket | Sulfide level: P. gingivalis, P. intermedia, T. forsythia |
| **Prognos-Stik** | GCF | Elevated MMPs such as elastases |
| **PerioCheck** | GCF | Neutral protease |
| **PerioGard, Pocket Watch** | GCF | **AST** |
| **PST** (susceptibility test) | Cheek cells | **IL-1 alpha and beta** gene polymorphism |

**Other devices** `[ECP p330]`

| Purpose | Device and technology |
|---|---|
| **Calculus detection only** | Perioscopy (fiberoptic endoscopy), DetecTar (spectro-optical), DIAGNOdent (autofluorescence) |
| **Calculus detection and removal** | PerioScan (ultrasound), Key Laser 3 (laser) |
| **Halitosis** | Halimeter (Rosenberg, 1991), Perio 2000; DIAGNOdent is also printed in this group |
| **HIV** | OraSure: collects **oral mucosal transudate**, not saliva, for 2 to 5 minutes; HIV-1 antibodies; results for HIV-1 and HIV-2 in 20 minutes |

- "PerioScan" names both a BANA card `[ECP p326, p330]` and an ultrasonic calculus device `[ECP p330]`."""
            },
            {
                "title": "7. Conclusion of the Evidence",
                "content": """**Quote** `[CCP p638]`
> "After all these years of intensive research, we still lack a proven diagnostic test that has demonstrated high predictive value for disease progression, has a proven impact on disease incidence and prevalence, and is simple, safe, and cost-effective."

- A proven **gold standard** of progression is itself missing `[CCP p638]`."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- AST: heart, liver, gum `[CCP p637]`.
- MMP-**8** is the front runner `[CCP p638]`.
- PST samples **cheek cells**, not GCF `[ECP p330]`."""
            },
            {
                "title": "9. Must-Draw Diagram: GCF Sampling and Its Markers",
                "content": """Draw a paper strip in the sulcus, the Periotron, and three groups of markers with an example kit for each `[CCP p636-p638; ECP p330]`. View the original schematic in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Periogard vs Periocheck vs PST",
                "headers": ["Feature", "Periogard", "Periocheck", "PST"],
                "rows": [
                    ["**Sample**", "GCF", "GCF", "Cheek cells"],
                    ["**Detects**", "AST", "Neutral proteases", "IL-1 gene polymorphism"],
                    ["**Tells about**", "Cell death", "Matrix breakdown", "Susceptibility"],
                    ["**Source**", "CCP p637; ECP p330", "CCP p637; ECP p330", "ECP p330"]
                ]
            },
            {
                "title": "Intracellular vs Extracellular Collagen Breakdown",
                "headers": ["Feature", "Intracellular", "Extracellular"],
                "rows": [
                    ["**Occurs in**", "Normal turnover, high in gingiva and ligament", "Associated with metalloproteinase activity"],
                    ["**Enzymes**", "Lysosomal: elastase, cathepsins, beta-glucuronidase", "Matrix metalloproteinases"],
                    ["**Source**", "CCP p637", "CCP p637"]
                ]
            }
        ],
        "must_draw": "GCF strip and Periotron with three groups of markers and their kits.",
        "viva_questions": [
            "Name the three groups of GCF components. (Answer: Host-derived enzymes, tissue breakdown products and inflammatory mediators [CCP p636].)",
            "What does the Periotron measure? (Answer: Change in capacitance of the wet strip, converted to GCF volume [CCP p636].)",
            "What extra use has Periotron 8000? (Answer: Sialometer [ECP p330].)",
            "When is urine useful? (Answer: In hypophosphatasia, for phosphoethanolamine [CCP p635].)",
            "Do GCF cytokines predict progression? (Answer: No, they correlate with status and severity only [CCP p637].)",
            "How does PGE2 behave in active sites? (Answer: It rises, fivefold according to ECP [CCP p637; ECP p329].)",
            "Which kit detects AST? (Answer: Periogard [CCP p637; ECP p330].)",
            "What dye is used in the AST kit? (Answer: Fast red [CCP p637].)",
            "What is the weakness of the AST test? (Answer: It cannot separate inflamed sites from sites losing attachment [CCP p637].)",
            "Where are elastase and beta-glucuronidase stored? (Answer: In primary granules of neutrophils [CCP p637].)",
            "What does Periocheck detect? (Answer: Neutral proteases in GCF [CCP p637; ECP p330].)",
            "What is MMP-8? (Answer: Collagenase-2 [CCP p638].)",
            "Why is MMP-8 promising? (Answer: It is active in periodontitis and falls after treatment [CCP p638].)",
            "What are TIMPs? (Answer: Tissue inhibitors of matrix metalloproteinases, low in periodontitis [CCP p637].)",
            "Which breakdown product comes from collagen? (Answer: Hydroxyproline [CCP p638].)",
            "What does PST test? (Answer: Polymorphism of the IL-1 alpha and beta genes in cheek cells [ECP p330].)",
            "What does OraSure collect? (Answer: Oral mucosal transudate with HIV-1 antibodies [ECP p330].)",
            "Is there a proven test for disease progression? (Answer: No [CCP p638].)"
        ]
    }
]
