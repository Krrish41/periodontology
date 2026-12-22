# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 4, Etiology of Periodontal Diseases
Chapter 11 Genetic Factors Associated with Periodontal Disease (CCP Reference, PDF pages 233-246; references to p248)
with the genetic lines of ECP Reference (PDF pages 311, 330, 593). ECP has no separate chapter on genetics.

Essay topics:

1. Genetic Terms and Study Designs
2. Aggressive Periodontitis: Inherited Disorders, Segregation and Linkage Studies
3. Association Studies: HLA Antigens, Interleukin-1 and Other Polymorphisms
4. Chronic Periodontitis: Family and Twin Studies, Clinical Implications and Future
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. Neither book prints review questions for this chapter in these pages, so all the questions below are predicted."""

CHAPTERS = [
    {
        "id": "etio_ch11_genetic_study_designs",
        "title": "Genetic Basis of Periodontal Disease: Terms, Segregation Analysis, Twin Studies, Linkage & Association Studies",
        "badge": "10-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "12 min read",
        "key_points": [
            "Periodontitis is multifactorial: genes and environment both act (CCP Reference, p234, p246).",
            "In monogenic disease genes are causative; in multifactorial disease they are susceptibility genes, or more correctly susceptibility alleles (CCP p234).",
            "Genotype is the genetic composition; phenotype is the collection of traits (CCP p234).",
            "Segregation analysis finds the best-fitting model of inheritance but cannot separate genes from unmeasured environmental causes (CCP p235).",
            "Monozygotic twins are genetically identical; dizygotic twins share on average 50% of genes by descent (CCP p235).",
            "Heritability is the proportion of phenotypic variation attributed to genetic variation; it applies to populations, not individuals (CCP p235).",
            "The LOD score is the statistic for linkage; linkage is detected within 20 to 30 centimorgans (CCP p235).",
            "Association studies compare allele frequency in cases and controls; an association need not mean a biologic link (CCP p236)."
        ],
        "clinical_pearl": "A heritability of 50% does not mean that the child of an affected parent has a 50% chance of disease. It means half of the variance in that population is genetic (CCP p235).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss the role of genetic factors in periodontal disease. (Predicted; needs all four topics of this chapter.)

### Short Essay (5 marks)

1. Twin studies. (Predicted)
2. Segregation, linkage and association studies. (Predicted)

### Brief Answers (2-3 marks)

1. Define heritability. (Predicted)
2. What is linkage disequilibrium? (Predicted)
3. Genotype and phenotype. (Predicted)
4. What is a LOD score? (Predicted)"""
            },
            {
                "title": "2. Why Genetics Matters",
                "content": """- Periodontitis was thought to be strictly environmental, but environment explains only **part** of the variability `[CCP p233]`.
- In the natural history study of **Loe**, with poor hygiene and no dental care, some people developed disease rapidly and others little or none `[CCP p233]`.
- The specific role of genes in susceptibility remains **largely unknown** `[CCP p233]`.
- Critics may say every disease has some genetic variation. So two further questions count: (1) **which alleles** have a measurable effect, (2) whether prevention, diagnosis or treatment can be **improved** by knowing them `[CCP p234-p235]`.

**Names** `[CCP p233]`: since the **1999** scheme, localized and generalized **juvenile** periodontitis are localized and generalized **aggressive** periodontitis. **Chronic** periodontitis is slow or moderately progressing disease; "adult periodontitis" meant patients **35 years or older**. Most studies here used the older age limits."""
            },
            {
                "title": "3. Genetic Terms",
                "content": """`[CCP p233-p235]`

| Term | Meaning |
|---|---|
| **Genome** | More than **3 billion** base pairs in **22** pairs of autosomes and two sex chromosomes; about **25,000-35,000** genes |
| **Gene** | Sequence of bases in noncontiguous segments called **exons**, the template for polypeptides |
| **Genotype** | Genetic composition of an organism |
| **Phenotype** | Collection of traits; results from genes **and** environment |
| **Locus** | Specific location on a chromosome |
| **Allele** | Variation in the nucleotide sequence at a locus |
| **Homozygous, heterozygous** | Identical, or different, alleles on homologous chromosomes |
| **Monogenic, oligogenic, polygenic** | One, several, or many genes |
| **Multifactorial** | Genetic plus environmental factors; most common diseases |
| **Genetic marker** | Any gene or sequence that can be mapped to a location |
| **Dominant allele** | Determines the phenotype in a heterozygote |
| **Recessive allele** | Determines it only when present at both loci |

**Penetrance** `[CCP p235]`
> "Penetrance refers to the probability that a particular phenotype will result from a genotype."

- **Naming a locus:** p = short arm (petite), q = long arm. **11q23** is chromosome 11, long arm, second region, third band `[CCP p234]`.
- **Environmental risk factors:** gram-negative anaerobes, smoking, poor oral hygiene. Carriers of susceptibility alleles develop disease **only** when exposed `[CCP p234]`."""
            },
            {
                "title": "4. Segregation Analyses",
                "content": """- **Method:** the observed pattern in **families** is compared with that expected under several models, and the **best fit** is chosen `[CCP p235]`.
- Transmission depends on: **autosome or sex chromosome**; **dominant or recessive**; **fully or partially penetrant**.
- **Power** depends on number and composition of families and on **heterogeneity** (different causes of the same disease), which it resolves poorly.
- **Limit:** it cannot tell genetic effects from unmeasured environment, such as **transmission of organisms within families**.
- **ECP glossary** puts the twin design first under this heading and then: "The observed pattern of disease in families is compared with patterns expected under various models of inheritance." `[ECP p593]` CCP treats twin studies as a **separate** design."""
            },
            {
                "title": "5. Twin Studies and Heritability",
                "content": """**Heritability** `[CCP p235]`
> "the proportion of phenotypic variation attributed to genetic variation"

- **Classic design:** reared-together **monozygotic (MZ)** and **dizygotic (DZ)** twins.
- **Present or absent traits:** a genetic effect is inferred when the **positive concordance rate** (pairs with both twins affected) is greater in MZ than DZ.
- **Continuous measures** (probing depth, attachment loss): **intraclass correlations**.
- **MZ twins reared apart** give a more powerful design, but are scarce. They still share the womb and often culture, which may **inflate** heritability.
- **Very large samples** are needed for precision. Heritability belongs to a **population** in a particular range of environments."""
            },
            {
                "title": "6. Linkage and Association Studies",
                "content": """**Principle** `[CCP p235]`: in meiosis two random alleles are passed on together **50%** of the time. Alleles that lie **close** tend to segregate together: they are **linked**. Recombination (crossover) is proportional to distance.

**Linkage study**

- Uses **families (pedigrees)** with several affected members.
- Needs: mode of inheritance, marker allele frequency, penetrance.
- Statistic: **logarithm of the odds (LOD) score**, the likelihood of linked versus not linked at a given recombination rate (theta).
- Works within **20-30 centimorgans**; 1 cM is about **1 million** bases. **Fine marker mapping** then narrows the region.

**Association study (linkage disequilibrium)** `[CCP p236]`

- Same marker allele linked to disease in **multiple families**. Compares allele frequency in **cases and controls** from one population.
- False associations come from: an **environmental** component, unrecognized **racial or ethnic** difference, or **chance**.
- True linkage disequilibrium means the two alleles lie **very close**.
- **Worked figure:** a haplotype on **70%** of disease chromosomes but **25%** of normal ones shows linkage disequilibrium.
- "High-risk" alleles may be specific to an **environment**: a low-response allele matters only where the pathogen is present."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- **MZ 100%, DZ 50%** shared genes `[CCP p235]`.
- **Families** for linkage, **cases and controls** for association `[CCP p235-p236]`.
- **LOD** = logarithm of the odds `[CCP p235]`.
- Susceptibility allele plus environment gives disease `[CCP p234]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Four Genetic Study Designs",
                "content": "Draw four boxes: a pedigree for segregation, MZ and DZ twin pairs, a chromosome with a marker close to the disease allele for linkage, and case and control groups with allele frequencies for association `[CCP p235-p236]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Linkage vs Association Studies",
                "headers": ["Feature", "Linkage study", "Association study"],
                "rows": [
                    ["**Subjects**", "Families with several affected members", "Cases and controls from one population"],
                    ["**Compares**", "Marker and disease passing together", "Allele frequencies"],
                    ["**Statistic or idea**", "LOD score", "Linkage disequilibrium"],
                    ["**Range or limit**", "Within 20-30 centimorgans", "Chance, race and environment can mislead"],
                    ["**Source**", "CCP p235", "CCP p235-p236"]
                ]
            },
            {
                "title": "Monogenic vs Multifactorial Disease",
                "headers": ["Feature", "Monogenic disease", "Multifactorial disease"],
                "rows": [
                    ["**Example**", "Huntington's disease", "Periodontitis"],
                    ["**Genes are called**", "Causative", "Susceptibility genes or alleles"],
                    ["**Effect of the gene**", "Almost everyone with it is affected", "Disease only with a harmful environment"],
                    ["**Environment**", "Minor role", "Major role"],
                    ["**Source**", "CCP p234", "CCP p234"]
                ]
            }
        ],
        "must_draw": "Four genetic study designs: segregation, twin, linkage and association.",
        "viva_questions": [
            "Is periodontitis a genetic disease? (Answer: It is multifactorial, with both genetic and environmental factors [CCP p234, p246].)",
            "Define genotype and phenotype. (Answer: Genotype is the genetic composition; phenotype is the collection of traits [CCP p234].)",
            "What is an allele? (Answer: A variation in the nucleotide sequence at a locus [CCP p234].)",
            "What does 11q23 mean? (Answer: Chromosome 11, long arm, second region, third band [CCP p234].)",
            "What is penetrance? (Answer: The probability that a particular phenotype will result from a genotype [CCP p235].)",
            "What is segregation analysis? (Answer: Comparison of the family pattern of disease with patterns expected under models of inheritance [CCP p235; ECP p593].)",
            "What is its chief weakness? (Answer: It cannot separate genetic effects from unmeasured environmental causes [CCP p235].)",
            "How many genes do dizygotic twins share? (Answer: On average 50% by descent [CCP p235].)",
            "Define heritability. (Answer: The proportion of phenotypic variation attributed to genetic variation [CCP p235].)",
            "What is the concordance rate? (Answer: The percentage of twin pairs in which both twins are affected [CCP p235].)",
            "What does the LOD score measure? (Answer: The likelihood that marker and disease alleles are linked versus not linked [CCP p235].)",
            "How long is one centimorgan? (Answer: About 1 million nucleotide bases in humans [CCP p235].)",
            "What is linkage disequilibrium? (Answer: Allelic association, when the same marker allele is linked to disease in multiple families [CCP p235].)",
            "Why may an association be false? (Answer: Environment, ethnic difference between cases and controls, or chance [CCP p236].)",
            "Why did adult periodontitis become chronic periodontitis? (Answer: The 1999 scheme bases diagnosis mainly on rate of progression, not age of onset [CCP p233].)"
        ]
    },
    {
        "id": "etio_ch11_aggressive_inherited_disorders",
        "title": "Genetics of Aggressive Periodontitis: Inherited Disorders, Papillon-Lefevre Syndrome, Segregation & Linkage Studies",
        "badge": "10-Mark Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "12 min read",
        "key_points": [
            "Several inherited disorders carry aggressive periodontitis; they affect phagocytes, epithelia, connective tissue or teeth (CCP Reference, p237).",
            "Papillon-Lefevre syndrome is autosomal recessive, from cathepsin C mutations on chromosome 11, with palmoplantar hyperkeratosis (CCP p237).",
            "Leukocyte adhesion deficiency type I is a defect of CD18; type II of CD15 (CCP p237).",
            "Hypophosphatasia: alkaline phosphatase gene mutation, cementum hypoplasia and premature loss of primary teeth (CCP p237).",
            "Aggressive periodontitis aggregates in families, but clustering alone does not prove a genetic basis (CCP p238).",
            "Segregation studies disagree: recessive in Finland, dominant in the largest United States study (CCP p239).",
            "Linkage has been reported to 4q11-13 and 1q25 (CCP p240).",
            "Even in Papillon-Lefevre syndrome destruction can be arrested by eliminating A. actinomycetemcomitans (CCP p237)."
        ],
        "clinical_pearl": "Young child, pockets and loose primary teeth: look at the palms and soles. Hyperkeratosis points to Papillon-Lefevre syndrome (CCP p237-p238).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss the genetic basis of aggressive periodontitis. (Predicted)

### Short Essay (5 marks)

1. Papillon-Lefevre syndrome. (Predicted)
2. Genetic disorders associated with periodontitis. (Predicted)
3. Leukocyte adhesion deficiency. (Predicted)

### Brief Answers (2-3 marks)

1. Gene defect in Papillon-Lefevre syndrome. (Predicted)
2. Defect in Chediak-Higashi syndrome. (Predicted)
3. Dental findings in hypophosphatasia. (Predicted)"""
            },
            {
                "title": "2. Why the Search Is Difficult",
                "content": """`[CCP p236]`

1. **Etiologic heterogeneity:** several causes, genetic and nongenetic, for the same disease.
2. **Genetic heterogeneity:** different genetic mechanisms reach the same clinical endpoint.
3. Most studies lack **statistical power**.
4. Diagnosis is **clinical and radiographic**, while immunologic and microbiologic features vary within one diagnosis."""
            },
            {
                "title": "3. Inherited Disorders With Aggressive Periodontitis",
                "content": """**Table 11-1** `[CCP p237]`

| Disorder | Protein or tissue defect |
|---|---|
| **Leukocyte adhesion deficiency type I** | **CD18** (beta-2 integrin chain of the LFA molecule) |
| **Leukocyte adhesion deficiency type II** | **CD15** (neutrophil ligand for E and P selectins); inborn error in **fucose** metabolism |
| **Acatalasia** | **Catalase** enzyme |
| **Chronic and cyclic neutropenias** | Unknown |
| **Chediak-Higashi syndrome** | Abnormal vesicle transport to and from neutrophil **lysosomes**; lysosomal trafficking regulator gene |
| **Ehlers-Danlos syndrome types IV and VIII** | **Type III collagen** in type IV; unknown in type VIII |
| **Papillon-Lefevre syndrome** | **Cathepsin C** (dipeptidyl aminopeptidase I) |
| **Hypophosphatasia** | Tissue-nonspecific **alkaline phosphatase** |
| **Trisomy 21** | Multiple; critical region at least 5 Mb long |
| **Prepubertal periodontitis (nonsyndromic)** | **Cathepsin C** |
| **Kindler syndrome** | Actin-extracellular matrix linkage; loss of function in **KIND-1** |

- Patients with phagocyte defects usually have **systemic infections** as well. Many, but not all, prepubertal periodontitis patients have a phagocyte defect."""
            },
            {
                "title": "4. Three Disorders in Detail",
                "content": """**Papillon-Lefevre syndrome (PLS)** `[CCP p237-p238]`

- Rare, **autosomal recessive**. **Palmoplantar hyperkeratosis** and aggressive periodontitis of **primary and secondary** dentitions shortly after eruption. Elbows and knees may be affected.
- Gene: cathepsin C at **11q14-q21**. Cathepsin C is a **cysteine protease** of epithelium and neutrophils that degrades proteins and activates **proenzymes**.
- Patients lack virtually all activity: **homozygotes**, or **compound heterozygotes** (a different mutation from each parent). A late-onset patient without the mutation suggests other causes.
- Destruction stops when ***A. actinomycetemcomitans*** is eliminated: it is a **specific infection in a highly susceptible host**.
- A **Jordanian family** with nonsyndromic prepubertal periodontitis was homozygous for a cathepsin C mutation. Others see prepubertal periodontitis as heterogeneous, in some families a **partially penetrant** PLS.

**Leukocyte adhesion deficiency (LAD)** `[CCP p237-p239]`

- Leukocytes must **adhere** to and cross the vessel wall. Three adhesion molecules share a **beta subunit, CD18**, each with its own alpha subunit (**CD11a, b or c**).
- **Homozygotes:** marked loss of molecules, recurrent infections (middle ear, tongue, perirectal) and prepubertal periodontitis.
- **Heterozygotes:** about **half** expression, adherence usually normal; possible raised risk of adult-onset disease.
- ECP names LAD type I as an added risk factor in the **prognosis** of aggressive periodontitis `[ECP p311]`.

**Hypophosphatasia** `[CCP p237]`

- Alkaline phosphatase gene at **1p36.1-p34**; dominant and recessive forms. Abnormal bone mineralization, skeletal anomalies, **cementum hypoplasia**.
- Infantile form usually **fatal**; milder forms in children and adults. **Premature loss of primary** and occasionally permanent teeth."""
            },
            {
                "title": "5. Segregation Analyses",
                "content": """**Family clustering** `[CCP p238]`: suggests but does not prove a genetic basis. Localized and generalized forms occur in the **same family**, and different forms follow one another in the **same person**, so they may share genetic risk factors.

**Table 11-2** `[CCP p239]`

| Group | Families (individuals) | Favored model | Comment |
|---|---|---|---|
| Caucasian and African American | 19 (88) | **X-linked dominant** | Few males; penetrance 75% |
| Finnish | 31 (158) | **Autosomal recessive** | Genetic ratio 0.26 (complete), 0.17 (very incomplete ascertainment); no affected parents |
| Finnish | 30 (142) | **Autosomal recessive** | Ratios highly consistent; no affected parents |
| Triracial isolate | 1 (50) | **Autosomal dominant** | Five generations; with dentinogenesis imperfecta; chromosome 4 |
| African American, Caucasian, Asian | 32 (199) | **Autosomal recessive** | X-linked favored in 8 of 33 kindreds (as printed) |
| United States, not specified | 28 (157) | **Autosomal recessive** | High risk of wrongly accepting recessive over dominant |
| African American, Caucasian | 100 (631) | **Autosomal dominant** | Allele more frequent in blacks than whites |

- **X-linked** inheritance (Melnick) is now attributed to **ascertainment bias**: women seek care and join studies more often. **Father-to-son** transmission, later reported, argues against it `[CCP p239]`.
- All support a **major gene**; polygenic models alone do not explain the patterns. Errors come from diagnosing older people and the **narrow age range** `[CCP p239-p240]`.
- **Schenkein's model** `[CCP p240]`: the disease allele (**dominant**) and the **IgG2** response to lipopolysaccharide (**codominant**) segregate independently. Two high-response alleles: **localized** disease. One: **more widespread** disease."""
            },
            {
                "title": "6. Linkage Studies",
                "content": """`[CCP p240]`

- **Boughman:** first linkage, to **4q11-13**, near the dentinogenesis imperfecta gene, in one extended family. Unlikely to matter in the general population.
- **Saxen and Koskimies:** linkage to the **HLA** region unlikely in Finnish families.
- **1q25:** four families with localized aggressive periodontitis, **LOD 3.48**, theta 0.0. The region spans over **25 million** base pairs."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- **PLS:** cathepsin C, chromosome **11** `[CCP p237]`.
- **LAD I:** CD18. **LAD II:** CD15 `[CCP p237]`.
- **Chediak-Higashi:** lysosome traffic. **Ehlers-Danlos IV:** type III collagen `[CCP p237]`.
- **Finland recessive, United States dominant** `[CCP p239]`.
- PLS parents may be **blood relatives**: rare recessive disease `[CCP p238]` (shown there for the nonsyndromic cathepsin C family)."""
            },
            {
                "title": "8. Must-Draw Diagram: Gene Defects and the Lesion",
                "content": "Draw the path of a neutrophil from vessel to pocket and mark where each disorder acts: adhesion (CD18, CD15), lysosomes (Chediak-Higashi), catalase, cathepsin C; then connective tissue (type III collagen) and cementum (alkaline phosphatase) `[CCP p237]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Leukocyte Adhesion Deficiency Type I vs Type II",
                "headers": ["Feature", "Type I", "Type II"],
                "rows": [
                    ["**Molecule**", "CD18, beta-2 integrin chain", "CD15, ligand for E and P selectins"],
                    ["**Basic fault**", "Integrin of the LFA molecule", "Inborn error in fucose metabolism"],
                    ["**Result**", "Leukocytes cannot adhere to endothelium", "Leukocytes cannot adhere to endothelium"],
                    ["**Source**", "CCP p237-p239", "CCP p237"]
                ]
            },
            {
                "title": "Papillon-Lefevre Syndrome vs Hypophosphatasia",
                "headers": ["Feature", "Papillon-Lefevre syndrome", "Hypophosphatasia"],
                "rows": [
                    ["**Defect**", "Cathepsin C", "Tissue-nonspecific alkaline phosphatase"],
                    ["**Inheritance**", "Autosomal recessive", "Autosomal dominant and recessive forms"],
                    ["**Outside the mouth**", "Palmoplantar hyperkeratosis", "Skeletal anomalies"],
                    ["**Teeth**", "Aggressive periodontitis, both dentitions", "Cementum hypoplasia, early loss of primary teeth"],
                    ["**Source**", "CCP p237-p238", "CCP p237"]
                ]
            }
        ],
        "must_draw": "Neutrophil path with the site of each inherited defect.",
        "viva_questions": [
            "Which gene is mutated in Papillon-Lefevre syndrome? (Answer: Cathepsin C on chromosome 11 [CCP p237].)",
            "How is Papillon-Lefevre syndrome inherited? (Answer: Autosomal recessive [CCP p237].)",
            "What are its two main features? (Answer: Palmoplantar hyperkeratosis and aggressive periodontitis [CCP p237].)",
            "Which organism is linked with periodontitis in this syndrome? (Answer: A. actinomycetemcomitans; eliminating it can arrest destruction [CCP p237].)",
            "What is defective in leukocyte adhesion deficiency type I? (Answer: CD18, the beta-2 integrin chain [CCP p237].)",
            "What is defective in type II? (Answer: CD15, the neutrophil ligand for E and P selectins [CCP p237].)",
            "What is the defect in Chediak-Higashi syndrome? (Answer: Abnormal transport of vesicles to and from neutrophil lysosomes [CCP p237].)",
            "Which enzyme is lacking in acatalasia? (Answer: Catalase [CCP p237].)",
            "Which collagen is affected in Ehlers-Danlos type IV? (Answer: Type III collagen [CCP p237].)",
            "Why are teeth lost early in hypophosphatasia? (Answer: Deficient alkaline phosphatase causes cementum hypoplasia and abnormal mineralization [CCP p237].)",
            "Which gene is affected in Kindler syndrome? (Answer: KIND-1 [CCP p237].)",
            "Does family clustering prove a genetic cause? (Answer: No, families also share environment [CCP p238].)",
            "Which mode of inheritance was favored in Finland? (Answer: Autosomal recessive [CCP p239].)",
            "Which mode was favored in the largest United States study? (Answer: Autosomal dominant [CCP p239].)",
            "Why was X-linked inheritance proposed and then doubted? (Answer: More affected females, later explained by ascertainment bias and father-to-son transmission [CCP p238-p239].)",
            "Name two chromosomal regions linked with aggressive periodontitis. (Answer: 4q11-13 and 1q25 [CCP p240].)"
        ]
    },
    {
        "id": "etio_ch11_hla_il1_polymorphisms",
        "title": "Association Studies: HLA Antigens, Interleukin-1 Genotype, TNF-Alpha & Fc-Gamma Receptor Polymorphisms",
        "badge": "Short Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "11 min read",
        "key_points": [
            "HLA genes lie on chromosome 6; more than 150 antigens are defined serologically (CCP Reference, p240).",
            "HLA-A9 and B15 are consistently associated with aggressive periodontitis: risk about 1.5 to 3.5 times (CCP p240).",
            "HLA-A2 appears less prevalent in aggressive periodontitis and may be protective (CCP p240).",
            "HLA-DR4 is associated with type 1 diabetes and diabetes-related complications including periodontitis (CCP p240).",
            "The IL-1 genes are clustered on the long arm of chromosome 2; one IL-1B variant gives a fourfold rise in production (CCP p243).",
            "The composite IL-1 genotype: nonsmokers were 6.8 times more likely to have severe disease (CCP p245).",
            "The composite genotype does not appear to raise the risk of aggressive periodontitis (CCP p243).",
            "The Fc-gamma RIIIb-NA2 allele was more prevalent in recurrent disease in a Japanese population (CCP p245)."
        ],
        "clinical_pearl": "A positive IL-1 test is a risk marker, not a diagnosis. It is too rare in Asian populations to be of diagnostic or prognostic value there (CCP p245).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Short Essay (5 marks)

1. Interleukin-1 gene polymorphism and periodontitis. (Predicted)
2. HLA antigens and periodontal disease. (Predicted)

### Brief Answers (2-3 marks)

1. Which HLA antigens are associated with aggressive periodontitis? (Predicted)
2. What is the composite IL-1 genotype? (Predicted)
3. What is the periodontitis susceptibility trait test? (Predicted)
4. What is a functional polymorphism? (Predicted)"""
            },
            {
                "title": "2. HLA Antigens",
                "content": """**Basics** `[CCP p240]`

- Human leukocyte antigens **regulate immune responses**; over **40 diseases**, mostly autoimmune, are associated with them.
- Class I and II genes are on **chromosome 6**, near genes for complement and **TNF-alpha**. More than **150** antigens; over **220** alleles of the DRB1 gene.
- With so many types, samples are small and chance findings are common: testing 150 antigens at 5% gives about **7** associations by chance alone.

| Antigen | Finding |
|---|---|
| **A9 and B15** | Risk about **1.5-3.5 times**; the two most consistent |
| **A2** | **Less** prevalent in aggressive periodontitis; perhaps **protective** |
| **DR4** | Type 1 diabetes; more prevalent in aggressive periodontitis in one small study (Katz), not in others |
| **B5** | More prevalent in adults **resistant** to disease `[CCP p245]` |"""
            },
            {
                "title": "3. Summary of HLA Studies (Table 11-3)",
                "content": """AP = aggressive, CP = chronic, RPP = rapidly progressive periodontitis. "Up" and "down" replace the printed arrows. `[CCP p241-p242]`

| Disease; group | Cases | Association | Comment |
|---|---|---|---|
| AP and non-AP; Caucasians | 19, 28 | A2, A5 down in non-AP | Trend for A2 down in AP; none with ANUG |
| RPP; Caucasians | 44 | A9 (A24) up | Trend for DR5 |
| AP and non-AP; Caucasians | 33, 41 | A2 down in non-AP | Similar trend for AP |
| AP; Caucasians | 39 | A9, A28, Bw15 up | None with CP; trend for A2 down |
| AP; Caucasians and African Americans | 30 | Bw15 up in blacks | Trend for B12 up in whites; no linkage in 8 families |
| AP; Japanese | 24 | None (class II only) | Trend for DRB1 1401, 1501; DQB1 0503, 0602 |
| AP; African Caribbeans | 38 | A1, B22, A28, DR7 up; A68(28), B5, DR2 down | None significant after correction |
| RPP; Ashkenazi and non-Ashkenazi Jews | 10 | DR4 up | Small sample |
| AP; Non-Ashkenazi Jews | 26 | A9, B15 up | In generalized, not localized, disease |
| RPP; six ethnogeographic groups | 12 | DRB1 0401, 0404, 0405 or 0408 up | None for all patients combined |
| LAP and RPP; Turkish | 30, 30 | A9 (A24), DR4 up | DR4 up in both groups |
| AP and CP; not specified | 49 | A9 up; A10 down | A10 down in the resistant group |
| AP and CP; Japanese | 55 | None (class II only) | Atypical DQB1 site in a subgroup |
| Generalized AP; European Caucasians | 90 | None (DQB1 only) | -- |
| Not specified; Caucasians | 30 | DR4, DR53, DQ3 up | Diabetes link may be through D antigens |
| AP and CP; not specified | 50 | A9, B44(12), Bw35, Cw4 up | Cw4 and Bw35 linked |
| CP; Caucasians and African Americans | 25 | A28, B5 down | A28 in blacks, B5 in whites |
| CP; Caucasians | 102 | B14, Cw 08 up; A3 down | -- |
| AP; Caucasians | 50 | DRB1 13(6) up; non-DRB3/4/5 down | -- |

- **Why results differ:** false positives, ethnic mix, different clinical criteria, true heterogeneity `[CCP p240]`."""
            },
            {
                "title": "4. Interleukin-1",
                "content": """**Biology** `[CCP p243]`

- Mainly from **activated monocytes**. Stimulates **bone resorption**, inhibits **collagen synthesis**, raises **matrix metalloproteinase** and **prostaglandin**.
- Two forms, **IL-1 alpha and IL-1 beta**, and a receptor **antagonist** that blocks them competitively. Genes on the **long arm of chromosome 2**.
- An **IL-1B** single-base variant (site **+3954**) is associated with a **fourfold** increase in production.

**Aggressive periodontitis** `[CCP p243]`

- The **more common** allele at +3954 was in linkage disequilibrium with generalized disease, but sibling pairs gave little evidence of linkage. It may be too common in African Americans to be diagnostic.
- The composite genotype does **not** appear to raise risk.

**Chronic periodontitis** `[CCP p245]`

- **Composite genotype** (Kornman): at least one copy of the **rarer** allele at **both** an IL-1A and an IL-1B locus. In Northern European adults, positive **nonsmokers** were **6.8 times** more likely to have severe disease.
- **Gore:** the rarer IL-1B allele, not the composite, was more prevalent in advanced disease. Risk seems to lie more with **IL-1B**.
- Too infrequent in **Asians** to be useful.
- ECP: IL-1 polymorphism with increased IL-1 beta raises the risk of severe, generalized chronic periodontitis `[ECP p311]`.

**Test:** the **PST** (periodontitis susceptibility trait) test uses **cheek cells** for IL-1 alpha and IL-1 beta gene polymorphism `[ECP p330]`."""
            },
            {
                "title": "5. Other Polymorphisms",
                "content": """- **TNF-alpha:** no association with chronic periodontitis (Galbraith), but one genotype gave more TNF-alpha from oral neutrophils in advanced disease `[CCP p245]`.
- **Functional polymorphism:** a variation that affects the structure or production of the final protein; TNF-alpha and IL-1 variants are examples `[CCP p245]`.
- **Fc-gamma receptor (neutrophil IgG receptor):** sets how well neutrophils engulf **opsonized** antigen. **RIIIb-NA2** allele more prevalent in **recurrent** disease (Kobayashi, Japan); not confirmed in refractory patients by others `[CCP p245]`.
- **Vitamin D receptor, IL-1 receptor antagonist, FMLP receptor:** associated with aggressive periodontitis; few associations verified `[CCP p243]`.
- ECP: genes also influence serum **IgG2** titers and neutrophil **Fc-gamma RII** receptors, which may matter in aggressive periodontitis `[ECP p311]`.
- **Refractory periodontitis:** continued loss after treatment; neutrophils usually show a **functional defect** `[CCP p245]`."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- **A9 and B15: risk. A2: protection** `[CCP p240]`.
- **HLA: chromosome 6. IL-1: chromosome 2** `[CCP p240, p243]`.
- **4 times** IL-1 production, **6.8 times** severe disease `[CCP p243, p245]`.
- Composite genotype: **chronic**, not aggressive `[CCP p243]`."""
            },
            {
                "title": "7. Must-Draw Diagram: IL-1 Genotype to Bone Loss",
                "content": "Draw chromosome 2 with the IL-1 cluster, an arrow to the monocyte making more IL-1 beta, and arrows to bone resorption, less collagen, metalloproteinase and prostaglandin; add chromosome 6 with the HLA antigens beside it `[CCP p240, p243]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "HLA Markers vs IL-1 Genotype",
                "headers": ["Feature", "HLA antigens", "IL-1 genotype"],
                "rows": [
                    ["**Chromosome**", "6", "2, long arm"],
                    ["**Main association**", "Aggressive periodontitis (A9, B15)", "Severe chronic periodontitis"],
                    ["**Size of risk**", "About 1.5-3.5 times", "6.8 times in nonsmokers"],
                    ["**Protective marker**", "A2 perhaps", "Not described"],
                    ["**Source**", "CCP p240", "CCP p243, p245"]
                ]
            }
        ],
        "must_draw": "IL-1 gene cluster to tissue destruction, with the HLA region on chromosome 6.",
        "viva_questions": [
            "On which chromosome are the HLA genes? (Answer: Chromosome 6 [CCP p240].)",
            "Which HLA antigens are associated with aggressive periodontitis? (Answer: HLA-A9 and B15 [CCP p240].)",
            "How much do they raise the risk? (Answer: About 1.5 to 3.5 times [CCP p240].)",
            "Which HLA antigen may be protective? (Answer: HLA-A2 [CCP p240].)",
            "Why is DR4 of interest? (Answer: It is associated with type 1 diabetes and its complications, including periodontitis [CCP p240].)",
            "Why do HLA studies give chance findings? (Answer: Testing 150 antigens at 5% gives about 7 false associations [CCP p240].)",
            "On which chromosome are the IL-1 genes? (Answer: The long arm of chromosome 2 [CCP p243].)",
            "What does IL-1 do to the periodontium? (Answer: It resorbs bone, inhibits collagen synthesis and raises metalloproteinase and prostaglandin [CCP p243].)",
            "What is the composite IL-1 genotype? (Answer: At least one copy of the rarer allele at both an IL-1A and an IL-1B locus [CCP p245].)",
            "What risk did it carry in nonsmokers? (Answer: 6.8 times for severe disease [CCP p245].)",
            "Does it raise the risk of aggressive periodontitis? (Answer: It does not appear to [CCP p243].)",
            "Why is the test of little use in Asians? (Answer: The genotype occurs too infrequently [CCP p245].)",
            "What sample does the PST test use? (Answer: Cheek cells [ECP p330].)",
            "What is a functional polymorphism? (Answer: A variation that affects the structure or production of the final protein [CCP p245].)",
            "What does the Fc-gamma receptor do? (Answer: It determines how efficiently neutrophils phagocytose opsonized antigens [CCP p245].)"
        ]
    },
    {
        "id": "etio_ch11_chronic_twin_clinical",
        "title": "Genetics of Chronic Periodontitis: Family & Twin Studies, Gene-Smoking Interaction, Clinical Implications & Future",
        "badge": "Short Essay Model",
        "category": "Etiology of Periodontal Diseases",
        "reading_time": "10 min read",
        "key_points": [
            "Twin studies in Minnesota: 38-82% of variance for gingivitis, probing depth and attachment loss was genetic (CCP Reference, p243).",
            "Reared-apart identical twins were as similar as reared-together twins (CCP p243).",
            "Concordance for periodontitis was 23% in MZ and 8% in DZ twins (CCP p243).",
            "Heritability of extent and severity is about 50% and is not explained by smoking, dental care or hygiene habits (CCP p243).",
            "Host genes influence the oral flora in adolescents but not the subgingival flora of adults (CCP p243-p244).",
            "A positive IL-1 genotype raised tooth loss 2.7 times in maintenance patients; with heavy smoking nearly eightfold (CCP p246).",
            "Smoking appears to override any genetic susceptibility or resistance (CCP p246).",
            "Few polymorphisms have been consistently associated with periodontal disease (CCP p246)."
        ],
        "clinical_pearl": "You cannot change the genes but you can change the smoking. Treat tobacco use first; its risk overrides genetic susceptibility (CCP p246).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Short Essay (5 marks)

1. Twin studies in chronic periodontitis. (Predicted)
2. Clinical implications of genetic studies in periodontology. (Predicted)
3. Interaction of smoking and the IL-1 genotype. (Predicted)

### Brief Answers (2-3 marks)

1. Concordance rates in twins for periodontitis. (Predicted)
2. What are single-nucleotide polymorphisms? (Predicted)"""
            },
            {
                "title": "2. Racial and Family Studies",
                "content": """`[CCP p243]`

- **African Americans** have more severe disease than Caucasians; **Sri Lankans** and **South Pacific islanders** seem more prone. Cause may be environment or genetic makeup.
- Measures of gingivitis and periodontitis **correlate within families**.
- **Japanese and Hawaiian children:** gingivitis first ascribed to **recessive genes**.
- **Hawaii, later:** similarity came from **shared culture and environment**, not shared genes.
- **Beaty** (mostly African American): correlation greater between **mother** and offspring than father and offspring; sibling correlations low; no genetic effect could be shown."""
            },
            {
                "title": "3. Twin Studies",
                "content": """`[CCP p243-p244]`

| Study | Finding |
|---|---|
| **Noack, 1940** | Periodontal conditions of identical twins often similar |
| **Minnesota** (reared together and apart) | **38-82%** of variance in gingivitis, probing depth, attachment loss is genetic; heritable effect on **crestal bone height** |
| **Attachment loss alone** | Heritability **48%** (90% confidence interval 21-71%) |
| **Questionnaire**, several thousand pairs | Concordance **23% in MZ**, **8% in DZ** |
| **Clinical study, same population** | Heritability of extent and severity about **50%** |

- Reared-apart MZ twins were **no less similar** than reared-together: family environment had no significant influence. Surprising, because hygiene and bacteria are acquired at home.
- The heritable part was **not** linked to smoking, dental care or hygiene habits: genes act through **biologic mechanisms**, not behavior.
- **Flora:** adolescent twins have more similar oral flora than unrelated pairs; in **adults** neither genes nor early environment influence subgingival bacteria. The effect on **initial** colonization does not persist."""
            },
            {
                "title": "4. Genes and Smoking",
                "content": """**The studies conflict** `[CCP p245-p246]`

| Study | IL-1 genotype and disease |
|---|---|
| **Kornman** | Associated with severe disease only in **nonsmokers** |
| **Later population-based study** | Associated in **smokers**, not nonsmokers |
| **Maintenance patients** | Tooth loss greatest in genotype-positive **smokers**: genotype alone **2.7 times**; with heavy smoking **nearly eightfold** |

- They appear to interact, but the nature and direction are **poorly understood**. A strongly harmful environment may **overwhelm** genetic susceptibility or resistance."""
            },
            {
                "title": "5. Clinical Implications",
                "content": """`[CCP p245-p246]`

1. **Genetic tests** may find patients likely to develop disease, recurrent disease or tooth loss; useful in only a **subset** of patients or populations.
2. **Counseling:** explain what a test can do, act on the result, advise and support before and after.
3. **Targeted prevention:** early, aggressive control of pathogens in susceptible people. Its efficacy is **not yet established**.
4. **Prognosis:** the IL-1 genotype may help predict tooth loss; prospective studies are needed.
5. **New treatment:** for example, selected **antiinflammatory drugs** for genetic hyperresponders (theoretical).
6. **Environment first:** tobacco control remains essential.
7. **Examine the family** of affected patients, and intensify maintenance in susceptible patients `[CCP p245]`."""
            },
            {
                "title": "6. Future of Genetic Studies",
                "content": """`[CCP p246]`

- **Genome-wide** searches were not yet feasible when the book was written; work centers on **candidate genes**.
- **Single-nucleotide polymorphisms (SNPs):** single base-pair substitutions, about every **1000** base pairs. Few change proteins, but they are useful markers. More than **800** were found in **75** candidate genes for **hypertension**.
- A variant should be called a risk marker only if (1) its gene has a **plausible role** in the disease and (2) the association is **confirmed** in independent populations.
- Studies must examine genes and environment **together**. Finding genes is of little use unless prevention or treatment improves."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- **23 vs 8:** MZ and DZ concordance `[CCP p243]`.
- **About 50%** heritability `[CCP p243]`.
- **2.7 times; nearly 8 times** with heavy smoking `[CCP p246]`.
- Genes shape the **first** flora, not the adult flora `[CCP p244]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Twin Evidence and Tooth Loss Risk",
                "content": "Draw two bar charts: concordance in MZ (23%) and DZ (8%) twins, and tooth loss risk with the IL-1 genotype alone (2.7 times) and with heavy smoking (nearly 8 times); below them genes and environment meeting at disease `[CCP p243, p246]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Genetics of Aggressive vs Chronic Periodontitis",
                "headers": ["Feature", "Aggressive periodontitis", "Chronic periodontitis"],
                "rows": [
                    ["**Main evidence**", "Family segregation, inherited disorders", "Twin studies"],
                    ["**Likely model**", "A major gene; mode disputed", "Heritability about 50%"],
                    ["**Markers**", "HLA-A9, B15; 1q25", "Composite IL-1 genotype"],
                    ["**Resistance marker**", "HLA-A2 perhaps", "HLA-B5 in one study"],
                    ["**Source**", "CCP p237-p243", "CCP p243-p246"]
                ]
            }
        ],
        "must_draw": "Bar charts of twin concordance and of tooth loss risk with genotype and smoking.",
        "viva_questions": [
            "What did Noack observe in 1940? (Answer: The periodontal conditions of identical twins were often similar [CCP p243].)",
            "How much of the variance was genetic in the Minnesota twins? (Answer: 38% to 82% [CCP p243].)",
            "What were the concordance rates? (Answer: 23% in MZ and 8% in DZ twins [CCP p243].)",
            "What is the heritability of clinical attachment loss? (Answer: 48%, with a 90% confidence interval of 21% to 71% [CCP p243].)",
            "Why are reared-apart twins informative? (Answer: They share genes but not a family environment [CCP p235].)",
            "Do genes act through oral hygiene behavior? (Answer: No, the heritable part was not associated with smoking, dental care or hygiene habits [CCP p243].)",
            "Do genes control the adult subgingival flora? (Answer: No significant influence was found in adults [CCP p244].)",
            "How much did the IL-1 genotype raise tooth loss? (Answer: 2.7 times [CCP p246].)",
            "What was the combined effect with heavy smoking? (Answer: Nearly eightfold tooth loss risk [CCP p246].)",
            "Which matters more, smoking or genotype? (Answer: Smoking appears to override genetic susceptibility or resistance [CCP p246].)",
            "What is a single-nucleotide polymorphism? (Answer: A single base-pair substitution, found about every 1000 base pairs [CCP p246].)",
            "When may a variant be called a risk marker? (Answer: When its gene has a plausible role and the association is confirmed in independent populations [CCP p246].)",
            "What must accompany a genetic test? (Answer: Full information, action on the result, and advice and support before and after [CCP p245].)",
            "Which parent's measures correlated more with the child in Beaty's study? (Answer: The mother's [CCP p243].)",
            "How could genetics change treatment? (Answer: For example, selected antiinflammatory drugs for genetic hyperresponders [CCP p246].)"
        ]
    }
]
