# -*- coding: utf-8 -*-
"""
Periodontology: Part 4, Etiology of Periodontal Diseases
Chapter 9 Microbiology of Periodontal Diseases (CCP Reference, PDF pages 174-203; references p203-p209)
merged with Chapter 6 Periodontal Microbiology (Dental Plaque) (ECP Reference, PDF pages 91-107)

Essay topics:

1. Dental Plaque: Definition, Niches, Types, Composition, Structure and Biofilm
2. Plaque Formation: Pellicle, Adhesion, Coaggregation, Complexes and Growth Dynamics
3. Biofilm Behavior: Physiology, Antibiotic Resistance, Quorum Sensing, Translocation and Full-Mouth Disinfection
4. Microbial Specificity: Plaque Hypotheses, Koch and Socransky Criteria
5. Microbiota of Health, Gingivitis, Periodontitis and Periimplantitis
6. Key Periodontal Pathogens, Virulence Factors and Vaccines
"""

_NO_PAPERS = """No past question papers were available for this topic. Questions printed in **ECP Reference** carry their page (its asterisks count how often a question was repeated in examinations); the remainder are predicted."""

CHAPTERS = [
    {
        "id": "etio_ch09_plaque_structure_biofilm",
        "title": "Dental Plaque: Definition, Oral Niches, Types, Composition, Microscopic Structure & Plaque as a Biofilm",
        "badge": "15-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "19 min read",
        "key_points": [
            "Dental plaque is a structured, resilient, yellow-grayish substance that adheres tenaciously to intraoral hard surfaces (CCP Reference, p177).",
            "The matrix makes it impossible to remove plaque by rinsing or sprays; materia alba is displaced by a water spray (CCP p177; ECP Reference, p92).",
            "One gram of plaque (wet weight) holds about 10^11 bacteria; more than 500 species are found in plaque and one person may carry 150 or more (CCP p177).",
            "Plaque is supragingival (coronal, marginal) or subgingival (attached, unattached), with peri-implant plaque listed separately (CCP p177; ECP p92).",
            "Marginal plaque starts gingivitis, tooth-associated plaque makes calculus and root caries, and tissue-associated plaque destroys tissue in periodontitis (CCP p178).",
            "Plaque is a biofilm: microcolonies in a matrix crossed by fluid channels that act as a primitive circulatory system (CCP p179-p180; ECP p92).",
            "Dextran is the predominant bacterial polysaccharide of the matrix; calcium and phosphorus are the main inorganic components (CCP p180; ECP p94).",
            "Teeth are the primary habitat of periopathogens and act as a port of entry for them (CCP p175)."
        ],
        "clinical_pearl": "If a water spray removes the deposit it is materia alba, not plaque. Plaque needs a brush, floss or an instrument, which is why mouthwash alone never replaces mechanical plaque control (CCP p177).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. What is microbial plaque? Describe its composition. Give chemical methods of plaque inhibition. `[ECP p105, Long Essay 1, asked once]` (Chemical control is in the Nonsurgical Therapy topics on plaque control.)
2. Describe structure, formation and microbiology of dental plaque. `[ECP p105, Long Essay 2, asked once]`
3. Classify plaque. Describe stages of plaque formation. `[ECP p105, Long Essay 5, asked three times]`

### Short Essay (5 marks)

1. Dental plaque. `[ECP p105, Short Essay 1]`
2. Subgingival plaque. `[ECP p105, Short Essay 2, asked twice]`
3. Materia alba. `[ECP p105, Short Essay 4]`
4. Plaque index. `[ECP p105, Short Essay 3]` (The index itself is in the Epidemiology topics.)

### Brief Answers (2-3 marks)

1. The sticky polysaccharide in plaque. `[ECP p105 MCQ 5, key (a) dextran]`
2. Why does plaque adhere to the tooth? `[ECP p105 MCQ 6, key (b) dextrans are insoluble and sticky]`
3. The inorganic component of plaque is primarily: `[ECP p106 MCQ 8, key (c) calcium and phosphorus]`
4. Biofilms in general have: `[ECP p106 MCQ 10, key (c) organized structure]`
5. What marks supragingival but not subgingival plaque? `[ECP p106 MCQ 18, key (d) composition is altered by dietary sugar]`"""
            },
            {
                "title": "2. Definitions",
                "content": """**Dental plaque** `[CCP p177]`
> "Dental plaque is defined clinically as a structured, resilient, yellow-grayish substance that adheres tenaciously to the intraoral hard surfaces, including removable and fixed restorations"

**Dental plaque** `[ECP p91]`
> "Dental plaque is an adherent intercellular matrix consisting primarily of proliferating microorganisms, along with a scattering of epithelial cells, leukocytes and macrophages."

**Dental plaque** `[ECP p91]`
> "Plaque can also be defined as the soft deposits that form the biofilm adhering to the tooth surface or other hard surfaces in the oral cavity, including removable and fixed restorations."

**Biofilm (Costerton)** `[ECP p91]`
> "matrix-enclosed bacterial populations adherent to each other and/or to surface or interfaces"

**Biofilm (Widerer and Charaklis, 1989)** `[ECP p91]`
> "biofilm is defined as the relatively undefinable microbial community associated with a tooth surface or any other hard, non-shedding material."

**Materia alba** `[CCP p177]`
> "Materia alba refers to soft accumulations of bacteria and tissue cells that lack the organized structure of dental plaque, and it is easily displaced with a water spray."

**Calculus** `[CCP p177]`
> "Calculus is a hard deposit that forms by mineralization of dental plaque, and it is generally covered by a layer of unmineralized plaque."

**Plaque, materia alba and food debris (Table 6.1)** `[ECP p92]`

| Feature | Plaque | Materia alba | Food debris |
|---|---|---|---|
| **Structure** | Organized | Amorphous | No structure |
| **Appearance and removal** | Pale yellow or white soft deposit; **cannot** be dislodged with water spray | Grayish white or yellow soft deposit; dislodged with **forceful rinsing** | Dislodged easily |
| **Adherence** | Closely adherent | Loosely adherent | None |"""
            },
            {
                "title": "3. Acquisition of the Oral Flora and the Five Niches",
                "content": """**From birth to the adult flora** `[CCP p174-p175]`

- The fetus is **sterile**; it acquires vaginal and fecal microorganisms in the birth canal.
- **Within hours** of birth: low numbers of mainly **facultative and aerobic** bacteria. **From the second day:** anaerobic bacteria in the edentulous mouth.
- **Within 2 weeks:** a nearly mature gut microbiota. **After weaning (over 2 years):** the whole human flora is about **10^14** microorganisms of more than **400** types; the body holds **10 times** more bacteria than human cells.
- After tooth eruption a more complex flora forms: more than **500** species can colonize the adult mouth, and one person typically harbors **150 or more**.
- Most oral bacteria are **commensal and beneficial**. Long-term systemic antibiotics reduce them and yeast infections follow.

**The mouth as an "open growth system"** `[CCP p175]`

Adhesion forces are balanced against removal forces: (1) swallowing, mastication and nose blowing; (2) tongue and hygiene implements; (3) washout by salivary, nasal and crevicular fluid; (4) ciliary motion. Most organisms survive only if they **adhere** to soft tissue (short term) or hard surfaces.

**Five major ecosystems (niches)** `[CCP p175; ECP p101]`

1. Intraoral, supragingival **hard surfaces**: teeth, implants, restorations, prostheses.
2. **Periodontal or periimplant pocket**: crevicular fluid, root cementum or implant surface, pocket epithelium.
3. **Buccal epithelium, palatal epithelium** and epithelium of the floor of the mouth.
4. **Dorsum of the tongue.**
5. **Tonsils.**

- Most species except **spirochetes** colonize all niches. *F. nucleatum* and *P. intermedia* are involved in **tonsillitis**, and most pathogens can colonize the **maxillary sinus** `[CCP p175]`.

**Adhesion to epithelium** `[CCP p175]`

- Adhesion varies widely between people and correlates with susceptibility: women prone to urinary infection carry **five times** more *E. coli* per cell; the same pattern is seen with *S. pneumoniae* (otitis media) and *H. influenzae* (bronchitis).
- *P. gingivalis* and *P. intermedia* adhered less in gingivitis-resistant rats, and *P. gingivalis* adhered less to pocket epithelium of periodontitis-resistant patients.
- **Rapid turnover** of oral epithelium is a natural cleansing mechanism.

**Why teeth and implants are unique** `[CCP p175]`

1. A hard, **nonshedding** surface that allows extensive structured deposits.
2. An **ectodermal interruption**, sealed only by epithelium and connective tissue.

- Teeth are the **primary habitat** and "port of entry" for periopathogens. After full-mouth extraction *A. actinomycetemcomitans* and *P. gingivalis* disappear (newer methods: they persist at very low levels); *P. intermedia* and other black-pigmented *Prevotella* can remain in lower numbers.
- *S. mutans* is an **"obligate periphyte"**: found only from eruption of the deciduous teeth, below detection after full-mouth extraction, and back within days of denture insertion `[CCP p175, p177]`."""
            },
            {
                "title": "4. Intraoral Habitats of Periodontal and Cariogenic Species (Table 9-1)",
                "content": """**Detection by niche** `[CCP p176]`

| Study, group | Species | Positive patients | Pocket | Mucosa | Tongue | Saliva | Tonsils | Supra |
|---|---|---|---|---|---|---|---|---|
| Asikainen 1991, periodontitis, adult | Aa | -- | 100% (a) | -- | 56% | 72% | -- | -- |
| Petit 1994, child, n = 45 | Aa | 5 | 4 (b) | 3 | 1 | 3 | 2 | -- |
|  | Pg | 1 | 0 | 1 | 0 | 1 | 1 | -- |
|  | Pi | 34 | 23 | 18 | 25 | 31 | 22 | -- |
|  | Spi | 13 | 6 | 0 | 7 | 3 | 1 | -- |
| Petit 1994, periodontitis, adult, n = 24 | Aa | 13 | 13 (b) | 11 | 11 | 11 | 5 | -- |
|  | Pg | 18 | 18 | 14 | 7 | 10 | 11 | -- |
|  | Pi | 24 | 24 | 22 | 23 | 23 | 23 | -- |
|  | Spi | 22 | 22 | 0 | 2 | 5 | 1 | -- |
| Von Troil-Linden 1995, periodontitis, adult, n = 10 | Aa | -- | 6 (c) | -- | -- | 6 | -- | -- |
|  | Pg | -- | 7 | -- | -- | 4 | -- | -- |
|  | Pi | -- | 10 | -- | -- | 9 | -- | -- |
| Danser 1994, early onset, adult, n = 8 | Aa | 2 | 2/- (d) | 2/0 | 2/0 | 2/0 | 2/0 | 1/0 |
|  | Pg | 6 | 6/- | 2/0 | 4/0 | 4/0 | 3/0 | 2/0 |
|  | Pi | 8 | 8/- | 4/1 | 6/3 | 6/4 | 5/3 | 6/1 |
|  | Prev | 8 | 3/- | 4/5 | 7/6 | 7/5 | 4/6 | 5/4 |
| Danser 1996, refractory, adult, n = 15 | Aa | 11 | 9/4 (e) | 10/9 | -- | 5/2 | -- | 2/0 |
|  | Pg | 10 | 6/5 | 9/7 | -- | 4/1 | -- | 6/0 |
|  | Pi | 15 | 11/1 | 15/15 | -- | 14/13 | -- | 11/1 |
| Gibbons and van Houte (f) | Sm | -- | ? | under 1 | under 1 | under 1 | -- | 0-50 |
|  | L | -- | ? | under 0.1 | under 0.1 | under 1 | -- | 0-1 |

- **Key:** Aa *A. actinomycetemcomitans*, Pg *P. gingivalis*, Pi *P. intermedia*, Spi spirochetes, Prev other *Prevotella* species, Sm *S. mutans*, L *Lactobacillus*.
- (a) percentage of positive sites in positive patients; (b) number of positive sites in positive patients; (c) positive sites in advanced periodontitis; (d) before/after full-mouth extraction; (e) before/after periodontal therapy including surgery; (f) percentage of total cultivable flora.
- **Read it as:** pathogens live in every niche, but **cariogenic species are nearly restricted to solid surfaces**."""
            },
            {
                "title": "5. Classification of Plaque",
                "content": """**By position** `[CCP p177; ECP p92]`

- **Supragingival plaque:** at or above the gingival margin.
  - **Coronal plaque:** in contact with only the tooth surface `[ECP p92]`.
  - **Marginal plaque:** in direct contact with the gingival margin.
- **Subgingival plaque:** below the margin, between tooth and pocket epithelium.
  - **Attached:** tooth, epithelium or connective tissue associated.
  - **Unattached.**
- **Peri-implant plaque** `[ECP p92]`.

**Supragingival and subgingival plaque (Table 6.2)** `[ECP p92]`

| Feature | Supragingival | Subgingival |
|---|---|---|
| **Matrix** | 50% matrix | Little or no matrix |
| **Flora** | Mostly gram-positive | Mostly gram-negative |
| **Motile bacteria** | Few | Common |
| **Oxygen** | Aerobic unless thick | Highly anaerobic areas present |
| **Metabolism** | Predominantly carbohydrates | Predominantly proteins |

**Tooth-associated and epithelium-associated subgingival plaque (Table 6.3)** `[ECP p93]`

| Tooth-associated | Epithelium-associated |
|---|---|
| Gram-positive bacteria predominate | Gram-positive and gram-negative bacteria |
| Does not extend to junctional epithelium | Extends to junctional epithelium |
| May penetrate cementum | May penetrate epithelium and connective tissue |
| Calculus formation and root caries | Gingivitis and periodontitis |

- **Epithelium-associated plaque** is loosely adherent because it lacks interbacterial matrix; it has gram-negative rods and cocci, many flagellated bacteria and spirochetes `[ECP p93]`.
- **Connective tissue-associated plaque** is demonstrated in **ANUG** and **localized aggressive periodontitis**; its significance is unclear `[ECP p93-p94]`.
- **Unattached plaque** is linked with **rapid** destruction; tooth-associated plaque with **slowly progressive** destruction `[ECP p94]`.

**Site and disease** `[CCP p178]`

| Plaque | What it is | Why it matters |
|---|---|---|
| **Marginal** | At the gingival margin | Initiates and develops **gingivitis** |
| **Supragingival and tooth-associated subgingival** | Adherent, more gram-positive | **Calculus** and **root caries** |
| **Tissue-associated subgingival** | Loose, gram-negative, motile | **Tissue destruction** in periodontitis |"""
            },
            {
                "title": "6. Microscopic Structure",
                "content": """**Supragingival plaque**

- **Stratified, multilayered.** Gram-positive **cocci and short rods** at the tooth surface; gram-negative **rods, filaments and spirochetes** in the outer surface of mature plaque `[CCP p177]`.
- **Corncob formation:** coccal cells attached along a central filament.
  - CCP: streptococci on filaments of *Bacterionema matruchotii* or *Actinomyces* `[CCP p183]`; the figure shows a central **gram-negative filamentous core** `[CCP p185]`.
  - ECP: a rod-shaped core such as *F. nucleatum* with streptococci `[ECP p96]`. **Answer: a central rod or filament with cocci around it.**

**Subgingival plaque** `[CCP p177-p178]`

- Differs because of **blood products** and a **low oxidation-reduction potential**; it is bathed in crevicular fluid, and host cells influence it.
- **Tooth-associated, cervical:** filaments dominate, with gram-positive rods and cocci: *S. mitis, S. sanguis, A. viscosus, A. naeslundii, Eubacterium*.
- **Deeper and apical:** filaments become few, then virtually absent; smaller organisms without orientation. A layer of **leukocytes** separates the apical border from the junctional epithelium, and gram-negative rods increase.
- **Tissue-facing layers:** no definite matrix; gram-negative rods and cocci, filaments, flagellated rods, spirochetes. Predominant: *S. oralis, S. intermedius, P. micros, P. gingivalis, P. intermedia, T. forsythia, F. nucleatum*. Host cells may be present, and bacteria may lie within soft tissue and **dentinal tubules**.
- **Test tube brush:** filaments to which **gram-negative rods** adhere `[CCP p183]`; also called bristle-brush, seen in tissue-associated plaque `[ECP p96]`.
- **Cuticle:** organic material between root surface and subgingival plaque, thought to be a remnant or secretion of junctional epithelial cells `[ECP p97]`."""
            },
            {
                "title": "7. Composition",
                "content": """**Bacteria + intercellular matrix = dental plaque** `[ECP p94]`

**Microorganisms**

- About **10^11** bacteria per gram wet weight; more than **10^9** on a single supragingival tooth surface; **10^3** in a healthy crevice to more than **10^8** in a deep pocket `[CCP p177]`.
- ECP: bacteria are about **70-80%** of the material; **1 mg** holds about **250 million** bacteria `[ECP p94]`.
- Up to **30%** of organisms in gingivitis may be **uncultivated** species `[CCP p177]`.
- **Nonbacterial:** *Mycoplasma*, yeasts, protozoa, viruses. **Host cells:** epithelial cells, macrophages, leukocytes `[CCP p177]`.

**Intercellular matrix: sources are saliva, crevicular fluid and bacterial products** `[CCP p180]`

| Component | What it is | Role or origin |
|---|---|---|
| **Polysaccharides** | **Dextran** predominant | Maintain integrity of the biofilm `[CCP p180]` |
| **Levans (fructans)** | Carbohydrate | Mainly **energy** `[ECP p94]` |
| **Glucans (dextran)** | Carbohydrate | Energy and the **organic skeleton** of plaque `[ECP p94]` |
| **Galactose, rhamnose** | Other carbohydrates | `[ECP p94]` |
| **Glycoproteins** | From saliva | Pellicle, later incorporated in plaque `[CCP p180]` |
| **Albumin** | Protein | Probably from crevicular fluid `[CCP p180]` |
| **Lipid** | Membrane debris | Disrupted bacterial and host cells, possibly food `[CCP p180]` |
| **Inorganic** | **Calcium, phosphorus**; traces of sodium, potassium, fluoride `[CCP p180]`; also magnesium `[ECP p94]` | Supragingival from **saliva**; subgingival from **crevicular fluid**, a serum transudate |

- Mineral gain turns plaque into **calculus**, common near salivary ducts: **lingual of mandibular incisors and canines, buccal of maxillary first molars**. Subgingival calculus is dark green or brown from **blood products** `[CCP p180]`.
- **Fluoride** comes mainly from toothpaste, rinses and water. It aids **remineralization**, prevents demineralization and inhibits many plaque organisms `[CCP p180]`."""
            },
            {
                "title": "8. Plaque as a Biofilm",
                "content": """**Structure** `[CCP p178-p180]`

- **Microcolonies** in a shaped matrix, or **glycocalyx**. The lower layers are dense and bound in polysaccharide; a looser, irregular layer lies on top and can extend into saliva.
- The bordering fluid has a **stationary sublayer** and a **moving layer**. Nutrients enter by diffusion; steep **oxygen gradients** in the deep part explain changes in species.
- **Open fluid-filled channels** run from the surface to the enamel, carry nutrients and other agents and act as a **primitive "circulatory" system**. Nutrients reach sessile microcolonies from the channels, not from the matrix.
- The matrix is a **barrier**: bacterial products are retained and concentrated, which fosters metabolic interaction. Free-floating bacteria are in the **planktonic state**.

**Figures and properties** `[ECP p92]`

- Microcolonies are **15-20%** and matrix **70-80%** by volume.
- **Shear force shapes the colony:** at **low** shear, towers or **mushrooms**; at **high** shear, elongated and rapidly oscillating.
- **Exopolysaccharides (EPS)** are the backbone: **50-95%** of dry weight. They keep integrity and prevent **desiccation** and attack by harmful agents. The matrix is mostly water and aqueous solutes.
- Biofilm sheds **antigens** (immune response) and releases **endotoxin** (inflammatory response), causing host tissue damage, and it protects its species from host defenses.
- It resists **mechanical removal** and **antibiotics**.

**Answer:** microcolonies are **nonrandomly** arranged. Bacteria are **70-80%** of plaque solids; 15-20% is their share of biofilm volume. The books: microcolonies are "nonrandomly distributed" `[CCP p178]` but "randomly distributed" `[ECP p92]`. The bacterial share is **70-80%** of plaque `[ECP p94]` yet **15-20%** of a biofilm `[ECP p92]`.

- Biofilms also form on prostheses and implants; the flora around teeth and implants in partially edentulous patients is **strikingly similar** `[CCP p178]`."""
            },
            {
                "title": "9. Clinical Assessment and Significance",
                "content": """**Assessment** `[ECP p93-p94]`

1. **Direct vision:** visible after **1 or 2 days** of undisturbed growth.
2. **Explorer or probe:** scrape off and view. Subgingival plaque is found only by running the end of a probe around the margin.
3. **Disclosing agents:** Skinner's iodine solution, basic fuchsin, Bismarck brown, **erythrosin (FDC Red No 3)**, two-tone dye (FDC Red and Green No 3).
4. **Clinical indices.**

**Significance** `[ECP p96-p97]`

- If kept from maturing, plaque may be compatible with gingival health. Mature supragingival plaque induces **gingivitis** and creates the microenvironment for subgingival plaque.
- The swollen gingiva makes more space, shelters bacteria from cleansing and feeds them with crevicular fluid. Many subgingival species cannot adhere by themselves and use supragingival bacteria to colonize."""
            },
            {
                "title": "10. Viva Pearls & Rapid Review",
                "content": """- Plaque **cannot** be rinsed off; materia alba can `[CCP p177]`.
- Matrix polysaccharide: **dextran**; energy store: **levan** `[CCP p180; ECP p94]`.
- Subgingival minerals come from **crevicular fluid**, not saliva `[CCP p180]`.
- *S. mutans* needs a **hard surface** `[CCP p175]`.
- **Apical** plaque: spirochetes, cocci and rods. **Coronal** plaque: filaments `[CCP p178]`."""
            },
            {
                "title": "11. Must-Draw Diagram: Subgingival Plaque and Biofilm",
                "content": "Draw a tooth and pocket with tooth-attached, unattached and epithelium-associated plaque and bacteria in connective tissue and on bone; beside it a biofilm with microcolonies, matrix, water channels and the fluid layers `[CCP p179-p180; ECP p93]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Supragingival vs Subgingival Plaque",
                "headers": ["Feature", "Supragingival plaque", "Subgingival plaque"],
                "rows": [
                    ["**Position**", "At or above the gingival margin", "Below the margin, in sulcus or pocket"],
                    ["**Matrix**", "50%", "Little or none"],
                    ["**Flora**", "Mostly gram-positive", "Mostly gram-negative"],
                    ["**Motility and oxygen**", "Few motile; aerobic unless thick", "Motile common; anaerobic areas"],
                    ["**Metabolism**", "Carbohydrates", "Proteins"],
                    ["**Minerals from**", "Saliva", "Crevicular fluid"],
                    ["**Source**", "ECP p92; CCP p177, p180", "ECP p92; CCP p177, p180"]
                ]
            },
            {
                "title": "Tooth-Associated vs Tissue-Associated Subgingival Plaque",
                "headers": ["Feature", "Tooth-associated", "Tissue-associated"],
                "rows": [
                    ["**Matrix**", "Adherent, similar to supragingival", "No definite matrix, loose"],
                    ["**Flora**", "Gram-positive rods and cocci, filaments", "Gram-negative rods, flagellates, spirochetes"],
                    ["**Reaches junctional epithelium**", "No", "Yes"],
                    ["**Penetrates**", "Cementum", "Epithelium and connective tissue"],
                    ["**Result**", "Calculus, root caries", "Tissue destruction"],
                    ["**Source**", "CCP p177-p178; ECP p93", "CCP p177-p178; ECP p93"]
                ]
            }
        ],
        "must_draw": "Subgingival plaque zones in a pocket, with a biofilm cross-section showing microcolonies, matrix and water channels.",
        "viva_questions": [
            "Define dental plaque clinically. (Answer: A structured, resilient, yellow-grayish substance that adheres tenaciously to the intraoral hard surfaces, including removable and fixed restorations [CCP p177].)",
            "How do you tell plaque from materia alba? (Answer: Plaque is organized and is not removed by a water spray; materia alba is unorganized and is easily displaced [CCP p177; ECP p92].)",
            "How many bacteria are in one gram of plaque? (Answer: About 10^11, wet weight [CCP p177].)",
            "How do bacterial counts differ between a healthy crevice and a deep pocket? (Answer: 10^3 in health and more than 10^8 in a deep pocket [CCP p177].)",
            "Name the five oral niches. (Answer: Supragingival hard surfaces, pocket, buccal and palatal and floor of mouth epithelium, dorsum of tongue, and tonsils [CCP p175; ECP p101].)",
            "Why is Streptococcus mutans called an obligate periphyte? (Answer: It is nearly restricted to solid surfaces and appears only when teeth erupt [CCP p175].)",
            "Classify supragingival plaque. (Answer: Coronal plaque and marginal plaque [ECP p92].)",
            "Which plaque is important for calculus and root caries? (Answer: Supragingival and tooth-associated subgingival plaque [CCP p178].)",
            "Which plaque is important for tissue destruction? (Answer: Tissue-associated subgingival plaque [CCP p178].)",
            "What is a corncob formation? (Answer: Cocci such as streptococci attached along a central filament or rod [CCP p183, p185; ECP p96].)",
            "What is a test tube brush formation? (Answer: Filaments to which gram-negative rods adhere [CCP p183; ECP p96].)",
            "What is the predominant polysaccharide of the matrix? (Answer: Dextran [CCP p180].)",
            "What is the source of minerals in supragingival and subgingival plaque? (Answer: Saliva for supragingival and crevicular fluid for subgingival plaque [CCP p180].)",
            "What do water channels do in a biofilm? (Answer: They carry nutrients and other agents and act as a primitive circulatory system [CCP p179-p180; ECP p92].)",
            "How does shear force change a biofilm colony? (Answer: Low shear gives towers or mushrooms and high shear gives elongated, oscillating colonies [ECP p92].)",
            "Name four disclosing agents. (Answer: Skinner's iodine, basic fuchsin, Bismarck brown and erythrosin [ECP p94].)"
        ]
    },
    {
        "id": "etio_ch09_plaque_formation",
        "title": "Plaque Formation: Pellicle, Bacterial Adhesion, Coaggregation, Microbial Complexes & Growth Dynamics",
        "badge": "15-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "19 min read",
        "key_points": [
            "Plaque forms in three phases: pellicle, initial adhesion and attachment, then colonization and maturation (CCP Reference, p180).",
            "The pellicle is a saliva-derived layer that forms within nanoseconds of polishing by selective adsorption (CCP p180-p181).",
            "Adhesion has four stages: transport, initial reversible adhesion, attachment and colonization (CCP p181).",
            "Early colonizers are gram-positive facultative streptococci and Actinomyces; they lower the redox potential for later anaerobes (CCP p183, p190; ECP Reference, p95).",
            "Coaggregation is cell-to-cell recognition of genetically distinct partners; Fusobacterium nucleatum bridges early and late colonizers (CCP p181, p183, p202).",
            "The red complex is P. gingivalis, T. forsythia and T. denticola and is associated with bleeding on probing (CCP p183).",
            "Clinically, plaque covers under 3% at 24 hours and about 30% of the crown by day 4, then levels off (CCP p185).",
            "Roughness above an Ra of about 0.2 micrometers promotes plaque and matters more than surface free energy (CCP p186)."
        ],
        "clinical_pearl": "Polish restorations and implant abutments to a roughness of about 0.2 micrometers. Smoother than that gives no further reduction in plaque, rougher than that favors bacteria (CCP p186).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Classify plaque. Describe stages of plaque formation. `[ECP p105, Long Essay 5, asked three times]`
2. Describe structure, formation and microbiology of dental plaque. `[ECP p105, Long Essay 2, asked once]`

### Short Essay (5 marks)

1. Acquired pellicle. (Predicted)
2. Coaggregation. (Predicted)
3. Microbial complexes of Socransky. (Predicted)
4. Surface roughness and plaque formation. (Predicted)

### Brief Answers (2-3 marks)

1. Primary colonization of plaque is dominated by: `[ECP p106 MCQ 12, key (a) facultative aerobic gram-positive rods]` (the better answer is cocci; see "Growth Dynamics of Supragingival Plaque")
2. In deep older plaque: `[ECP p105 MCQ 2, key (a) streptococci and Actinomyces are replaced by rod-like organisms]`
3. Bacteria in plaque are held together by: `[ECP p106 MCQ 15, key (d) hydrophobic forces, covalent bonds and van der Waals forces]`
4. Which complex is associated with bleeding on probing? `[ECP p106 MCQ 16, key (a) red complex]`
5. Irreversible colonization of exposed enamel takes place in about: `[ECP p106 MCQ 19, key (d) 2-4 hours]`
6. According to Glickman, maximum plaque accumulates in about: `[ECP p106 MCQ 20, key (c) 30 days]`
7. Which dietary component affects plaque composition? `[ECP p106 MCQ 13, key (a) carbohydrate]`"""
            },
            {
                "title": "2. Phase 1: Formation of the Pellicle",
                "content": """**Pellicle** `[ECP p94]`
> "Pellicle is the initial organic structure that forms on the surfaces of the teeth and artificial prosthesis."

- **All** oral surfaces, hard and soft, are coated. **Within nanoseconds** of vigorous polishing a thin saliva-derived layer covers the tooth `[CCP p180]`.
- **Composition:** glycoproteins (mucins), **proline-rich proteins**, phosphoproteins such as **statherin**, histidine-rich proteins, enzymes such as **alpha-amylase**, and other molecules that serve as **receptors** for bacteria `[CCP p180]`.
- The term **"acquired pellicle" is misleading** because it implies a wait of hours; bacteria can join the deposit **within seconds** of prophylaxis `[CCP p180-p181]`.
- **Mechanism:** 2-hour pellicle differs from saliva in amino acids, so it forms by **selective adsorption**; forces are **electrostatic, van der Waals and hydrophobic** `[CCP p181]`. ECP: ionic interaction between negatively charged **phosphate groups** of hydroxyapatite and oppositely charged salivary macromolecules `[ECP p94]`.
- **Thickness:** 100 nm at 2 hours to **500-1,000 nm** `[ECP p94]`.
- The **substrate** affects its composition, packing, density and configuration, so surface characteristics are **transferred through** the pellicle. Bacteria may detach by **cohesive failure** within it `[CCP p181]`."""
            },
            {
                "title": "3. Phase 2: Initial Adhesion and Attachment (Four Stages)",
                "content": """The same principles apply to pipelines, cardiovascular prostheses and airplane wings; no single mechanism explains adhesion `[CCP p181]`.

| Stage | What happens | Detail |
|---|---|---|
| **1. Transport to the surface** | Random contact | **Brownian motion** (average 40 micrometers per hour), **sedimentation**, **liquid flow** (several orders of magnitude faster than diffusion), **active movement** (chemotaxis) |
| **2. Initial adhesion** | **Reversible**, from about **50 nm** | Van der Waals **attraction** and electrostatic **repulsion** |
| **3. Attachment** | Firm anchorage | **Covalent, ionic or hydrogen bonds**, by direct contact or extracellular filaments up to **10 nm** |
| **4. Colonization** | Growth and biofilm | Cell division and coaggregation |

**Physics of stage 2: the DLVO theory** `[CCP p181-p182]`

- **DLVO:** Derjaguin, Landau, Verwey and Overbeek. Above **1 nm** separation, total Gibbs energy = van der Waals attraction + electrostatic repulsion.
- **Secondary minimum**, **5-20 nm** from the surface: weak, **reversible** binding.
- **Energy barrier:** a positive maximum.
- **Primary minimum**, under **2 nm** from the surface (the same page also gives under 1 nm): **irreversible** adhesion, where hydrogen bonding, ion pairs and steric interaction dominate.

**Specific binding in stage 3** `[CCP p181]`

- **Adhesins** on bacteria bind complementary **receptors** in the pellicle; binding is **species specific**.
- **Streptococci**, especially *S. sanguis*, the principal early colonizers, bind **acidic proline-rich proteins**, alpha-amylase and sialic acid.
- ***Actinomyces viscosus*** has **fimbriae** whose adhesins bind proline-rich proteins.
- **Cryptitopes** (cryptic, hidden; topo, place): hidden receptors exposed only when a protein **adsorbs** and changes shape. They explain sharp tropism.
- A **rough** surface protects against shear, so reversible bonding becomes irreversible more often.

**ECP: three modes of attachment** `[ECP p94-p95]`

1. **Electrostatic:** negatively charged bacteria and pellicle are linked by cations such as **calcium**.
2. **Hydrophobic:** close structural fit; **lipoteichoic acid** may provide a long hydrophobic area.
3. **Specific lectin-like:** bacterial **lectins** recognize carbohydrates in the pellicle.

Adhesion occurs between bacteria and clean tooth, pellicle, same species, different species and matrix `[ECP p95]`."""
            },
            {
                "title": "4. Phase 3: Colonization, Coaggregation and Succession",
                "content": """**Coaggregation** `[CCP p181]`
> "cell-to-cell recognition of genetically distinct partner cell types"

- At least **18 genera** coaggregate, through stereochemical interaction of protein and carbohydrate plus hydrophobic, electrostatic and van der Waals forces. Most are mediated by **lectinlike adhesins** and are inhibited by **lactose** and other galactosides `[CCP p181-p183]`.
- **Fusobacteria coaggregate with all other human oral bacteria.** Veillonellae, capnocytophagae and prevotellae bind streptococci and actinomycetes. Each new cell becomes a **bridge** for the next `[CCP p183]`.

| Pair | Type |
|---|---|
| *F. nucleatum* with *S. sanguis* | Secondary with early `[CCP p183]` |
| *Prevotella loescheii* with *A. viscosus* | Secondary with early `[CCP p183]` |
| *Capnocytophaga ochraceus* with *A. viscosus* | Secondary with early `[CCP p183]` |
| Streptococci with streptococci | **Intrageneric** `[CCP p183]` |
| *F. nucleatum* with *P. gingivalis* or *T. denticola* | Late, gram-negative with gram-negative `[CCP p183]` |

**Succession**

- **Primary colonizers:** streptococci and actinomycetes, **facultative anaerobes**; doubling time under **1 hour** in the first 4 hours. They prepare the environment `[CCP p183]`. ECP: *A. viscosus* and *S. sanguis* `[ECP p95]`.
- **Secondary colonizers:** *P. intermedia, P. loescheii, Capnocytophaga, F. nucleatum, P. gingivalis*. They do not colonize clean teeth; they adhere to bacteria already present `[CCP p183]`.
- **Growth** is by adhesion of new bacteria and by **multiplication** of attached bacteria `[ECP p95]`; multiplication dominates `[CCP p185]`.
- The concept supports the use of **probiotics** `[CCP p183]`."""
            },
            {
                "title": "5. Microbial Complexes (Socransky)",
                "content": """Based on more than **13,000** plaque samples, **40** subgingival organisms and DNA hybridization; grouped by how often they were recovered together `[CCP p183]`.

| Complex | **CCP Reference** members (p183) | **ECP Reference** members, Table 6.6 (p100) |
|---|---|---|
| **Outside complexes** | *Actinomyces naeslundii, A. viscosus* | -- |
| **Purple** | *Actinomyces odontolyticus* | *Veillonella parvula, A. odontolyticus* |
| **Yellow** | *Streptococcus* species | *S. sanguis, S. gordonii, S. intermedius, S. oralis, S. mitis* |
| **Green** | *Eikenella corrodens, A. actinomycetemcomitans* serotype a, *Capnocytophaga* | *F. nucleatum, P. intermedia, E. nodatum, S. constellatus, C. gracilis, C. rectus, P. micros, P. nigrescens* |
| **Orange** | *Fusobacterium, Prevotella, Campylobacter* | No separate row printed |
| **Red** | *P. gingivalis, T. forsythia, T. denticola* | The same three |

- **Early colonizers:** independent, yellow or purple. **Secondary colonizers:** green, orange or red `[CCP p183]`.
- **Red complex** is associated with **bleeding on probing** `[CCP p183]`.
- **Trend from purple to red (Table 6.5):** gram-positive to gram-negative, aerobic to anaerobic, nonmotile to motile, health to disease `[ECP p100]`.
- **Answer:** **orange** complex: *F. nucleatum*, *P. intermedia*, *P. nigrescens*, *P. micros*, *Campylobacter*. **Red** complex: *P. gingivalis*, *T. forsythia*, *T. denticola*. The books: the organisms ECP lists as **green** are those CCP calls **orange**; the ECP table names five colors in the text but prints no orange row, so the row label is probably missing. ECP also heads the red complex "motile", though both books describe *P. gingivalis* as nonmotile `[CCP p201; ECP p102]`."""
            },
            {
                "title": "6. Growth Dynamics of Supragingival Plaque",
                "content": """**Ultrastructural timeline** `[CCP p184-p185]`

1. **2-8 hours:** streptococci saturate pellicle binding sites and cover **3-30%** of enamel.
2. **Next 20 hours:** a short period of rapid growth. After **1 day** the term **biofilm** is fully deserved; organisms form a palisade and each crack holds one type.
3. At **2-6 million** bacteria per square millimeter, growth accelerates (**three or four doublings**) to **32 million**. This depends on **cell density**, not on subject, surface, tooth or time.
4. **3 days:** thickness **20-30 micrometers**.

**Clinical growth curve** `[CCP p185-p186]`

| Time | Finding |
|---|---|
| **First 24 hours** | Under **3%** of the vestibular surface: clinically negligible |
| **Next 3 days** | Rapid, exponential growth |
| **Day 4** | About **30%** of the crown covered |
| **After day 4** | Area levels off; composition shifts to **anaerobic, gram-negative** flora with fusobacteria, filaments, spirals and spirochetes |

- Generation time lengthens from **1 hour** to **12 hours** in 3-day plaque, which explains the plateau `[CCP p186]`.
- **At night** growth falls by about **50%**, because supragingival plaque feeds mainly on **saliva** `[CCP p186]`.
- **Transition:** from an early aerobic, gram-positive **facultative** flora to an oxygen-deprived, gram-negative **anaerobic** one `[CCP p186]`.

**Answer:** **streptococci (gram-positive cocci)** come first. The books: ECP MCQ 12 gives **gram-positive rods** as the dominant primary colonizers `[ECP p106]`, while CCP names **streptococci**, gram-positive cocci, as the principal early colonizers `[CCP p181]`, and ECP itself says the first components are mainly **cocci** `[ECP p94]`."""
            },
            {
                "title": "7. Factors That Change the Rate of Formation",
                "content": """| Factor | Effect | Source |
|---|---|---|
| **Topography** | Starts along the **gingival margin** and **interdental space** (protected from shear), then spreads coronally; also from grooves, cracks, perikymata and pits, giving an "individualized" pattern | `[CCP p186]` |
| **Surface roughness** | Rough crowns, abutments and denture bases hold more plaque, with more motile organisms and spirochetes. **Threshold Ra about 0.2 micrometers.** Roughness **outweighs** surface free energy | `[CCP p186]` |
| **Heavy and light formers** | Wettability of teeth, saliva-induced aggregation and salivary flow explained **90%** of the variation (Simonsson, 133 people). Fast formers had more gram-negative rods at day 14 (**35% vs 17%**) | `[CCP p186-p187]` |
| **Position in the mouth** | Faster in the **lower jaw**, **molar** areas, **buccal** surfaces (especially upper) and **interdental** regions | `[CCP p188]` |
| **Gingival inflammation** | Faster beside **inflamed** margins, through crevicular fluid | `[CCP p188]` |
| **Age** | **No influence** on amount or composition (20-25 vs 65-80 years, 21 days), but older subjects got **more severe gingivitis** | `[CCP p188]` |
| **Others** | Diet, chewing fibrous food, smoking, copper amalgam, tongue and palate brushing, colloid stability of bacteria, salivary antimicrobials, pellicle chemistry, retention depth of the dentogingival area | `[CCP p187-p188]` |
| **ECP list** | Diet, **age**, salivary factors, oral hygiene, tooth alignment, systemic disease and host factors | `[ECP p93]` |

- **Answer:** age does **not** change the rate. The books: ECP lists **age** as an influence `[ECP p93]`; CCP says recent papers clearly show it is not `[CCP p188]`.
- **No spontaneous tooth cleaning:** apples, carrots or a full dinner make a negligible difference to 4-day plaque `[CCP p188-p189]`.
- **Strip experiment:** plaque on rough halves (Ra 2.0) was equal on cellulose acetate and Teflon; on smooth halves (Ra 0.1) the low-energy Teflon had less `[CCP p188]`."""
            },
            {
                "title": "8. De Novo Subgingival Plaque Formation",
                "content": """- It cannot be watched directly, because a pocket cannot be **sterilized** `[CCP p188]`.
- After debridement bacteria fall by about **3 logs** (10^8 to 10^5), then regrow almost to baseline (-0.5 log) **within 7 days** `[CCP p188-p189]`.
- **Why recolonization is fast:** **5-80%** of treated surfaces still carry plaque and calculus, and pathogens hide in **soft tissue** and **dentinal tubules** `[CCP p189]`.
- **Implant model:** an abutment is a "pristine" surface. A complex flora with most periopathogens is established within **1 week**, then pathogens rise slowly. The only source is the supragingival environment, which shows the importance of **cross-infection** `[CCP p189]`.
- **Smooth abutments** (Ra under 0.2) held **25 times fewer** bacteria than rough ones. The flora also depends on remaining teeth and their periodontitis `[CCP p189]`.
- **Dogs, 6-mm pockets:** smooth roots held less plaque; rough roots had more inflammatory cells in the junctional epithelium; **root grooves** meant more attachment loss `[CCP p189]`."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- Pellicle forms in **nanoseconds**; bacteria join it within **seconds** `[CCP p180-p181]`.
- **Reversible** at 5-20 nm, **irreversible** under 2 nm `[CCP p181]`.
- ***F. nucleatum*** is the bridge `[CCP p202]`.
- **Red complex:** "P, T, T" (memory aid, extra): *P. gingivalis, T. forsythia, T. denticola*.
- Magic roughness number: **0.2 micrometers** `[CCP p186]`."""
            },
            {
                "title": "10. Must-Draw Diagram: Stages of Plaque Formation",
                "content": "Draw the tooth, the pellicle with receptors, early streptococci and Actinomyces, a Fusobacterium bridge and late colonizers; add the four stages and the day 0 to 7 growth curve `[CCP p181-p186]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Early vs Late Plaque Colonizers",
                "headers": ["Feature", "Early (primary)", "Late (secondary)"],
                "rows": [
                    ["**Examples**", "S. sanguis, A. viscosus", "P. intermedia, F. nucleatum, P. gingivalis"],
                    ["**Gram and oxygen**", "Gram-positive, facultative", "Gram-negative, anaerobic"],
                    ["**Bind to**", "Pellicle receptors", "Bacteria already in plaque"],
                    ["**Complex**", "Independent, yellow, purple", "Green, orange, red"],
                    ["**Energy**", "Sugars", "Amino acids and peptides"],
                    ["**Source**", "CCP p181-p183, p190", "CCP p183, p190"]
                ]
            },
            {
                "title": "Reversible vs Irreversible Bacterial Adhesion",
                "headers": ["Feature", "Reversible", "Irreversible"],
                "rows": [
                    ["**Position**", "Secondary minimum, 5-20 nm", "Primary minimum, under 2 nm"],
                    ["**Forces**", "Van der Waals and electrostatic", "Hydrogen bonds, ion pairs, steric interaction"],
                    ["**Strength**", "Weak", "Firm"],
                    ["**Favored by**", "Smooth surface under shear", "Rough surface that shelters bacteria"],
                    ["**Source**", "CCP p181", "CCP p181"]
                ]
            }
        ],
        "must_draw": "Pellicle, early colonizers, Fusobacterium bridge and late colonizers, with the clinical growth curve.",
        "viva_questions": [
            "What are the three phases of plaque formation? (Answer: Pellicle formation, initial adhesion and attachment of bacteria, and colonization with maturation [CCP p180].)",
            "What is the pellicle made of? (Answer: Salivary glycoproteins, proline-rich proteins, phosphoproteins such as statherin, histidine-rich proteins and enzymes such as amylase [CCP p180].)",
            "Why is the term acquired pellicle misleading? (Answer: It implies that bacteria need hours of pellicle before colonizing, but they are present within seconds [CCP p180-p181].)",
            "How thick is the pellicle? (Answer: About 100 nm at 2 hours, rising to 500-1,000 nm [ECP p94].)",
            "Name the four stages of bacterial adhesion. (Answer: Transport, initial adhesion, attachment and colonization [CCP p181].)",
            "What does DLVO stand for? (Answer: Derjaguin, Landau, Verwey and Overbeek [CCP p181].)",
            "What is a cryptitope? (Answer: A hidden receptor in a pellicle protein that is exposed only after it adsorbs to the tooth [CCP p181].)",
            "Define coaggregation. (Answer: Cell-to-cell recognition of genetically distinct partner cell types [CCP p181].)",
            "Which organism coaggregates with all other oral bacteria? (Answer: Fusobacterium nucleatum, as part of the fusobacteria [CCP p183].)",
            "Name the red complex. (Answer: Porphyromonas gingivalis, Tannerella forsythia and Treponema denticola [CCP p183; ECP p100].)",
            "Which clinical sign goes with the red complex? (Answer: Bleeding on probing [CCP p183].)",
            "How much of the crown is covered by plaque at day 4? (Answer: About 30% on average [CCP p185].)",
            "What happens to plaque growth at night? (Answer: It falls by about 50% because nutrients come mainly from saliva [CCP p186].)",
            "What is the threshold surface roughness? (Answer: An average roughness of about 0.2 micrometers [CCP p186].)",
            "Where does plaque form fastest? (Answer: Lower jaw, molar areas, buccal surfaces and interdental regions [CCP p188].)",
            "Does eating fibrous food clean the teeth? (Answer: No, the reduction in plaque is negligible [CCP p188].)",
            "How fast does the subgingival flora return after debridement? (Answer: Almost to pretreatment levels within 7 days [CCP p188-p189].)"
        ]
    },
    {
        "id": "etio_ch09_biofilm_behavior_translocation",
        "title": "Biofilm Behavior: Metabolic Interactions, Antibiotic Resistance, Quorum Sensing, Translocation & One-Stage Full-Mouth Disinfection",
        "badge": "10-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "13 min read",
        "key_points": [
            "Early colonizers use oxygen and lower the redox potential, which favors anaerobes (CCP Reference, p189-p190).",
            "Mature plaque bacteria are anaerobic and asaccharolytic and live on amino acids and small peptides (CCP p190).",
            "Organisms in a biofilm are 1000 to 1500 times more resistant to antibiotics than in the planktonic state (CCP p190).",
            "Quorum sensing is bacterial communication by signaling compounds that switch on genes at a threshold cell density (CCP p190-p191).",
            "Conjugation, transformation, plasmid transfer and transposon transfer all occur more easily in a biofilm (CCP p191).",
            "Pathogens are transmissible within families, but transmission is not the same as contagion (CCP p191; ECP Reference, p101).",
            "Translocation from untreated sites can jeopardize therapy; one-stage full-mouth disinfection treats all niches within 24 hours (CCP p191-p192; ECP p101).",
            "Streptococcus mutans increases for up to 8 months after mechanical debridement (CCP p192)."
        ],
        "clinical_pearl": "Disrupt the biofilm before giving an antibiotic. An intact biofilm is over a thousandfold more resistant, so a drug alone fails where scaling plus the drug succeeds (CCP p190, p192).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe plaque as a biofilm and explain why it resists antimicrobial agents. (Predicted)

### Short Essay (5 marks)

1. Quorum sensing. (Predicted)
2. One-stage full-mouth disinfection. (Predicted)
3. Bacterial translocation. (Predicted)
4. Types of infection in relation to the periodontium. (Predicted)

### Brief Answers (2-3 marks)

1. Methods of transferring information in a biofilm. `[ECP p106 MCQ 14, key (d) quorum sensing, conjugation and plasmid transfer]`
2. Bacterial communication in a biofilm is known as: `[ECP p106 MCQ 17, key (c) quorum sensing]`
3. What is the ecological plaque hypothesis? (Predicted)
4. Who introduced one-stage full-mouth disinfection? (Predicted)"""
            },
            {
                "title": "2. Physiologic Properties and Metabolic Interactions",
                "content": """**Physiologic transition** `[CCP p189-p190]`

| Stage | Energy source | Notes |
|---|---|---|
| **Early, gram-positive** (streptococci, *Actinomyces*) | **Sugars**; saliva is the carbon source | Use oxygen, lower the redox potential |
| **Mature, gram-negative** | **Amino acids and small peptides** | Anaerobic, asaccharolytic |

**Who feeds whom** `[CCP p190]`

| Product | From | Used by |
|---|---|---|
| **Lactate, formate** | Streptococci and actinomycetes | Other plaque organisms |
| **Succinate** | *Capnocytophaga ochraceus* | *P. gingivalis* |
| **Protoheme** | *Campylobacter rectus* | *P. gingivalis* |
| **Ammonia** | Breakdown of host proteins | Nitrogen source for bacteria |
| **Hemin iron** | Host hemoglobin | *P. gingivalis* |
| **Steroid hormones** | Host | *P. intermedia* |

- These **interdependencies** are probably critical to survival and explain specific structural interactions.

**Ecological plaque hypothesis** `[CCP p190]`

- The pathologic flora is the **result** of a change in the habitat. A change in nutrients, or a chemical or physical change, is the primary cause of overgrowth by pathogens.
- Example: more **crevicular fluid** enriches proteolytic species with heme-containing molecules.
- **Therapeutic idea:** reduce crevicular flow, or make the site less anaerobic with **redox agents**."""
            },
            {
                "title": "3. Antimicrobial Resistance in Biofilms",
                "content": """Bacteria in a biofilm are **1000 to 1500 times** more resistant to antibiotics than in the planktonic state `[CCP p190]`. Mechanisms differ by species, antibiotic and habitat:

1. **Nutritional status, growth rate, temperature, pH** and prior exposure to subeffective doses.
2. **Slower growth**, which makes them less susceptible to many, not all, antibiotics.
3. **Matrix as an ion-exchange resin:** strongly charged or reactive agents are removed before reaching deep zones. The matrix is not in itself a significant barrier to diffusion.
4. **Trapped extracellular enzymes:** **beta-lactamase, formaldehyde lyase, formaldehyde dehydrogenase** inactivate mainly positively charged **hydrophilic** antibiotics. **Macrolides** (positively charged but hydrophobic) are unaffected.
5. **"Super-resistant" bacteria** with **multidrug-resistance pumps** that extrude the drug.

- ECP: biofilm is resistant to **mechanical removal** as well as antibiotics `[ECP p92]`."""
            },
            {
                "title": "4. Quorum Sensing and Gene Exchange",
                "content": """**Quorum sensing** `[CCP p190-p191]`

- Bacteria regulate specific genes through the accumulation of **signaling compounds**. At a **threshold level (quorum cell density)** gene expression is activated.
- Easier in **microcolonies**, where the signals stay concentrated.
- **Effects:** genes for **antibiotic resistance**; growth of **beneficial** species; discouragement of **competitors**.
- Signals are produced by *P. gingivalis, P. intermedia* and *F. nucleatum* `[ECP p92]`.

**Exchange of genetic information** `[CCP p191]`

| Route | What it is |
|---|---|
| **Conjugation** | Exchange of genes through a **sex pilus** |
| **Transformation** | Small pieces of **environmental DNA** enter the chromosome |
| **Plasmid transfer** | Transfer of plasmids |
| **Transposon transfer** | Transfer of transposons |

High cell density helps exchange within species, across species and even across genera."""
            },
            {
                "title": "5. Types of Infection and Transmission",
                "content": """**Types of infection** `[ECP p101]`

| Type | What it is |
|---|---|
| **Endogenous** | Bacteria of the **resident flora** (skin, nose, mouth, intestinal and urinary tract); they may cause life-threatening infection in another organ |
| **Opportunistic** | Usually avirulent organisms become virulent in a **compromised host** |
| **Exogenous** | Organisms **not** normally resident; some virulent clones of *A. actinomycetemcomitans* and *P. gingivalis* may be exogenous |

- Bacteria alone cannot induce destructive periodontal disease `[ECP p101]`.

**Transmission between people** `[CCP p191; ECP p101]`

- **Fingerprinting** shows that pathogens pass within families; cariogenic species pass from mother to child.
- **Contagion** is different: the likelihood that a transmitted organism causes **disease** in an uninfected host.

**Translocation (cross-infection) between niches: the evidence** `[CCP p191]`

- **Loesche:** streptomycin-resistant *S. mutans* on a dental **inlay** spread to neighboring teeth, and to the opposite quadrant by an **explorer**. ECP prints "dental implant" for the inlay `[ECP p101]`.
- **Edman:** *S. mutans* implanted with inoculated **floss**.
- **Christersson:** *A. actinomycetemcomitans* carried by a **periodontal probe** into a clean pocket in localized aggressive periodontitis; the inoculation was temporary.
- **Implants:** teeth are a **reservoir**; Sumida found matching strains on teeth and implants of the same patient."""
            },
            {
                "title": "6. Translocation and the Outcome of Therapy",
                "content": """**Guided tissue regeneration (Nowzari)** `[CCP p191]`

- Patients with a healthy remaining dentition had less membrane contamination at insertion and at **6 weeks**, and more attachment gain: **3.4 vs 1.4 mm**.

**Tetracycline fibers (Mombelli)** `[CCP p191]`

| At 6 months | Whole mouth treated | Two deepest pockets only |
|---|---|---|
| **Pocket reduction** | 1.7 mm | 0.9 mm |
| **Attachment gain** | 0.7 mm | 0.3 mm |

**One-stage, full-mouth disinfection (Leuven group, 1990s)** `[CCP p191-p192; ECP p101]`

1. **Full-mouth scaling and root planing within 24 hours.**
2. **Subgingival irrigation** of all pockets with **1% chlorhexidine gel**.
3. **Tongue brushing** with an antiseptic.
4. **Mouth rinsing** with an antiseptic, for saliva and tonsils.

- **Aim:** suppress pathogens quickly in pockets **and** all other habitats.
- **Compared with** planing by quadrant at **2-week** intervals: better attachment gain, pocket reduction and microbial shift. Apatzidou and Kinane were less convincing but still found **0.8 mm** more attachment gain in deep pockets `[CCP p192]`.

**Balance between cariogenic species and periopathogens** `[CCP p192]`

- *S. mutans* rises in number and detection for up to **8 months** after debridement.
- **Why:** (1) it occupies spots freed by therapy; (2) the new subgingival ecosystem, anaerobic, with low redox potential and pH and rich in protein, allows its growth; (3) it grows **down** from the supragingival area."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- **1000 to 1500 times**: resistance in a biofilm `[CCP p190]`.
- **Macrolides** escape matrix enzymes `[CCP p190]`.
- Transmission is **not** contagion `[CCP p191]`.
- **24 hours, 1% chlorhexidine gel, Leuven** `[CCP p191-p192]`.
- After periodontal therapy watch for **caries** `[CCP p192]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Biofilm Resistance and Translocation",
                "content": "Draw a biofilm with the five resistance mechanisms labeled, and the mouth as five linked niches with saliva, probe and explorer as carriers and the four steps of full-mouth disinfection `[CCP p190-p192]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Biofilm vs Planktonic Bacteria",
                "headers": ["Feature", "Biofilm", "Planktonic"],
                "rows": [
                    ["**State**", "Adherent to a surface, in a matrix", "Free floating in saliva or crevicular fluid"],
                    ["**Antibiotic resistance**", "1000 to 1500 times higher", "Baseline"],
                    ["**Growth**", "Slower", "Faster"],
                    ["**Communication and gene exchange**", "Easy, signals stay concentrated", "Signals dissolve in the surroundings"],
                    ["**Source**", "CCP p180, p190-p191", "CCP p180, p190-p191"]
                ]
            },
            {
                "title": "One-Stage Full-Mouth Disinfection vs Quadrant Root Planing",
                "headers": ["Feature", "One-stage full-mouth", "Quadrant by quadrant"],
                "rows": [
                    ["**Time**", "Within 24 hours", "2-week intervals"],
                    ["**Niches treated**", "Pockets, tongue, mucosa, saliva, tonsils", "Pockets of one quadrant"],
                    ["**Chlorhexidine**", "1% gel in all pockets, antiseptic brushing and rinsing", "Not described"],
                    ["**Result**", "Better attachment, depth and flora", "Risk of recolonization from untreated sites"],
                    ["**Source**", "CCP p191-p192; ECP p101", "CCP p192"]
                ]
            }
        ],
        "must_draw": "Biofilm resistance mechanisms and the translocation routes between oral niches.",
        "viva_questions": [
            "What energy source do mature plaque bacteria use? (Answer: Amino acids and small peptides [CCP p190].)",
            "Which products feed Porphyromonas gingivalis? (Answer: Succinate from Capnocytophaga ochraceus, protoheme from Campylobacter rectus and hemin iron from the host [CCP p190].)",
            "Why does Prevotella intermedia rise in pregnancy? (Answer: Steroid hormones increase its proportion in subgingival plaque [CCP p190].)",
            "State the ecological plaque hypothesis. (Answer: Environmental change in the habitat is the primary cause of overgrowth by pathogens [CCP p190].)",
            "How much more resistant are biofilm bacteria? (Answer: 1000 to 1500 times more than in the planktonic state [CCP p190].)",
            "How does the matrix resist antibiotics? (Answer: It acts as an ion-exchange resin and traps inactivating enzymes such as beta-lactamase [CCP p190].)",
            "Which antibiotics are unaffected by trapped enzymes? (Answer: Macrolides, which are positively charged but hydrophobic [CCP p190].)",
            "What are super-resistant bacteria? (Answer: Biofilm cells with multidrug-resistance pumps that extrude the drug [CCP p190].)",
            "Define quorum sensing. (Answer: Communication by signaling compounds that activate genes when a threshold cell density is reached [CCP p190-p191].)",
            "What is conjugation? (Answer: Exchange of genes through a direct connection formed by a sex pilus [CCP p191].)",
            "How does transmission differ from contagion? (Answer: Transmission is transfer of the organism; contagion is the likelihood that it then causes disease [CCP p191; ECP p101].)",
            "What did Christersson show? (Answer: A periodontal probe can carry A. actinomycetemcomitans to a clean pocket [CCP p191].)",
            "List the steps of one-stage full-mouth disinfection. (Answer: Full-mouth planing within 24 hours, 1% chlorhexidine gel in pockets, antiseptic tongue brushing and antiseptic rinsing [CCP p191-p192; ECP p101].)",
            "What happens to Streptococcus mutans after periodontal therapy? (Answer: It increases for up to 8 months [CCP p192].)",
            "What is an opportunistic infection? (Answer: Usually avirulent organisms become virulent in a compromised host [ECP p101].)"
        ]
    },
    {
        "id": "etio_ch09_microbial_specificity",
        "title": "Microbial Specificity: Nonspecific, Specific & Environmental Plaque Hypotheses; Koch's Postulates & Socransky's Criteria",
        "badge": "15-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "15 min read",
        "key_points": [
            "Active periodontitis needs a susceptible host, pathogenic species, and absence or a small proportion of beneficial bacteria (CCP Reference, p192).",
            "Nonspecific plaque hypothesis: disease results from noxious products of the entire plaque flora (CCP p193).",
            "Specific plaque hypothesis: only certain plaque is pathogenic, depending on specific microorganisms (CCP p193-p194; ECP Reference, p97).",
            "The nonspecific hypothesis is discarded, yet much treatment, namely plaque removal, still rests on it (CCP p193; ECP p97).",
            "Environmental plaque hypothesis (Haffajee, 1991): the entire subgingival microbiota plays a key role (ECP p97).",
            "Key pathogens with strong evidence: A. actinomycetemcomitans, T. forsythia and P. gingivalis (CCP p193).",
            "The amount of a pathogen, not its mere presence, decides disease (CCP p193, p195).",
            "Koch's postulates do not fit periodontitis; Socransky's five criteria are used instead (CCP p195; ECP p98)."
        ],
        "clinical_pearl": "A positive microbiologic test does not mean periodontitis. Most pathogens are also found in healthy mouths, so treat the clinical findings, not the laboratory report (CCP p195, p199).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Give definition and composition of dental plaque. Discuss specific and nonspecific plaque hypothesis. `[ECP p105, Long Essay 4, asked twice]`
2. Describe in detail the role of dental plaque in initiation and progression of periodontal disease. `[ECP p105, Long Essay 3, asked four times]`

### Short Essay (5 marks)

1. Socransky's criteria for periodontal pathogens. (Predicted)
2. Koch's postulates and their limits in periodontitis. (Predicted)
3. Beneficial bacteria in plaque. (Predicted)
4. Models of disease progression. (Predicted)

### Brief Answers (2-3 marks)

1. The common etiology of periodontitis is: `[ECP p105 MCQ 1, key (c) local irritating factors]`
2. Supragingival plaque causes: `[ECP p105 MCQ 3, key (a) gingivitis]`
3. Specific plaque hypothesis was put forward by: `[ECP p106 MCQ 9, key (c) Loesche]`
4. Breakdown of periodontal fibers is due to which bacterial enzyme? `[ECP p105-p106 MCQ 7, key (a) collagenase]`"""
            },
            {
                "title": "2. Three Requirements for Active Periodontitis",
                "content": """`[CCP p192-p193]`

**1. A susceptible host**

- Small amounts of plaque are controlled by body defenses; disease follows when the **balance** between bacterial load and host response is disturbed.
- Partly **hereditary**: markers linked with raised **interleukin-1** production; most important in early-onset disease.
- **Smoking:** direct, linear dose response; **odds ratio 2.0 to 5.0** for attachment loss, and poorer healing.
- **Diabetes:** higher risk. **Severe stress** (divorce, financial strain) with poor coping.
- **Viruses** (cytomegalovirus, Epstein-Barr, papillomavirus, herpesvirus) may change the host response.

**2. Pathogenic species**, of the susceptible clonal type and in **sufficient numbers**

| Evidence | Species |
|---|---|
| **Strong (key pathogens)** | *A. actinomycetemcomitans, T. forsythia, P. gingivalis* |
| **Moderate, above a threshold** | *P. intermedia, P. nigrescens, C. rectus, P. micros, F. nucleatum, Eubacterium nodatum*, various spirochetes |

- Mere presence is not enough; they must reach a **critical mass**.

**3. Absence, or a small proportion, of beneficial bacteria.** They act by:

1. passively **occupying a niche**;
2. limiting a pathogen's **adhesion**;
3. affecting its **vitality or growth**;
4. affecting its production of **virulence factors**;
5. **degrading** virulence factors.

- **Example:** *S. sanguis* makes **hydrogen peroxide**, which kills *A. actinomycetemcomitans*.
- **Therapy** therefore reduces pathogens and restores a less anaerobic environment, often by surgical pocket elimination, because host susceptibility cannot yet be altered. Persisting pathogens mean a poor outcome.
- **Systemic links:** potential association with **nosocomial pneumonia** and **adverse pregnancy outcome**; more modest with atherosclerosis, cardiovascular disease and stroke `[CCP p193]`."""
            },
            {
                "title": "3. Nonspecific Plaque Hypothesis",
                "content": """**Statement** `[CCP p193]`
> "The nonspecific plaque hypothesis maintains that periodontal disease results from the "elaboration of noxious products by the entire plaque flora.""

- **All plaque is equally pathogenic**; the total **bulk** decides `[ECP p97]`. Small amounts are neutralized by the host; large amounts overwhelm it.
- **Origin:** belief of the mid-1900s, from studies correlating age and plaque with periodontitis `[CCP p193]`. ECP credits **Theilade, 1986** `[ECP p97]`.
- **Implication:** control disease by controlling the **amount** of plaque. Debridement and oral hygiene still rest on it, though it has been **discarded** in favor of the specific hypothesis.

**Observations against it** `[CCP p193; ECP p97]`

1. Some people with much plaque, calculus and gingivitis **never** develop periodontitis.
2. Disease is **site specific**: healthy and advanced sites lie side by side despite a uniform host response.
3. Plaque **differs** between diseased and healthy sites."""
            },
            {
                "title": "4. Specific Plaque Hypothesis",
                "content": """**Statement** `[CCP p193-p194]`
> "The specific plaque hypothesis states that only certain plaque is pathogenic, and its pathogenicity depends on the presence of or increase in specific microorganisms."

- Proposed by **Walter Loesche, 1976** `[ECP p97]`.
- Specific organisms produce substances that mediate **destruction of host tissues** `[CCP p194; ECP p97]`.

**How it was accepted** `[CCP p194]`

- **Early 1960s:** microscopy showed different morphotypes at healthy and diseased sites.
- Better **sampling, handling and culture media**.
- Recognition of ***A. actinomycetemcomitans*** in **localized aggressive periodontitis**.
- Then association studies, cross-sectional and longitudinal."""
            },
            {
                "title": "5. Environmental and Ecological Hypotheses",
                "content": """**Environmental plaque hypothesis: Haffajee and colleagues, 1991** `[ECP p97]`

- The **entire** subgingival microbiota plays a key role. Removing commensals such as *S. sanguis* may also remove pathogens that depend on them for nutrients.
- A susceptible host **and** pathogens that multiply in large numbers within the biofilm are needed.
- ECP considers it the **most appropriate for chronic periodontitis**.

**Ecological plaque hypothesis** `[CCP p190]`: environmental change in the pocket is the primary cause of overgrowth by pathogens (see the biofilm topic).

**Endogenous or exogenous?** `[ECP p98-p99; CCP p195]`

- **Endogenous:** members of the indigenous flora overgrow. Endpoint of therapy: **reduction**.
- **Exogenous:** derived from outside; the site must be contaminated and quantity of plaque is not necessary. Endpoint: **eradication** and prevention of reinfection.

**Viral role** `[ECP p99]`: Epstein-Barr virus, human cytomegalovirus and mixed herpesviruses alter neutrophils, macrophages and lymphocytes, or destroy the **epithelial barrier**."""
            },
            {
                "title": "6. Complicating Factors and Models of Progression",
                "content": """**Why pathogens are hard to identify** `[CCP p194-p195]`

- Many species cannot be isolated; the disease is **chronic**, with bursts and remission; the clinical **classification** keeps changing and may group different diseases.
- Periodontitis is a **mixed infection**: up to **10 species** must be evaluated, and no single antibiotic covers all; combinations raise side effects.

**Models of progression (Figure 9-18)** `[CCP p194, p197]`

| Model | What it says |
|---|---|
| **A. Gradual (continuous)** | Progressive loss at some sites, none at others; mean **0.05 to 0.3 mm** per year |
| **B. Random burst** | Activity at random at any site |
| **C. Asynchronous multiple burst** | Several sites burst within a **finite period**, then long inactivity |

- It is unclear which model is correct.

**Sensitive tests find pathogens in healthy people; so** `[CCP p195]`

1. Specificity of microbial testing falls: a positive test does not mean disease.
2. The **threshold** between health and disease is unknown and varies by subject.
3. **Genotype** information is needed to judge pathogenicity.
4. Pathogens may be endogenous or exogenous.

- The flora may be the **cause or the consequence** of disease: strict anaerobes may add little to initiation in shallow pockets."""
            },
            {
                "title": "7. Criteria for Identifying Pathogens",
                "content": """**Koch's postulates (1870s)** `[CCP p195]`. The causative agent:

1. Must be routinely isolated from **diseased individuals**.
2. Must be grown in **pure culture** in the laboratory.
3. Must produce a **similar disease** when inoculated into susceptible laboratory animals.
4. Must be **recovered** from lesions in a diseased laboratory animal.

- *S. mutans* fulfills them for **caries**.
- **Problems in periodontitis:** (1) not all organisms can be cultured, such as oral spirochetes; (2) sites of **active disease** are hard to define and culture; (3) no good **animal model**. ECP: **more than one** organism is involved `[ECP p98]`.

**Socransky's criteria** (Forsyth Dental Center, Boston `[CCP p195]`; 1977 `[ECP p98]`)

| Criterion | What is needed |
|---|---|
| **1. Association** | Increased numbers at diseased sites; reduced or absent in healthy sites (ECP) |
| **2. Elimination** | Eliminated or decreased in sites that resolve with treatment |
| **3. Host response** | Altered cellular or humoral immune response; specific antibodies (ECP) |
| **4. Animal models** | Capable of causing disease in experimental animals |
| **5. Virulence factors** | Factors that enable destruction of periodontal tissues |

- Data support ***A. actinomycetemcomitans*** and ***P. gingivalis*** `[CCP p195]`.

**Haffajee's requirements (1991)** `[ECP p98]`: a **virulent clonal type**; the **genetic chromosomal factors** to initiate disease; a **susceptible host**; numbers above the host **threshold**; the **correct site**."""
            },
            {
                "title": "8. How Plaque Damages Tissue",
                "content": """**Mechanisms** `[ECP p98]`: physical nature of plaque; **invasion** of tissues; release of **toxic and inflammatory substances**; bacterial **specificity**.

**Flowchart 6.1** `[ECP p98]`

- **Quantity** of plaque leads to **gingivitis**.
- **Quality** of plaque acts through **virulence factors**:

| Virulence factor | Examples |
|---|---|
| **Enzymes** | Collagenase, hyaluronidase, elastase, trypsin-like proteases, antibody protease, complement protease |
| **Toxins** | Endotoxins, exotoxins |
| **Metabolic products** | Hydrogen sulfide, ammonia, volatile fatty acid |

All three end in **periodontal tissue damage**. About **30** of nearly 400 species are considered periodontopathic `[ECP p98]`."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- **Loesche** specific, **Theilade** nonspecific, **Haffajee** environmental `[ECP p97]`.
- **Discarded in theory, used in practice:** the nonspecific hypothesis `[CCP p193]`.
- *S. sanguis* kills *A. actinomycetemcomitans* with **hydrogen peroxide** `[CCP p193]`.
- Socransky = Koch **without pure culture**, plus elimination, host response and virulence `[CCP p195]`.
- Smoking odds ratio **2.0 to 5.0** `[CCP p192]`."""
            },
            {
                "title": "10. Must-Draw Diagram: Hypotheses and Pathogenic Mechanisms",
                "content": "Draw three circles (susceptible host, pathogens, lack of beneficial bacteria) overlapping at periodontitis, and the flowchart from microbial plaque to quantity and quality, virulence factors and tissue damage `[CCP p192; ECP p98]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Nonspecific vs Specific Plaque Hypothesis",
                "headers": ["Feature", "Nonspecific", "Specific"],
                "rows": [
                    ["**Proposed by (ECP)**", "Theilade, 1986", "Loesche, 1976"],
                    ["**Pathogenic plaque**", "All plaque, equally", "Only certain plaque"],
                    ["**Decided by**", "Total bulk", "Specific microorganisms"],
                    ["**Treatment**", "Reduce plaque to a minimum", "Eliminate or reduce specific pathogens"],
                    ["**Status**", "Discarded, but basis of daily treatment", "Accepted in its place"],
                    ["**Source**", "CCP p193; ECP p97", "CCP p193-p194; ECP p97"]
                ]
            },
            {
                "title": "Koch's Postulates vs Socransky's Criteria",
                "headers": ["Feature", "Koch", "Socransky"],
                "rows": [
                    ["**Association**", "Routinely isolated from diseased individuals", "Increased at diseased sites"],
                    ["**Culture**", "Pure culture required", "Not required"],
                    ["**Animals**", "Similar disease and recovery of the organism", "Capable of causing disease in animal models"],
                    ["**Extra criteria**", "None", "Elimination, host response, virulence factors"],
                    ["**Suits**", "Single-organism infection, such as caries by S. mutans", "Mixed infection of periodontitis"],
                    ["**Source**", "CCP p195", "CCP p195; ECP p98"]
                ]
            }
        ],
        "must_draw": "Three-factor model of periodontitis with the quantity and quality flowchart of plaque pathogenicity.",
        "viva_questions": [
            "What three factors decide whether periodontitis becomes active? (Answer: A susceptible host, pathogenic species, and absence or a small proportion of beneficial bacteria [CCP p192].)",
            "Name the key pathogens with strong evidence. (Answer: A. actinomycetemcomitans, T. forsythia and P. gingivalis [CCP p193].)",
            "State the nonspecific plaque hypothesis. (Answer: Disease results from noxious products elaborated by the entire plaque flora [CCP p193].)",
            "State the specific plaque hypothesis. (Answer: Only certain plaque is pathogenic, depending on the presence of or increase in specific microorganisms [CCP p193-p194].)",
            "Who proposed the specific plaque hypothesis? (Answer: Walter Loesche in 1976 [ECP p97].)",
            "Who does ECP credit with the nonspecific hypothesis? (Answer: Theilade, 1986 [ECP p97].)",
            "What facts contradict the nonspecific hypothesis? (Answer: Heavy plaque without periodontitis, and site specificity of disease [CCP p193].)",
            "What is the environmental plaque hypothesis? (Answer: The entire subgingival microbiota plays a key role in disease; Haffajee, 1991 [ECP p97].)",
            "State Koch's postulates. (Answer: Isolated from disease, grown in pure culture, reproduces disease in animals, and recovered from the animal lesion [CCP p195].)",
            "Why do Koch's postulates fail in periodontitis? (Answer: Not all organisms can be cultured, active sites are hard to define, and there is no good animal model [CCP p195].)",
            "List Socransky's criteria. (Answer: Association, elimination, host response, animal pathogenicity and virulence factors [CCP p195; ECP p98].)",
            "Give one example of a beneficial bacterium. (Answer: Streptococcus sanguis, whose hydrogen peroxide kills A. actinomycetemcomitans [CCP p193].)",
            "What is the asynchronous multiple-burst model? (Answer: Several sites burst over a finite period and then stay inactive for long periods [CCP p194].)",
            "How fast is attachment lost in the gradual model? (Answer: 0.05 to 0.3 mm per year on average [CCP p197].)",
            "Why does the endogenous or exogenous question matter? (Answer: Endogenous species are reduced; exogenous species must be eradicated and reinfection prevented [CCP p195].)",
            "Which virulence factors damage tissue? (Answer: Enzymes, toxins and metabolic products [ECP p98].)"
        ]
    },
    {
        "id": "etio_ch09_microbiota_health_disease",
        "title": "Microbiota of Periodontal Health, Gingivitis, Chronic & Aggressive Periodontitis, Necrotizing Disease, Abscess & Periimplantitis",
        "badge": "15-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "15 min read",
        "key_points": [
            "Gram-positive facultative rods and cocci fall from about 75% in health to 44% in gingivitis and 10-13% in periodontitis (CCP Reference, p195-p196).",
            "Gram-negative rods rise from 13% to 40% to 74% (CCP p196).",
            "Experimental gingivitis: 21 days without hygiene; plaque is clinically visible after 36 hours (CCP p196).",
            "Pregnancy gingivitis: Prevotella intermedia uses steroid hormones as growth factors (CCP p196; ECP Reference, p99).",
            "Chronic periodontitis: 90% anaerobic and 75% gram-negative species (CCP p197).",
            "Localized aggressive periodontitis: A. actinomycetemcomitans in almost all sites, up to 90% of cultivable flora (CCP p198).",
            "Necrotizing disease: P. intermedia and especially spirochetes, which penetrate tissue (CCP p198).",
            "The microbial composition cannot differentiate one form of periodontitis from another (CCP p198)."
        ],
        "clinical_pearl": "In localized aggressive periodontitis plan debridement plus systemic antibiotics from the start. Mechanical therapy alone fails because A. actinomycetemcomitans invades the tissue (CCP p198).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe in detail the role of dental plaque in initiation and progression of periodontal disease. `[ECP p105, Long Essay 3, asked four times]`
2. Discuss the microorganisms associated with periodontal health and disease. (Predicted)

### Short Essay (5 marks)

1. Microbial shift from health to disease. (Predicted)
2. Experimental gingivitis. (Predicted)
3. Microbiology of localized aggressive periodontitis. (Predicted)
4. Microbiology of periimplantitis. (Predicted)

### Brief Answers (2-3 marks)

1. The organism least likely in a normal gingival crevice: `[ECP p105 MCQ 4, key (c) diphtheroids]`
2. Which organism rises in pregnancy gingivitis? (Predicted)
3. Name three beneficial species. (Predicted)
4. Which viruses are linked with periodontitis? (Predicted)"""
            },
            {
                "title": "2. The Microbial Shift",
                "content": """**Five shifts from health to disease** `[CCP p197; ECP p100]`

1. From gram **positive** to gram **negative**.
2. From **cocci to rods** (and at a later stage to **spirochetes**).
3. From **nonmotile to motile** organisms.
4. From **facultative** anaerobes to **obligate** anaerobes.
5. From **fermenting to proteolytic** species.

**Proportions in culture** `[CCP p195-p196]`

| Group | Health | Gingivitis | Periodontitis |
|---|---|---|---|
| **Gram-positive facultative rods and cocci** | About 75% | 44% | 10-13% |
| **Gram-negative rods** | 13% | 40% | 74% (advanced) |

- Bacteria per gram of plaque are **twice** as high at diseased sites. By phase-contrast or dark-field microscopy there are **fewer cocci, more motile rods and spirochetes** `[CCP p195]`.
- **Trap:** almost all key pathogens are **immobile** rods, except ***Campylobacter rectus*** `[CCP p195]`."""
            },
            {
                "title": "3. Periodontal Health",
                "content": """`[CCP p196; ECP p99]`

- Recovery is **meager**. Mainly gram-positive facultative *Streptococcus* and *Actinomyces*: *S. sanguis, S. mitis, A. viscosus, A. naeslundii*.
- Small numbers of gram-negatives: *P. intermedia, F. nucleatum, Capnocytophaga, Neisseria, Veillonella*; a few spirochetes and motile rods.
- **Protective or beneficial:** ***S. sanguis, Veillonella parvula, Capnocytophaga ochraceus***. High at inactive sites, low at active ones. *S. sanguis* makes **hydrogen peroxide**. High levels of *C. ochraceus* and *S. sanguis* go with **more attachment gain** after therapy."""
            },
            {
                "title": "4. Gingivitis",
                "content": """**Experimental gingivitis (Loe et al.; Theilade et al.)** `[CCP p186, p196]`

1. Health is first established, then hygiene stops for **21 days**.
2. **8 hours:** 10^3 to 10^4 bacteria per square millimeter, rising **100 to 1000 times** in the next 24 hours.
3. **36 hours:** plaque is clinically **visible**.
4. Initial flora: gram-positive rods, gram-positive cocci, gram-negative cocci. Then gram-negative **rods and filaments**, then **spirochetes and motile** forms (day 7 on).
5. First signs of inflammation from **day 3**. When hygiene resumes, both flora and gingiva return to health.

**Plaque-induced (chronic) gingivitis** `[CCP p196; ECP p99]`

- **Gram-positive 56%, gram-negative 44%; facultative 59%, anaerobic 41%.**
- **Gram-positive:** *S. sanguis, S. mitis, S. intermedius, S. oralis, A. viscosus, A. naeslundii, P. micros*.
- **Gram-negative:** *F. nucleatum, P. intermedia, V. parvula, Haemophilus, Capnocytophaga, Campylobacter*.

**Pregnancy-associated gingivitis:** acute inflammation; crevicular steroid hormones rise and ***P. intermedia*** uses them as **growth factors** `[CCP p196]`.

- Gingivitis reflects a **selected alteration** of plaque, not only its amount; many people have long-standing gingivitis that never becomes periodontitis `[CCP p196]`."""
            },
            {
                "title": "5. Chronic Periodontitis",
                "content": """`[CCP p196-p197]`

- Microscopy: raised **spirochetes**. Culture: **anaerobic 90%, gram-negative 75%**.
- **Most often at high levels:** *P. gingivalis, T. forsythia, P. intermedia, C. rectus, E. corrodens, F. nucleatum, A. actinomycetemcomitans, P. micros, Treponema, Eubacterium* (the same list in `[ECP p99]`).
- **Raised at active sites:** *C. rectus, P. gingivalis, P. intermedia, F. nucleatum, T. forsythia*.
- **Linked with progression; removal improves response:** *P. gingivalis, P. intermedia, T. forsythia, C. rectus, A. actinomycetemcomitans*.
- *P. gingivalis* and *A. actinomycetemcomitans* **invade** host cells.
- **Viruses:** Epstein-Barr virus-1 (EBV-1) and human cytomegalovirus (HCMV), found with high levels of *P. gingivalis, T. forsythia, P. intermedia* and *T. denticola*; their role is undetermined."""
            },
            {
                "title": "6. Aggressive, Systemic, Refractory, Necrotizing Disease and Abscess",
                "content": """**Localized aggressive periodontitis** `[CCP p197-p198]`

- Around **puberty**, more often in **females**, at **permanent first molars and incisors**; defective **neutrophil** function is common. First signs may be seen around deciduous canines and second molars. Untreated, it often becomes generalized.
- Flora: gram-negative, **capnophilic** and anaerobic rods. ***A. actinomycetemcomitans*** at almost all sites, up to **90%** of cultivable flora: the primary agent in most, not all, cases.
- Also *P. gingivalis, E. corrodens, C. rectus, F. nucleatum, B. capillus, Eubacterium brachy, Capnocytophaga*, spirochetes, EBV-1 and HCMV.
- **Answer:** *P. gingivalis* **is** found at significant levels. The books: the text finds *P. gingivalis* at significant levels `[p198]`; Table 9-2 marks it only "occasionally isolated" `[p200]`.

**Lists given only by ECP** `[ECP p99-p100]`

| Disease | Organisms |
|---|---|
| **Generalized juvenile periodontitis** | *A. actinomycetemcomitans, P. gingivalis, P. intermedia, Capnocytophaga, E. corrodens, Neisseria* |
| **Refractory periodontitis** | *A. actinomycetemcomitans, T. forsythia, P. gingivalis, P. intermedia, Wolinella recta* |

**Necrotizing disease** `[CCP p198]`

- Necrosis of marginal gingiva and papillae, with stress or **HIV**; malodor, pain, lymphadenopathy, fever, malaise.
- High ***P. intermedia*** and especially **spirochetes**, which penetrate necrotic and apparently unaffected connective tissue.

**Periodontal abscess** `[CCP p198; ECP p100]`

- In untreated periodontitis, during maintenance, or after planing of deep pockets; also without periodontitis from a **foreign object** (popcorn kernel, floss) or endodontic problems. Pain, swelling, suppuration, bleeding, mobility; possibly lymphadenopathy and raised white cell count.
- *F. nucleatum, P. intermedia, P. gingivalis, P. micros, T. forsythia*.

**Periodontitis as a manifestation of systemic disease** `[CCP p198]`

- Formerly "prepubertal periodontitis". Neutrophil or **leukocyte adhesion defects**, or a **cathepsin C** gene mutation. The bacteria are the **usual** ones, so the destruction reflects **host susceptibility**; it may be the first sign of systemic disease in a child."""
            },
            {
                "title": "7. Specificity Tables",
                "content": """**Species in clinical forms of periodontitis (Table 9-2)** `[CCP p200]`

| Species | Adult | Refractory | Localized aggressive | Early onset |
|---|---|---|---|---|
| *A. actinomycetemcomitans* | ++ | ++ | +++ | ++ |
| *P. gingivalis* | +++ | ++ | O | +++ |
| *P. intermedia/nigrescens* | +++ | +++ | ++ | +++ |
| *T. forsythia* | +++ | ++ | O | ++ |
| *Fusobacterium* species | +++ | ++ | + | ++ |
| *P. micros* | +++ | ++ | O | ++ |
| *Eubacterium* species | ++ | + | NE | + |
| *C. rectus* | ++ | + | + | ++ |
| *Treponema* species | +++ | ++ | ++ | +++ |
| Enteric rods, pseudomonads | O | + | NE | NE |
| *Candida* species | NE | O | NE | NE |

NE not elevated compared with health; O occasionally isolated; + under 10%, ++ under 50%, +++ over 50% of patients positive.

**Prevalence of key pathogens (Table 9-3)** `[CCP p200]`

| Species | Health % | Periodontitis % | p value | Odds ratio |
|---|---|---|---|---|
| *A. actinomycetemcomitans* | 12.8 | 31.0 | 0.002 | 3.1 |
| *P. gingivalis* | 10.6 | 59.5 | under 0.001 | **12.3** |
| *P. intermedia/nigrescens* | 69.1 | 87.9 | 0.001 | 3.3 |
| *T. forsythia* | 47.9 | 90.5 | under 0.001 | **10.4** |
| *F. nucleatum* | 85.1 | 95.7 | 0.014 | 3.9 |
| *P. micros* | 67 | 94 | under 0.001 | 7.7 |
| *C. rectus* | 13.8 | 20.7 | not significant | 1.6 |

- There is no "black-or-white" situation: pathogens occur in **10-85%** of healthy subjects, so tests have low specificity `[CCP p198-p199]`."""
            },
            {
                "title": "8. Periimplantitis",
                "content": """**Periimplantitis** `[CCP p199]`
> "The term periimplantitis refers to an "inflammatory process" affecting the tissues around an already-osseointegrated implant and resulting in loss of supporting bone"

- **Healthy periimplant pockets:** many coccoid cells, low anaerobic to aerobic ratio, few gram-negative anaerobes, few pathogens.
- **Periimplantitis:** flora like periodontitis: anaerobic gram-negative rods, motile organisms, spirochetes. *A. actinomycetemcomitans, P. gingivalis, T. forsythia, P. micros, C. rectus, Fusobacterium* and *Capnocytophaga* come from failing sites but also from healthy ones. Association does not prove cause.
- **Unusual organisms** `[CCP p200]`: *Pseudomonas aeruginosa*, enterobacteriaceae, *Candida albicans*, *Staphylococcus aureus* and *S. epidermidis*; resistant to common antibiotics, so perhaps opportunists after systemic antibiotics.
- **Failures cluster within patients**: losing one implant raises the odds of losing another, so systemic factors matter `[CCP p200]`."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- **75, 44, 10-13** falls; **13, 40, 74** rises `[CCP p195-p196]`.
- Highest odds ratio: ***P. gingivalis* 12.3**, then ***T. forsythia* 10.4** `[CCP p200]`.
- Pregnancy: ***P. intermedia***. Puberty, molars and incisors: ***A. actinomycetemcomitans***. Necrosis: **spirochetes**.
- Losing gingivitis takes only the return of **oral hygiene** `[CCP p186]`."""
            },
            {
                "title": "10. Must-Draw Diagram: Microbial Shift",
                "content": "Draw paired bars for gram-positive facultative and gram-negative rods in health, gingivitis and periodontitis, with the five shifts below and the signature organism of each disease `[CCP p196-p198]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Microbiota of Chronic vs Localized Aggressive Periodontitis",
                "headers": ["Feature", "Chronic periodontitis", "Localized aggressive periodontitis"],
                "rows": [
                    ["**Signature**", "P. gingivalis, T. forsythia, Treponema", "A. actinomycetemcomitans, up to 90% of the flora"],
                    ["**Flora**", "90% anaerobic, 75% gram-negative", "Capnophilic and anaerobic gram-negative rods"],
                    ["**P. gingivalis (Table 9-2)**", "Over 50% of patients", "Occasionally isolated"],
                    ["**Host**", "Broad susceptibility factors", "Neutrophil defects common"],
                    ["**Therapy point**", "Debridement and hygiene", "Debridement with systemic antibiotics"],
                    ["**Source**", "CCP p197, p200", "CCP p197-p198, p200"]
                ]
            },
            {
                "title": "Flora of Healthy vs Diseased Implants",
                "headers": ["Feature", "Healthy periimplant pocket", "Periimplantitis"],
                "rows": [
                    ["**Cells**", "Mostly coccoid", "Rods, motile organisms, spirochetes"],
                    ["**Oxygen**", "Low anaerobic to aerobic ratio", "Mostly anaerobic gram-negative"],
                    ["**Pathogens**", "Low detection", "Conventional periodontal pathogens"],
                    ["**Unusual species**", "Staphylococci also reported on implants", "Pseudomonas, enterobacteria, Candida, staphylococci"],
                    ["**Source**", "CCP p199-p200", "CCP p199-p200"]
                ]
            }
        ],
        "must_draw": "Bar chart of the microbial shift with signature organisms for each disease.",
        "viva_questions": [
            "List the microbial shifts from health to disease. (Answer: Gram-positive to gram-negative, cocci to rods and spirochetes, nonmotile to motile, facultative to obligate anaerobes, fermenting to proteolytic [CCP p197; ECP p100].)",
            "What share of gram-negative rods is found in health, gingivitis and periodontitis? (Answer: 13%, 40% and 74% [CCP p196].)",
            "Which organisms predominate in health? (Answer: Gram-positive facultative Streptococcus and Actinomyces species [CCP p196; ECP p99].)",
            "Name three beneficial species. (Answer: S. sanguis, Veillonella parvula and Capnocytophaga ochraceus [CCP p196].)",
            "Who described experimental gingivitis? (Answer: Loe et al. and Theilade et al. [CCP p196].)",
            "How long does the experimental gingivitis model last? (Answer: 21 days without oral hygiene [CCP p196].)",
            "When does plaque become clinically visible? (Answer: After 36 hours [CCP p196].)",
            "What is the gram-positive to gram-negative ratio in chronic gingivitis? (Answer: 56% to 44% [CCP p196; ECP p99].)",
            "Which organism dominates pregnancy gingivitis and why? (Answer: Prevotella intermedia, which uses steroid hormones as growth factors [CCP p196].)",
            "Which viruses are associated with chronic periodontitis? (Answer: Epstein-Barr virus-1 and human cytomegalovirus [CCP p197; ECP p99].)",
            "Which organism is the primary agent of localized aggressive periodontitis? (Answer: A. actinomycetemcomitans, up to 90% of the cultivable flora [CCP p198].)",
            "Which organisms are high in necrotizing gingivitis? (Answer: Prevotella intermedia and especially spirochetes [CCP p198].)",
            "Which organisms are found in periodontal abscesses? (Answer: F. nucleatum, P. intermedia, P. gingivalis, P. micros and T. forsythia [CCP p198; ECP p100].)",
            "Which pathogen has the highest odds ratio for periodontitis? (Answer: P. gingivalis, 12.3 [CCP p200].)",
            "Define periimplantitis. (Answer: An inflammatory process affecting the tissues around an already-osseointegrated implant and resulting in loss of supporting bone [CCP p199].)",
            "Can culture tell one form of periodontitis from another? (Answer: No, the microbial composition cannot differentiate them [CCP p198].)"
        ]
    },
    {
        "id": "etio_ch09_key_periodontal_pathogens",
        "title": "Key Periodontal Pathogens: Morphology, Culture, Virulence Factors & Periodontal Vaccines",
        "badge": "15-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "15 min read",
        "key_points": [
            "A. actinomycetemcomitans: small gram-negative nonmotile rod, 0.4-1 micrometer, star-shaped internal colony structure; leukotoxin is its key weapon (CCP Reference, p200-p201).",
            "T. forsythia: spindle-shaped, pleomorphic obligate anaerobe that needs N-acetylmuramic acid and 14 days to grow (CCP p201; ECP Reference, p103).",
            "P. gingivalis: black-pigmented on blood agar from hemin, strongly proteolytic, with fimbriae, capsule and gingipains (CCP p201; ECP p102).",
            "P. intermedia and P. nigrescens: brown-black colonies, less virulent and less proteolytic than P. gingivalis (CCP p202).",
            "C. rectus is one of the rare motile organisms, by a polar flagellum, and makes a leukotoxin (CCP p202).",
            "F. nucleatum is cigar-shaped and bridges early and late colonizers (CCP p202).",
            "Spirochetes are 5-15 micrometers long and 0.5 micrometers wide and travel through viscous environments (CCP p203).",
            "No periodontal vaccine for human use exists; most success is with P. gingivalis in animals (ECP p105)."
        ],
        "clinical_pearl": "Link each organism to one picture: star-shaped colony is A. actinomycetemcomitans, black colony with strong proteolysis is P. gingivalis, cigar shape is F. nucleatum, corkscrew is Treponema (CCP p201-p203).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Enumerate the periodontal pathogens and describe their key characteristics and virulence factors. (Predicted)

### Short Essay (5 marks)

1. Porphyromonas gingivalis. (Predicted)
2. Actinobacillus (Aggregatibacter) actinomycetemcomitans. (Predicted)
3. Oral spirochetes. (Predicted)
4. Periodontal vaccines. (Predicted)

### Brief Answers (2-3 marks)

1. What are gingipains? (Predicted)
2. What is leukotoxin? (Predicted)
3. What was the former name of *Tannerella forsythia*? (Predicted)
4. Which periodontal pathogen is a gram-positive coccus? (Predicted)"""
            },
            {
                "title": "2. Reclassification of Periodontal Bacteria",
                "content": """**Table 6.4** `[ECP p99]`

| Previous name | Current name |
|---|---|
| *Wolinella recta* | ***Campylobacter rectus*** |
| *Bacteroides gingivalis* | ***Porphyromonas gingivalis*** |
| *Bacteroides intermedius* | ***Prevotella intermedia*** |
| *Bacteroides melaninogenicus* | ***Prevotella melaninogenica*** |
| *Actinobacillus actinomycetemcomitans* | ***Aggregatibacter actinomycetemcomitans*** |
| *Bacteroides forsythus* | ***Tannerella forsythia*** |

CCP uses the older name *Actinobacillus*; both names mean the same organism."""
            },
            {
                "title": "3. Aggregatibacter (Actinobacillus) actinomycetemcomitans",
                "content": """| Feature | Detail |
|---|---|
| **Morphology** | Small, short (**0.4-1 micrometer**) straight or curved rod with rounded ends; **nonmotile**, gram negative `[CCP p200]`. **Capnophilic**, saccharolytic; singly, in clumps or pairs; peritrichous fimbriae `[ECP p103]` |
| **Strains** | Multiple biotypes; **five serotypes a to e** by polysaccharide; African strains make more leukotoxin `[CCP p200-p201]`. a and b most common, c 10%, **b raised in localized juvenile periodontitis**; serotypes based on heat-stable surface antigen `[ECP p103]` |
| **Culture** | White, translucent, smooth, **nonhemolytic** colony; selective medium with **vancomycin and bacitracin** under **5-10% carbon dioxide**; **star-shaped** internal structure `[CCP p201]` |

**Virulence factors**

| Factor | Action |
|---|---|
| **Leukotoxin** | Forms **pores** in neutrophils, monocytes and some lymphocytes; they die by osmotic pressure. The most significant factor `[CCP p201]` |
| **Lipopolysaccharide** | Endotoxin `[CCP p201]`; bone resorption, platelet aggregation, necrosis, interleukins and TNF `[ECP p103]` |
| **Collagenase** | Destroys connective tissue `[CCP p201]` |
| **Protease** | Cleaves **IgG** `[CCP p201]` |
| **Cytolethal distending toxin, immunosuppressive factors** | Heat-labile toxin: cell distension, **cell cycle arrest**, actin rearrangement, apoptosis; affects blastogenesis, antibody, cytokines, chemotaxis and phagocytosis `[ECP p103]` |"""
            },
            {
                "title": "4. Porphyromonas gingivalis",
                "content": """| Feature | Detail |
|---|---|
| **Morphology** | **Nonmotile**, pleomorphic (coccal to short) rod; gram-negative **obligate anaerobe** `[CCP p201]` |
| **Strains** | Genotypes by **capsule** type `[CCP p201]`; **six** forms `[ECP p102]` |
| **Culture** | Anaerobic; **brown, dark green or black** colonies on blood agar from **hemin** `[CCP p201]` |

**Virulence factors**

| Factor | Action |
|---|---|
| **Fimbriae** | Adhesion `[CCP p201]`, coaggregation `[ECP p102]` |
| **Capsule** | Defends against **phagocytosis** `[CCP p201]` |
| **Proteases: gingipains (rgpA, rgpB, kgp)**, prolyltripeptidyl peptidase | Destroy **immunoglobulins, complement**, heme-sequestering proteins and host **collagenase inhibitors** `[CCP p201]`; degrade type I and IV collagen and **fibrinogen**, so blood does not clot `[ECP p102]` |
| **Periodontain** | Acts on degraded proteins `[ECP p102]` |
| **Hemolysin** | Agglutination and lysis of erythrocytes `[ECP p102]` |
| **Collagenase** | Listed among its factors `[CCP p201]` |
| **Lipopolysaccharide** | Osteoblasts and monocytes release **IL-1, PGE2, TNF-alpha** `[ECP p102]` |

- Also **inhibits neutrophil migration** across epithelium, alters cytokines and **invades** soft tissue `[CCP p201]`."""
            },
            {
                "title": "5. Tannerella forsythia and Treponema denticola",
                "content": """***Tannerella forsythia*** `[CCP p201; ECP p103]`

- **Nonmotile**, spindle-shaped, highly **pleomorphic** rod; gram-negative obligate anaerobe. Strain D-10 is the most common in plaque (ECP).
- Slow: **14 days** for minute colonies; needs **N-acetylmuramic acid** from other species such as *F. nucleatum*.
- **Virulence:** proteolytic enzymes destroy immunoglobulins and complement (CCP); **trypsin-like protease** (degrades benzoyl-DL arginine naphthylamide); **sialidase** degrades glycoproteins and glycolipids; **N-acetyl-beta-glucosaminidase** undermines the pocket basement membrane; **cell envelope lipoprotein** makes fibroblasts release IL-6 and TNF-alpha (ECP). It induces **apoptosis** (both).

**Spirochetes** `[CCP p203; ECP p102]`

- Helical, motile rods, **5-15 micrometers** long, **0.5 micrometers** wide, **three to eight** irregular spirals; gram negative but stain poorly; **periplasmic flagella** (ECP).
- **Species:** *T. denticola, T. vincentii, T. socranskii* (periodontitis), *T. pallidum* (secondary syphilis, as CCP states). ECP adds *T. amylovorum, T. maltophilum, T. medium, T. pectinovorum*.
- **Culture:** extremely difficult, strict anaerobic; broth with serum, trypticase, fatty acids; lecithin, ascorbic acid and ammonium for optimum growth (ECP).
- **Virulence:** travels through **viscous** fluid; penetrates epithelium and connective tissue; some degrade **collagen and even dentin**; proteases destroy IgA, IgM, IgG and complement (CCP).

| *T. denticola* factor (ECP p102) | Action |
|---|---|
| **Major surface protein (Msp)** | Metabolic inhibition of fibroblasts, cell detachment, cytoskeletal disruption, basement membrane degradation, activation of MMPs, less superoxide in neutrophils |
| **Chymotrypsin-like protease** | Listed with the above group |
| **Outer-sheath peptidases, trypsin-like proteases, LPS** | Nitric oxide, TNF-alpha, IL-1 |
| **Cystalysin, hemolysins** | Degrade sulfur-containing substances; lyse erythrocytes |"""
            },
            {
                "title": "6. Prevotella, Campylobacter, Fusobacterium, Peptostreptococcus and Eubacterium",
                "content": """| Organism | Morphology | Culture | Virulence |
|---|---|---|---|
| ***P. intermedia, P. nigrescens*** | Short, round-ended, **nonmotile**, gram-negative rods; fimbriae (ECP) | Anaerobic; **brown-black** colonies `[CCP p202]` | **Less** virulent and proteolytic than *P. gingivalis* `[CCP p202]`. Hydrolases, hemolysin, LPS, **interpain A**, cysteine protease; degrades immunoglobulin, **C3** and hemoglobin; IL-1, IL-6, IL-8 `[ECP p104]` |
| ***Campylobacter rectus*** | Gram-negative short curved or helical rod; **motile, polar flagellum** `[CCP p202]` | Anaerobic; **gray** stain when sulfide forms FeS | **Leukotoxin**; less virulent than *P. gingivalis* |
| ***F. nucleatum*** | Gram-negative, **cigar-shaped**, pointed ends `[CCP p202]`; nonmotile, intracellular granules `[ECP p104]` | Anaerobic; purple on specific medium `[CCP p202]`; dark colonies on enriched blood agar `[ECP p104]` | **Apoptosis** of mononuclear cells and neutrophils; cytokines, elastase, oxygen radicals; **bridging organism** |
| ***Peptostreptococcus micros*** | Gram-**positive coccus**, obligate anaerobe `[CCP p202]`; oval to rod-shaped, microaerophilic, rough and smooth morphotypes `[ECP p104]` | Horse or sheep blood agar `[ECP p104]` | Cell wall induces TNF-alpha, IL-1 beta, IL-6, IL-8 `[ECP p104]` |
| ***Eubacterium*** (*E. nodatum, E. brachy, E. timidum*) | Gram-**positive**, small pleomorphic rod, obligate anaerobe `[CCP p202-p203]` | Difficult on standard blood agar | Not described |

- *F. nucleatum* subspecies: *nucleatum, polymorphum, vincentii*, with *F. periodonticum* `[CCP p202]`; *fusiforme* and *vincentii* `[ECP p104]`.
- *P. intermedia* strains: VPI 8944-like with **gingivitis**, VPI 4197-like (including ATCC 25611) with **periodontitis** `[ECP p104]`.
- **Answer:** a gram-positive **coccus** and **obligate anaerobe**. The books: *P. micros* is a **coccus** and **obligate anaerobe** (CCP) but **oval to rod-shaped** and **microaerophilic** (ECP)."""
            },
            {
                "title": "7. Periodontal Vaccines and Future Advances",
                "content": """**Vaccines** `[ECP p105]`

- **Why:** no treatment fully regenerates lost tissue, and the role of pathogens and host response is better understood.
- **Active and passive** immunization have been tried. Best results are in animals, and to a limited extent in humans, against ***P. gingivalis***: whole cell, **fimbriae, proteases** or **capsular polysaccharide**. Few studies target *A. actinomycetemcomitans*, and an antigen still has to be characterized.
- Effective vaccines exist for **companion animals**; none has succeeded for **human** use.

**Future advances** `[CCP p203]`

- **DNA-based** methods save time and cost, allow many more samples and detect organisms that cannot be cultivated.
- Better understanding of the **host response**; use of **beneficial commensals (probiotics)**."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- **Leukotoxin:** *A. actinomycetemcomitans* and *C. rectus* `[CCP p201-p202]`.
- **Black pigment:** *P. gingivalis* and *Prevotella* `[CCP p201-p202]`.
- **Gram-positive** pathogens: *P. micros* and *Eubacterium* `[CCP p202]`.
- **Motile** pathogens: *C. rectus* and spirochetes `[CCP p202-p203]`.
- **14 days and N-acetylmuramic acid:** *T. forsythia* `[CCP p201]`."""
            },
            {
                "title": "9. Must-Draw Diagram: Shapes of the Key Pathogens",
                "content": "Draw each pathogen by shape (short rod with star-shaped colony, coccobacillus, spindle, curved rod with polar flagellum, cigar, coccus, spirochete) with its main virulence factor `[CCP p200-p203]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "P. gingivalis vs A. actinomycetemcomitans",
                "headers": ["Feature", "P. gingivalis", "A. actinomycetemcomitans"],
                "rows": [
                    ["**Oxygen**", "Obligate anaerobe", "Capnophilic, 5-10% carbon dioxide"],
                    ["**Colony**", "Black-brown on blood agar", "White, translucent, star-shaped center"],
                    ["**Energy**", "Strongly proteolytic", "Saccharolytic"],
                    ["**Main weapon**", "Gingipains, capsule, fimbriae", "Leukotoxin"],
                    ["**Typing**", "Capsule types", "Serotypes a to e"],
                    ["**Disease**", "Chronic periodontitis", "Localized aggressive periodontitis"],
                    ["**Source**", "CCP p197, p201; ECP p102", "CCP p198, p200-p201; ECP p103"]
                ]
            }
        ],
        "must_draw": "Seven key pathogens drawn by shape with their main virulence factor.",
        "viva_questions": [
            "Describe A. actinomycetemcomitans. (Answer: A small, short, nonmotile gram-negative rod of 0.4-1 micrometer with rounded ends [CCP p200].)",
            "What does its colony look like? (Answer: White and translucent with a star-shaped internal structure [CCP p201].)",
            "How does leukotoxin act? (Answer: It forms pores in neutrophils, monocytes and some lymphocytes, which die by osmotic pressure [CCP p201].)",
            "How many serotypes of A. actinomycetemcomitans are there? (Answer: Five, a to e, with b raised in localized juvenile periodontitis [CCP p200; ECP p103].)",
            "What is the new name of Actinobacillus actinomycetemcomitans? (Answer: Aggregatibacter actinomycetemcomitans [ECP p99].)",
            "What was Tannerella forsythia called before? (Answer: Bacteroides forsythus [ECP p99].)",
            "Which growth factor does T. forsythia need? (Answer: N-acetylmuramic acid [CCP p201; ECP p103].)",
            "Why is P. gingivalis black on blood agar? (Answer: A metabolic end product from blood, hemin [CCP p201].)",
            "What are gingipains? (Answer: Proteases of P. gingivalis of types rgpA, rgpB and kgp [ECP p102].)",
            "What is the function of its capsule and fimbriae? (Answer: The capsule resists phagocytosis and fimbriae mediate adhesion [CCP p201].)",
            "Which periodontal pathogen has a polar flagellum? (Answer: Campylobacter rectus [CCP p202].)",
            "Describe F. nucleatum. (Answer: A gram-negative cigar-shaped bacillus with pointed ends that bridges early and late colonizers [CCP p202].)",
            "Name the gram-positive pathogens. (Answer: Peptostreptococcus micros and Eubacterium species [CCP p202].)",
            "What are the dimensions of oral spirochetes? (Answer: 5-15 micrometers long and 0.5 micrometers in diameter [CCP p203; ECP p102].)",
            "What does the Msp of T. denticola do? (Answer: It inhibits fibroblast metabolism, detaches cells and activates matrix metalloproteinases [ECP p102].)",
            "Which organism is the main vaccine target? (Answer: P. gingivalis, as whole cell, fimbriae, proteases or capsular polysaccharide [ECP p105].)"
        ]
    }
]
