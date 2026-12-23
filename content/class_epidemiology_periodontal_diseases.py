# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 3, Classification and Epidemiology
Chapter 8 Epidemiology of Gingival and Periodontal Diseases (CCP Reference, PDF pages 150-169; references p169-172)
merged with Chapter 5 Epidemiology of Gingival and Periodontal Diseases (ECP Reference, PDF pages 75-87)

Essay topics:

1. Epidemiology: Definition, Aims, Measures of Disease and Study Designs
2. Diagnosis, Diagnostic Testing, Risk and Prognosis
3. Indices: Definition, Ideal Requirements, Uses and Gingival Inflammation Indices
4. Indices of Periodontal Destruction and Treatment Needs
5. Plaque, Calculus and Tooth Mobility Indices
6. Epidemiology of Gingivitis and Chronic Periodontitis
7. Risk Factors for Chronic Periodontitis and Epidemiology of Aggressive Periodontitis
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. **ECP Reference** prints seven MCQs and no essays for this chapter; essay questions below are predicted."""

CHAPTERS = [
    {
        "id": "class_ch08_epidemiology_study_designs",
        "title": "Epidemiology of Periodontal Diseases: Definition, Aims, Prevalence & Incidence, Cross-Sectional, Case-Control, Cohort & Randomized Trials",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "12 min read",
        "key_points": [
            "Epidemiology studies the distribution and determinants of health-related states in specified populations and applies this to control health problems (CCP Reference, p151).",
            "Three aims: describe distribution and size, identify etiological factors, provide data for services (ECP Reference, p76).",
            "Prevalence: persons with the disease divided by persons in the population, at a point or period (CCP p151).",
            "Incidence: new cases divided by persons at risk, always with a stated time period (CCP p151).",
            "Prevalence comes from cross-sectional and incidence from longitudinal studies (ECP p75).",
            "Case-control works backward from effect to cause and suits rare diseases (CCP p152; ECP p76).",
            "Cohort studies follow disease-free subjects, give incidence and show that exposure came first (CCP p152).",
            "Experimental studies give the strongest evidence for cause and effect because exposure is controlled (CCP p152)."
        ],
        "clinical_pearl": "Higher prevalence in older adults is mostly accumulation of cases of a nonfatal chronic disease; it does not prove that older adults are at higher risk (CCP p151).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Printed and Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Define epidemiology. Describe its aims and the epidemiologic study designs used in periodontology. (Predicted)

### Short Essay (5 marks)

1. Prevalence and incidence. (Predicted)
2. Cohort study versus case-control study. (Predicted)
3. Design of a randomized clinical trial. (Predicted)

### Brief Answers (ECP MCQs with printed keys) `[ECP p86-p87]`

1. Epidemiology is primarily concerned with: **(b)** occurrence and distribution of disease in the population.
2. Prevalence refers to: **(c)** proportion of population affected by disease.
3. Prevalence of a disease is: **(c)** proportion.
4. Incidence is: **(c)** number of new cases of a specific disease within a defined population over a period of time.
5. Case control studies are also called: **(a)** retrospective.
6. Best approach to study a rare disease: **(a)** case control study.
7. True about prevalence and incidence: **(c)** incidence is rate and prevalence is not."""
            },
            {
                "title": "2. Definitions (Verbatim)",
                "content": """**Epidemiology** `[CCP p151]`
> "the study of the distribution and determinants of health-related states or events in specified populations, and the application of this study to control health problems."

**Epidemiology** `[ECP p75]`
> "The study of health and disease in populations, how the states are influenced by heredity, biological, physical and social environmental ways of living."

**Prevalence** `[CCP p151]`
> "Prevalence is the proportion of persons in a population who have the disease of interest at a given point in or period of time."

**Prevalence rate** `[ECP p75]`
> "This refers to all current cases (new and old) existing at a given point in time or over a period of time in a given population."

**Incidence** `[CCP p151]` (also called risk or cumulative incidence)
> "the average percentage of unaffected persons who will develop the disease of interest during a given period of time."

**Incidence rate** `[ECP p75]`
> "This is defined as the number of new cases occurring in a defined population during a specific period of time." """
            },
            {
                "title": "3. Purposes and Aims",
                "content": """| CCP purposes (p151) | ECP aims (p76) |
|---|---|
| Determine the **amount and distribution** of a disease | Describe the **distribution and size** of disease problems |
| Investigate **causes** | Identify the **etiological factors** in pathogenesis |
| Apply this knowledge to **control** | Provide data for **planning, implementation and evaluation** of services for prevention, control and treatment |

- **Public health versus clinical practice:** public health emphasizes the health of **population groups**; clinical practice, of **individual patients**. A clinician may blame plaque and calculus; a public health practitioner, low socioeconomic status or lack of access `[CCP p151]`.
- **Assumption:** distribution of disease in a population is **not random** `[CCP p151]`.
- Water **fluoridation** is a successful intervention built on epidemiologic data `[CCP p151]`.
- **Use to the clinician** `[CCP p150]`: is this rare or common; does my patient fit the profile; where on the continuum from normality to disease; what is the natural history and prognosis?"""
            },
            {
                "title": "4. Measures of Disease",
                "content": """| Measure | Calculation | Use |
|---|---|---|
| **Prevalence** | Persons with disease / persons in the population `[CCP p151]` | Burden of disease; need for health care resources |
| **Point prevalence** | All current cases at a given point of time / estimated population at the same time x 100 `[ECP p76]` | -- |
| **Period prevalence** | All existing cases / estimated population at risk x 100 `[ECP p76]` | -- |
| **Incidence** | New cases / persons **at risk** and disease-free at the start `[CCP p151]` | Occurrence of new disease |

- ECP prints "at a given point of time" in the period prevalence formula too; its own definition says "over a period of time" `[ECP p75-p76]`.
- **Prevalence rises** with new cases, more sensitive diagnostic tests, treatments that enhance survival, and age in a nonfatal chronic disease. It **falls** with death or cure `[CCP p151]`.
- Incidence without a **time period** has little meaning `[CCP p151]`.
- **Incident periodontal disease** usually means new lesions in people who may have other lesions, plus progression of existing lesions; measured as **change in attachment level**, rarely separating the two `[CCP p151-p152]`."""
            },
            {
                "title": "5. Types of Epidemiologic Research",
                "content": """| Class | Types |
|---|---|
| **Observational** | Descriptive; analytical (ECP: cross-sectional, case control, cohort) |
| **Experimental** | Randomized clinical trial; field trials (ECP); community intervention trials (CCP) |

`[ECP p75; CCP p152]`

**Difference kept:** the ECP list puts **cross-sectional** under analytical `[ECP p75]`, though its text names only case control and cohort as analytical `[ECP p76]`; CCP calls cross-sectional **descriptive** `[CCP p152]`.

- **Descriptive studies** document occurrence, progression and distribution in relation to host and environment: **when, where and who** `[ECP p75]`.
- **Longitudinal studies** repeat observations in the same population. Uses: natural history, risk factors, incidence. Disadvantage: difficult to organize and time consuming `[ECP p76]`.
- **Experimental epidemiology** introduces a preventive or therapeutic agent and compares with **concurrent controls** `[ECP p76]`."""
            },
            {
                "title": "6. Observational Designs in Detail",
                "content": """| Design | Method | Advantages | Limitations |
|---|---|---|---|
| **Cross-sectional** (prevalence study, disease frequency survey) | Disease and characteristics measured at one point in time | Prevalence, comparison, hypotheses; cheaper and quicker; repeated surveys show trends; more useful for chronic disease (ECP) | Only prevalent cases, no incidence; cannot always show which came first |
| **Cohort** (prospective, incidence, longitudinal) | Disease-free subjects classed as exposed or unexposed and followed | Gives incidence; exposure precedes disease; strong support for association | Long, expensive; large numbers if disease is rare |
| **Case-control** (retrospective) | Cases and controls recruited, then assessed for exposure | Efficient, quick, fewer resources; preferred for **rare** disease | Temporal relation not always clear; cannot give prevalence or incidence |

`[CCP p152; ECP p76]`"""
            },
            {
                "title": "7. Randomized Clinical Trial (ECP Flowchart 5.1)",
                "content": """`[ECP p76]`

1. Select suitable population.
2. Select suitable sample.
3. Make necessary exclusions: those not eligible; those who do not wish to give consent.
4. Randomise.
5. Experimental group and control group.
6. Manipulation and follow-up.
7. Assessment.

- In a drug trial one group receives the study drug; another a **placebo, delayed treatment or the current standard treatment** `[CCP p152]`.
- **Caution:** a statistically significant relationship does **not prove** cause and effect, even if one change comes first; both variables may change because of a **third variable** `[CCP p159]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Study Designs and the RCT",
                "content": "Draw the tree of observational and experimental studies beside the seven-step RCT flowchart `[ECP p75-p76]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Prevalence vs Incidence",
                "headers": ["Feature", "Prevalence", "Incidence"],
                "rows": [
                    ["**Counts**", "All cases, new and old", "New cases only"],
                    ["**Denominator**", "Whole population", "Persons at risk and disease-free"],
                    ["**Study**", "Cross-sectional", "Longitudinal (cohort)"],
                    ["**ECP MCQ key**", "Proportion", "Rate"],
                    ["**Source**", "CCP p151; ECP p75-p76, p87", "CCP p151; ECP p75, p87"]
                ]
            },
            {
                "title": "Cohort vs Case-Control",
                "headers": ["Feature", "Cohort", "Case-control"],
                "rows": [
                    ["**Direction**", "Prospective: exposure to disease", "Retrospective: effect to cause"],
                    ["**Starts with**", "Disease-free subjects", "Cases and controls"],
                    ["**Incidence**", "Can be calculated", "Cannot be calculated"],
                    ["**Rare disease**", "Needs large numbers", "Preferred"],
                    ["**Source**", "CCP p152; ECP p76", "CCP p152; ECP p76"]
                ]
            }
        ],
        "must_draw": "Tree of epidemiologic study types beside the randomized clinical trial flowchart.",
        "viva_questions": [
            "Define epidemiology. (Answer: The study of the distribution and determinants of health-related states or events in specified populations, and the application of this study to control health problems [CCP p151].)",
            "Three aims of epidemiology? (Answer: Describe distribution and size, identify etiological factors, provide data for planning and evaluating services [ECP p76].)",
            "Define prevalence. (Answer: Proportion of persons in a population who have the disease at a given point in or period of time [CCP p151].)",
            "Define incidence. (Answer: Average percentage of unaffected persons who will develop the disease during a given period [CCP p151].)",
            "Two types of prevalence? (Answer: Point and period [ECP p75].)",
            "Who forms the denominator for incidence? (Answer: Persons at risk who do not have the disease at the start [CCP p151].)",
            "Why can a better treatment raise prevalence? (Answer: Enhanced survival keeps more cases in the population [CCP p151].)",
            "Which study gives prevalence? (Answer: Cross-sectional [CCP p152; ECP p75].)",
            "Two limitations of cross-sectional studies? (Answer: No incidence, and the time order of exposure and disease may be unknown [CCP p152].)",
            "Best design for a rare disease? (Answer: Case-control [CCP p152; ECP p87].)",
            "Why is a cohort study stronger than a case-control study? (Answer: It shows that exposure preceded disease and gives incidence [CCP p152].)",
            "Which studies give the strongest evidence of cause? (Answer: Experimental studies, because exposure is controlled [CCP p152].)",
            "Steps of a randomized clinical trial? (Answer: Population, sample, exclusions, randomise, experimental and control groups, manipulation and follow-up, assessment [ECP p76].)",
            "Does a significant association prove causation? (Answer: No, it can only suggest it; a third variable may explain both [CCP p159].)"
        ]
    },
    {
        "id": "class_ch08_diagnostic_tests_risk_prognosis",
        "title": "Normal versus Abnormal, Sensitivity, Specificity & Predictive Values of Diagnostic Tests, Risk Factors versus Prognostic Factors",
        "badge": "10-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "9 min read",
        "key_points": [
            "Sensitivity is the proportion of subjects with the disease who test positive: A / (A + C) (CCP Reference, p153).",
            "Specificity is the proportion without the disease who test negative: D / (B + D) (CCP p153).",
            "A sensitive test is most informative when negative; a specific test when positive (CCP p153-p154).",
            "Positive predictive value A / (A + B); negative predictive value D / (C + D) (CCP p153-p154).",
            "Predictive values depend on prevalence; sensitivity and specificity are characteristics of the test (CCP p154).",
            "Risk is the likelihood that a person will get a disease in a specified time period (CCP p154).",
            "Prognosis is the prediction of the course or outcome of existing disease (CCP p154).",
            "Smoking may be both a risk factor and a prognostic factor (CCP p155)."
        ],
        "clinical_pearl": "Give a highly sensitive test first to rule out disease, then a highly specific test to those who are positive to rule it in (CCP p154).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10 marks)

1. Discuss the principles of diagnostic testing as applied to periodontal disease. (Predicted)

### Short Essay (5 marks)

1. Sensitivity and specificity. (Predicted)
2. Predictive values and the effect of prevalence. (Predicted)
3. Risk factors versus prognostic factors. (Predicted)

### Brief Answers (2-3 marks)

1. Formula for sensitivity.
2. What is a false negative?
3. Define risk assessment.
4. Name five prognostic factors in periodontics."""
            },
            {
                "title": "2. Normal versus Abnormal",
                "content": """- Some diagnoses are obvious (a teenager with extensive bone loss at first molars and lower incisors). Often there is a **gray area**: is **3 mm of attachment loss on one tooth** periodontitis? `[CCP p152-p153]`
- **Cost of error:** unnecessary treatment, or disease left untreated. In studies misclassification gives wrong prevalence and invalid associations `[CCP p153]`.

| Approach to the threshold | Example |
|---|---|
| **Unusual** (statistical) | Two standard deviations from the mean, or the 95th percentile. Not adequate for all: every disease would have the same prevalence |
| **Associated with increased risk** | Diastolic pressure of 90 mm Hg, above which cardiovascular risk is greater |

`[CCP p153]`"""
            },
            {
                "title": "3. Diagnostic Tests: The Two-by-Two Table",
                "content": """**Table 8-1** `[CCP p153]`

| Test result | Disease | No disease |
|---|---|---|
| **Positive** | A (true positive) | B (false positive) |
| **Negative** | C (false negative) | D (true negative) |

| Value | Formula | Meaning |
|---|---|---|
| **Sensitivity** | A / (A + C) | Proportion of subjects **with** the disease who test positive |
| **Specificity** | D / (B + D) | Proportion of subjects **without** the disease who test negative |
| **Positive predictive value** | A / (A + B) | Probability that a person with a positive test has the disease |
| **Negative predictive value** | D / (C + D) | Probability that a person with a negative test does not have it |

`[CCP p153-p154]`

- **Microbiologic tests** help in planning treatment for new patients, recall intervals, monitoring therapy, choosing antibiotics in non-responders, and screening before extensive restorative or implant therapy. **Immunologic and biochemical** tests of host response are being developed `[CCP p153]`."""
            },
            {
                "title": "4. Choosing the Test and the Threshold",
                "content": """| | Highly sensitive test | Highly specific test |
|---|---|---|
| Rarely gives | False negatives | False positives |
| Choose when | **Missing** the disease is severe (HIV; active periodontal disease) | A **false label** harms emotionally, physically or financially |
| Most informative if | **Negative** (rules out) | **Positive** (rules in) |

`[CCP p153-p154]`

- Sensitivity comes at the **expense of specificity**. Raising the blood pressure threshold from 90 to 100 mm Hg gives fewer false positives (more specific) and more false negatives (less sensitive) `[CCP p154]`.
- Place the threshold by the **penalty** for the wrong decision `[CCP p154]`.
- **Effect of prevalence** `[CCP p154]`: as prevalence falls, more positives are false; near zero the positive predictive value approaches **zero**. As it rises, more negatives are false; near 100% the negative predictive value approaches **zero**."""
            },
            {
                "title": "5. Risk, Risk Factors and Risk Assessment",
                "content": """**Risk** `[CCP p154]`: the likelihood that a person will get a disease in a specified time period.

**Risk factors** `[CCP p154]`: characteristics of individuals that place them at increased risk for getting a disease.

- Exposure must occur **before** onset; it may be single, episodic or continuous.
- Removal should reduce risk, but **may not make existing disease disappear**.
- Rarely does one factor explain a person's entire risk; importance changes with knowledge.

**Risk assessment** `[CCP p154]`: predicting an individual's probability of disease. Uses:

1. Predict **who is at risk** (smokers, diabetics) and set hygiene appointments.
2. **Aid diagnosis** (*A. actinomycetemcomitans* in an adolescent with first molar bone loss).
3. **Prevent** disease by modifying risk factors (smoking cessation)."""
            },
            {
                "title": "6. Prognosis and Prognostic Factors",
                "content": """**Prognosis** `[CCP p154]`: the prediction of the course or outcome of the disease.

- Periodontal outcomes: **tooth loss, recurrent disease, loss of function** `[CCP p155]`.
- **Prognostic factors** predict outcome **once disease is present**: tooth type, furcation involvement, bone loss, pocket depth, tooth mobility, occlusal force, home care, systemic disease, cigarette smoking `[CCP p155]`.
- With disease present, two processes run together: **reduce risk in healthy sites** and **improve prognosis in diseased sites** `[CCP p155]`.
- A confirmed etiologic factor need not have the same effect on **response to treatment**: smoking may affect mucogingival root coverage more than regenerative bone grafting `[CCP p159]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Two-by-Two Table",
                "content": "Draw the table with cells A to D; mark sensitivity and specificity down the columns and predictive values along the rows `[CCP p153]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Risk Factor vs Prognostic Factor",
                "headers": ["Feature", "Risk factor", "Prognostic factor"],
                "rows": [
                    ["**Predicts**", "Who will get the disease", "Course or outcome of existing disease"],
                    ["**Applies**", "Before onset", "After onset"],
                    ["**Examples**", "Smoking, diabetes", "Furcation, bone loss, mobility, smoking"],
                    ["**Source**", "CCP p154", "CCP p154-p155"]
                ]
            }
        ],
        "must_draw": "Two-by-two table of test result against true disease status with the four formulas.",
        "viva_questions": [
            "Define sensitivity. (Answer: Proportion of subjects with the disease who test positive, A / (A + C) [CCP p153].)",
            "Define specificity. (Answer: Proportion of subjects without the disease who test negative, D / (B + D) [CCP p153].)",
            "When is a sensitive test most informative? (Answer: When negative [CCP p153].)",
            "When is a specific test most informative? (Answer: When positive [CCP p154].)",
            "Define positive predictive value. (Answer: Probability that a person with a positive test has the disease, A / (A + B) [CCP p154].)",
            "How does low prevalence affect positive predictive value? (Answer: It falls toward zero because more positives are false [CCP p154].)",
            "What happens to specificity if the threshold is raised? (Answer: It increases, while sensitivity decreases [CCP p154].)",
            "What sequence of tests is used? (Answer: Sensitive first to rule out, then specific to rule in [CCP p154].)",
            "Define risk. (Answer: Likelihood that a person will get a disease in a specified time period [CCP p154].)",
            "Must a risk factor come before disease? (Answer: Yes [CCP p154].)",
            "Define prognosis. (Answer: Prediction of the course or outcome of the disease [CCP p154].)",
            "Name one factor that is both risk and prognostic. (Answer: Smoking [CCP p155].)",
            "Uses of microbiologic tests? (Answer: Treatment planning, recall intervals, monitoring, antibiotic choice, screening before restorative or implant therapy [CCP p153].)"
        ]
    },
    {
        "id": "class_ch08_indices_gingival",
        "title": "Dental Indices: Definition, Ideal Requirements & Uses; Gingival Index (Loe and Silness), PMA, Modified Gingival & Bleeding Indices",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "13 min read",
        "key_points": [
            "An index gives numerical values on a graduated scale with definite upper and lower limits (ECP Reference, p77).",
            "The ideal index is simple, quick, accurate, reproducible and quantitative (CCP Reference, p155).",
            "Gingival index (Loe and Silness, 1963): four areas per tooth, scored 0 to 3 (CCP p155; ECP p78-p79).",
            "GI grades: 0.1 to 1.0 mild, 1.1 to 2.0 moderate, 2.1 to 3.0 severe (CCP p156; ECP p79).",
            "Bleeding on probing separates GI score 2 from score 1 (CCP p155; ECP p79).",
            "Modified gingival index drops probing and scores 0 to 4 (CCP p156).",
            "PMA index (Schour and Massler, 1944) counts affected gingival units (ECP p78).",
            "Sulcus bleeding index is scored 0 to 5 at 30 seconds; papillary bleeding index 0 to 4 (ECP p79)."
        ],
        "clinical_pearl": "Bleeding on gentle probing may appear before any change in color, form or texture, and is objective. But it may come from periodontitis, so a bleeding index alone cannot separate it from gingivitis (CCP p156).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Define index. Give the ideal requirements and uses of an index and describe the indices used to assess gingival inflammation. (Predicted)

### Short Essay (5 marks)

1. Gingival index of Loe and Silness. (Predicted)
2. Gingival bleeding indices. (Predicted)
3. Modified gingival index. (Predicted)

### Brief Answers (2-3 marks)

1. Define an index.
2. PMA index.
3. Criteria for sulcus bleeding index score 1.
4. Two changes made in the modified gingival index."""
            },
            {
                "title": "2. Definition, Criteria and Characteristics",
                "content": """**Index** `[ECP p77]`
> "Indices are numerical values describing the relative status of the population on a graduated scale with definite upper and lower limits, which are designed to permit and facilitate comparisons with other populations and are classified by the same criteria and methods."

**Index** `[CCP p155]`
> "Indices are methods for quantifying the amount and severity of diseases or conditions in individuals or populations."

**Criteria for selecting an index** `[ECP p77]`

1. Simple to use and calculate.
2. Permits screening of many people in a short time.
3. Minimum armamentarium and expenditure.
4. Clear-cut, understandable criteria, for inter- and intraexaminer reproducibility and standardization.
5. As free as possible from subjective interpretation.
6. Defines clinical conditions objectively.
7. Reproducible, valid and reliable.

**Further characteristics** `[ECP p77]`: accurate; amenable to statistical analysis; not excessively time consuming; no patient discomfort, acceptable to the patient."""
            },
            {
                "title": "3. Uses and List of Indices",
                "content": """| Setting | Uses |
|---|---|
| **Individual patients** | Help the patient recognize an oral problem; show effectiveness of oral hygiene; motivate; evaluate treatment over time |
| **Research** | Baseline data; effectiveness of agents; effectiveness of mechanical devices (toothbrushes, interdental devices, water irrigators) |
| **Community health** | Prevalence and trends of incidence; baseline of dental health practices; needs of a community and results of programs |

`[ECP p77]`

| Purpose | Indices |
|---|---|
| **Gingival inflammation** | PMA; gingivitis component of the periodontal disease index; gingival index; bleeding indices (sulcus, papillary, bleeding points, interdental, gingival bleeding) |
| **Periodontal destruction** | Russell's periodontal index; Ramfjord's periodontal disease index; extent and severity index; gingival bone count; periodontal severity index |
| **Plaque** | Ramfjord plaque component; OHI-S; Turesky-Gilmore-Glickman; Silness and Loe; modified navy; PHP; plaque weight; plaque-free score; O'Leary plaque control record |
| **Calculus** | OHI-S component; Ramfjord component; probe method (Volpe); calculus surface index (Ennever); marginal line calculus index (Muhlemann and Villa) |
| **Treatment needs** | Gingival periodontal index; CPITN (Ainamo); PTNS (Bellini) |

`[ECP p77-p78]`

- Gingival indices measure one or more of: **color, contour, bleeding, extent of involvement, crevicular fluid flow** `[CCP p155]`."""
            },
            {
                "title": "4. PMA Index and Gingival Component of the PDI",
                "content": """**Papillary marginal attached (PMA) index, Schour and Massler, 1944** `[ECP p78]`

- Counts the **number of units affected** rather than severity, like the DMF index.
- Units: **papillary (P), marginal (M), attached (A)**; inflammation present 1, absent 0.
- P, M and A totals are added to give the score per person.
- Severity was added later: P on **0 to 5**, M and A on **0 to 3**.
- ECP heads the section "Papillary Marginal Attachment"; its list and components say **attached** `[ECP p77-p78]`.

**Gingival component of the periodontal disease index (Ramfjord)** `[ECP p78]`

- Six Ramfjord teeth; add gingival unit values and divide by the number of teeth present."""
            },
            {
                "title": "5. Gingival Index (Loe and Silness, 1963)",
                "content": """**Purpose:** severity and quantity of gingival inflammation in individuals or large populations; **only gingival tissues** are assessed `[CCP p155]`.

**Areas** `[CCP p155]`: facial, mesial, distal, lingual. ECP: distal facial papilla, facial margin, mesial facial papilla, entire lingual gingival margin `[ECP p78-p79]`.

**Instrument:** probe run along the soft tissue wall of the crevice `[CCP p155]`; a blunt instrument `[ECP p79]`.

| Score | Criteria (CCP Box 8-1, p155) | ECP p79 |
|---|---|---|
| **0** | Normal gingiva | No inflammation |
| **1** | Mild: slight change in color and slight edema; **no bleeding on probing** | Mild, no bleeding on probing |
| **2** | Moderate: redness, edema, glazing; **bleeding on probing** | Moderate, bleeding on probing |
| **3** | Severe: marked redness and edema; ulceration; tendency to **spontaneous bleeding** | Severe inflammation |

**Calculation:** four area scores / 4 = tooth score; sum of tooth scores / number of teeth = GI for the person. All or selected teeth `[CCP p155; ECP p79]`.

| GI score | Interpretation |
|---|---|
| 0.1 to 1.0 | Mild |
| 1.1 to 2.0 | Moderate |
| 2.1 to 3.0 | Severe |

`[CCP p156; ECP p79]`"""
            },
            {
                "title": "6. Modified Gingival Index",
                "content": """`[CCP p156, Box 8-2]` Two changes to the GI:

1. **No gingival probing** (it could disturb plaque and irritate gingiva); allows repeated evaluation and calibration of examiners.
2. **Redefined scores** for mild and moderate inflammation, to detect early subtle change.

| Score | Criteria |
|---|---|
| **0** | Absence of inflammation |
| **1** | Mild: slight color change, little texture change of **any portion of, but not the entire**, marginal or papillary unit |
| **2** | Mild, criteria as above, involving the **entire** marginal or papillary unit |
| **3** | Moderate: glazing, redness, edema and/or hypertrophy |
| **4** | Severe: marked redness, edema and/or hypertrophy; spontaneous bleeding, congestion or ulceration |

- MGI 3 and 4 correspond to GI 2 and 3.
- Four units per tooth (two marginal, two papillary); full or partial mouth; mean of unit scores.
- Perhaps the **most widely used index in clinical trials** of therapeutic agents.
- Does not assess pockets or attachment loss."""
            },
            {
                "title": "7. Gingival Bleeding Indices",
                "content": """| Index | Method | Reading time | Score |
|---|---|---|---|
| **Sulcus bleeding index** (Muhlemann and Son, 1971) | Probe parallel to the long axis; four units: labial and lingual M, mesial and distal P | 30 seconds | 0 to 5 |
| **Papillary bleeding index** (Muhlemann, 1977) | Blunt probe from the base of the papilla to its tip, mesial then distal | -- | 0 to 4 |
| **Bleeding points index** (Lenox and Kopczyk) | Probe drawn horizontally through the crevice of a quadrant (printed "gradient"); interproximal, facial, lingual | 30 seconds | Present or absent |
| **Interdental bleeding index** (Caton and Polson) | Triangular soft wooden toothpick inserted from the facial, depressing the papilla up to **2 mm**, four times | 15 seconds | Bleeding sites / sites evaluated |
| **Gingival bleeding index** (Ainamo and Bay) | Gentle probing of the crevice | 10 seconds | Percentage of margins examined |

`[ECP p79]` The ECP list on p77 credits the sulcus bleeding index to "Muhlemann and Mazor"; the text on p79 says "Muhlemann and Son (1971)". Both kept.

| Score | Sulcus bleeding index | Papillary bleeding index |
|---|---|---|
| **0** | Normal appearing gingiva, no bleeding | No bleeding |
| **1** | No color or contour change, but bleeding on probing | A single discrete bleeding point |
| **2** | Bleeding, color change, no edema or contour change | Several isolated points or a single fine line of blood |
| **3** | Bleeding, color change, mild inflammatory edema | Interdental triangle fills with blood shortly after probing |
| **4** | Bleeding, color change, severe inflammatory edema | Profuse bleeding; flows immediately into the marginal sulcus |
| **5** | Spontaneous bleeding, color change, very severe edema with or without ulceration | -- |

`[ECP p79]`

**NIDCR protocol** `[CCP p156]`: facial and mesiofacial sites of teeth in **two random quadrants** (one maxillary, one mandibular). NIDR probe, graduated at **2, 4, 6, 8, 10, 12 mm**. Dry; start with the most posterior tooth except the third molar; place the probe **2 mm** into the sulcus at the facial site and sweep to the mesial interproximal area; then record bleeding at each site.

- Bleeding on routine charting probes deeper than epidemiologic sweeping, so bleeding is more likely `[CCP p159]`.
- After plaque and calculus removal, ulceration heals in **7 to 10 days**; it can return within **2 days** if plaque reaccumulates `[CCP p159]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Gingival Index Areas and Scores",
                "content": "Draw a tooth with its facial margin, two papillae and lingual margin labeled, beside the 0 to 3 scale `[CCP p155; ECP p78-p79]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Gingival Index vs Modified Gingival Index",
                "headers": ["Feature", "Gingival index", "Modified gingival index"],
                "rows": [
                    ["**Probing**", "Yes", "No"],
                    ["**Range**", "0 to 3", "0 to 4"],
                    ["**Mild inflammation**", "One score", "Two scores: part or whole of the unit"],
                    ["**Bleeding**", "Score 2 on probing; score 3 spontaneous", "Spontaneous only, score 4"],
                    ["**Source**", "CCP p155; ECP p78-p79", "CCP p156"]
                ]
            }
        ],
        "must_draw": "Tooth with the four gingival scoring areas and the 0 to 3 gingival index scale.",
        "viva_questions": [
            "Define an index. (Answer: Numerical values describing the relative status of the population on a graduated scale with definite upper and lower limits, permitting comparison with other populations classified by the same criteria and methods [ECP p77].)",
            "Ideal properties of an index? (Answer: Simple and quick, accurate, reproducible and quantitative [CCP p155].)",
            "Who gave the gingival index and when? (Answer: Loe and Silness, 1963 [ECP p78; CCP p155].)",
            "Which areas are scored in the GI? (Answer: Facial, mesial, distal and lingual [CCP p155].)",
            "GI score 2 criteria? (Answer: Moderate inflammation: redness, edema, glazing and bleeding on probing [CCP p155].)",
            "GI interpretation? (Answer: 0.1-1.0 mild, 1.1-2.0 moderate, 2.1-3.0 severe [CCP p156; ECP p79].)",
            "Two changes in the modified gingival index? (Answer: No probing, and redefined scores for mild and moderate inflammation [CCP p156].)",
            "What does PMA stand for? (Answer: Papillary, marginal and attached gingiva [ECP p78].)",
            "Does PMA count severity? (Answer: Originally only the number of units affected; severity was added later [ECP p78].)",
            "Sulcus bleeding index score 1? (Answer: No color or contour change but bleeding on probing [ECP p79].)",
            "How long after probing is the SBI read? (Answer: 30 seconds [ECP p79].)",
            "Papillary bleeding index score 3? (Answer: Interdental triangle fills with blood shortly after probing [ECP p79].)",
            "Which index uses a wooden toothpick? (Answer: Interdental bleeding index of Caton and Polson [ECP p79].)",
            "Within what time is the Ainamo and Bay index positive? (Answer: 10 seconds [ECP p79].)",
            "Markings on the NIDR probe? (Answer: 2, 4, 6, 8, 10 and 12 mm [CCP p156].)",
            "Why is bleeding a better sign than color? (Answer: It is objective and may appear before changes in color, form or texture [CCP p156].)",
            "Name indices for gingival bleeding. (Printed case question, ECP Ch 55.) (Answer: Sulcular, papillary, bleeding points, interdental and gingival bleeding indices [ECP p563].)"
        ]
    },
    {
        "id": "class_ch08_indices_destruction_needs",
        "title": "Periodontal Index (Russell), Periodontal Disease Index (Ramfjord), Extent & Severity Index, CPITN & Treatment Need Indices",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "14 min read",
        "key_points": [
            "Russell's periodontal index (1956) scores 0, 1, 2, 6 and 8; score 4 only when radiographs are available (CCP Reference, p160; ECP Reference, p80).",
            "The PI uses no calibrated probe and underestimates disease (CCP p160; ECP p80).",
            "Ramfjord's index (1959) uses teeth 16, 21, 24, 36, 41 and 44 (ECP p80; names in CCP p160).",
            "Ramfjord used the cementoenamel junction as the fixed landmark for attachment loss, the indirect method (CCP p160-p161).",
            "PDI 4: up to 3 mm apical to the CEJ; 5: 3 to 6 mm; 6: more than 6 mm (CCP p161; ECP p81).",
            "ESI = (extent, severity): percentage of sites with loss over 1 mm, and mean loss in those sites (CCP p161).",
            "CPITN records the worst finding per sextant with the WHO probe (ECP p86).",
            "Radiographic bone loss runs from the CEJ to the alveolar crest; rarely used in population surveys (CCP p162)."
        ],
        "clinical_pearl": "Attachment loss is a subtraction: (gingival margin to sulcus base) minus (gingival margin to CEJ). If the margin lies on cementum the second value is recorded as negative, so recession is added (CCP p160-p161).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe the indices used to measure periodontal destruction. (Predicted)

### Short Essay (5 marks)

1. Russell's periodontal index. (Predicted)
2. Periodontal disease index of Ramfjord. (Predicted)
3. CPITN. (Predicted)
4. Extent and severity index. (Predicted)

### Brief Answers (2-3 marks)

1. Name the Ramfjord teeth.
2. Drawback of the periodontal index.
3. Index teeth of the CPITN.
4. What does ESI (20, 3.0) mean?"""
            },
            {
                "title": "2. Periodontal Index (Russell, 1956)",
                "content": """**Equipment:** light source, mouth mirror, explorer; **no probing** (it "added little and proved to be a troublesome focus of examiner disagreement") `[CCP p160]`. All teeth present are examined `[ECP p80]`.

| Score | Criteria for field studies | Radiographic criteria (ECP Table 5.1) |
|---|---|---|
| **0** | **Negative:** no overt inflammation nor loss of function | Essentially normal |
| **1** | **Mild gingivitis:** overt inflammation in the free gingiva that does not circumscribe the tooth | -- |
| **2** | **Gingivitis:** inflammation completely circumscribes the tooth; no apparent break in the epithelial attachment | -- |
| **4** | Used **only when radiographs are available** (ECP) | Early notch-like resorption of the alveolar crest |
| **6** | **Gingivitis with pocket formation:** attachment broken; no interference with mastication; tooth firm, not drifted | Horizontal bone loss of the entire crest, up to half the root length |
| **8** | **Advanced destruction with loss of masticatory function:** loose, drifted, dull on percussion, depressible | Loss of more than half the root length, infrabony defects, widened ligament, root resorption |

`[CCP p160; ECP p80]`

**Score per person** = sum of tooth scores / number of teeth. Population score = sum of individual scores / persons examined `[CCP p160]`.

| Clinical condition | Group PI score | Stage |
|---|---|---|
| Clinically normal supportive tissues | 0 to 0.2 | -- |
| Simple gingivitis | 0.3 to 0.9 | -- |
| Beginning destructive disease | 0.7 to 1.9 | Reversible |
| Established destructive disease | 1.6 to 5.0 | Irreversible |
| Terminal disease | 3.8 to 8.0 | Irreversible |

`[ECP p80]`

- **Uses:** epidemiological surveys, National Health Survey `[ECP p80]`. Fast and easy, gives little weight to gingivitis and great weight to advanced disease `[CCP p160]`.
- **Drawback:** **underestimates** disease, and pockets without obvious supragingival calculus."""
            },
            {
                "title": "3. Periodontal Disease Index (Ramfjord, 1959)",
                "content": """Developed after a 1957 study in **India** for the World Health Organization `[CCP p160]`.

**Ramfjord teeth** `[CCP p160; ECP p78, p80]`

| Tooth | FDI | Universal |
|---|---|---|
| Maxillary right first molar | 16 | 3 |
| Maxillary left central incisor | 21 | 9 |
| Maxillary left first premolar | 24 | 12 |
| Mandibular left first molar | 36 | 19 |
| Mandibular right central incisor | 41 | 25 |
| Mandibular right first premolar | 44 | 28 |

- A missing tooth is **not substituted** `[CCP p161]`.

| Score | Criteria |
|---|---|
| **0** | Absence of inflammation |
| **1** | Mild to moderate gingival changes, not extending all around the tooth |
| **2** | Mild to moderately severe gingivitis, extending all around the tooth |
| **3** | Severe gingivitis: marked redness, tendency to bleed, ulceration |
| **4** | Crevice extends apical to the CEJ in any area, not more than **3 mm** |
| **5** | **3 to 6 mm** apical to the CEJ |
| **6** | **More than 6 mm** apical to the CEJ |

`[CCP p161; ECP p81]` Person score = sum / teeth examined (0 to 6).

**Indirect method of measuring attachment loss** `[CCP p160-p161]`

1. **Margin on enamel:** measure margin to CEJ, then margin to sulcus base. Loss = second minus first.
2. **Margin on cementum:** CEJ to margin is recorded as a **minus** value; also measure CEJ to the base.

- **Sites:** mesial, facial, distal, lingual `[CCP p161]`; ECP records buccal and mesial `[ECP p81]`. Difference kept. Interproximal readings are taken at the buccal aspect of the contact area with the probe along the long axis.
- **Probe:** University of Michigan "0" probe `[ECP p80]`.
- The PDI also has scores for calculus, attrition, mobility and proximal contacts. Rarely used today, but the **teeth** and the **method** survive (NHANES) `[CCP p161]`."""
            },
            {
                "title": "4. Extent and Severity Index (Carlos and Coworkers)",
                "content": """- Separate estimates of **extent** and **severity**; does **not** assess gingival inflammation `[CCP p161]`.
- Diseased site: attachment loss **greater than 1 mm** (readings are rounded down, so 2 mm or more) `[CCP p161]`.
- **Extent** = percentage of sites diseased. **Severity** = mean loss per diseased site.
- **ESI (20, 3.0)** = 20% of sites diseased; mean loss in those sites 3.0 mm `[CCP p161]`.
- **Sites:** 14 in half the maxilla and 14 in the contralateral mandible, NIDR probe, Ramfjord criteria `[ECP p81]`. Little information is lost by the half-mouth method `[CCP p161]`.
- **Concept:** chronic process with intermittent activity and remission, affecting sites at different rates `[ECP p81]`."""
            },
            {
                "title": "5. Radiographic Assessment and the NIDCR Protocol",
                "content": """**Radiographic indices** `[ECP p81]`

- **Gingival bone count index (Dunning and Leach):** gingival condition 0 to 3 and level of the crest.
- **Periodontitis severity index (Adams and Nystrom):** clinical inflammation x interproximal bone loss, using a modified **Schei ruler**.

**Radiographs in surveys** `[CCP p162]`: rarely used, for ethical and practical reasons. Bite-wings; **CEJ to alveolar crest**, in mm or percentage of root length; thresholds from over 1 mm to over 3 mm. Highly correlated with probed attachment loss.

- **Sources of error:** (1) projection geometry; (2) film contrast and density; (3) obstruction by other structures. Computer programs detect changes as small as **0.5 mm**; digital subtraction radiography and densitometric analysis help.

**NIDCR periodontal assessment (NHANES III)** `[CCP p161-p162]`: periodontal destruction, gingival assessment, calculus.

| Component | Method | Score |
|---|---|---|
| **Attachment loss, pocket depth** | Facial and mesiofacial sites, two random quadrants, indirect method | mm |
| **Furcation** | Eight teeth: maxillary first and second molars and first premolars, mandibular first and second molars; #17 explorer (maxillary), #3 cowhorn (mandibular) | 0 none; 1 partial; 2 through |
| **Calculus** | Same sites, NIDCR probe | 0 none; 1 supragingival only; 2 supragingival and subgingival |

- CCP says "eight teeth", but the teeth named (first and second molars in both jaws and maxillary first premolars) count as **ten** in a full mouth; eight does not follow from the list `[CCP p162]`.
- From 1999 NHANES is **continuous**, released every 2 years; a third site was added in 1999-2000 `[CCP p162]`."""
            },
            {
                "title": "6. CPITN (Ainamo and Associates)",
                "content": """**Community periodontal index of treatment needs** `[ECP p86]`

- Recorded by **sextants**. Third molars excluded unless they function as second molars.
- A sextant needs **two or more teeth** not indicated for extraction.
- **Index teeth:** 17, 16 | 11 | 26, 27 | 47, 46 | 31 | 36, 37. Worst finding recorded. **WHO probe.**

| Order printed | Periodontal status | Treatment need (as printed, 0 to 3) |
|---|---|---|
| 1 | Healthy periodontium | **0:** no treatment needed |
| 2 | Bleeding, seen directly or by mouth mirror | **1:** oral hygiene needs improvement |
| 3 | Calculus felt; entire black (printed "blunt") area of the probe visible | **2:** oral hygiene improvement and professional scaling |
| 4 | Pocket 4 or 5 mm | 2 (Extra: pairing not printed) |
| 5 | Pocket more than 6 mm | **3:** oral hygiene improvement, professional scaling and complex treatment |

- ECP prints the status list numbered 1 to 5 and the needs 0 to 3 as separate lists; the row pairing, and the usual status codes 0 to 4, are **Extra**.
- **Advantage:** rapid examination of a population.
- **Disadvantages:** information lost when only the worst score is kept; underestimates pockets greater than 6 mm in older groups and overestimates scaling need in younger groups."""
            },
            {
                "title": "7. Gingival Periodontal Index and PTNS",
                "content": """**Gingival periodontal index** `[ECP p85]`: assesses (1) gingival status, (2) periodontal status, (3) materia alba, calculus and overhangs together. **Six segments** (anterior, left and right posterior in each arch); the worst condition in each is scored.

| Score | Gingival status |
|---|---|
| **0** | Tissue tightly adapted, firm, physiologic architecture |
| **1** | Slight to moderate inflammation, not completely surrounding any one tooth |
| **2** | Above changes completely encircling one or more teeth |
| **3** | Marked inflammation: ulceration, spontaneous hemorrhage, loss of continuity of papilla, marked deviation from contour, recession, clefts |

Gingival status = sum of scores / number of segments.

**Periodontal treatment need system (Bellini)** `[ECP p86]`: four classes, by procedures relative to **time** requirement.

| Class | Unit | Plaque | Calculus or overhangs | Inflammation | Pocket |
|---|---|---|---|---|---|
| **0** | Mouth | No | No | No | No |
| **A** | Mouth | Yes | No | Yes | Under 5 mm |
| **B** | Quadrant | Yes | Yes | Yes | Under 5 mm |
| **C** | Quadrant | Yes | Yes | Yes | Over 5 mm (text: 5 mm or deeper) |"""
            },
            {
                "title": "8. Must-Draw Diagram: Indirect Measurement of Attachment Loss",
                "content": "Draw two teeth, one with the margin on enamel and one with recession, marking the CEJ, gingival margin, sulcus base and the subtraction `[CCP p160-p161]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "PI vs PDI vs ESI",
                "headers": ["Feature", "Periodontal index", "Periodontal disease index", "Extent and severity index"],
                "rows": [
                    ["**Author**", "Russell, 1956", "Ramfjord, 1959", "Carlos and coworkers"],
                    ["**Teeth**", "All present", "Six selected", "Half mouth, 28 sites"],
                    ["**Probe**", "No", "Yes", "Yes (NIDR)"],
                    ["**Scores**", "0, 1, 2, (4), 6, 8", "0 to 6", "Percentage and mm"],
                    ["**Gingivitis included**", "Yes", "Yes", "No"],
                    ["**Source**", "CCP p160; ECP p80", "CCP p160-p161; ECP p80-p81", "CCP p161; ECP p81"]
                ]
            }
        ],
        "must_draw": "Indirect measurement of attachment loss with the gingival margin on enamel and on cementum.",
        "viva_questions": [
            "Who developed the periodontal index? (Answer: Russell, 1956 [CCP p160; ECP p80].)",
            "Scores of the periodontal index? (Answer: 0, 1, 2, 6 and 8, with 4 when radiographs are available [CCP p160; ECP p80].)",
            "PI score 6? (Answer: Gingivitis with pocket formation; tooth firm, no loss of function [CCP p160; ECP p80].)",
            "Main criticism of the PI? (Answer: It underestimates disease [CCP p160; ECP p80].)",
            "Name the Ramfjord teeth. (Answer: 16, 21, 24, 36, 41 and 44 [ECP p80; CCP p160].)",
            "Is a missing Ramfjord tooth substituted? (Answer: No [CCP p161].)",
            "What fixed landmark did Ramfjord introduce? (Answer: Cementoenamel junction [CCP p160].)",
            "PDI score 5? (Answer: Crevice 3 to 6 mm apical to the CEJ [CCP p161; ECP p81].)",
            "What is the indirect method? (Answer: Margin to sulcus base minus margin to CEJ [CCP p161].)",
            "What does ESI (20, 3.0) mean? (Answer: 20% of sites diseased with a mean loss of 3.0 mm in them [CCP p161].)",
            "Threshold for a diseased site in the ESI? (Answer: Attachment loss greater than 1 mm [CCP p161].)",
            "CPITN index teeth? (Answer: 17, 16, 11, 26, 27, 47, 46, 31, 36, 37 [ECP p86].)",
            "Which probe is used in the CPITN? (Answer: WHO probe [ECP p86].)",
            "Treatment need 3 in the CPITN? (Answer: Oral hygiene improvement, professional scaling and complex treatment [ECP p86].)",
            "Two disadvantages of the CPITN? (Answer: Information is lost by keeping the worst score; underestimates deep pockets in older and overestimates scaling in younger groups [ECP p86].)",
            "How is radiographic bone loss measured? (Answer: CEJ to alveolar crest on bite-wings [CCP p162].)",
            "PTNS class C? (Answer: Quadrant with plaque, calculus or overhangs, inflammation and pockets over 5 mm [ECP p86].)",
            "Scores for furcation in the NIDCR protocol? (Answer: 0 none, 1 partial, 2 through [CCP p162].)"
        ]
    },
    {
        "id": "class_ch08_indices_plaque_calculus_mobility",
        "title": "Plaque Index (Silness and Loe), OHI-S (Greene and Vermillion), Turesky Modification, Calculus Indices & Tooth Mobility Indices",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "12 min read",
        "key_points": [
            "OHI-S (Greene and Vermillion, 1964) = debris index + calculus index, each 0 to 3 (ECP Reference, p82).",
            "OHI-S levels: 0.0 to 1.2 good, 1.3 to 3.0 fair, 3.1 to 6.0 poor (ECP p82).",
            "DI-S or CI-S levels: 0.0 to 0.6 good, 0.7 to 1.8 fair, 1.9 to 3.0 poor (ECP p82).",
            "OHI-S surfaces: facial of 3, 8, 14, 24; lingual of 19 and 30 (ECP p82).",
            "Silness and Loe plaque index (1964) scores thickness at the gingival area and ignores coronal extent (ECP p82).",
            "Turesky-Gilmore-Glickman modification of Quigley-Hein (1970): 0 to 5 after disclosing (ECP p82).",
            "O'Leary plaque control record: under 10% is the guideline before surgery or restorative work (ECP p84).",
            "Miller's mobility index 1938; Glickman's 1972 (ECP p83)."
        ],
        "clinical_pearl": "Use O'Leary's record or a plaque-free score to decide when to operate: about 10% plaque surfaces, or better than 90% plaque-free, after initial therapy (ECP p84).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe the indices used to assess plaque and calculus. (Predicted)

### Short Essay (5 marks)

1. Simplified oral hygiene index. (Predicted)
2. Plaque index of Silness and Loe. (Predicted)
3. Tooth mobility indices. (Predicted)

### Brief Answers (2-3 marks)

1. Teeth and surfaces for the OHI-S.
2. Turesky modification of the Quigley-Hein index.
3. O'Leary plaque control record.
4. Nyman's mobility degrees."""
            },
            {
                "title": "2. Simplified Oral Hygiene Index (Greene and Vermillion, 1964)",
                "content": """`[ECP p82]` Measures tooth surface covered by **debris** and **calculus**.

- **Instruments:** mouth mirror and Shepherd's crook or sickle-type explorer; **no disclosing agent**.
- **Surfaces:** facial of **3, 8, 14, 24**; lingual of **19, 30**.
- **DI-S:** explorer moved from the incisal third toward the gingival third.
- **CI-S:** explorer in the distal gingival crevice, drawn subgingivally from distal to mesial contact.

| Score | Debris index (DI-S) | Calculus index (CI-S) |
|---|---|---|
| **0** | No debris or stain | No calculus |
| **1** | Soft debris on not more than one-third, or extrinsic stains without debris | Supragingival calculus on not more than one-third |
| **2** | More than one-third, not more than two-thirds | More than one-third, not more than two-thirds, and/or individual **flecks** of subgingival calculus |
| **3** | More than two-thirds | More than two-thirds, and/or a continuous **heavy band** of subgingival calculus |

**Calculation:** each component = total / surfaces examined; **OHI-S = DI-S + CI-S**.

| Level | DI-S or CI-S | OHI-S |
|---|---|---|
| **Good** | 0.0 to 0.6 | 0.0 to 1.2 |
| **Fair** | 0.7 to 1.8 | 1.3 to 3.0 |
| **Poor** | 1.9 to 3.0 | 3.1 to 6.0 |"""
            },
            {
                "title": "3. Plaque Index (Silness and Loe, 1964)",
                "content": """`[ECP p82-p83]` Unique: ignores coronal extent and assesses only the **thickness of plaque at the gingival area**.

- **Surfaces:** distofacial, facial, mesiofacial, lingual; whole dentition or selected teeth.
- Mouth mirror, light, explorer and **air-drying**.

| Score | Criteria |
|---|---|
| **0** | No plaque in the gingival area |
| **1** | Film adhering to the free gingival margin and adjacent tooth; recognized only by **running a probe** across the surface |
| **2** | Moderate accumulation in the pocket and on the margin and/or tooth, seen by the **naked eye** |
| **3** | **Abundance** of soft matter in the pocket and/or on the margin and tooth |

Tooth score = four scores / 4; person = sum of tooth scores / teeth examined."""
            },
            {
                "title": "4. Other Plaque Indices",
                "content": """**Turesky-Gilmore-Glickman modification of Quigley-Hein (1970)** `[ECP p82]`: facial and lingual surfaces of **all teeth after disclosing**. Useful in longitudinal studies and trials.

| Score | Criteria |
|---|---|
| **0** | No plaque |
| **1** | Separate flecks at the cervical margin |
| **2** | Thin continuous band, up to 1 mm |
| **3** | Band wider than 1 mm, less than one-third of the crown |
| **4** | At least one-third, less than two-thirds |
| **5** | Two-thirds or more |

**Plaque component of the PDI (Ramfjord)** `[ECP p81]`: six Ramfjord teeth, **Bismarck brown**; missing teeth not substituted; only fully erupted teeth.

| Score | Criteria |
|---|---|
| **0** | No plaque |
| **1** | On some but not all interproximal, buccal and lingual surfaces |
| **2** | On all, covering less than one-half |
| **3** | On all, covering more than one-half |

| Index | Key points |
|---|---|
| **Modified navy** `[ECP p83]` | Emphasizes the gingival two-thirds. Gingival third in two horizontal halves, each split into distal, middle, mesial; middle third into distal and mesial halves; incisal third undivided. Total / surfaces. Variation: distal mesial plaque index (DMPI) |
| **Patient hygiene performance (PHP)**, Podshadley and Haley `[ECP p84]` | First index solely to assess debris removal after brushing instruction. Teeth printed as 3, 8, 18, 19, 24, 30; debris 1 or 0. Good 0.1 to 1.7, fair 1.8 to 3.4, poor 3.5 to 5.0 |
| **Plaque weight** `[ECP p84]` | Mylar foils on the lingual of lower anteriors weighed after a set time; direct removal is simpler but less precise |
| **Plaque-free score**, Grant, Stern and Everett `[ECP p84]` | All erupted teeth, four surfaces, disclosed. Plaque-free surfaces / available surfaces x 100. Papillary bleeding also noted: 32 teeth have 30 interdental areas |
| **Plaque control record**, O'Leary `[ECP p84]` | Similar. 0% ideal; **under 10%** guideline, equal to **over 90%** plaque-free |

**Printing points** `[ECP p84]`: the "excellent" score for PHP is left blank. The PHP list repeats 18 and 19 where the OHI-S list has 14 and 19; possible misprint, kept as printed."""
            },
            {
                "title": "5. Calculus Indices",
                "content": """| Index | Method | Score |
|---|---|---|
| **OHI-S component** | As above `[ECP p82, p84]` | 0 to 3 |
| **Ramfjord component of the PDI** | Teeth 3, 9, 12, 19, 25, 28; four surfaces; explorer. High reproducibility, quick `[ECP p84-p85]` | Range 0 to 3: supragingival calculus (printed "plaque") not more than 1 mm; moderate supra- and subgingival; abundant |
| **Probe method, Volpe** | Lingual of six mandibular teeth, graduated probe. Longitudinal studies; reproducible but needs excessive training `[ECP p85]` | Millimeters |
| **Calculus surface index, Ennever** | Four mandibular incisors; tests agents rapidly `[ECP p85]` | Not over 0.5 mm; not over 1 mm; over 1 mm |
| **Marginal line calculus index, Muhlemann and Villa** | Supragingival calculus along the margin, lingual of four mandibular incisors `[ECP p85]` | -- |
| **NIDCR** | 0 none, 1 supragingival, 2 supra- and subgingival `[CCP p162]` | 0 to 2 |"""
            },
            {
                "title": "6. Tooth Mobility Indices",
                "content": """`[ECP p83-p84]`

| Index | Grades |
|---|---|
| **Miller, 1938** | (1) First distinguishable sign of movement; (2) crown deviates within 1 mm of normal; (3) easily noticeable, more than 1 mm in any direction, or rotated or depressed in the socket |
| **Glickman, 1972** | I slightly more than normal; II moderately more; III severe faciolingual and/or mesiodistal with vertical displacement |
| **Prichard, 1972** | Slight; moderate; extensive lateral or mesiodistal with vertical displacement (signs used for refinement) |
| **Wasserman, 1973** | Normal; slight, less than 1 mm buccolingual; moderate, up to about 2 mm; severe, more than 2 mm |
| **Nyman, 1975** | 0: less than 0.2 mm; 1: 0.2 to 1 mm; 2: 1 to 2 mm; 3: over 2 mm and/or vertical |
| **"Flezer" (as printed), 1980** | M0 firm; M1 slight; M2 definite to considerable, no impairment of function; M3 extreme, loose tooth, incompatible (printed "incomparable") with function |"""
            },
            {
                "title": "7. Must-Draw Diagram: Debris and Plaque Scores",
                "content": "Draw four crowns with debris covering none, one-third, two-thirds and more, for DI-S 0 to 3, and the OHI-S interpretation bar `[ECP p82]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Plaque Index vs OHI-S vs Turesky Modification",
                "headers": ["Feature", "Plaque index", "OHI-S", "Turesky modification"],
                "rows": [
                    ["**Author, year**", "Silness and Loe, 1964", "Greene and Vermillion, 1964", "Turesky, Gilmore, Glickman, 1970"],
                    ["**Assesses**", "Thickness at the gingival area", "Area of debris and calculus", "Area from the cervical margin"],
                    ["**Disclosing**", "Not used", "Not used", "Used"],
                    ["**Teeth**", "All or selected", "Six surfaces", "All teeth"],
                    ["**Range**", "0 to 3", "0 to 6", "0 to 5"],
                    ["**Source**", "ECP p82-p83", "ECP p82", "ECP p82"]
                ]
            }
        ],
        "must_draw": "Four crowns showing DI-S scores 0 to 3 with the OHI-S interpretation scale.",
        "viva_questions": [
            "Components of the OHI-S? (Answer: Simplified debris index and simplified calculus index [ECP p82].)",
            "Teeth examined in the OHI-S? (Answer: Facial of 3, 8, 14, 24 and lingual of 19, 30 [ECP p82].)",
            "Interpret an OHI-S of 1.0. (Answer: Good, 0.0 to 1.2 [ECP p82].)",
            "OHI-S poor range? (Answer: 3.1 to 6.0 [ECP p82].)",
            "Is a disclosing agent used in the OHI-S? (Answer: No [ECP p82].)",
            "What is unique about the Silness and Loe plaque index? (Answer: It assesses thickness of plaque at the gingival area and ignores coronal extent [ECP p82].)",
            "Plaque index score 1? (Answer: A film recognized only by running a probe across the tooth [ECP p83].)",
            "Turesky score 2? (Answer: Thin continuous band up to 1 mm at the cervical margin [ECP p82].)",
            "Stain used in the Ramfjord plaque component? (Answer: Bismarck brown [ECP p81].)",
            "Goal in O'Leary's record? (Answer: Less than 10% of surfaces with plaque [ECP p84].)",
            "First index for assessing debris removal after instruction? (Answer: Patient hygiene performance index of Podshadley and Haley [ECP p84].)",
            "How is plaque-free score calculated? (Answer: Plaque-free surfaces divided by available surfaces x 100 [ECP p84].)",
            "Which calculus index uses a graduated probe? (Answer: Probe method of Volpe and associates [ECP p85].)",
            "Teeth in the calculus surface index? (Answer: Four mandibular incisors [ECP p85].)",
            "Miller's second grade? (Answer: Crown deviates within 1 mm of its normal position [ECP p83].)",
            "Nyman degree 3? (Answer: Mobility over 2 mm and/or vertical mobility [ECP p83].)",
            "Glickman grade III? (Answer: Severe faciolingual and/or mesiodistal mobility with vertical displacement [ECP p83].)",
            "Name indices for oral hygiene. (Printed case question, ECP Ch 55.) (Answer: Oral hygiene index and its simplified form, patient hygiene performance index, plaque index, Turesky modification of Quigley-Hein, calculus index [ECP p563].)"
        ]
    },
    {
        "id": "class_ch08_epidemiology_gingivitis_chronic",
        "title": "Epidemiology of Gingivitis & Chronic Periodontitis: Prevalence, Trends in National Surveys, Progression & Experimental Gingivitis",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "12 min read",
        "key_points": [
            "NHANES III (1988-1994): 54% of persons aged 13 and older had gingival bleeding at one or more sites (CCP Reference, p156).",
            "Bleeding was most prevalent at 13 to 17 years, 63% (CCP p157).",
            "Experimental gingivitis: 12 subjects developed gingivitis in 10 to 21 days; resolved within 1 week of hygiene (CCP p159).",
            "Mean GI rose from 0.27 to 1.05 without brushing (CCP p159).",
            "Attachment loss over 3 mm: 53.1% of adults aged 30 and older; 35.7% at 30-39 to 89.2% at 80-90 (CCP p162).",
            "Pockets over 4 mm: 23.1%; no rise with age (CCP p163).",
            "Chronic periodontitis progresses slowly, in a minority of adults and sites (CCP p164).",
            "Survey methods differ, so no trend in prevalence can be claimed (CCP p157, p163-p164)."
        ],
        "clinical_pearl": "How much periodontitis there is depends on the case definition: 99% of adults have attachment loss over 1 mm, but only 7% have loss over 7 mm (CCP p162-p163).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe the epidemiology of gingivitis and chronic periodontitis. (Predicted)

### Short Essay (5 marks)

1. Experimental gingivitis study of Loe et al. (Predicted)
2. Prevalence of chronic periodontitis and the effect of case definition. (Predicted)
3. Rate of progression of chronic periodontitis. (Predicted)

### Brief Answers (2-3 marks)

1. When does experimental gingivitis appear?
2. Why does attachment loss, but not pocket depth, increase with age?
3. Why is bleeding reduced in smokers?
4. What is a gingivitis case?"""
            },
            {
                "title": "2. Case Definitions",
                "content": """**Gingivitis** `[CCP p155]`
> "inflammation of the gingiva in which the junctional epithelium remains attached to the tooth at its original level."

- This would exclude any tooth with attachment loss; plaque-induced gingivitis with **nonprogressing** loss is now recognized.
- A **gingivitis case** is generally a person with at least **mild inflammation in at least one gingival unit** assessed. No universal threshold exists `[CCP p155]`.

**Periodontitis** `[CCP p160]`
> "inflammation of the periodontium that extends beyond the gingiva and produces destruction of the connective tissue attachment of the teeth."

- The amount of disease needed to call a person a case **varies widely** between studies `[CCP p160]`."""
            },
            {
                "title": "3. Gingivitis: How Much and in Whom",
                "content": """| Finding | Value |
|---|---|
| Persons 13 and older with one or more bleeding sites, NHANES III | **54%** `[CCP p156]` |
| Counting only sites without attachment loss | **47%** (about 7% bled only at sites with loss) `[CCP p157]` |
| Peak age group, 13 to 17 years | **63%** `[CCP p157]` |
| Sites bleeding per person: all persons / those with bleeding | **10% / 18%** `[CCP p157]` |
| U.S. schoolchildren 14 to 17 years | **61.5%**; 65% at 14, 57% at 17; 6% of sites `[CCP p157]` |

- Declines gradually to the **35 to 44** group, rises at **45 to 54**, then fairly constant `[CCP p157]`.
- **Typical profile** `[CCP p157, p159]`: adolescents more than prepubertal children or adults; pregnancy; **males** more than females at all ages, with more sites, probably from poorer plaque control.
- **Puberty:** raised testosterone (boys), estradiol and progesterone (girls) accompany higher *Prevotella intermedia* and *P. nigrescens* `[CCP p157, p159]`."""
            },
            {
                "title": "4. Gingivitis: Why",
                "content": """**Experimental gingivitis (Loe et al.)** `[CCP p159]`

- **12 individuals** (9 dental students, 1 instructor, 2 laboratory technicians) stopped all oral hygiene.
- All developed gingivitis within **10 to 21 days**. Mean GI rose **0.27 to 1.05**.
- Resolved in all within **1 week** of resuming hygiene.
- **Conclusion:** bacterial plaque is **essential** in producing gingival inflammation.

- Better oral hygiene and more frequent brushing go with lower PI scores, after control for age, race, socioeconomic status, alcohol, smoking and dental visits (NHANES I) `[CCP p159-p160]`.
- Hygiene alone converts bleeding sites to nonbleeding `[CCP p159]`.
- **Smoking:** role in gingivitis unclear; bleeding is **reduced**, perhaps by the **vasoconstrictive** effect of nicotine. Consider this when assessing bleeding `[CCP p160]`."""
            },
            {
                "title": "5. National Surveys and Trends (Table 8-2)",
                "content": """`[CCP p158]`

| Survey | Years | Examined | Method | Gingivitis | Pockets | Attachment loss |
|---|---|---|---|---|---|---|
| **HES** | 1960-1962 | 18-79 | PI, no probing | 48.5% | 25.4% had pockets | Not assessed |
| **HANES I** | 1971-1974 | 6-74 | PI, no probing | 25% | 4.5% had 1-3 pockets; 12.1% had 4 or more | Not assessed |
| **HRSA** | 1981 | 19 and older | Modified PI; mesial pocket depth in mm | 50% (note) | 28% had a tooth with 4-6 mm | Not assessed |
| **NIDR** | 1985-1986 | Employed, 18-64 | Bleeding, Ramfjord technique | 44% | 13.4% had a site of 4-6 mm | 43.8%, 3 mm or more |
| **NHANES III** | 1988-1994 | 13 and older | Bleeding, Ramfjord technique | 54% | 21.0% had one or more sites (4 mm or more) | 38.1%, 3 mm or more |

- **Printing fault in CCP:** some lines are shifted between columns. Average PI per person (1.13 and 0.83), "8% had 1 or more teeth with pocket 6 mm or more" and "0.6% with pocket 7 mm or more" are printed under HES/HANES I/HRSA in places that do not fit; the most likely reading is HES 1.13, HANES I 0.83, HRSA 8%, NIDR 0.6%. The HRSA 50% probably means gingivitis **without** pockets of 4 mm or more. Check p158.
- **Trend:** populations, sampling and methods differ, so a decline in gingivitis or periodontitis **cannot be shown** `[CCP p157, p163-p164]`. The number of U.S. adults over 25 with some periodontal disease was expected to rise through at least **2010** `[CCP p164]`."""
            },
            {
                "title": "6. Chronic Periodontitis: How Much",
                "content": """NHANES III, adults **30 years and older** `[CCP p162-p163]`

| Finding | Value |
|---|---|
| Attachment loss over 1 mm / over 7 mm | **99% / 7%** |
| Over 3 mm at one or more sites | **53.1%** (text on p165: "3 mm or more", 53%) |
| By age, over 3 mm | **35.7%** at 30-39; **89.2%** at 80-90 |
| Teeth affected per person: all / those affected | **19.6% / 36.6%** |
| Pockets over 4 mm | **23.1%** of persons; 5.2% of teeth |
| Recession over 1 mm | **38%** at 30-39; **90%** at 80-90 `[CCP p165]` |

- **Teeth most affected:** maxillary molars and mandibular incisors; **least:** maxillary central incisors `[CCP p163]`.
- **Profile** `[CCP p164-p165]`: clinically significant after age **30**; males more than females.
- Attachment loss rises with age as a **cumulative effect**; pocket depth does not, probably because **recession** increases `[CCP p165]`."""
            },
            {
                "title": "7. Chronic Periodontitis: New Disease and Progression",
                "content": """No nationally representative longitudinal data exist in the United States `[CCP p164]`.

| Study | Findings |
|---|---|
| **China**, 10 years, age 20-80 | 79.8% of sites lost attachment; about 48% over 2 mm, 21.8% over 3 mm, 9% over 4 mm; **0.15 to 0.19 mm per year**; little influence of age `[CCP p164]` |
| **North Carolina**, 36 months, age 65 and older (change 3 mm or more) | 40% no change; 27.5% new lesions only; 11.1% progression only; 20.1% both `[CCP p164]` |
| **Haffajee**, Japan, 1 year, 271 persons | 27.3% had loss of 3 mm or more at one or more sites; greater with age and baseline loss `[CCP p165]` |
| **Ismail**, Tecumseh, 28 years, 167 re-examined | 13.3% lost 2 mm or more, 3.0% 3 mm, 1.2% 4 mm; 59.3% of sites unchanged; 0.04 mm per year; 10.9% of teeth lost `[CCP p165]` |
| **Albandar**, Oslo (printed "Sweden"), 6 years, 142 re-examined | 70% few or no sites; 25% moderate; 5% high rate; 90% of sites unchanged; 0.03 to 0.05 mm per year `[CCP p165]` |
| **Papapanou**, Sweden, 10 years, 201 re-examined | 17% lost 2 mm or more; 0.07 to 0.14 mm per year at 25-65; **0.28 mm** at 70 `[CCP p165]` |

- **Conclusion:** progresses fairly slowly and in only a **minority** of adults `[CCP p164]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Prevalence Bars",
                "content": "Draw bars for gingival bleeding (54%), attachment loss over 3 mm (53.1%) with its rise from 35.7% to 89.2%, and pockets over 4 mm (23.1%) `[CCP p156, p162-p163]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Attachment Loss vs Pocket Depth with Age",
                "headers": ["Feature", "Attachment loss", "Pocket depth"],
                "rows": [
                    ["**Prevalence in adults 30 and older**", "53.1% (over 3 mm)", "23.1% (over 4 mm)"],
                    ["**Change with age**", "Rises steadily", "Little variation"],
                    ["**Reason**", "Cumulative over life", "Recession increases with age"],
                    ["**Source**", "CCP p162, p165", "CCP p163, p165"]
                ]
            }
        ],
        "must_draw": "Bar diagram of the prevalence of gingival bleeding, attachment loss by age and pockets in the NHANES III survey.",
        "viva_questions": [
            "Prevalence of gingival bleeding in NHANES III? (Answer: 54% of persons aged 13 and older [CCP p156].)",
            "Age group with most gingival bleeding? (Answer: 13 to 17 years, 63% [CCP p157].)",
            "Do males or females have more gingivitis? (Answer: Males, in all age groups [CCP p159].)",
            "Who showed that plaque causes gingivitis? (Answer: Loe et al., in 12 individuals who stopped oral hygiene [CCP p159].)",
            "How soon did gingivitis develop? (Answer: Within 10 to 21 days [CCP p159].)",
            "How soon did it resolve? (Answer: Within 1 week of resuming hygiene [CCP p159].)",
            "Why may bleeding be reduced in smokers? (Answer: Vasoconstrictive effect of nicotine [CCP p160].)",
            "Prevalence of attachment loss over 3 mm? (Answer: 53.1% of U.S. adults aged 30 and older [CCP p162].)",
            "Why does prevalence vary between studies? (Answer: It depends on the case definition or threshold [CCP p162-p163].)",
            "Teeth most affected by attachment loss? (Answer: Maxillary molars and mandibular incisors [CCP p163].)",
            "Teeth least affected? (Answer: Maxillary central incisors [CCP p163].)",
            "Why do pockets not increase with age? (Answer: Recession increases with age [CCP p165].)",
            "Annual attachment loss in the Chinese study? (Answer: 0.15 to 0.19 mm [CCP p164].)",
            "Is periodontitis declining in the United States? (Answer: It cannot be concluded, because survey methods differ [CCP p163-p164].)",
            "How does chronic periodontitis progress? (Answer: Fairly slowly and in a minority of adults and sites [CCP p164].)"
        ]
    },
    {
        "id": "class_ch08_risk_factors_aggressive_epidemiology",
        "title": "Risk Factors for Chronic Periodontitis (Smoking, Diabetes, Age, Bacteria, Genetics) & Epidemiology of Aggressive Periodontitis",
        "badge": "15-Mark Essay Model",
        "category": "Classification and Epidemiology",
        "reading_time": "12 min read",
        "key_points": [
            "Three microorganisms were accepted as etiologic agents in 1996: A. actinomycetemcomitans, P. gingivalis, T. forsythia (CCP Reference, p165).",
            "Pathogens are necessary but not sufficient; expression depends on the host response (CCP p166).",
            "Smoking may be the most important environmental factor: up to five times the risk of severe periodontitis (CCP p166).",
            "Diabetes: threefold risk among the Pimas; metabolic control matters (CCP p166).",
            "Aging does not cause periodontitis; greater prevalence is cumulative (CCP p166).",
            "Absence of bleeding on probing on two or more occasions has a predictive value of 0.972 for health (CCP p167).",
            "Aggressive periodontitis in U.S. adolescents: localized 0.53%, generalized 0.13% (CCP p168).",
            "70% to 75% of localized aggressive patients have depressed neutrophil chemotaxis (CCP p169)."
        ],
        "clinical_pearl": "A well-controlled diabetic has periodontal disease levels similar to a nondiabetic and can keep a healthy periodontium after treatment, so ask about metabolic control and duration, not only the diagnosis (CCP p166).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss the risk factors for chronic periodontitis. (Predicted)
2. Epidemiology of aggressive periodontitis. (Predicted)

### Short Essay (5 marks)

1. Smoking as a risk factor. (Predicted)
2. Is age a risk factor for periodontitis? (Predicted)
3. Role of *A. actinomycetemcomitans* and neutrophils in localized aggressive periodontitis. (Predicted)

### Brief Answers (2-3 marks)

1. Why were the Pima Indians studied?
2. Predictive value of absent bleeding on probing.
3. Is obesity a risk factor?"""
            },
            {
                "title": "2. Bacteria and the Host Response Paradigm",
                "content": """- Periodontitis is an infectious disease associated with mainly **gram-negative** bacteria. The **1996 World Workshop** accepted three etiologic agents: ***A. actinomycetemcomitans, Porphyromonas gingivalis, Tannerella forsythia*** `[CCP p165]`.
- *P. gingivalis* and *T. forsythia* are often found in **chronic**, *A. actinomycetemcomitans* in **aggressive** periodontitis `[CCP p165-p166]`.
- Pathogens are **necessary but not sufficient**; they explain only a small portion of cases `[CCP p166]`.
- **New paradigm:** bacteria cause the disease, but extent and severity depend on **how the host responds**. Monocytes secrete **prostaglandin E, interleukin-1 and tumor necrosis factor**; the protective response destroys connective tissue and bone `[CCP p166]`."""
            },
            {
                "title": "3. Smoking, Diabetes and Age",
                "content": """**Smoking: five lines of evidence** `[CCP p166]`

1. Higher prevalence among smokers (cross-sectional).
2. Higher incidence (longitudinal).
3. Significant after controlling for other risk factors.
4. Rises with the amount smoked.
5. Biologically plausible mechanisms.

Smokers are **up to five times** more likely to develop severe periodontitis.

**Diabetes mellitus** `[CCP p166]`

- Prevalence and severity are significantly higher in type 1 and type 2 than in nondiabetic persons. About 9 of 10 diabetics have type 2.
- **Pima Indians** (Arizona): highest recorded incidence of type 2 diabetes; **threefold** risk of periodontitis in diabetics.
- Effects are similar in both types for similar **duration**. **Poor control** increases prevalence, severity and extent; good control gives levels like nondiabetics.

**Age** `[CCP p166]`

- Current opinion: **aging does not cause periodontitis**; attachment and bone loss are cumulative measures. Susceptibility to severe destruction shows **early**.
- With lifelong good oral hygiene progression is negligible: **more than 95%** with good hygiene had no periodontitis."""
            },
            {
                "title": "4. Other Characteristics: Strength of Evidence",
                "content": """`[CCP p166-p167]`

| Characteristic | Evidence and conclusion |
|---|---|
| **Nutrition** | Dated, mostly animal studies of severe deficiency; minor deficiency showed no effect; controlled longitudinal studies lacking |
| **Low socioeconomic and educational status** | More severe disease, but not after adjusting for **oral hygiene and smoking**; no direct effect on pathogenesis |
| **Osteoporosis** | Longitudinal data scarce; multivariate results inconsistent |
| **HIV infection and AIDS** | Data scarce; appear to **elevate risk** of severe periodontitis |
| **Infrequent dental visits** | Longitudinal data available; multivariate analyses inconsistent |
| **Bacteria** | Generally considered **causal**. Presence is a controversial predictor; **absence** of the five to seven putative pathogens reliably indicates no future loss in most patients |
| **Bleeding on probing** | Predictor, not causal; alone does not predict loss, but does with increasing pocket depth. **Absence** on two or more occasions indicates health: predictive value **0.972** |
| **Previous periodontal disease** | Strong predictor; advanced existing disease has the greatest risk. Not likely causal |
| **Genetic factors** | Strongly associated with **aggressive** and less with chronic forms |
| **Stress** | Mostly studies of NUG; associations shown; more studies needed |
| **Obesity** | Associated after adjustment (Japan: risk **1.3** for each 5% increase in body fat), but studies are cross-sectional; **not yet classified** as a risk factor |"""
            },
            {
                "title": "5. Aggressive Periodontitis: Case Definitions",
                "content": """**Aggressive periodontitis** `[CCP p167]`: "periodontal destruction that becomes clinically significant during adolescence or early adulthood."

- **Localized:** bone loss around first molars and incisors. **Generalized:** more widespread `[CCP p167]`.

**U.S. schoolchildren survey** (attachment loss over 3 mm) `[CCP p168]`

| Case | Criteria |
|---|---|
| **Localized** | At least one first molar **and** at least one incisor or second molar, with two or fewer canines or premolars |
| **Generalized** | Localized criteria not met; **four or more teeth**, at least two being second molars, canines or premolars |
| **Incidental attachment loss** | Neither met; one or more teeth |"""
            },
            {
                "title": "6. Aggressive Periodontitis: How Much and in Whom",
                "content": """| Prevalence in U.S. adolescents, 1986-1987 | All | African American | White |
|---|---|---|---|
| **Localized** | 0.53% | 2.05% | 0.14% |
| **Generalized** | 0.13% | 0.59% | 0.03% |
| **Incidental loss** | 1.61% | 4.63% | 0.91% |

`[CCP p168]` Together almost **300,000** adolescents. Most studies report localized disease **below 1%**.

- **Gender:** unclear; about equal in larger studies. By race: African American **males 2.9 times** more than females; white **females 2.5 times** more than males `[CCP p168]`.

**New disease** `[CCP p168]`

| Study | Findings |
|---|---|
| **United Kingdom**, 167 subjects, 14 to 19 years | Loss over 1 mm: 3% to **77%** of subjects; over 2 mm: 0% to **14%**. At 19: 31% and 3.1% of sites. Most affected: maxillary first molars, mandibular central incisors. Baseline subgingival calculus and plaque predicted loss |
| **Norway**, 2767 at baseline (1984), 215 re-examined in 1992 | Radiographic loss (over 2 mm) in about 3.5% at 14 years; **doubled** by 1992. Three or more sites: 2.5% to 33.3% (as printed; does not fit a doubling, check p168) |

- Young subjects with disease tend to deteriorate further, more at initially affected sites and in low socioeconomic status `[CCP p168]`."""
            },
            {
                "title": "7. Aggressive Periodontitis: Why",
                "content": """**1. *A. actinomycetemcomitans*** `[CCP p168-p169]`: the primary pathogen of localized disease; elimination brings improvement.

- Produces a **leukotoxin that kills neutrophils**. Highly toxic strains make **10 to 20 times** more.
- Studied in **21 families**: children with highly leukotoxic strains were more likely to develop localized disease.
- Persons of African background are more likely to carry virulent strains.
- Not all infected develop disease, and not all patients have detectable organisms.

**2. Neutrophil defect** `[CCP p169]`: **depressed chemotaxis** in **70% to 75%** of localized cases; genetic, runs in families. Not all with the defect develop disease, so other **unidentified host factors** are likely."""
            },
            {
                "title": "8. Must-Draw Diagram: Aggressive Periodontitis by Race",
                "content": "Draw paired bars for localized, generalized and incidental loss in African American and white adolescents `[CCP p168]`. View the original schematic in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Epidemiology: Chronic vs Aggressive Periodontitis",
                "headers": ["Feature", "Chronic", "Aggressive"],
                "rows": [
                    ["**Prevalence**", "53.1% of adults (loss over 3 mm)", "0.53% localized, 0.13% generalized (adolescents)"],
                    ["**Age**", "After 30 years", "Adolescence or early adulthood"],
                    ["**Bacteria**", "P. gingivalis, T. forsythia", "A. actinomycetemcomitans"],
                    ["**Main host factor**", "Smoking, diabetes", "Neutrophil chemotaxis defect, familial"],
                    ["**Gender**", "Males more", "Unclear; differs by race"],
                    ["**Source**", "CCP p162-p166", "CCP p167-p169"]
                ]
            }
        ],
        "must_draw": "Paired bars of localized, generalized and incidental attachment loss in African American and white adolescents.",
        "viva_questions": [
            "Which three organisms were accepted as etiologic agents in 1996? (Answer: A. actinomycetemcomitans, P. gingivalis and T. forsythia [CCP p165].)",
            "Are pathogens sufficient to cause periodontitis? (Answer: No, necessary but not sufficient; host response decides expression [CCP p166].)",
            "Most important environmental risk factor? (Answer: Cigarette smoking [CCP p166].)",
            "How much does smoking raise the risk of severe periodontitis? (Answer: Up to five times [CCP p166].)",
            "Why were the Pima Indians studied? (Answer: Highest recorded incidence of type 2 diabetes; diabetics had a threefold risk [CCP p166].)",
            "Does aging cause periodontitis? (Answer: No, by current opinion; the effect is cumulative [CCP p166].)",
            "Is low socioeconomic status an independent factor? (Answer: No, the association is lost after adjusting for oral hygiene and smoking [CCP p167].)",
            "Significance of no bleeding on repeated probing? (Answer: Excellent indicator of health, predictive value 0.972 [CCP p167].)",
            "Best clinical predictor of future loss? (Answer: Existing advanced periodontitis; it is a predictor, not a cause [CCP p167].)",
            "Is obesity an accepted risk factor? (Answer: Not yet; evidence is cross-sectional [CCP p167].)",
            "Prevalence of localized aggressive periodontitis in U.S. adolescents? (Answer: 0.53% [CCP p168].)",
            "In which group is it commoner? (Answer: African Americans, 2.05% against 0.14% in whites [CCP p168].)",
            "What does the leukotoxin of A. actinomycetemcomitans do? (Answer: Kills neutrophils [CCP p169].)",
            "How often is neutrophil chemotaxis depressed in localized disease? (Answer: 70% to 75% of patients [CCP p169].)",
            "Define incidental attachment loss. (Answer: One or more teeth with loss over 3 mm, not meeting localized or generalized criteria [CCP p168].)",
            "Teeth most affected in the United Kingdom study? (Answer: Maxillary first molars and mandibular central incisors [CCP p168].)"
        ]
    }
]
