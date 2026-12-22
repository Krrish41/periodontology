# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 4, Etiology of Periodontal Diseases
Chapter 15 Molecular Biology of the Host-Microbe Interaction in Periodontal Diseases
(CCP Reference, PDF pages 299-309; references to p314). ECP Reference has no matching chapter.

Essay topics:

1. Innate Immunity, Toll-Like Receptors and Signaling
2. Effects of Pathogen-Associated Molecular Patterns on Resident and Nonresident Cells
3. Bone Destruction: LPS, Cytokines, the RANKL-RANK-OPG System and Therapy
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`, the CCP chapter prints no questions and ECP has no matching chapter, so all the questions below are predicted."""

CHAPTERS = [
    {
        "id": "etio_ch15_tlr_innate_signaling",
        "title": "Toll-Like Receptors & Innate Immunity: Pattern Recognition, PAMPs, MyD88 Pathway, NF-kappa B & AP-1",
        "badge": "Short Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "10 min read",
        "key_points": [
            "Innate immunity acts within minutes; acquired immunity needs at least 7 to 10 days (CCP Reference, p299).",
            "Pattern recognition receptors (PRRs) recognize pathogen-associated molecular patterns (PAMPs), conserved structures absent from the host (CCP p299-p300).",
            "Ten mammalian toll-like receptors have been identified in humans (CCP p300).",
            "TLR-2: lipoproteins, peptidoglycan, atypical LPS; TLR-4: LPS and heat-shock proteins; TLR-5: flagellin; TLR-9: CpG DNA (CCP p300).",
            "P. gingivalis LPS preferentially uses TLR-2, not TLR-4 (CCP p300).",
            "Signal chain: TLR, MyD88, IRAK, TRAF6, TAK1, then NF-kappa B and AP-1 to cytokine genes (CCP p300-p301).",
            "The MyD88-independent pathway gives delayed NF-kappa B and interferon-beta, probably not cytokine induction (CCP p302).",
            "TLR-2 and TLR-4 expression appears increased in severe periodontal disease (CCP p300)."
        ],
        "clinical_pearl": "Remember P. gingivalis as the exception: a gram-negative organism whose LPS signals mainly through TLR-2 (CCP p300).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss the molecular biology of host-microbe interaction in periodontal disease. (Predicted; needs all three topics of this chapter.)

### Short Essay (5 marks)

1. Toll-like receptors. (Predicted)
2. Innate immune response in periodontal disease. (Predicted)

### Brief Answers (2-3 marks)

1. What is a PAMP? (Predicted)
2. Ligands of TLR-2 and TLR-4. (Predicted)
3. What is NF-kappa B? (Predicted)

*Source: CCP Reference, Ch 15 (p299-p302).*"""
            },
            {
                "title": "2. Innate and Acquired Immunity",
                "content": """`[CCP p299]`

- The two are activated **one after the other**; both aim to eliminate the pathogen.
- **Innate:** within **minutes**; defends for the first **hours and days**; cellular and humoral parts; believed **nonspecific** but very effective.
- **Acquired:** needs at least **7 to 10 days**; **T and B lymphocytes**; specific; covers any lapse of the innate system.
- **The problem for innate immunity:** many pathogens, few receptors, and microbes that **mutate** to escape. **The answer:** recognize structures that are **conserved** and absent from higher eukaryotes."""
            },
            {
                "title": "3. PRRs, PAMPs and Toll",
                "content": """**Pathogen-associated molecular patterns (PAMPs)** `[CCP p300]`
> "PAMPs are shared among pathogens but not expressed by the host."

- PAMPs have **essential roles** for the pathogen, so they are **not** subject to high mutation rates `[CCP p300]`.
- **Pattern recognition receptors (PRRs)** on host cells bind them. The toll-like receptors (TLRs) are a major class and **bridge innate and acquired** responses `[CCP p300]`.
- **Toll:** first described as the gene of a type I transmembrane receptor for **dorsoventral development** of the fruit fly (*Drosophila*) embryo. Flies without it resist **fungi and gram-positive bacteria** poorly `[CCP p300]`.
- **Ten** TLRs are known in humans `[CCP p300]`.
- **Where:** myelomonocytic, endothelial and epithelial cells, gingival fibroblasts and others. TLR-2 and TLR-4 seem **increased in severe disease** `[CCP p300]`."""
            },
            {
                "title": "4. Ligands of the Toll-Like Receptors",
                "content": """**General ligands** `[CCP p300]`

| Receptor | Ligand |
|---|---|
| **TLR-2** | Peptidoglycan, bacterial lipoproteins, atypical LPS, zymosan |
| **TLR-3** | Double-stranded RNA |
| **TLR-4** | LPS, heat-shock proteins |
| **TLR-5** | Flagellin |
| **TLR-9** | CpG motifs of bacterial DNA |

**Table 15-1: in periodontal disease** `[CCP p300]`

| Receptor | PAMP | Pathogen |
|---|---|---|
| **TLR-2** | Lipoproteins | *Tannerella forsythia* (printed *Bacteroides forsythus*) |
| **TLR-2** | Atypical LPS | *P. gingivalis*, *C. ochracea* |
| **TLR-2** | Outer membrane proteins | Oral treponemes |
| **TLR-2** | Fimbriae | *P. gingivalis* |
| **TLR-2** | Nonendotoxic glycoprotein | *P. intermedia* |
| **TLR-4** | HSP-60 (GroEL) | *P. gingivalis* |
| **TLR-4** | LPS | *A. actinomycetemcomitans*, *F. nucleatum* |
| **TLR-9** | CpG-containing DNA | *A. actinomycetemcomitans*, *P. gingivalis*, *P. micros* |

- Most studies cover TLR-2 and TLR-4, which recognize **gram-positive** and **gram-negative** PAMPs respectively.
- **Exception:** *P. gingivalis* LPS prefers **TLR-2**. Earlier data had it binding TLR-4 in gingival fibroblasts.
- A later page calls CpG DNA a ligand for **TLR-3 and TLR-9** `[CCP p305]`; the list above gives TLR-3 double-stranded RNA only."""
            },
            {
                "title": "5. Receptor Structure and MyD88 Signaling",
                "content": """**Structure** `[CCP p300]`: extracellular **leucine-rich** domain; intracellular domain homologous with the **IL-1 receptor type I**, called the **toll/IL-1R (TIR) domain**.

**MyD88-dependent pathway (Figure 15-1)** `[CCP p300-p301]`

1. PAMP binds the TLR; **MyD88** associates with the receptor tail. (Mal is another adapter.)
2. MyD88 recruits **IRAK-4**, which phosphorylates **IRAK-1**.
3. **TRAF6** joins the IRAK complex, which leaves the receptor.
4. It forms a complex with **TAK1** (with TAB1 and TAB2); TAK1 is phosphorylated.
5. TAK1 activates two arms:
   - **IKK complex:** phosphorylates I-kappa B, freeing **NF-kappa B (p50/p65)** to enter the nucleus and switch on cytokine genes.
   - **MKK3/6:** phosphorylate **p38 MAPK**, which activates **AP-1**.
6. **p38** also phosphorylates RNA-binding proteins that **stabilize cytokine mRNA**, amplifying production.

**Full names** `[CCP p301]`: MyD88 = myeloid differentiation primary-response protein 88; IRAK = IL-1 receptor-associated kinase; TRAF6 = TNF receptor-associated factor-6; TAK1 = transforming growth factor-beta-activated kinase."""
            },
            {
                "title": "6. Branch Points and MAP Kinases",
                "content": """`[CCP p302]`

| Pathway | Adapter | Result |
|---|---|---|
| **MyD88-dependent** | MyD88 | IRAK, TRAF6, NF-kappa B; **essential for cytokine induction** |
| **MyD88-independent** | TIRAP, TRIF, TRAM | No IRAK; NF-kappa B with **delayed** kinetics; **interferon-beta** and IFN-dependent genes |

- **First branch point:** the receptor's cytoplasmic domain. **Second:** **TAK-1** (a MAPKKK), leading to **AP-1** (through MAPK) or **NF-kappa B** (through IKK).
- **Adapters:** MyD88 is common to all known TLRs; **MD-2** belongs only to TLR-4; **TIRAP (Mal)** serves TLR-2 and TLR-4 `[CCP p301-p302]`.
- **MAP kinases:** **ERK** mainly by growth factors and hormones; **JNK and p38** by environmental stress and inflammatory cytokines.
- Why one receptor uses several pathways is not fully understood: perhaps compensation, or specificity of the response."""
            },
            {
                "title": "7. Receptors on Periodontal Fibroblasts",
                "content": """- Gingival and PDL fibroblasts make **IL-1, IL-6 and IL-8** when stimulated by LPS of *P. gingivalis*, *P. intermedia* or *A. actinomycetemcomitans* `[CCP p300]`.
- **CD14** is the membrane receptor for common surface components such as LPS and peptidoglycan. Fibroblasts are generally **devoid** of it `[CCP p300]`.
- **Controversy:** some report activation through **soluble** CD14, others found **membrane** CD14 on gingival fibroblasts. Expression is heterogeneous; in PDL fibroblasts **5% to 22.9%** of cells were CD14 positive `[CCP p300-p301]`.
- Both types **constitutively** express TLR-2 and TLR-4. PDL cells express **more TLR-2**, and similar TLR-4 `[CCP p301]`.
- **Cementoblasts** express TLR-2, TLR-4 and CD14 `[CCP p301]`.
- Whether TLR-4 is specific for LPS and TLR-2 for peptidoglycan and lipoprotein is **controversial**; both can respond to LPS `[CCP p301]`."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- **Minutes** against **7 to 10 days** `[CCP p299]`.
- **TLR-4: LPS. TLR-5: flagellin. TLR-9: CpG DNA** `[CCP p300]`.
- **MyD88, IRAK, TRAF6, TAK1, NF-kappa B** `[CCP p301]`.
- **Ten** human TLRs `[CCP p300]`."""
            },
            {
                "title": "9. Must-Draw Diagram: TLR Signaling",
                "content": "Draw the cell membrane with TLR-2 and TLR-4 (with CD14 and MD-2), and TLR-9 with its DNA ligand; lead MyD88 to IRAK, TRAF6 and TAK1; split to NF-kappa B and to MKK3/6, p38 and AP-1; end at cytokine genes in the nucleus `[CCP p301]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Innate vs Acquired Immunity: Time Course",
                "headers": ["Feature", "Innate", "Acquired"],
                "rows": [
                    ["**Onset**", "Within minutes", "At least 7 to 10 days"],
                    ["**Specificity**", "Believed nonspecific; uses PRRs", "Specific"],
                    ["**Main agents**", "Cellular and humoral components", "T and B lymphocytes"],
                    ["**Source**", "CCP p299", "CCP p299"]
                ]
            },
            {
                "title": "TLR-2 vs TLR-4",
                "headers": ["Feature", "TLR-2", "TLR-4"],
                "rows": [
                    ["**General target**", "Gram-positive PAMPs", "Gram-negative PAMPs"],
                    ["**Ligands**", "Peptidoglycan, lipoproteins, atypical LPS, zymosan", "LPS, heat-shock proteins"],
                    ["**Oral examples**", "P. gingivalis LPS and fimbriae, treponemes", "A. actinomycetemcomitans and F. nucleatum LPS"],
                    ["**Special adapter**", "TIRAP (Mal)", "TIRAP (Mal) and MD-2"],
                    ["**Source**", "CCP p300-p302", "CCP p300-p302"]
                ]
            }
        ],
        "must_draw": "Toll-like receptor signaling from membrane to cytokine genes.",
        "viva_questions": [
            "How fast does innate immunity act? (Answer: Within minutes of invasion [CCP p299].)",
            "How long does acquired immunity need? (Answer: At least 7 to 10 days [CCP p299].)",
            "What are PAMPs? (Answer: Pathogen-associated molecular patterns, conserved structures shared among pathogens but not expressed by the host [CCP p300].)",
            "Why do PAMPs rarely mutate? (Answer: They have essential roles for the pathogen [CCP p300].)",
            "Where was toll first described? (Answer: In Drosophila, for dorsoventral development of the embryo [CCP p300].)",
            "How many human TLRs are known? (Answer: Ten to date [CCP p300].)",
            "What does TLR-4 recognize? (Answer: LPS and heat-shock proteins [CCP p300].)",
            "What does TLR-5 recognize? (Answer: Flagellin [CCP p300].)",
            "What does TLR-9 recognize? (Answer: CpG motifs of bacterial DNA [CCP p300].)",
            "Which TLR does P. gingivalis LPS prefer? (Answer: TLR-2 [CCP p300].)",
            "What is the TIR domain? (Answer: The intracellular domain shared by toll-like receptors and the IL-1 receptor [CCP p300].)",
            "Name the first adapter of the main pathway. (Answer: MyD88 [CCP p300-p302].)",
            "Which transcription factors are activated? (Answer: NF-kappa B and AP-1 [CCP p300].)",
            "What holds NF-kappa B back in the cytoplasm? (Answer: I-kappa B, until it is phosphorylated by the IKK complex [CCP p301].)",
            "What does p38 do besides activating AP-1? (Answer: It stabilizes cytokine mRNA through RNA-binding proteins [CCP p301].)",
            "What does the MyD88-independent pathway produce? (Answer: Interferon-beta, with delayed NF-kappa B activation [CCP p302].)",
            "Which periodontal fibroblast has more TLR-2? (Answer: The periodontal ligament fibroblast [CCP p301].)"
        ]
    },
    {
        "id": "etio_ch15_pamp_effects_on_cells",
        "title": "Effects of Microbial PAMPs on Periodontal Cells: Epithelium, Dendritic Cells, Fibroblasts, Osteoblasts & Leukocytes",
        "badge": "Short Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "11 min read",
        "key_points": [
            "Resident cells meet PAMPs first; the epithelial cell is the first type stimulated (CCP Reference, p302).",
            "Epithelial IL-8 calls neutrophils; ICAM-1 guides leukocytes to the pocket (CCP p302).",
            "P. gingivalis LPS downregulates ICAM-1 and IL-8, which helps it evade defense (CCP p302).",
            "Dendritic cells link innate and acquired immunity through MHC class II and co-stimulation (CCP p302).",
            "The fibroblast is the most abundant cell of the periodontium (CCP p303).",
            "Gingival fibroblasts and cementoblasts raise osteoprotegerin under LPS, a protective effect (CCP p303-p304).",
            "LPS makes osteoblasts release resorptive mediators and lowers osteoprotegerin (CCP p304).",
            "LPS can turn monocytes into osteoclasts even without osteoblasts (CCP p305)."
        ],
        "clinical_pearl": "The same bacterium can excite and silence the host. P. gingivalis LPS lowers IL-8 and ICAM-1, and its proteinases degrade TNF-alpha (CCP p302): quiet tissue does not mean harmless flora.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Short Essay (5 marks)

1. Role of resident cells of the periodontium in host defense. (Predicted)
2. Effect of bacterial lipopolysaccharide on periodontal cells. (Predicted)

### Brief Answers (2-3 marks)

1. Role of dendritic cells. (Predicted)
2. How does P. gingivalis evade the host? (Predicted)
3. Most abundant cell of the periodontium. (Predicted)

*Source: CCP Reference, Ch 15 (p302-p305).*"""
            },
            {
                "title": "2. General Principles",
                "content": """`[CCP p302]`

- PAMPs act on **resident** cells (present in health) and **nonresident** inflammatory cells.
- Exposure can cause cell death by **necrosis or apoptosis**, or release of mediators. These form a network of cytokines and chemokines whose main purpose is to **prevent sepsis**.
- Some PAMPs **inhibit** the host: a means of **evasion**. *P. gingivalis* proteinases **degrade TNF-alpha**."""
            },
            {
                "title": "3. Mediators by Cell Type",
                "content": """**Table 15-2** `[CCP p304]`

| Cell | PAMPs | Mediators or effects |
|---|---|---|
| **Epithelial cells** | LPS, fimbriae, glycoprotein, whole bacteria, cell wall extracts | IL-8, G-CSF, GM-CSF, beta-defensin-2, MMP-3, MMP-9 |
| **Dendritic cells** | Fimbriae, LPS, CpG DNA, DNA | IFN-alpha, IL-6, IL-8, IL-10, IL-12, TNF-alpha, GM-CSF |
| **Endothelial cells** | LPS, heat-shock proteins | IL-6, GM-CSF, ICAM-1 |
| **Gingival fibroblasts** | LPS, peptidoglycan, CpG DNA | IL-1 beta, IL-6, IL-8, TNF-alpha, PGE2, MCP-1 |
| **PDL fibroblasts** | LPS | IL-6, IL-8, MMP-13 |
| **Cementoblasts** | LPS | OPN, OCN, RANKL |
| **Macrophages** | LPS, CpG DNA | IL-1 alpha, IL-1 beta, IL-6, IL-12, TNF-alpha, MMP-1, NO |
| **Osteoblasts** | LPS | IL-1 beta, IL-6, TNF-alpha, RANKL, PGE2, NO, MMP-2, MMP-9 |
| **Neutrophils** | DNA | IL-8, chemotaxis, shedding of L-selectin |
| **Monocytes** | LPS, CpG DNA, fimbriae | IFN-gamma, IL-1 beta, IL-6, IL-8, IL-12, TNF-alpha, RANKL, PGE2 |
| **B lymphocytes** | CpG DNA, heat-stress proteins, cell sonicate extracts | IL-6, IL-10, IL-12, TNF-alpha, proliferation, antibody production |
| **T lymphocytes** | LPS, CpG DNA, peptidoglycan | IFN-beta, IL-4, IL-10, IL-13, inhibition of apoptosis |"""
            },
            {
                "title": "4. Epithelial, Dendritic and Endothelial Cells",
                "content": """**Epithelial cell: first to be stimulated** `[CCP p302]`

- Expresses **TLR-2 and TLR-9**.
- LPS of *A. actinomycetemcomitans* raises **ICAM-1**, ligand of **LFA-1**: leukocytes attach and migrate toward the pocket lumen.
- Makes **IL-8**, a neutrophil chemoattractant and activator. *P. gingivalis* LPS **lowers** both ICAM-1 and IL-8.
- Makes **MMPs**: direct tissue damage.

**Dendritic (Langerhans) cell: sentinel of innate immunity** `[CCP p302]`

- In epithelium and connective tissue. TLR-9 recognition starts **maturation**.
- Mature cells present antigen with **MHC class II** and make cytokines and co-stimulators (**CD40, CD54, CD80, CD86**), giving **Th1 or Th2** responses.
- Fimbriated *P. gingivalis* gives **Th1**; its LPS may shift to **Th2** (it activates TLR-2, not TLR-9).

**Endothelial cell** `[CCP p304]`

- Stimulated by IL-8, and directly by LPS through **TLR-4 and p38 MAPK**: **monocyte adhesion** rises.
- More **E-selectin, ICAM-1, VCAM-1**.
- Can present antigen (**MHC class I and II**) and induce IL-2, IL-4 and IFN-beta from T cells with **LFA-3**, but cannot by itself turn naive cells into Th1 effectors."""
            },
            {
                "title": "5. Macrophages, Fibroblasts and Cementoblasts",
                "content": """**Macrophage** `[CCP p302-p303]`: few in health; efficient **antigen-presenting cell** derived from blood monocytes. CpG DNA and LPS make it release cytokines, **MMP-1** and **nitric oxide**.

**Fibroblast: most abundant cell of the periodontium** `[CCP p303]`

| Feature | Gingival fibroblast | PDL fibroblast |
|---|---|---|
| **Alkaline phosphatase** | Not described | Present, like osteoblasts |
| **IL-8 after LPS** | Higher | Lower (reported to lack CD14) |
| **IL-8 after peptidoglycan** | Lower | Higher (more TLR-2) |
| **Other** | Adhesion molecules; more **OPG** under LPS | Proteinases that degrade soft and mineralized tissue |

- **Evasion:** the capsular polysaccharide of *A. actinomycetemcomitans* strain **Y4** inhibits IL-6 and IL-8 induction by LPS of the same organism. This may lean toward blocking bone resorption.

**Cementoblast** `[CCP p304]`: LPS **lowers RANKL** and raises **OPG and osteopontin**, through TLR-4 and possibly TLR-2. Possibly protects bone and root from resorption. (Table 15-2 lists RANKL among the mediators; the text says it is decreased.)"""
            },
            {
                "title": "6. Osteoblasts and Osteoclast Precursors",
                "content": """`[CCP p304]`

- LPS makes osteoblasts release **resorptive** mediators and **inhibits OPG**.
- *P. intermedia* LPS inhibits osteoblast **differentiation and mineralization**.
- LPS, CpG DNA and capsular polysaccharide of *A. actinomycetemcomitans* **promote osteoclast differentiation** of marrow cells.
- **Paradox:** without stromal cells and osteoblasts, LPS **inhibits** RANKL-induced differentiation (less M-CSF receptor and RANK). If precursors are first **primed with RANKL**, LPS increases differentiation **synergistically**, helped by TNF-alpha and PGE2."""
            },
            {
                "title": "7. Nonresident Cells",
                "content": """`[CCP p305]`

**Neutrophils:** respond to IL-8 and endothelial adhesion molecules; PAMPs also act directly through **TLR-2** (chemotaxis, L-selectin shedding, cytokines).

**Monocytes**

- Release cytokines, proliferate and adhere to endothelium.
- LPS turns them into **osteoclasts even without osteoblasts**; **RANKL** is thought central.
- Effects may need co-stimulation such as **GM-CSF**.
- With **IL-12**, *P. gingivalis* LPS raises **IFN-gamma** from T cells: **Th1**, cell-mediated, positive feedback.
- Without co-stimulation it induces **IL-10** instead, lowers IL-12 and shifts to **Th2**. Blocking MEK1 (ERK1/2) and PI3K reverses this.
- **MMP control:** p38 raises MMP-1; ERK1/2 regulated MMP-1 and MMP-9 in one study.
- *P. gingivalis* LPS potently induces **IL-1 receptor antagonist**, which may restrain destruction.

**B lymphocytes:** lack TLR-4 but express **TLR-9**; CpG DNA causes proliferation, antibody production and co-stimulators (MHC class II, CD80, CD86), and IL-12 with co-stimulation.

**T lymphocytes**

- Usually activated through other cells. LPS can act directly, depending on species and strain and on monocytes and soluble co-stimulation.
- *E. coli* LPS: **IFN-gamma** from CD4+ and CD8+ cells. *P. gingivalis* LPS: more **Th2** cytokines.
- No difference in proliferation between naive and memory CD4+ cells.
- **CpG DNA** inhibits CD4+ **apoptosis**; peptidoglycan and LPS do not."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- First cell stimulated: **epithelial**. Most abundant: **fibroblast** `[CCP p302-p303]`.
- **IL-8** calls neutrophils `[CCP p302]`.
- B cells: **TLR-9 yes, TLR-4 no** `[CCP p305]`.
- **IL-12 gives Th1; IL-10 gives Th2** `[CCP p305]`."""
            },
            {
                "title": "9. Must-Draw Diagram: PAMPs Acting on Periodontal Cells",
                "content": "Draw biofilm on the tooth, the epithelium sending IL-8 to neutrophils in a vessel, a dendritic cell presenting to a T cell, a macrophage and fibroblast releasing cytokines and MMPs, and an osteoblast sending RANKL to an osteoclast on bone `[CCP p303]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Gingival vs PDL Fibroblasts Under Bacterial Challenge",
                "headers": ["Feature", "Gingival fibroblast", "PDL fibroblast"],
                "rows": [
                    ["**CD14**", "Disputed; some express it", "Reported to lack it; 5% to 22.9% positive in one study"],
                    ["**TLR-2**", "Lower", "Higher"],
                    ["**IL-8 after LPS**", "Higher", "Lower"],
                    ["**IL-8 after peptidoglycan**", "Lower", "Higher"],
                    ["**Alkaline phosphatase**", "Not described", "Present"],
                    ["**Source**", "CCP p301, p303", "CCP p301, p303"]
                ]
            },
            {
                "title": "Th1 vs Th2 Drive by P. gingivalis Components",
                "headers": ["Feature", "Toward Th1", "Toward Th2"],
                "rows": [
                    ["**Stimulus**", "Fimbriated organism; LPS with IL-12", "LPS without co-stimulation"],
                    ["**Key cytokines**", "IL-12, IFN-gamma", "IL-10"],
                    ["**Immunity**", "Cell mediated", "Not stated here"],
                    ["**Source**", "CCP p302, p305", "CCP p302, p305"]
                ]
            }
        ],
        "must_draw": "Biofilm PAMPs acting on epithelial, dendritic, connective tissue and bone cells.",
        "viva_questions": [
            "Which cell is first stimulated by PAMPs? (Answer: The epithelial cell [CCP p302].)",
            "What does epithelial IL-8 do? (Answer: It attracts and activates neutrophils [CCP p302].)",
            "What is the ligand of LFA-1? (Answer: ICAM-1 [CCP p302].)",
            "How does P. gingivalis LPS affect ICAM-1 and IL-8? (Answer: It downregulates both [CCP p302].)",
            "What do P. gingivalis proteinases do to TNF-alpha? (Answer: They degrade it [CCP p302].)",
            "What is the role of dendritic cells? (Answer: They are sentinels that present antigen with MHC class II and activate T cells [CCP p302].)",
            "Name the co-stimulatory molecules of dendritic cells. (Answer: CD40, CD54, CD80 and CD86 [CCP p302].)",
            "What is the most abundant cell of the periodontium? (Answer: The fibroblast [CCP p303].)",
            "Which fibroblast has alkaline phosphatase activity? (Answer: The periodontal ligament fibroblast [CCP p303].)",
            "How do cementoblasts respond to LPS? (Answer: They lower RANKL and raise osteoprotegerin and osteopontin [CCP p304].)",
            "How do osteoblasts respond to LPS? (Answer: They release resorptive mediators and reduce osteoprotegerin [CCP p304].)",
            "Which adhesion molecules rise on endothelium? (Answer: E-selectin, ICAM-1 and VCAM-1 [CCP p304].)",
            "Can monocytes become osteoclasts without osteoblasts? (Answer: Yes, LPS can induce it [CCP p305].)",
            "Which TLR do B cells lack? (Answer: TLR-4; they express TLR-9 [CCP p305].)",
            "Which cytokine drives a Th1 response? (Answer: IL-12, through IFN-gamma [CCP p305].)",
            "Which PAMP inhibits CD4+ apoptosis? (Answer: CpG DNA [CCP p305].)"
        ]
    },
    {
        "id": "etio_ch15_bone_destruction_rankl",
        "title": "Molecular Basis of Bone Destruction: LPS, Cytokines, RANKL-RANK-OPG, Rheumatoid Arthritis Link & Therapeutic Targets",
        "badge": "10-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "12 min read",
        "key_points": [
            "LPS raises osteoblastic RANKL, IL-1, PGE2 and TNF-alpha, all of which drive osteoclasts (CCP Reference, p305).",
            "RANKL binds RANK on osteoclast precursors; osteoprotegerin is the soluble decoy receptor (CCP p308-p309).",
            "Active osteoclast formation also requires M-CSF (CCP p308).",
            "IL-1 with TNF: IL-1 activity doubles, TNF or lymphotoxin activity rises 100-fold (CCP p307).",
            "C-reactive protein is twofold in periodontal or cardiovascular disease and threefold in both (CCP p307).",
            "Periodontitis and rheumatoid arthritis share high cytokines and MMPs with low TIMPs (CCP p306).",
            "Pyridinoline cross-links are markers of collagen resorption (CCP p307-p308).",
            "Targets of therapy: osteoclast formation, RANKL, MMPs, IL-1 and TNF, NF-kappa B and p38 (CCP p309)."
        ],
        "clinical_pearl": "RANKL opens the lock, RANK is the lock, osteoprotegerin blocks the key. A low OPG or a high RANKL both end in bone loss (CCP p308-p309).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe the molecular mechanism of bone destruction in periodontal disease. (Predicted)

### Short Essay (5 marks)

1. RANKL-RANK-OPG system. (Predicted)
2. Similarities between periodontitis and rheumatoid arthritis. (Predicted)
3. Therapeutic strategies against bone resorption. (Predicted)

### Brief Answers (2-3 marks)

1. What is osteoprotegerin? (Predicted)
2. Name four stimulators of bone resorption. (Predicted)
3. What are gingipains? (Predicted)

*Source: CCP Reference, Ch 15 (p305-p309).*"""
            },
            {
                "title": "2. LPS-Mediated Bone Destruction",
                "content": """- *P. gingivalis* LPS is considered a **key factor** in periodontitis `[CCP p305]`.
- It sets off **recruitment** of inflammatory cells, **prostanoids and cytokines**, **lytic enzymes** and **osteoclast activation** `[CCP p305]`.
- LPS raises osteoblastic **RANKL, IL-1, PGE2, TNF-alpha**: each increases osteoclast activity, viability and differentiation `[CCP p305]`.
- **Experiment** `[CCP p305]`: LPS injected interproximally in rats **three times a week for 8 weeks** gave severe horizontal and vertical bone loss with generalized furcation lesions on microCT.

**Bone-remodeling cycle (Figure 15-4), about 3 months** `[CCP p306]`

1. **Pre-osteoclasts** are recruited and become active **osteoclasts**, which dig **resorption pits**.
2. Transient **mononuclear cells** replace them.
3. By **coupling**, **pre-osteoblasts** are recruited, become matrix-secreting **osteoblasts** and form bone.
4. Some are trapped in the matrix as **osteocytes**."""
            },
            {
                "title": "3. The Inflammatory Response",
                "content": """**Sequence** `[CCP p306]`

1. More **blood flow** and **vascular permeability**.
2. **Neutrophils** cross the pocket lining: first line, nonspecific, acute.
3. **Monocytes/macrophages, T cells, B cells**: modulate the response.
4. Mediators: **anaphylatoxins**, **kinins**, **leukotrienes, prostaglandins, neuropeptides**.

**Cytokine balance** `[CCP p306]`

| Group | Members |
|---|---|
| **Early response** | IL-1 alpha, IL-1 beta, IL-6, TNF-alpha |
| **Other proinflammatory** | LIF, IFN-gamma, oncostatin M, CNTF, TGF-beta, GM-CSF, IL-11, IL-12, IL-17, IL-18, IL-8, other chemokines, neuromodulatory factors |
| **Antiinflammatory** | IL-4, IL-10, IL-13, IL-16, IFN-alpha, TGF-beta, IL-1ra, GM-CSF, soluble TNF and IL-6 receptors |

- TGF-beta and GM-CSF appear in **both** printed lists.

**Acute-phase response** `[CCP p307]`: macrophage TNF-alpha, IL-1 and IL-6 raise **C-reactive protein (CRP)** and **mannose-binding protein**, natural activators of complement.

- CRP: **twofold** in periodontal **or** cardiovascular disease, **threefold** in both.
- Periodontal treatment lowers **CRP and IL-6** and may improve the systemic condition."""
            },
            {
                "title": "4. TNF-Alpha and IL-1",
                "content": """**TNF-alpha** `[CCP p307]`: from activated monocytes/macrophages and T lymphocytes.

| Receptor | Site | Effect |
|---|---|---|
| **TNF-R1 (p55)** | Many cell types | **Upregulates** inflammation |
| **TNF-R2 (p75)** | Endothelium and hematopoietic cells | Appears to **dampen** it |

- Blocking TNF-alpha inhibits **osteoclast formation**. High TNF is found in GCF in periodontitis and synovial fluid in rheumatoid arthritis.

**IL-1** `[CCP p307]`

- Raised in diseased sites; correlates with **probing depth and attachment loss**.
- **Synergy:** IL-1 with TNF or lymphotoxin **doubles** the resorbing activity of IL-1 and raises that of TNF or lymphotoxin **100-fold**.
- Therapy lowers **IL-1 beta and TNF-alpha**.

**Why some people lose more bone** `[CCP p307]`: cytokine hyperresponsiveness from **single-nucleotide polymorphisms**, which vary between racial and ethnic groups (see Ch 11)."""
            },
            {
                "title": "5. Tissue Destruction and Its Markers",
                "content": """- Destruction is **initiated by bacteria**, mainly LPS, but **propagated by the host** `[CCP p307]`.
- Bacterial enzymes: hyaluronidases, collagenases, proteases. ***P. gingivalis* gingipains** (Arg- and Lys-specific cysteine proteinases) are key virulence factors `[CCP p307]`.
- Other *P. gingivalis* factors: cytoplasmic membranes, peptidoglycans, outer membrane proteins, LPS, capsules, fimbriae `[CCP p307]`.
- Host proteases break collagen and open **inroads for leukocytes** `[CCP p307]`.
- **Markers** `[CCP p307-p308]`: collagen cross-links **hydroxylysylpyridinoline (HP, pyridinoline)** and **lysylpyridinoline (LP, deoxypyridinoline)**. LP is most prominent in **bone and dentin**. Both rise when collagen is resorbed.
- **MMPs outweigh** their inhibitors `[CCP p308]`.
- **Course** `[CCP p308-p309]`: attachment lost, epithelium migrates apically, pocket deepens, osteoclasts act, plaque and anaerobes increase, tooth is finally lost."""
            },
            {
                "title": "6. RANKL, RANK and Osteoprotegerin",
                "content": """`[CCP p308-p309]`

| Molecule | What it is | Action |
|---|---|---|
| **RANKL** | Receptor activator of NF-kappa B ligand; **TNF ligand family**; on stromal cells, osteoblasts, T cells | Binds RANK: proliferation and differentiation to osteoclasts, **less apoptosis** |
| **RANK** | Receptor on osteoclasts and precursors | Receives the signal |
| **OPG** | **Soluble decoy receptor** from osteoblasts, marrow stromal and other cells | Blocks RANKL from RANK: **less resorption** |

- **M-CSF** is also required, with **cell-to-cell contact** between monocyte/macrophage precursors and osteoblasts, stromal cells, T and B cells.
- Hormones and cytokines that enhance osteoclasts: **PTH, calcitriol, PTH-related protein, PGE2, thyroxine, IL-11**.
- *A. actinomycetemcomitans* raises **RANKL on CD4+ T cells**: bone loss. Similar excess occurs in rheumatoid arthritis and osteoporosis.

**Table 15-4: mediators of bone resorption** `[CCP p307]`

| Stimulators | Inhibitors |
|---|---|
| IL-1, IL-6, TNF | Interferon-gamma |
| Parathyroid hormone, PTH-related protein | Osteoprotegerin |
| Prostaglandin E2 | Estrogens |
| M-CSF | Androgens |
| RANK, RANK ligand | Calcitonin |
| 1,25-dihydroxyvitamin D3 | Cyclosporin |"""
            },
            {
                "title": "7. Periodontitis and Rheumatoid Arthritis",
                "content": """**Table 15-3** `[CCP p306]`

| Feature | Periodontal disease | Rheumatoid arthritis |
|---|---|---|
| **IL-1, IL-6, TNF-alpha** | High | High |
| **MMPs** | High | High |
| **TIMPs** | Low | Low |
| **PGE2** | Present | Present |
| **Inflammatory infiltrate** | Present | Present |
| **Active osteoclast** | Present | Present |
| **C-reactive protein** | Elevated | Elevated |
| **NSAID effect** | Reported | Reported |

- Both are bone-destructive. Rheumatoid arthritis shows **remission and exacerbation** `[CCP p306]`."""
            },
            {
                "title": "8. Therapeutic Strategies",
                "content": """**Figure 15-6: agents against resorption** `[CCP p309]`

| Agent | Point of action |
|---|---|
| **NSAIDs, p38 inhibitors, NF-kappa B inhibitors** | Block hematoprogenitor cells becoming pre-osteoclasts |
| **OPG, anti-RANKL antibody** | Block RANKL-RANK interaction |
| **Estrogen, SERMs** | Lower osteoclast activity; may promote apoptosis |
| **Bisphosphonates** | Promote osteoclast apoptosis |
| **Chemically modified tetracyclines** (such as doxycycline) | Less protease breakdown of organic matrix |
| **Anti-integrins** | Block first osteoclast adhesion to matrix |

- **Low-dose doxycycline** (an MMP inhibitor) is used with root planing or surgery; diabetic and refractory patients benefited. (CCP prints "systemic MMP administration" here; MMP **inhibitor** is evidently meant.)
- **Soluble IL-1 and TNF antagonists**, given locally: encouraging in nonhuman primates. **Gene therapy vectors** may lengthen delivery.
- **NF-kappa B and p38 inhibitors** are being developed: they act before gene expression or mRNA stability `[CCP p308-p309]`.
- Clinical use is in Ch 53, Host Modulation Agents."""
            },
            {
                "title": "9. Viva Pearls & Rapid Review",
                "content": """- **RANKL up or OPG down = bone loss** `[CCP p308-p309]`.
- **100-fold** synergy of TNF with IL-1 `[CCP p307]`.
- CRP **2 times**, then **3 times** `[CCP p307]`.
- **R1 rouses, R2 restrains** (TNF receptors) `[CCP p307]`."""
            },
            {
                "title": "10. Must-Draw Diagram: RANKL, RANK and OPG",
                "content": "Draw LPS above an osteoblast or stromal cell and a T cell, each carrying RANKL; a precursor cell with RANK receiving RANKL and M-CSF; an arrow to a multinucleated osteoclast in its pit; and OPG capturing RANKL `[CCP p308]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "RANKL vs Osteoprotegerin",
                "headers": ["Feature", "RANKL", "Osteoprotegerin"],
                "rows": [
                    ["**Nature**", "Ligand of the TNF family", "Soluble decoy receptor"],
                    ["**Made by**", "Stromal cells, osteoblasts, T cells", "Osteoblasts, marrow stromal cells, others"],
                    ["**Effect on bone**", "Osteoclasts form and survive", "Osteoclast formation blocked"],
                    ["**Effect of LPS on osteoblasts**", "Raised", "Lowered"],
                    ["**Source**", "CCP p304-p308", "CCP p304, p308-p309"]
                ]
            },
            {
                "title": "TNF Receptor 1 vs TNF Receptor 2",
                "headers": ["Feature", "TNF-R1 (p55)", "TNF-R2 (p75)"],
                "rows": [
                    ["**Distribution**", "Multiple cell types", "Endothelial and hematopoietic cells"],
                    ["**Effect**", "Upregulates inflammation", "Appears to dampen it"],
                    ["**Source**", "CCP p307", "CCP p307"]
                ]
            }
        ],
        "must_draw": "RANKL, RANK and osteoprotegerin control of osteoclast formation.",
        "viva_questions": [
            "What is RANKL? (Answer: Receptor activator of NF-kappa B ligand, a TNF family member essential for osteoclast formation [CCP p308].)",
            "Where is RANK found? (Answer: On osteoclasts and their precursors [CCP p308].)",
            "What is osteoprotegerin? (Answer: A soluble decoy receptor that stops RANKL from binding RANK [CCP p308-p309].)",
            "Which other factor is required for osteoclast formation? (Answer: M-CSF [CCP p308].)",
            "Which osteoblastic products does LPS raise? (Answer: RANKL, IL-1, PGE2 and TNF-alpha [CCP p305].)",
            "How long is the bone-remodeling cycle? (Answer: About 3 months [CCP p306].)",
            "Name four stimulators of bone resorption. (Answer: IL-1, TNF, PGE2 and parathyroid hormone [CCP p307].)",
            "Name four inhibitors of bone resorption. (Answer: Osteoprotegerin, interferon-gamma, estrogens and calcitonin [CCP p307].)",
            "What is the synergy of IL-1 and TNF? (Answer: IL-1 activity doubles and TNF activity rises 100-fold [CCP p307].)",
            "Which TNF receptor promotes inflammation? (Answer: TNF-R1, p55 [CCP p307].)",
            "How high is CRP in patients with both periodontal and cardiovascular disease? (Answer: Threefold above those with neither [CCP p307].)",
            "Give three features common to periodontitis and rheumatoid arthritis. (Answer: High cytokines, high MMPs with low TIMPs, and active osteoclasts [CCP p306].)",
            "What are gingipains? (Answer: Arg- and Lys-specific cysteine proteinases of P. gingivalis [CCP p307].)",
            "Which collagen cross-link is prominent in bone and dentin? (Answer: Lysylpyridinoline [CCP p308].)",
            "How do bisphosphonates act? (Answer: They promote osteoclast apoptosis [CCP p309].)",
            "How do anti-integrins act? (Answer: They block initial osteoclast adhesion to the matrix [CCP p309].)"
        ]
    }
]
