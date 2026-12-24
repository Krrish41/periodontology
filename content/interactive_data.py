# -*- coding: utf-8 -*-
"""
Interactive data presets, comparison pairs, spotters, and 15-mark exam rubric for Periodontology Pro.
"""

CLASSIFICATION_PRESETS = {
    "norm_ch04_gingiva_macroscopic_features": {
        "title": "Nordland and Tarnow (1988) Papillary Height Explorer",
        "types": [
            {
                "name": "Normal",
                "badge": "Full embrasure",
                "hemodynamics": "Papilla fills the embrasure | apical to the contact point",
                "summary": "The papilla tip occupies the entire embrasure space apical to the interdental contact point or area (ECP p37)."
            },
            {
                "name": "Class I",
                "badge": "Contact point to proximal CEJ",
                "hemodynamics": "Tip between contact point and proximal CEJ",
                "summary": "Tip of the interdental papilla lies between the interdental contact point and the level of the proximal CEJ (ECP p37)."
            },
            {
                "name": "Class II",
                "badge": "At or apical to proximal CEJ",
                "hemodynamics": "Coronal to the midbuccal CEJ",
                "summary": "Tip at or apical to the proximal CEJ, but coronal to the midbuccal CEJ (ECP p37)."
            },
            {
                "name": "Class III",
                "badge": "At or apical to midbuccal CEJ",
                "hemodynamics": "Greatest loss of papillary height",
                "summary": "Tip at or apical to the midbuccal CEJ (ECP p37)."
            }
        ]
    },
    "norm_ch05_periodontal_ligament": {
        "title": "Principal Fiber Group Explorer: Six PDL Groups",
        "types": [
            {
                "name": "Transseptal",
                "badge": "Reconstructs after bone loss",
                "hemodynamics": "Cementum to cementum | over the crest",
                "summary": "Interproximal support; no bone attachment; reconstructs even after alveolar bone destruction (CCP p110)."
            },
            {
                "name": "Alveolar crest",
                "badge": "Prevents extrusion",
                "hemodynamics": "Obliquely apical | cementum to crest",
                "summary": "Prevents extrusion and resists lateral movement (CCP p110)."
            },
            {
                "name": "Horizontal and oblique",
                "badge": "Oblique = largest",
                "hemodynamics": "Lateral force | vertical load",
                "summary": "Horizontal fibers resist lateral forces; the oblique group is the largest and converts vertical masticatory load to tension on bone (CCP p110)."
            },
            {
                "name": "Apical and interradicular",
                "badge": "Tipping, rotation, torque",
                "hemodynamics": "Apex | furcation",
                "summary": "Apical fibers resist tipping and rotation (ECP p48); interradicular fibers resist torque and vertical forces in multirooted teeth (CCP p110)."
            }
        ]
    },
    "norm_ch05_cementum": {
        "title": "Cementum Classification Explorer (Schroeder; Schroeder and Page)",
        "types": [
            {
                "name": "AAC",
                "badge": "1-15 micrometres",
                "hemodynamics": "Acellular afibrillar | coronal, on enamel",
                "summary": "Acellular afibrillar cementum is found on enamel near the CEJ (CCP p115-p116; ECP p56-p57)."
            },
            {
                "name": "AEFC",
                "badge": "30-230 micrometres",
                "hemodynamics": "Acellular extrinsic fiber | Sharpey's fibers | cervical",
                "summary": "Contains Sharpey's fibers; located in the cervical root (CCP p115; ECP p56)."
            },
            {
                "name": "CMSC",
                "badge": "100-1000 micrometres",
                "hemodynamics": "Cellular mixed stratified | apical and furcation",
                "summary": "Found in the apical third and furcations (CCP p115; ECP p56)."
            },
            {
                "name": "CIFC and intermediate",
                "badge": "Fills lacunae / about 10 micrometres",
                "hemodynamics": "CIFC repairs resorption | intermediate near HERS",
                "summary": "Cellular intrinsic fiber cementum fills resorption lacunae; intermediate (Hopewell-Smith) cementum is about 10 micrometres with enamel-like proteins (CCP p116; ECP p56-p57)."
            }
        ]
    },
    "perio_ch27_pocket_classification_clinical_features": {
            "title": "Pocket Classification Explorer: Four Bases of Classification",
            "types": [
                    {
                            "name": "By tissue destruction",
                            "badge": "CCP and ECP",
                            "hemodynamics": "Gingival pocket versus periodontal pocket (ECP adds combined)",
                            "summary": "Gingival pocket = enlargement without destruction; periodontal pocket = destruction of supporting tissues (CCP p474; ECP p255)."
                    },
                    {
                            "name": "By bone relationship",
                            "badge": "Suprabony or intrabony",
                            "hemodynamics": "Base coronal or apical to the crest",
                            "summary": "Suprabony = horizontal loss; intrabony = vertical angular loss (CCP p475)."
                    },
                    {
                            "name": "By surfaces involved",
                            "badge": "Simple, compound, complex",
                            "hemodynamics": "One, two or more, or spiral",
                            "summary": "Complex or spiral pockets twist around the tooth and are most common in furcations (CCP p475; ECP p255)."
                    },
                    {
                            "name": "By wall and activity (ECP)",
                            "badge": "Edematous, fibrotic; active, inactive",
                            "hemodynamics": "Soft tissue wall and episodic activity",
                            "summary": "Listed by ECP as soft tissue wall types and disease activity types (ECP p256)."
                    }
            ]
    },
    "perio_ch28_furcation_involvement": {
            "title": "Furcation Grades Explorer (CCP)",
            "types": [
                    {
                            "name": "Grade I",
                            "badge": "Incipient",
                            "hemodynamics": "Early bone loss at the furcation entrance",
                            "summary": "Incipient bone loss (CCP p503)."
                    },
                    {
                            "name": "Grade II",
                            "badge": "Cul-de-sac",
                            "hemodynamics": "Partial bone loss",
                            "summary": "Partial bone loss forming a cul-de-sac (CCP p503)."
                    },
                    {
                            "name": "Grade III",
                            "badge": "Through-and-through",
                            "hemodynamics": "Total bone loss",
                            "summary": "Total bone loss with through-and-through opening of the furcation (CCP p503)."
                    },
                    {
                            "name": "Grade IV",
                            "badge": "Exposed",
                            "hemodynamics": "Grade III plus recession",
                            "summary": "Like grade III, with gingival recession exposing the furcation to view (CCP p503)."
                    }
            ]
    },
    "perio_ch28_patterns_of_bone_destruction": {
            "title": "Osseous Defect Explorer: Walls and Patterns",
            "types": [
                    {
                            "name": "Horizontal",
                            "badge": "Most common",
                            "hemodynamics": "Margin perpendicular to the tooth",
                            "summary": "Height reduced; interdental septa and plates affected unequally (CCP p499)."
                    },
                    {
                            "name": "One-wall",
                            "badge": "Hemiseptum",
                            "hemodynamics": "One osseous wall",
                            "summary": "Vertical defect with a single wall (CCP p502)."
                    },
                    {
                            "name": "Two-wall",
                            "badge": "Circumferential",
                            "hemodynamics": "Two osseous walls",
                            "summary": "For example distal to an upper premolar (CCP p501)."
                    },
                    {
                            "name": "Three-wall",
                            "badge": "Intrabony",
                            "hemodynamics": "Three osseous walls",
                            "summary": "Mesial aspects of molars; the original intrabony defect (CCP p502; ECP p274)."
                    },
                    {
                            "name": "Combined",
                            "badge": "More walls apically",
                            "hemodynamics": "Apical walls exceed occlusal walls",
                            "summary": "For example three walls apically and two occlusally (CCP p500, p502)."
                    },
                    {
                            "name": "Crater",
                            "badge": "Interdental concavity",
                            "hemodynamics": "Between facial and lingual walls",
                            "summary": "35.2% of all defects; 62% of mandibular defects (CCP p502)."
                    }
            ]
    },
    "perio_ch29_tissue_response_stages": {
            "title": "Stages of Tissue Response to Occlusal Force",
            "types": [
                    {
                            "name": "Stage I Injury",
                            "badge": "Resorption up",
                            "hemodynamics": "Pressure and tension zones; stasis at 30 minutes",
                            "summary": "Compression, hyalinization, necrosis, undermining resorption; bone resorption increases and formation falls (CCP p509-p511)."
                    },
                    {
                            "name": "Stage II Repair",
                            "badge": "Formation up",
                            "hemodynamics": "New cells, fibers, bone and cementum",
                            "summary": "Buttressing bone, central and peripheral (lipping); resorption falls and formation rises (CCP p510-p511)."
                    },
                    {
                            "name": "Stage III Adaptive remodeling",
                            "badge": "Back to normal",
                            "hemodynamics": "Thickened funnel-shaped PDL",
                            "summary": "Angular defects without pockets, loose teeth, more vessels; resorption and formation return to normal (CCP p511; ECP p138)."
                    }
            ]
    },
    "perio_ch30_biomechanics_dysfunction_deterioration": {
            "title": "Disc and Condyle States in the TMJ",
            "types": [
                    {
                            "name": "Reciprocal click",
                            "badge": "Reduces",
                            "hemodynamics": "Disc anterior at closure, reduced on opening",
                            "summary": "Click on opening and again on closing as the condyle moves onto and off the disc (CCP p524)."
                    },
                    {
                            "name": "Closed lock",
                            "badge": "No reduction",
                            "hemodynamics": "Disc stays anterior; retrodiscal tissue loaded",
                            "summary": "Disc displacement without reduction; limited opening and pain; history of sounds (CCP p524-p525)."
                    },
                    {
                            "name": "Adherence",
                            "badge": "Poor lubrication",
                            "hemodynamics": "Synovial lubrication lost",
                            "summary": "Disc stuck to condyle limits rotation; disc fixed to fossa blocks forward movement in translation (CCP p525)."
                    },
                    {
                            "name": "Subluxation and open lock",
                            "badge": "Hypermobility",
                            "hemodynamics": "Condyle beyond the eminentia",
                            "summary": "Self-reduction often possible; if discs are trapped posteriorly the mandible is locked open (CCP p525)."
                    }
            ]
    },
    "perio_ch31_chronic_periodontitis_features_severity": {
            "title": "Severity of Chronic Periodontitis (Clinical Attachment Loss)",
            "types": [
                    {
                            "name": "Slight (mild)",
                            "badge": "1 to 2 mm",
                            "hemodynamics": "ECP: bone loss under 20%",
                            "summary": "No more than 1 to 2 mm clinical attachment loss; minimal furcation involvement (CCP p537; ECP p280)."
                    },
                    {
                            "name": "Moderate",
                            "badge": "3 to 4 mm",
                            "hemodynamics": "ECP: bone loss up to 40%",
                            "summary": "3 to 4 mm clinical attachment loss; early to moderate furcation involvement in ECP (CCP p537; ECP p280)."
                    },
                    {
                            "name": "Severe",
                            "badge": "5 mm or more (CCP)",
                            "hemodynamics": "ECP: 7 mm or more, bone loss over 40%",
                            "summary": "CCP 5 mm or more; ECP 7 mm or more with furcation up to grade III and excessive mobility (CCP p537; ECP p280)."
                    }
            ]
    },
    "perio_ch32_nup_features_treatment": {
        "title": "Necrotizing Periodontal Diseases",
        "types": [
            {
                "name": "NUG",
                "badge": "Gingiva only",
                "hemodynamics": "No bone loss classically",
                "summary": "Punched-out ulcerated papilla, pain and bleeding (CCP p540)."
            },
            {
                "name": "NUP, non-AIDS type",
                "badge": "Attachment and bone loss",
                "hemodynamics": "After repeated NUG (ECP)",
                "summary": "Deep interdental craters without conventional pockets (ECP p292)."
            },
            {
                "name": "NUP, AIDS-associated",
                "badge": "Very rapid",
                "hemodynamics": "CD4+ often below 200 cells/mm3",
                "summary": "Large necrosis, bone exposure and sequestration (CCP p542; ECP p293)."
            },
            {
                "name": "Necrotizing ulcerative stomatitis",
                "badge": "Vestibule and palate",
                "hemodynamics": "Extension of NUP",
                "summary": "Severe progressive lesion beyond the periodontium (CCP p542)."
            }
        ]
    },
    "perio_ch32_systemic_disease_periodontitis": {
        "title": "Systemic Conditions with Severe Periodontitis (ECP)",
        "types": [
            {
                "name": "Papillon-Lefevre syndrome",
                "badge": "Autosomal recessive",
                "hemodynamics": "Palms, soles, dura",
                "summary": "Primary teeth lost by 5 or 6 years (ECP p295)."
            },
            {
                "name": "Chediak-Higashi syndrome",
                "badge": "Hereditary",
                "hemodynamics": "Neutrophils and monocytes",
                "summary": "Oral ulceration and rapidly destructive periodontitis (ECP p295)."
            },
            {
                "name": "Down syndrome",
                "badge": "Trisomy 21",
                "hemodynamics": "T cells, PMN chemotaxis",
                "summary": "Worst in the lower anterior region (ECP p295)."
            },
            {
                "name": "Hypophosphatasia",
                "badge": "Familial skeletal",
                "hemodynamics": "Low alkaline phosphatase",
                "summary": "Incisors lost without gingival inflammation (ECP p295)."
            },
            {
                "name": "Neutropenia",
                "badge": "Inherent or acquired",
                "hemodynamics": "Low neutrophil count",
                "summary": "Destructive generalized lesions in children (ECP p296)."
            },
            {
                "name": "Leukocyte adhesion deficiency",
                "badge": "Rare",
                "hemodynamics": "Neutrophils and monocytes",
                "summary": "Acute proliferative gingiva at primary eruption (ECP p296)."
            }
        ]
    },
    "perio_ch33_localized_aggressive_periodontitis": {
        "title": "Aggressive Periodontitis: Forms and Former Names",
        "types": [
            {
                "name": "Localized aggressive periodontitis",
                "badge": "Formerly LJP",
                "hemodynamics": "Onset about puberty",
                "summary": "First molars and incisors; no more than two other teeth (CCP p546-p547)."
            },
            {
                "name": "Generalized aggressive periodontitis",
                "badge": "Formerly GJP and RPP",
                "hemodynamics": "Usually under 30 years",
                "summary": "At least three permanent teeth other than first molars and incisors (CCP p546, p549)."
            }
        ]
    },
    "perio_ch33_risk_factors_aggressive": {
        "title": "Virulence Factors of A. actinomycetemcomitans (ECP Table 26.1)",
        "types": [
            {
                "name": "Leukotoxin",
                "badge": "Cell killing",
                "hemodynamics": "PMNs and macrophages",
                "summary": "Destroys polymorphonuclear leukocytes and macrophages (ECP p288)."
            },
            {
                "name": "Endotoxin",
                "badge": "Mediators",
                "hemodynamics": "Prostaglandins, interleukins, TNF-alpha",
                "summary": "Activates host cells to secrete inflammatory mediators (ECP p288)."
            },
            {
                "name": "Bacteriocin",
                "badge": "Antibody",
                "hemodynamics": "IgG and IgM",
                "summary": "May inhibit IgG and IgM production (ECP p288)."
            },
            {
                "name": "Collagenase",
                "badge": "Matrix",
                "hemodynamics": "Collagen",
                "summary": "Causes degradation of collagen (ECP p288)."
            },
            {
                "name": "Chemotactic inhibition factors",
                "badge": "Migration",
                "hemodynamics": "Neutrophils",
                "summary": "May inhibit neutrophil chemotaxis (ECP p288)."
            }
        ]
    },
    "perio_ch34_hiv_aids_classification": {
        "title": "CDC Classification of HIV Infection (1993)",
        "types": [
            {
                "name": "Category A",
                "badge": "Acute or asymptomatic",
                "hemodynamics": "Laboratory 1: 500 or more CD4/mm3",
                "summary": "Persistent generalized lymphadenopathy, malaise, fatigue, low-grade fever (CCP p555; ECP p299)."
            },
            {
                "name": "Category B",
                "badge": "Symptomatic",
                "hemodynamics": "Laboratory 2: 200 to 499 CD4/mm3",
                "summary": "Candidiasis, herpes zoster, hairy leukoplakia, thrombocytopenia (CCP p555; ECP p299)."
            },
            {
                "name": "Category C",
                "badge": "Outright AIDS",
                "hemodynamics": "Laboratory 3: below 200 CD4/mm3",
                "summary": "Life-threatening conditions; clinical letters and laboratory numbers are separate scales (CCP p555; ECP p299)."
            }
        ]
    },
    "perio_ch34_candidiasis_hairy_leukoplakia": {
        "title": "Clinical Types of Oral Candidiasis",
        "types": [
            {
                "name": "Pseudomembranous",
                "badge": "Thrush",
                "hemodynamics": "Scrapes off",
                "summary": "Yellow-white curdlike lesions (CCP p556)."
            },
            {
                "name": "Erythematous",
                "badge": "Red patches",
                "hemodynamics": "May mimic desquamative gingivitis",
                "summary": "Buccal or palatal mucosa, depapillated tongue (CCP p556-p557)."
            },
            {
                "name": "Hyperplastic",
                "badge": "Least common",
                "hemodynamics": "Resists removal",
                "summary": "Buccal mucosa and tongue (CCP p557)."
            },
            {
                "name": "Angular cheilitis",
                "badge": "Commissures",
                "hemodynamics": "Crusting, fissuring",
                "summary": "Erythematous lip corners (CCP p557)."
            }
        ]
    },
    "perio_ch34_gingival_periodontal_diseases_hiv": {
        "title": "Periodontal Diseases Associated with HIV",
        "types": [
            {
                "name": "Linear gingival erythema",
                "badge": "Formerly HIV-G",
                "hemodynamics": "No attachment loss",
                "summary": "Red marginal line not proportional to plaque (ECP p298)."
            },
            {
                "name": "Necrotizing ulcerative gingivitis",
                "badge": "Formerly HIV-NG",
                "hemodynamics": "Soft tissue only",
                "summary": "Necrosis of papilla tips and margins (ECP p298)."
            },
            {
                "name": "Necrotizing ulcerative periodontitis",
                "badge": "Formerly HIV-P",
                "hemodynamics": "CD4+ below 200",
                "summary": "Craters, exposed bone, no deep pockets (CCP p569; ECP p298)."
            },
            {
                "name": "Necrotizing stomatitis",
                "badge": "Like noma",
                "hemodynamics": "Severe CD4 suppression",
                "summary": "Soft tissue and bone necrosis with sequestration (CCP p569; ECP p299)."
            }
        ]
    },
    "class_ch01_levels_sources_of_evidence": {
        "title": "Best Methodology by Type of Question (CCP Table 1-1)",
        "types": [
            {
                "name": "Therapy, prevention",
                "badge": "Question 1",
                "hemodynamics": "SR of RCTs",
                "summary": "Allows comparison between intervention and control groups; largest volume of evidence-based literature (CCP p57)."
            },
            {
                "name": "Diagnosis",
                "badge": "Question 2",
                "hemodynamics": "SR of controlled trials",
                "summary": "Compares a diagnostic measure with the gold standard measure for the same disease (CCP p57)."
            },
            {
                "name": "Etiology, causation, harm",
                "badge": "Question 3",
                "hemodynamics": "SR of cohort studies",
                "summary": "Compares an exposed group with an unexposed group (CCP p57)."
            },
            {
                "name": "Prognosis",
                "badge": "Question 4",
                "hemodynamics": "SR of inception cohort studies",
                "summary": "Follows progression of a group with the disease (CCP p57)."
            }
        ]
    },
    "class_ch02_twelve_tools_study_designs": {
        "title": "Controlled Study Designs",
        "types": [
            {
                "name": "Randomized controlled trial",
                "badge": "Level 1",
                "hemodynamics": "Random assignment to exposure",
                "summary": "Monitored longitudinally for the endpoint; the gold standard design (CCP p63-p64)."
            },
            {
                "name": "Cohort study",
                "badge": "Level 2",
                "hemodynamics": "Exposed versus nonexposed",
                "summary": "Optimal design when no randomization is used (CCP p64)."
            },
            {
                "name": "Case-control study",
                "badge": "Level 3",
                "hemodynamics": "Cases versus controls",
                "summary": "Compares prevalence of exposure; most challenging for reliable evidence (CCP p64)."
            },
            {
                "name": "Biologic plausibility",
                "badge": "Level 5",
                "hemodynamics": "Deductive inference",
                "summary": "Lowest level of evidence (CCP p63)."
            }
        ]
    },
    "class_ch03_outcomes_diagnosis_implementation": {
        "title": "Risk Factors for Caries and Periodontal Disease in Adults (CCP Table 3-1)",
        "types": [
            {
                "name": "Pit and fissure caries",
                "badge": "6-15 years",
                "hemodynamics": "Anatomy of teeth",
                "summary": "Susceptible when teeth first erupt (CCP p79)."
            },
            {
                "name": "Smooth surface caries",
                "badge": "15 into adulthood",
                "hemodynamics": "Quality of saliva",
                "summary": "Buffering capacity, antibacterial potential and Streptococcus mutans levels (CCP p79)."
            },
            {
                "name": "Root surface caries",
                "badge": "Sixth and seventh decades",
                "hemodynamics": "Quantity of saliva",
                "summary": "Xerostomia; depends on medications and history of radiation (CCP p79)."
            },
            {
                "name": "Periodontal disease",
                "badge": "Fourth and fifth decades",
                "hemodynamics": "Smoking, attachment loss, systemic, bacterial, genetic",
                "summary": "Smoking, previous attachment loss, diabetes or AIDS, pathogenic bacteria and genetic risks (CCP p79)."
            }
        ]
    },
    "norm_ch06_age_changes_periodontium": {
        "title": "Age Changes by Tissue",
        "types": [
            {
                "name": "Gingival epithelium",
                "badge": "Tissue 1",
                "hemodynamics": "Thinner, less keratinized",
                "summary": "Flattened rete pegs and altered cell density; some studies show no change (CCP p133-p134; ECP p64)."
            },
            {
                "name": "Gingival connective tissue",
                "badge": "Tissue 2",
                "hemodynamics": "Coarser and denser",
                "summary": "More stable collagen, less cellular, more mast cells (CCP p135; ECP p64)."
            },
            {
                "name": "Periodontal ligament",
                "badge": "Tissue 3",
                "hemodynamics": "Fewer fibroblasts, more elastic fibers",
                "summary": "Width varies with function (CCP p135; ECP p64)."
            },
            {
                "name": "Cementum",
                "badge": "Tissue 4",
                "hemodynamics": "5 to 10 times wider",
                "summary": "Greater apically and lingually; irregular surface (CCP p136)."
            },
            {
                "name": "Alveolar bone",
                "badge": "Tissue 5",
                "hemodynamics": "Irregular periodontal surface",
                "summary": "Socket healing unaffected in CCP (p136); healing capacity reduced in ECP (p64)."
            }
        ]
    },
    "class_ch07_classification_systems_aap_1999": {
        "title": "AAP 1999 Classification of Periodontal Diseases and Conditions",
        "types": [
            {
                "name": "Gingival diseases",
                "badge": "Group 1",
                "hemodynamics": "Plaque-induced; non-plaque-induced",
                "summary": "May occur with no attachment loss or with stable loss (CCP p141)."
            },
            {
                "name": "Chronic periodontitis",
                "badge": "Group 2",
                "hemodynamics": "Localized; generalized",
                "summary": "Under or over 30% of sites; graded by clinical attachment loss (CCP p141; ECP p72)."
            },
            {
                "name": "Aggressive periodontitis",
                "badge": "Group 3",
                "hemodynamics": "Localized; generalized",
                "summary": "Formerly early-onset periodontitis (CCP p145; ECP p74)."
            },
            {
                "name": "Periodontitis as a manifestation of systemic diseases",
                "badge": "Group 4",
                "hemodynamics": "Hematologic; genetic; not otherwise specified",
                "summary": "Neutropenia, leukemia, Down syndrome, Papillon-Lefevre syndrome and others (CCP p146; ECP p72)."
            },
            {
                "name": "Necrotizing periodontal diseases",
                "badge": "Group 5",
                "hemodynamics": "NUG; NUP",
                "summary": "Tissue necrosis is the primary feature (CCP p147)."
            },
            {
                "name": "Abscesses of the periodontium",
                "badge": "Group 6",
                "hemodynamics": "Gingival; periodontal; pericoronal",
                "summary": "Classified by tissue of origin (CCP p147; ECP p72)."
            },
            {
                "name": "Periodontitis associated with endodontic lesions",
                "badge": "Group 7",
                "hemodynamics": "Endodontic-periodontal; periodontal-endodontic; combined",
                "summary": "Classified by sequence (CCP p147)."
            },
            {
                "name": "Developmental or acquired deformities and conditions",
                "badge": "Group 8",
                "hemodynamics": "Tooth-related; mucogingival; occlusal trauma",
                "summary": "Four subdivisions (CCP p148; ECP p72-p73)."
            }
        ]
    },
    "class_ch07_gingival_diseases_classification": {
        "title": "Dental Plaque-Induced Gingival Diseases",
        "types": [
            {
                "name": "Associated with plaque only",
                "badge": "Group I",
                "hemodynamics": "With or without local factors",
                "summary": "Interaction of plaque biofilm and host (CCP p141-p142)."
            },
            {
                "name": "Modified by systemic factors",
                "badge": "Group II",
                "hemodynamics": "Endocrine; blood dyscrasias",
                "summary": "Puberty, menstrual cycle, pregnancy, diabetes; leukemia (CCP p142)."
            },
            {
                "name": "Modified by medications",
                "badge": "Group III",
                "hemodynamics": "Enlargement; gingivitis",
                "summary": "Phenytoin, cyclosporine, calcium channel blockers, oral contraceptives (CCP p142-p143)."
            },
            {
                "name": "Modified by malnutrition",
                "badge": "Group IV",
                "hemodynamics": "Vitamin C deficiency",
                "summary": "Bright-red, swollen, bleeding gingiva (CCP p143)."
            }
        ]
    },
    "class_ch08_epidemiology_study_designs": {
        "title": "Epidemiologic Study Designs",
        "types": [
            {
                "name": "Cross-sectional",
                "badge": "Prevalence",
                "hemodynamics": "One point in time",
                "summary": "Cannot give incidence or time order (CCP p152)."
            },
            {
                "name": "Case-control",
                "badge": "Retrospective",
                "hemodynamics": "Effect to cause",
                "summary": "Preferred for rare disease (CCP p152; ECP p76)."
            },
            {
                "name": "Cohort",
                "badge": "Prospective",
                "hemodynamics": "Exposure to disease",
                "summary": "Gives incidence; long and expensive (CCP p152)."
            },
            {
                "name": "Randomized clinical trial",
                "badge": "Experimental",
                "hemodynamics": "Controlled exposure",
                "summary": "Strongest evidence for cause and effect (CCP p152)."
            }
        ]
    },
    "class_ch08_indices_gingival": {
        "title": "Gingival Index (Loe and Silness, 1963)",
        "types": [
            {
                "name": "Normal",
                "badge": "Score 0",
                "hemodynamics": "No inflammation",
                "summary": "Normal gingiva (CCP p155)."
            },
            {
                "name": "Mild",
                "badge": "Score 1",
                "hemodynamics": "No bleeding on probing",
                "summary": "Slight change in color, slight edema (CCP p155)."
            },
            {
                "name": "Moderate",
                "badge": "Score 2",
                "hemodynamics": "Bleeding on probing",
                "summary": "Redness, edema, glazing (CCP p155)."
            },
            {
                "name": "Severe",
                "badge": "Score 3",
                "hemodynamics": "Spontaneous bleeding",
                "summary": "Marked redness, edema, ulceration (CCP p155)."
            }
        ]
    },
    "class_ch08_indices_destruction_needs": {
        "title": "Russell's Periodontal Index",
        "types": [
            {
                "name": "Negative",
                "badge": "Score 0",
                "hemodynamics": "Normal",
                "summary": "No overt inflammation or loss of function (CCP p160)."
            },
            {
                "name": "Mild gingivitis",
                "badge": "Score 1",
                "hemodynamics": "Part of the tooth",
                "summary": "Does not circumscribe the tooth (CCP p160)."
            },
            {
                "name": "Gingivitis",
                "badge": "Score 2",
                "hemodynamics": "Whole tooth",
                "summary": "No break in the epithelial attachment (CCP p160)."
            },
            {
                "name": "Early crestal resorption",
                "badge": "Score 4",
                "hemodynamics": "Radiographs only",
                "summary": "Notch-like resorption of the crest (ECP p80)."
            },
            {
                "name": "Gingivitis with pocket formation",
                "badge": "Score 6",
                "hemodynamics": "Tooth firm",
                "summary": "Attachment broken, function normal (CCP p160)."
            },
            {
                "name": "Advanced destruction",
                "badge": "Score 8",
                "hemodynamics": "Loss of function",
                "summary": "Loose, drifted, dull, depressible (CCP p160)."
            }
        ]
    },
    "nonsurg_ch49_phase_i_objectives_sequence": {
        "title": "Seven Steps of Phase I Therapy",
        "types": [
            {
                "name": "Limited plaque control instruction",
                "badge": "Step 1",
                "hemodynamics": "First appointment",
                "summary": "Toothbrush only, on smooth and regular surfaces (CCP p764)."
            },
            {
                "name": "Supragingival calculus removal",
                "badge": "Step 2",
                "hemodynamics": "Scalers, curettes, ultrasonics",
                "summary": "Clears the way for restorations and hygiene (CCP p764)."
            },
            {
                "name": "Recontour restorations and crowns",
                "badge": "Step 3",
                "hemodynamics": "Burs or diamond-coated files",
                "summary": "Miniflap may be needed for subgingival overhangs (CCP p765)."
            },
            {
                "name": "Obturation of carious lesions",
                "badge": "Step 4",
                "hemodynamics": "Final or temporary",
                "summary": "Caries is an infection and a bacterial reservoir (CCP p765)."
            },
            {
                "name": "Comprehensive plaque control",
                "badge": "Step 5",
                "hemodynamics": "Brush, floss, other aids",
                "summary": "All supragingival areas (CCP p765)."
            },
            {
                "name": "Subgingival root treatment",
                "badge": "Step 6",
                "hemodynamics": "Scaling and root planing",
                "summary": "Smooth, regular contours on all surfaces (CCP p765)."
            },
            {
                "name": "Tissue reevaluation",
                "badge": "Step 7",
                "hemodynamics": "Pockets reprobed",
                "summary": "Decides whether surgery is indicated (CCP p765)."
            }
        ]
    },
    "nonsurg_ch49_phase_i_healing_referral": {
        "title": "Factors in the Decision to Refer",
        "types": [
            {
                "name": "5-mm standard",
                "badge": "Main guideline",
                "hemodynamics": "5 mm or greater",
                "summary": "Attachment loss at reevaluation; about half the support remains (CCP p766)."
            },
            {
                "name": "Extent and root length",
                "badge": "Factors 1 and 2",
                "hemodynamics": "Short roots worse",
                "summary": "Deep localized loss suggests reconstructive techniques (CCP p766)."
            },
            {
                "name": "Hypermobility",
                "badge": "Factor 3",
                "hemodynamics": "Guarded prognosis",
                "summary": "Suggests a more guarded prognosis (CCP p766)."
            },
            {
                "name": "Difficult instrumentation",
                "badge": "Factor 4",
                "hemodynamics": "Deep pockets, furcations",
                "summary": "Makes scaling and root planing much harder (CCP p766)."
            },
            {
                "name": "Restorative work, age",
                "badge": "Factors 5 and 6",
                "hemodynamics": "Young: more aggressive",
                "summary": "Prognosis matters before extensive restorations (CCP p766-p767)."
            },
            {
                "name": "No resolution",
                "badge": "Factor 7",
                "hemodynamics": "Inflammation persists",
                "summary": "Further therapy may be necessary (CCP p767)."
            }
        ]
    },
    "nonsurg_ch50_plaque_control_toothbrushes": {
        "title": "Plaque Control Aids and Bristle Grades",
        "types": [
            {
                "name": "Soft bristle",
                "badge": "0.007 inch",
                "hemodynamics": "0.2 mm",
                "summary": "Recommended nylon bristle; cleans slightly below the margin (CCP p771)."
            },
            {
                "name": "Medium bristle",
                "badge": "0.012 inch",
                "hemodynamics": "0.3 mm",
                "summary": "Most preferred in ECP Table 37.1 (CCP p771; ECP p365)."
            },
            {
                "name": "Hard bristle",
                "badge": "0.014 inch",
                "hemodynamics": "0.4 mm",
                "summary": "Associated with more recession (CCP p771)."
            },
            {
                "name": "First generation powered",
                "badge": "Broxodent",
                "hemodynamics": "Electric or battery",
                "summary": "Introduced from 1939 (ECP p367-p368)."
            },
            {
                "name": "Second generation powered",
                "badge": "Interplak, Rotadent",
                "hemodynamics": "Vibrating, reciprocal, rotating",
                "summary": "Rechargeable, pressure sensor heads (ECP p368)."
            },
            {
                "name": "Third generation powered",
                "badge": "Sonicare",
                "hemodynamics": "Sonic",
                "summary": "Acoustic energy adds fluid shear (CCP p771-p772; ECP p368)."
            }
        ]
    },
    "nonsurg_ch50_toothbrushing_methods": {
        "title": "Toothbrushing Methods by Motion",
        "types": [
            {
                "name": "Bass",
                "badge": "Vibratory",
                "hemodynamics": "45 degrees into the sulcus",
                "summary": "Most often recommended for periodontal patients (CCP p773)."
            },
            {
                "name": "Stillman",
                "badge": "Vibratory",
                "hemodynamics": "Half gingiva, half tooth",
                "summary": "Removes cervical soft deposits (ECP p366)."
            },
            {
                "name": "Modified Stillman",
                "badge": "Roll",
                "hemodynamics": "Coronal movement",
                "summary": "For progressing recession and exposed roots (ECP p366)."
            },
            {
                "name": "Charters",
                "badge": "Vibratory",
                "hemodynamics": "Bristles toward the crown",
                "summary": "Healing wounds after surgery, receded papillae (ECP p367)."
            },
            {
                "name": "Fones",
                "badge": "Circular",
                "hemodynamics": "Rotary",
                "summary": "Listed as rotary or circular (CCP p773; ECP p365)."
            },
            {
                "name": "Leonard",
                "badge": "Vertical",
                "hemodynamics": "Up and down",
                "summary": "Vertical technique (CCP p773; ECP p365)."
            },
            {
                "name": "Scrub",
                "badge": "Horizontal",
                "hemodynamics": "Simplest, commonest",
                "summary": "Poor removal; abrasion and recession (CCP p773; ECP p367)."
            }
        ]
    },
    "nonsurg_ch50_dentifrices_caries_disclosing": {
        "title": "Dentifrice Ingredients and Fluoride Levels",
        "types": [
            {
                "name": "Abrasives",
                "badge": "20-40%",
                "hemodynamics": "Silicon and aluminum oxides",
                "summary": "Tooth powder has about 95% (CCP p772)."
            },
            {
                "name": "Humectants",
                "badge": "20-40%",
                "hemodynamics": "Glycerin, sorbitol",
                "summary": "Maintain moisture (ECP p368)."
            },
            {
                "name": "Detergent",
                "badge": "1-2%",
                "hemodynamics": "Sodium lauryl sulfate",
                "summary": "Foaming agent (ECP p368)."
            },
            {
                "name": "Pyrophosphate",
                "badge": "Tartar control",
                "hemodynamics": "30% or more; 10-50%",
                "summary": "New supragingival calculus only (CCP p773; ECP p368)."
            },
            {
                "name": "Routine fluoride",
                "badge": "1000-1100 ppm",
                "hemodynamics": "All periodontal patients",
                "summary": "Daily use (CCP p780)."
            },
            {
                "name": "High fluoride",
                "badge": "5000 ppm",
                "hemodynamics": "High caries risk",
                "summary": "Better for reversing active root caries (CCP p780)."
            }
        ]
    },
    "nonsurg_ch50_interdental_cleaning_aids": {
        "title": "Embrasure Types",
        "types": [
            {
                "name": "Type 1",
                "badge": "Papilla fills the space",
                "hemodynamics": "Dental floss",
                "summary": "No gingival recession (ECP p369; CCP p777)."
            },
            {
                "name": "Type 2",
                "badge": "Moderate recession",
                "hemodynamics": "Interdental brush, wood tips",
                "summary": "Exposed root surfaces (ECP p369; CCP p777)."
            },
            {
                "name": "Type 3",
                "badge": "Papilla lost",
                "hemodynamics": "Single-tufted brush",
                "summary": "Gingiva tightly bound to bone, as in diastema (ECP p369)."
            }
        ]
    },
    "nonsurg_ch50_chemical_plaque_control_irrigation": {
        "title": "Antimicrobial Agents by Generation",
        "types": [
            {
                "name": "First generation",
                "badge": "Plaque down 20-50%",
                "hemodynamics": "4-6 times daily",
                "summary": "Antibiotics, quaternary ammonium compounds, phenols, sanguinarine (ECP p370-p371)."
            },
            {
                "name": "Second generation",
                "badge": "Plaque down 70-90%",
                "hemodynamics": "1-2 times daily",
                "summary": "Bisbiguanides such as chlorhexidine (ECP p371)."
            },
            {
                "name": "Third generation",
                "badge": "Not yet available",
                "hemodynamics": "Specific organisms",
                "summary": "Yet to be developed clinically (ECP p371)."
            },
            {
                "name": "Essential oils",
                "badge": "ADA accepted",
                "hemodynamics": "Plaque down 20-35%",
                "summary": "Thymol, eucalyptol, menthol, methyl salicylate (CCP p781)."
            },
            {
                "name": "Triclosan",
                "badge": "Toothpaste",
                "hemodynamics": "With zinc citrate or copolymer",
                "summary": "Some reduction of plaque and gingivitis (CCP p781)."
            }
        ]
    },
    "nonsurg_ch50_motivation_education_scoring": {
        "title": "Scoring Systems for Patient Education",
        "types": [
            {
                "name": "Plaque control record",
                "badge": "O'Leary",
                "hemodynamics": "Goal 10% or fewer",
                "summary": "Four stained surfaces per tooth, not occlusal (CCP p783)."
            },
            {
                "name": "Bleeding points index",
                "badge": "Probe 1 mm",
                "hemodynamics": "Goal 10%, 0 ideal",
                "summary": "Read after 30 seconds, four surfaces per tooth (CCP p783-p784)."
            },
            {
                "name": "Plaque index",
                "badge": "Silness and Loe",
                "hemodynamics": "No staining",
                "summary": "Convenient, but plaque is not highlighted (CCP p783)."
            }
        ]
    },
    "nonsurg_ch51_instrument_classification_diagnostic": {
        "title": "Periodontal Probes and Their Markings",
        "types": [
            {
                "name": "Williams pattern",
                "badge": "1, 2, 3, 5, 7, 8, 9, 10 mm",
                "hemodynamics": "4 and 6 missing",
                "summary": "Measures probing depth (CCP p790; ECP p341)."
            },
            {
                "name": "UNC-15",
                "badge": "Every mm to 15",
                "hemodynamics": "Color at 5, 10, 15 mm",
                "summary": "15 mm long (CCP p790; ECP p341)."
            },
            {
                "name": "Marquis",
                "badge": "3-mm sections",
                "hemodynamics": "Color coded",
                "summary": "Also described as a color-coded probe (CCP p790; ECP p341)."
            },
            {
                "name": "Michigan O",
                "badge": "3, 6, 8 mm",
                "hemodynamics": "Plain markings",
                "summary": "Also made with Williams markings (CCP p790; ECP p341)."
            },
            {
                "name": "WHO",
                "badge": "3.5, 8.5, 11.5 mm",
                "hemodynamics": "Color 3.5-5.5 mm",
                "summary": "0.5-mm ball at the tip (CCP p790; ECP p341)."
            },
            {
                "name": "Nabers #2",
                "badge": "3, 6, 9, 12 mm",
                "hemodynamics": "Curved, blunt",
                "summary": "For furcation areas (CCP p790)."
            }
        ]
    },
    "nonsurg_ch51_scalers_curettes": {
        "title": "Choosing a Hand Instrument",
        "types": [
            {
                "name": "Gracey 1-2, 3-4",
                "badge": "Anterior teeth",
                "hemodynamics": "One edge, offset blade",
                "summary": "Area specific (CCP p794; ECP p344)."
            },
            {
                "name": "Gracey 5-6",
                "badge": "Anterior and premolars",
                "hemodynamics": "One edge, offset blade",
                "summary": "Area specific (CCP p794; ECP p344)."
            },
            {
                "name": "Gracey 7-8, 9-10",
                "badge": "Posterior facial and lingual",
                "hemodynamics": "One edge, offset blade",
                "summary": "No 9-10 in After Five or Mini Five sets (CCP p794-p796)."
            },
            {
                "name": "Gracey 11-12",
                "badge": "Posterior mesial",
                "hemodynamics": "Modified as 15-16",
                "summary": "15-16 has the 13-14 shank (CCP p795)."
            },
            {
                "name": "Gracey 13-14",
                "badge": "Posterior distal",
                "hemodynamics": "Modified as 17-18",
                "summary": "17-18 shank is 3 mm longer, blade 1 mm shorter (CCP p795)."
            },
            {
                "name": "Sickle",
                "badge": "Supragingival calculus",
                "hemodynamics": "Pull stroke",
                "summary": "Triangular section, pointed tip (CCP p790-p791)."
            },
            {
                "name": "Hoe",
                "badge": "Ledges or rings",
                "hemodynamics": "Pull stroke",
                "summary": "Two-point contact, 99-degree bend (CCP p798-p799)."
            },
            {
                "name": "Chisel",
                "badge": "Tight anterior proximal areas",
                "hemodynamics": "Push motion",
                "summary": "45-degree bevel (CCP p799; ECP p345)."
            }
        ]
    },
    "nonsurg_ch51_powered_polishing_surgical_instruments": {
        "title": "Powered and Polishing Instruments",
        "types": [
            {
                "name": "Magnetostrictive",
                "badge": "20,000-45,000 cps",
                "hemodynamics": "Elliptic, all sides",
                "summary": "Generates heat and needs water cooling (CCP p800-p801)."
            },
            {
                "name": "Piezoelectric",
                "badge": "20,000-45,000 cps",
                "hemodynamics": "Linear, two sides",
                "summary": "Water cools frictional heat (CCP p800-p801)."
            },
            {
                "name": "Sonic",
                "badge": "2000-6500 cps",
                "hemodynamics": "Compressed air",
                "summary": "Less power than ultrasonic units (CCP p800)."
            },
            {
                "name": "Dental endoscope",
                "badge": "0.99 mm",
                "hemodynamics": "x24 to x46",
                "summary": "Sheath flushes the pocket (CCP p801-p802)."
            },
            {
                "name": "EVA system",
                "badge": "Diamond file",
                "hemodynamics": "Reciprocating",
                "summary": "Corrects overhanging proximal restorations (CCP p802-p803)."
            },
            {
                "name": "Prophy-Jet",
                "badge": "Air-powder",
                "hemodynamics": "Sodium bicarbonate slurry",
                "summary": "Extrinsic stain; avoid in respiratory illness (CCP p803)."
            }
        ]
    },
    "nonsurg_ch51_principles_instrumentation": {
        "title": "Blade Angulation",
        "types": [
            {
                "name": "Insertion",
                "badge": "About 0 degrees",
                "hemodynamics": "0-40 degrees in ECP",
                "summary": "Face flush against the tooth (CCP p809; ECP p356)."
            },
            {
                "name": "Scaling and root planing",
                "badge": "45-90 degrees",
                "hemodynamics": "Working range",
                "summary": "Just less than 90 for heavy calculus (CCP p810)."
            },
            {
                "name": "Too closed",
                "badge": "Less than 45 degrees",
                "hemodynamics": "Error",
                "summary": "Burnishes calculus (CCP p810; ECP p356)."
            },
            {
                "name": "Too open",
                "badge": "More than 90 degrees",
                "hemodynamics": "Curettage only",
                "summary": "Engages the pocket lining (CCP p810; ECP p356)."
            }
        ]
    },
    "nonsurg_ch51_scaling_root_planing_technique": {
        "title": "Evaluating Root Instrumentation",
        "types": [
            {
                "name": "Immediately",
                "badge": "Explorer, light, air",
                "hemodynamics": "Hard and smooth",
                "summary": "Smoothness is the best immediate sign (CCP p826)."
            },
            {
                "name": "Before 2 weeks",
                "badge": "Do not probe",
                "hemodynamics": "Epithelium healing",
                "summary": "Reepithelialization takes 1 to 2 weeks (CCP p826; ECP p358)."
            },
            {
                "name": "After 2 weeks, bleeding",
                "badge": "Residual deposits",
                "hemodynamics": "or inadequate plaque control",
                "summary": "Find the cause before planing again (CCP p826)."
            },
            {
                "name": "After 2-4 weeks, healthy",
                "badge": "No further planing",
                "hemodynamics": "Slight roughness accepted",
                "summary": "Avoids overinstrumentation (CCP p826)."
            }
        ]
    },
    "nonsurg_ch51_ultrasonic_scaling": {
        "title": "Can This Patient Have Ultrasonic Scaling?",
        "types": [
            {
                "name": "Older pacemaker",
                "badge": "Avoid",
                "hemodynamics": "Interference",
                "summary": "Newer pacemakers can be treated safely (CCP p825); ECP lists all (p360)."
            },
            {
                "name": "Communicable disease",
                "badge": "Avoid",
                "hemodynamics": "Aerosol spread",
                "summary": "Includes disease transmitted by aerosol (CCP p825; ECP p360)."
            },
            {
                "name": "Respiratory risk",
                "badge": "Avoid",
                "hemodynamics": "Immunosuppressed, chronic lung disease",
                "summary": "Do not use ultrasonic or sonic devices (CCP p825; ECP p360)."
            },
            {
                "name": "Titanium implant",
                "badge": "No metal tip",
                "hemodynamics": "Plastic-tipped insert",
                "summary": "Metal etches or gouges titanium (CCP p825)."
            },
            {
                "name": "Young child",
                "badge": "Avoid (ECP)",
                "hemodynamics": "Large pulp chambers",
                "summary": "Heat and vibration may harm growing tissue (ECP p360)."
            },
            {
                "name": "Necrotizing ulcerative gingivitis",
                "badge": "Useful",
                "hemodynamics": "Less trauma",
                "summary": "Initial debridement in acute pain (CCP p825)."
            }
        ]
    },
    "nonsurg_ch51_instrument_sharpening": {
        "title": "Sharpening Angles and Strokes",
        "types": [
            {
                "name": "Curette, internal angle",
                "badge": "70-80 degrees",
                "hemodynamics": "Stone at 100-110 degrees",
                "summary": "Finish with a down stroke (CCP p828-p829)."
            },
            {
                "name": "Gracey",
                "badge": "70-80 degrees",
                "hemodynamics": "Outer edge only",
                "summary": "Turn the stone to keep the curve (CCP p830)."
            },
            {
                "name": "Sickle",
                "badge": "70-80 degrees",
                "hemodynamics": "Pull stroke to finish",
                "summary": "Do not round the tip (CCP p831)."
            },
            {
                "name": "Chisel",
                "badge": "45 degrees",
                "hemodynamics": "Push stroke",
                "summary": "Whole bevel on the stone (CCP p831)."
            },
            {
                "name": "Hoe, back-action chisel",
                "badge": "45 degrees",
                "hemodynamics": "Pull stroke",
                "summary": "Otherwise as for the chisel (CCP p798, p831-p832)."
            },
            {
                "name": "Gingivectomy knife",
                "badge": "Back bevel only",
                "hemodynamics": "Pull stroke",
                "summary": "Around the entire edge (CCP p832)."
            }
        ]
    },
    "nonsurg_ch52_chemotherapeutic_principles": {
        "title": "Generations of Antimicrobial Agents and Key Terms",
        "types": [
            {
                "name": "First generation",
                "badge": "20-50% plaque reduction",
                "hemodynamics": "4 to 6 times daily",
                "summary": "Poor substantivity: quaternary ammonium compounds, sanguinarine (ECP p515)."
            },
            {
                "name": "Second generation",
                "badge": "70-90% plaque reduction",
                "hemodynamics": "Twice daily",
                "summary": "Slow release: chlorhexidine, triclosan combinations (ECP p515)."
            },
            {
                "name": "Third generation",
                "badge": "Specific organisms",
                "hemodynamics": "Delmopinol",
                "summary": "Alters cohesive and adhesive properties of films (ECP p515)."
            },
            {
                "name": "Antiinfective agent",
                "badge": "Reduces bacteria",
                "hemodynamics": "CCP definition",
                "summary": "Works by reducing the number of bacteria present (CCP p839)."
            },
            {
                "name": "Antiseptic",
                "badge": "Living surfaces",
                "hemodynamics": "Topical or subgingival",
                "summary": "Destroys microorganisms or inhibits reproduction (CCP p839)."
            },
            {
                "name": "Disinfectant",
                "badge": "Inanimate surfaces",
                "hemodynamics": "Subcategory of antiseptic",
                "summary": "Generally applied to inanimate surfaces (CCP p839)."
            }
        ]
    },
    "nonsurg_ch52_systemic_antibiotics": {
        "title": "Systemic Antibiotics in Periodontal Therapy",
        "types": [
            {
                "name": "Tetracyclines",
                "badge": "Bacteriostatic",
                "hemodynamics": "2-10 times serum level",
                "summary": "Localized aggressive periodontitis; anticollagenase (CCP p842-p843)."
            },
            {
                "name": "Metronidazole",
                "badge": "Bactericidal",
                "hemodynamics": "Anaerobes",
                "summary": "NUG and refractory disease; avoid alcohol and warfarin (CCP p843-p844)."
            },
            {
                "name": "Amoxicillin, Augmentin",
                "badge": "Bactericidal",
                "hemodynamics": "Cell wall",
                "summary": "Augmentin resists penicillinase (CCP p844)."
            },
            {
                "name": "Clindamycin",
                "badge": "Penicillin allergy",
                "hemodynamics": "Anaerobes",
                "summary": "Risk of pseudomembranous colitis (CCP p844)."
            },
            {
                "name": "Ciprofloxacin",
                "badge": "Quinolone",
                "hemodynamics": "Gram-negative rods",
                "summary": "All strains of A. actinomycetemcomitans (CCP p845)."
            },
            {
                "name": "Azithromycin",
                "badge": "Azalide macrolide",
                "hemodynamics": "7-10 days in tissue",
                "summary": "Delivered to inflamed sites by phagocytes (CCP p845)."
            }
        ]
    },
    "nonsurg_ch52_local_drug_delivery": {
        "title": "Local Drug Delivery Products",
        "types": [
            {
                "name": "Actisite",
                "badge": "Tetracycline fiber",
                "hemodynamics": "10 days",
                "summary": "0.5 mm fiber, 12.7 mg per 9 inches, removed (CCP p848)."
            },
            {
                "name": "Atridox",
                "badge": "Doxycycline 10%",
                "hemodynamics": "Gel in syringe",
                "summary": "Accepted by the American Dental Association (CCP p848)."
            },
            {
                "name": "Arestin",
                "badge": "Minocycline 2%",
                "hemodynamics": "Microspheres",
                "summary": "Pockets of 6 mm or greater gained attachment (CCP p848)."
            },
            {
                "name": "Elyzol",
                "badge": "Metronidazole 25%",
                "hemodynamics": "Oil-based gel",
                "summary": "Two applications one week apart (CCP p849)."
            },
            {
                "name": "PerioChip",
                "badge": "Chlorhexidine 2.5 mg",
                "hemodynamics": "7-10 days",
                "summary": "4.0 x 5.0 x 0.35 mm gelatin chip (CCP p849)."
            }
        ]
    },
    "nonsurg_ch52_sdd_nsaids": {
        "title": "Host-Directed Drugs in Chapter 52",
        "types": [
            {
                "name": "Doxycycline hyclate",
                "badge": "20 mg twice daily",
                "hemodynamics": "Collagenase inhibitor",
                "summary": "No antibacterial effect, no resistance (CCP p846)."
            },
            {
                "name": "Flurbiprofen",
                "badge": "NSAID",
                "hemodynamics": "Cyclooxygenase inhibitor",
                "summary": "Bone loss inhibited, effect lost on stopping (CCP p847)."
            },
            {
                "name": "Other NSAIDs studied",
                "badge": "Ibuprofen, naproxen",
                "hemodynamics": "Mefenamic acid",
                "summary": "Interfere with arachidonic acid metabolism (CCP p847)."
            },
            {
                "name": "Doxycycline with flurbiprofen",
                "badge": "Combination",
                "hemodynamics": "Investigational",
                "summary": "May enhance the anticollagenase effect (CCP p847)."
            }
        ]
    },
    "nonsurg_ch53_host_modulation_agents": {
        "title": "Classification of Host Modulatory Agents",
        "types": [
            {
                "name": "Immune and inflammatory response",
                "badge": "Prevents destruction",
                "hemodynamics": "Cytokine antagonists",
                "summary": "IL-1 and TNF-alpha antagonists, nitric oxide synthase inhibitors, vaccines (ECP p182)."
            },
            {
                "name": "Matrix metalloproteinase inhibitors",
                "badge": "Prevents destruction",
                "hemodynamics": "SDD, CMTs",
                "summary": "SDD is the only approved systemic agent (CCP p855; ECP p182)."
            },
            {
                "name": "Arachidonic acid metabolites",
                "badge": "Prevents destruction",
                "hemodynamics": "NSAIDs",
                "summary": "Rebound effect; not indicated (CCP p854-p855)."
            },
            {
                "name": "Bone metabolism",
                "badge": "Prevents destruction",
                "hemodynamics": "Bisphosphonates",
                "summary": "Risk of avascular necrosis of the jaws (CCP p855)."
            },
            {
                "name": "Proresolution mediators",
                "badge": "Promotes healing",
                "hemodynamics": "Lipoxins, resolvins, protectins",
                "summary": "Upregulate protective responses (ECP p182)."
            },
            {
                "name": "Enamel matrix derivative, growth factors",
                "badge": "Promotes healing",
                "hemodynamics": "Emdogain, PDGF, BMPs",
                "summary": "Emdogain is the only approved local agent (CCP p855)."
            }
        ]
    },
    "nonsurg_ch53_sdd_mechanism_evidence": {
        "title": "Evidence for SDD by Duration and Group",
        "types": [
            {
                "name": "1 month",
                "badge": "Insufficient",
                "hemodynamics": "Rebound",
                "summary": "Collagenase returned to placebo levels (CCP p858)."
            },
            {
                "name": "3 months",
                "badge": "Effective",
                "hemodynamics": "47.3% less collagenase",
                "summary": "No rebound after stopping (CCP p858)."
            },
            {
                "name": "9 months",
                "badge": "Five-center trial",
                "hemodynamics": "Gains kept 3 months",
                "summary": "Prevented disease progression (CCP p858-p860)."
            },
            {
                "name": "Genotype-positive patients",
                "badge": "Ryan et al.",
                "hemodynamics": "50% to 61%",
                "summary": "Fall in IL-1 beta and MMP-9 (CCP p860)."
            },
            {
                "name": "Smokers",
                "badge": "Hierarchic response",
                "hemodynamics": "Like nonsmokers on placebo",
                "summary": "Benefit even in a resistant group (CCP p861)."
            }
        ]
    },
    "nonsurg_ch53_sdd_clinical_protocol": {
        "title": "Response to Initial Therapy with SDD",
        "types": [
            {
                "name": "Good response",
                "badge": "Plaque below 15%",
                "hemodynamics": "Maintenance",
                "summary": "Most sites below 5 mm, minimal bleeding (CCP p863)."
            },
            {
                "name": "Moderate response",
                "badge": "Plaque 15% to 40%",
                "hemodynamics": "3 more months of SDD",
                "summary": "Isolated sites above 5 mm persist (CCP p863)."
            },
            {
                "name": "Poor response",
                "badge": "Plaque above 40%",
                "hemodynamics": "Full-mouth root planing",
                "summary": "Generalized pockets above 5 mm (CCP p863)."
            },
            {
                "name": "Moderate or poor after more treatment",
                "badge": "Hygiene decides",
                "hemodynamics": "Surgery or maintenance",
                "summary": "No surgery without real hygiene improvement (CCP p863)."
            }
        ]
    },
    "nonsurg_ch54_power_scalers_mechanism": {
        "title": "Power Scalers and Tip Designs",
        "types": [
            {
                "name": "Sonic",
                "badge": "2000-6500 cps",
                "hemodynamics": "Compressed air",
                "summary": "Elliptic to orbital stroke; large universal tips (CCP p869)."
            },
            {
                "name": "Magnetostrictive",
                "badge": "18,000-50,000 cps",
                "hemodynamics": "Metal stack",
                "summary": "Elliptic stroke, four active surfaces (CCP p870)."
            },
            {
                "name": "Piezoelectric",
                "badge": "18,000-50,000 cps",
                "hemodynamics": "Ceramic discs",
                "summary": "Linear stroke, two active surfaces (CCP p870)."
            },
            {
                "name": "Universal large tip",
                "badge": "High power",
                "hemodynamics": "Heavy calculus",
                "summary": "Large, tenacious deposits (CCP p871)."
            },
            {
                "name": "Thin straight tip",
                "badge": "Low power",
                "hemodynamics": "Gingivitis, maintenance",
                "summary": "Deplaquing (CCP p871)."
            },
            {
                "name": "Thin contra-angled tips",
                "badge": "Low power",
                "hemodynamics": "Right and left",
                "summary": "Adapt to root morphology; exploration (CCP p871)."
            }
        ]
    },
    "nonsurg_ch54_power_scalers_outcomes": {
        "title": "Outcomes of Power Scaling",
        "types": [
            {
                "name": "Bleeding, depth, attachment",
                "badge": "Same as hand",
                "hemodynamics": "Up to 2 years",
                "summary": "Similar improvement with both (CCP p871)."
            },
            {
                "name": "Furcations",
                "badge": "Class II and III",
                "hemodynamics": "Ultrasonic better",
                "summary": "Equal in class I (CCP p871)."
            },
            {
                "name": "Root substance",
                "badge": "11.6 micrometers",
                "hemodynamics": "Ultrasonic least",
                "summary": "Hand 108.9, sonic 93.5 (CCP p871)."
            },
            {
                "name": "Time",
                "badge": "3.9 minutes per tooth",
                "hemodynamics": "Hand 5.9",
                "summary": "Less operator fatigue (CCP p872)."
            },
            {
                "name": "Aerosol",
                "badge": "Blood contaminated",
                "hemodynamics": "Three defenses",
                "summary": "Barriers, rinse, high-speed evacuation (CCP p873)."
            },
            {
                "name": "Pacemaker",
                "badge": "Magnetostrictive",
                "hemodynamics": "Avoid",
                "summary": "Electromagnetic interference with pacing (CCP p873)."
            }
        ]
    },
    "nonsurg_ch55_irrigation_principles": {
        "title": "Oral Irrigation at a Glance",
        "types": [
            {
                "name": "Professional irrigation",
                "badge": "70-95% of depth",
                "hemodynamics": "Blunt cannula 1-3 mm",
                "summary": "Little added benefit over root planing (CCP p876-p877)."
            },
            {
                "name": "Supragingival home",
                "badge": "About 50%",
                "hemodynamics": "Standard jet tip",
                "summary": "Full-mouth use at or coronal to the margin (CCP p879)."
            },
            {
                "name": "Subgingival home",
                "badge": "90% to 6 mm, 64% deeper",
                "hemodynamics": "Soft site-specific tip",
                "summary": "Deep pocket, furcation, implant, bridge (CCP p879)."
            },
            {
                "name": "Penetration",
                "badge": "Factor 1",
                "hemodynamics": "Calculus blocks",
                "summary": "Must reach the base of the pocket (CCP p876)."
            },
            {
                "name": "Concentration",
                "badge": "Factor 2",
                "hemodynamics": "Biofilm resists",
                "summary": "50 to 5000 times more is needed (CCP p877)."
            },
            {
                "name": "Duration",
                "badge": "Factor 3",
                "hemodynamics": "Half-life 13 minutes",
                "summary": "Crevicular fluid washes the agent out (CCP p877)."
            }
        ]
    },
    "nonsurg_ch55_home_irrigation_outcomes": {
        "title": "Home Irrigation: Outcomes and Patients",
        "types": [
            {
                "name": "Gingivitis",
                "badge": "52% against 30%",
                "hemodynamics": "Water with brushing",
                "summary": "Compared with brushing alone (CCP p880)."
            },
            {
                "name": "Bleeding",
                "badge": "Water better than rinse",
                "hemodynamics": "Flemmig et al.",
                "summary": "Irrigation beat 0.12% chlorhexidine rinsing (CCP p881)."
            },
            {
                "name": "Host mediators",
                "badge": "IL-1 beta, PGE2 down",
                "hemodynamics": "IL-10 up",
                "summary": "Seen after 14 days of water (CCP p881)."
            },
            {
                "name": "Implants",
                "badge": "Soft subgingival tip",
                "hemodynamics": "0.06% chlorhexidine",
                "summary": "Jet tip not studied (CCP p881)."
            },
            {
                "name": "Orthodontic patients",
                "badge": "80% and 60%",
                "hemodynamics": "Aerobes, lactobacilli",
                "summary": "Better than brushing and rinsing (CCP p881)."
            },
            {
                "name": "Diabetes",
                "badge": "12-week study",
                "hemodynamics": "Twice daily water",
                "summary": "Less inflammation and serum mediators (CCP p881)."
            }
        ]
    },
    "nonsurg_ch56_occlusal_evaluation": {
        "title": "Occlusal Examination at a Glance",
        "types": [
            {
                "name": "Interincisal opening",
                "badge": "At least 40 mm",
                "hemodynamics": "TMD screening 1",
                "summary": "Measured with a ruler on the lower incisors (CCP p887, p889)."
            },
            {
                "name": "Opening pathway",
                "badge": "Deviation",
                "hemodynamics": "TMD screening 2",
                "summary": "Diagram any shift from the midline (CCP p887)."
            },
            {
                "name": "Joint sounds",
                "badge": "Click or crepitus",
                "hemodynamics": "TMD screening 3",
                "summary": "Record position in the cycle and pain (CCP p887-p888)."
            },
            {
                "name": "Joint tenderness",
                "badge": "Light palpation",
                "hemodynamics": "TMD screening 4",
                "summary": "Lateral aspect of the condyles (CCP p888)."
            },
            {
                "name": "Muscle tenderness",
                "badge": "Moderate pressure",
                "hemodynamics": "TMD screening 5",
                "summary": "Masseter, pterygoid, temporalis (CCP p888)."
            },
            {
                "name": "Occlusal contacts",
                "badge": "Mylar strips",
                "hemodynamics": "Intraoral",
                "summary": "Feel the firmness of contact (CCP p888)."
            }
        ]
    },
    "nonsurg_ch56_occlusal_therapy": {
        "title": "Occlusal Therapy: What and When",
        "types": [
            {
                "name": "Occlusal appliance",
                "badge": "Reversible",
                "hemodynamics": "First choice",
                "summary": "Hard acrylic or composite; redistributes force (CCP p891)."
            },
            {
                "name": "Coronoplasty",
                "badge": "Irreversible",
                "hemodynamics": "After reevaluation",
                "summary": "Selective reshaping for a stable occlusion (CCP p893)."
            },
            {
                "name": "Primary trauma",
                "badge": "Adequate support",
                "hemodynamics": "Conservative",
                "summary": "Night guard and grinding if mobility progresses (ECP p503)."
            },
            {
                "name": "Secondary trauma",
                "badge": "Reduced support",
                "hemodynamics": "Complicated",
                "summary": "Advanced therapy, grinding and splinting (ECP p503)."
            },
            {
                "name": "Bruxism",
                "badge": "Appliance",
                "hemodynamics": "No grinding",
                "summary": "No evidence that adjustment helps (CCP p893)."
            },
            {
                "name": "Mobile maxillary canine",
                "badge": "Maxillary appliance",
                "hemodynamics": "Palatal contact",
                "summary": "Greater stabilizing effect (CCP p891)."
            }
        ]
    },
    "nonsurg_ch57_ortho_benefits_effects": {
        "title": "Orthodontics and the Periodontium",
        "types": [
            {
                "name": "Contraindication",
                "badge": "Persistent disease",
                "hemodynamics": "After phase I",
                "summary": "The only contraindication (ECP p507)."
            },
            {
                "name": "Strong force",
                "badge": "Hyalinization",
                "hemodynamics": "Movement delayed",
                "summary": "Avascular, cell-free zone (ECP p508)."
            },
            {
                "name": "Light force",
                "badge": "Continuous movement",
                "hemodynamics": "Preferred effect",
                "summary": "Simultaneous resorption and formation (ECP p508)."
            },
            {
                "name": "Bands, short term",
                "badge": "Gingivitis",
                "hemodynamics": "Hyperplasia",
                "summary": "Mostly no attachment loss (ECP p507)."
            },
            {
                "name": "Fiberotomy",
                "badge": "Prevents relapse",
                "hemodynamics": "Supracrestal",
                "summary": "Circumferential supracrestal fibers (ECP p508)."
            },
            {
                "name": "PAOO",
                "badge": "Corticotomy and graft",
                "hemodynamics": "Regional acceleration",
                "summary": "Combined with orthodontic force (ECP p508)."
            }
        ]
    },
    "nonsurg_ch57_ortho_osseous_defects": {
        "title": "Defect and What to Do",
        "types": [
            {
                "name": "Osseous crater",
                "badge": "Surgery",
                "hemodynamics": "Before movement",
                "summary": "Does not improve with orthodontics (CCP p897)."
            },
            {
                "name": "Three-wall defect",
                "badge": "Regenerate",
                "hemodynamics": "Wait 3 to 6 months",
                "summary": "Move only when stable (CCP p898)."
            },
            {
                "name": "Hemiseptal defect",
                "badge": "Orthodontics",
                "hemodynamics": "Upright, erupt, intrude",
                "summary": "No prior osseous surgery (CCP p898)."
            },
            {
                "name": "Horizontal bone loss",
                "badge": "Brackets by bone level",
                "hemodynamics": "Reduce the crown",
                "summary": "Improves crown-to-root ratio (CCP p900)."
            },
            {
                "name": "Class III furcation",
                "badge": "Hemisection or implant",
                "hemodynamics": "Recall 2 to 3 months",
                "summary": "Roots may be moved 7 or 8 mm apart (CCP p902)."
            },
            {
                "name": "Root proximity",
                "badge": "Separate 2 to 3 mm",
                "hemodynamics": "Oblique brackets",
                "summary": "Bone forms between the roots (CCP p904)."
            }
        ]
    },
    "nonsurg_ch57_forced_eruption_gingival": {
        "title": "Eruption, Intrusion and Embrasures",
        "types": [
            {
                "name": "Fracture at bone crest",
                "badge": "Erupt 4 mm",
                "hemodynamics": "2.5 + 1.5 mm",
                "summary": "Biologic width and ferrule (CCP p905)."
            },
            {
                "name": "Short tooth, deep sulcus",
                "badge": "Gingivectomy",
                "hemodynamics": "Step 2",
                "summary": "Moves the margin apically (CCP p907)."
            },
            {
                "name": "Thick, abraded edge",
                "badge": "Intrude",
                "hemodynamics": "Step 4",
                "summary": "Then restore the edge (CCP p907)."
            },
            {
                "name": "Divergent roots",
                "badge": "Parallel the roots",
                "hemodynamics": "Open embrasure",
                "summary": "Reposition the brackets (CCP p910)."
            },
            {
                "name": "Triangular crowns",
                "badge": "Reshape contact",
                "hemodynamics": "Open embrasure",
                "summary": "Lengthened contact meets the papilla (CCP p910)."
            },
            {
                "name": "After movement",
                "badge": "Hold 6 months",
                "hemodynamics": "Fiber reorientation",
                "summary": "Prevents reintrusion or re-extrusion (CCP p905, p907)."
            }
        ]
    },
    "nonsurg_ch58_pulp_periodontium_pathways": {
        "title": "Pulp and Periodontium: Links",
        "types": [
            {
                "name": "Developmental",
                "badge": "Apical foramen, canals",
                "hemodynamics": "Grooves, projections",
                "summary": "Also congenital absence of cementum (ECP p476)."
            },
            {
                "name": "Pathologic",
                "badge": "Vertical fracture",
                "hemodynamics": "Resorption",
                "summary": "Also lost cementum and destroyed Sharpey's fibers (ECP p476)."
            },
            {
                "name": "Iatrogenic",
                "badge": "Perforation",
                "hemodynamics": "Root planing",
                "summary": "Also root fracture from endodontic treatment (ECP p476-p477)."
            },
            {
                "name": "Pulp to periodontium",
                "badge": "After necrosis",
                "hemodynamics": "Retrograde periodontitis",
                "summary": "Bone loss at apex, furcation or root side (CCP p912; ECP p480)."
            },
            {
                "name": "Periodontium to pulp",
                "badge": "Rare",
                "hemodynamics": "Retrograde pulpitis",
                "summary": "Only when plaque reaches the apical foramina (CCP p913)."
            },
            {
                "name": "Accessory canals",
                "badge": "2% to 27%",
                "hemodynamics": "Mostly apical",
                "summary": "True incidence unknown (CCP p913)."
            }
        ]
    },
    "nonsurg_ch58_endo_perio_lesions": {
        "title": "Endo-Perio Lesions: Treat and Predict",
        "types": [
            {
                "name": "Primary endodontic",
                "badge": "Root canal only",
                "hemodynamics": "Excellent",
                "summary": "Heals in 3-6 months (ECP p479)."
            },
            {
                "name": "Endodontic, then periodontal",
                "badge": "Root canal, then planing",
                "hemodynamics": "Limited by periodontium",
                "summary": "Plaque and calculus in the tract (ECP p479)."
            },
            {
                "name": "Primary periodontal",
                "badge": "Periodontal therapy",
                "hemodynamics": "Depends on therapy",
                "summary": "Pulp is vital (ECP p479)."
            },
            {
                "name": "Periodontal, then endodontic",
                "badge": "Both",
                "hemodynamics": "Depends on therapy",
                "summary": "Pulp tests may be mixed (ECP p479)."
            },
            {
                "name": "True combined",
                "badge": "Both, resection",
                "hemodynamics": "Questionable",
                "summary": "Includes vertical root fracture (ECP p479)."
            },
            {
                "name": "Sequence",
                "badge": "Endodontics first",
                "hemodynamics": "Then residual pocket",
                "summary": "Agreed in both books (CCP p917; ECP p481)."
            }
        ]
    },
    "surg_ch59_phase_ii_objectives": {
        "title": "Classification of Periodontal Surgery",
        "types": [
            {
                "name": "Resective",
                "badge": "Pocket reduction",
                "hemodynamics": "Remove or displace the wall",
                "summary": "Gingivectomy, apically displaced flap, undisplaced flap (CCP p922; ECP p377)."
            },
            {
                "name": "Regenerative",
                "badge": "Pocket reduction",
                "hemodynamics": "Rebuild lost tissue",
                "summary": "Flaps with grafts and membranes (CCP p922; ECP p377)."
            },
            {
                "name": "Plastic surgery",
                "badge": "Morphologic defects",
                "hemodynamics": "Widen attached gingiva",
                "summary": "Free gingival grafts and other techniques (CCP p922)."
            },
            {
                "name": "Esthetic surgery",
                "badge": "Morphologic defects",
                "hemodynamics": "Cover roots, rebuild papillae",
                "summary": "Root coverage and papilla re-creation (CCP p922)."
            },
            {
                "name": "Preprosthetic",
                "badge": "Morphologic defects",
                "hemodynamics": "Prepare for restorations",
                "summary": "Crown lengthening, ridge augmentation, vestibular deepening (CCP p922)."
            },
            {
                "name": "Implant surgery",
                "badge": "Morphologic defects",
                "hemodynamics": "1-stage or 2-stage",
                "summary": "Placement, guided bone regeneration, sinus grafts (CCP p922; ECP p377)."
            }
        ]
    },
    "surg_ch59_selection_of_method": {
        "title": "Critical Zones and Methods",
        "types": [
            {
                "name": "Zone 1",
                "badge": "Soft tissue wall",
                "hemodynamics": "Edematous or fibrotic",
                "summary": "Morphology, thickness, topography, inflammation (CCP p924)."
            },
            {
                "name": "Zone 2",
                "badge": "Tooth surface",
                "hemodynamics": "Deposits and access",
                "summary": "Phase I should have solved most problems (CCP p924)."
            },
            {
                "name": "Zone 3",
                "badge": "Underlying bone",
                "hemodynamics": "Shape and height",
                "summary": "Craters and angular loss guide the technique (CCP p924)."
            },
            {
                "name": "Zone 4",
                "badge": "Attached gingiva",
                "hemodynamics": "Adequate band?",
                "summary": "Check frenum, recession and pocket at the mucogingival junction (CCP p924)."
            },
            {
                "name": "New attachment",
                "badge": "Ideal method",
                "hemodynamics": "Coronal reunion",
                "summary": "Bone fill with new ligament and cementum (CCP p925)."
            },
            {
                "name": "Removal of the wall",
                "badge": "Most common method",
                "hemodynamics": "Shrink, excise or displace",
                "summary": "Scaling, gingivectomy, undisplaced or apically displaced flap (CCP p925)."
            }
        ]
    },
    "surg_ch60_general_principles": {
        "title": "Sedation and Hemostatic Agents",
        "types": [
            {
                "name": "Nitrous oxide and oxygen",
                "badge": "Mild anxiety",
                "hemodynamics": "Inhalation",
                "summary": "Quick onset, adjustable, rapid recovery; needs cooperation (CCP p928)."
            },
            {
                "name": "Oral benzodiazepine",
                "badge": "Mild to moderate",
                "hemodynamics": "Oral",
                "summary": "Diazepam 2-10 mg; level cannot be controlled (CCP p928-p929)."
            },
            {
                "name": "Intravenous benzodiazepine",
                "badge": "Moderate to severe",
                "hemodynamics": "Titrated",
                "summary": "Almost immediate onset; formal training needed (CCP p929)."
            },
            {
                "name": "Gelatin sponge",
                "badge": "4 to 6 weeks",
                "hemodynamics": "Pork skin",
                "summary": "Do not overpack (CCP p930)."
            },
            {
                "name": "Oxidized regenerated cellulose",
                "badge": "Bactericidal",
                "hemodynamics": "Surface dressing allowed",
                "summary": "Not in deep wounds (CCP p930)."
            },
            {
                "name": "Thrombin",
                "badge": "Topical only",
                "hemodynamics": "Bovine derived",
                "summary": "Never inject: fatal clotting (CCP p930)."
            }
        ]
    },
    "surg_ch60_periodontal_dressings": {
        "title": "Types of Periodontal Pack",
        "types": [
            {
                "name": "Wondr-Pak",
                "badge": "Zinc oxide-eugenol",
                "hemodynamics": "Ward, 1923",
                "summary": "Powder and liquid; eugenol allergy possible (CCP p931; ECP p379)."
            },
            {
                "name": "Coe-Pak",
                "badge": "Noneugenol",
                "hemodynamics": "Metallic oxide and fatty acids",
                "summary": "Two tubes; most widely used in the United States (CCP p931)."
            },
            {
                "name": "Other noneugenol packs",
                "badge": "Zinc oxide based",
                "hemodynamics": "ECP list",
                "summary": "Periocare, Periopac, Perioputty, Vocopac (ECP p379)."
            },
            {
                "name": "Barricaid",
                "badge": "Photocuring",
                "hemodynamics": "Others",
                "summary": "Light-cured dressing (ECP p379)."
            },
            {
                "name": "Cyanoacrylate",
                "badge": "Others",
                "hemodynamics": "Not in common use",
                "summary": "Noneugenol dressing (CCP p931; ECP p379)."
            },
            {
                "name": "Methacrylate gel",
                "badge": "Tissue conditioner",
                "hemodynamics": "Not in common use",
                "summary": "Noneugenol dressing (CCP p931; ECP p379)."
            }
        ]
    },
    "surg_ch60_complications_hypersensitivity": {
        "title": "Postoperative Problems and Their Control",
        "types": [
            {
                "name": "Persistent bleeding",
                "badge": "First week",
                "hemodynamics": "Remove pack",
                "summary": "Pressure, sutures or electrocautery, then repack (CCP p934; ECP p386)."
            },
            {
                "name": "Percussion sensitivity",
                "badge": "Ligament or pack",
                "hemodynamics": "Relieve occlusion",
                "summary": "Look for infection, missed calculus and excess pack (CCP p934)."
            },
            {
                "name": "Swelling",
                "badge": "First 2 days",
                "hemodynamics": "Gone by day 4",
                "summary": "If painful: amoxicillin 500 mg every 8 hours for 1 week (CCP p934)."
            },
            {
                "name": "Weakness",
                "badge": "24 hours",
                "hemodynamics": "Transient bacteremia",
                "summary": "Prevent with amoxicillin next time (CCP p934)."
            },
            {
                "name": "Severe pain",
                "badge": "4.6%",
                "hemodynamics": "Emergency visit",
                "summary": "Check for infection; antibiotics and analgesics (CCP p935)."
            },
            {
                "name": "Root hypersensitivity",
                "badge": "Hydrodynamic",
                "hemodynamics": "Weeks",
                "summary": "Plaque control and tubule-blocking agents (CCP p935-p936)."
            }
        ]
    },
    "surg_ch60_surgical_instruments": {
        "title": "Surgical Instruments at a Glance",
        "types": [
            {
                "name": "Kirkland knife",
                "badge": "Kidney shaped",
                "hemodynamics": "Gingivectomy",
                "summary": "Whole periphery cuts (CCP p938)."
            },
            {
                "name": "Orban knife",
                "badge": "Spear shaped",
                "hemodynamics": "Interdental",
                "summary": "Cuts on both sides (CCP p938)."
            },
            {
                "name": "Blades #12D, #15, #15C",
                "badge": "Single use",
                "hemodynamics": "Reach, thin, scallop",
                "summary": "Three common blades (CCP p938)."
            },
            {
                "name": "Electrosurgery",
                "badge": "1.5-7.5 MHz",
                "hemodynamics": "Keep moving",
                "summary": "Avoid with poorly shielded pacemakers (CCP p939)."
            },
            {
                "name": "Chisels",
                "badge": "Pull or push",
                "hemodynamics": "Bone",
                "summary": "Back-action is pulled, Ochsenbein is pushed (CCP p939)."
            },
            {
                "name": "Castroviejo needleholder",
                "badge": "Delicate",
                "hemodynamics": "Quick release",
                "summary": "For precise suturing (CCP p940)."
            }
        ]
    },
    "surg_ch61_mandible_maxilla": {
        "title": "Landmarks and Their Surgical Risk",
        "types": [
            {
                "name": "Mandibular canal",
                "badge": "Inferior alveolar nerve",
                "hemodynamics": "Third molar closest",
                "summary": "Keep 2 mm clear of implants (CCP p942, p948)."
            },
            {
                "name": "Mental foramen",
                "badge": "Premolar apices",
                "hemodynamics": "Opens up and distally",
                "summary": "Injury gives lip paresthesia (CCP p942-p943)."
            },
            {
                "name": "Lingual nerve",
                "badge": "Third molar",
                "hemodynamics": "Superficial",
                "summary": "At risk in split flaps and releasing incisions (CCP p943)."
            },
            {
                "name": "External oblique ridge",
                "badge": "Bony shelf",
                "hemodynamics": "Molars",
                "summary": "Resective osseous surgery is limited (CCP p943)."
            },
            {
                "name": "Greater palatine foramen",
                "badge": "3 to 4 mm",
                "hemodynamics": "Profuse bleeding",
                "summary": "Avoid in palatal flaps and donor sites (CCP p944)."
            },
            {
                "name": "Maxillary sinus",
                "badge": "30 x 30 x 25 mm",
                "hemodynamics": "Thin floor",
                "summary": "Avoid oroantral communication (CCP p945)."
            }
        ]
    },
    "surg_ch61_anatomic_spaces": {
        "title": "Anatomic Spaces: Key Sign of Infection",
        "types": [
            {
                "name": "Canine fossa",
                "badge": "Eye closes",
                "hemodynamics": "Upper lip, eyelids",
                "summary": "Nasolabial fold obliterated (CCP p946)."
            },
            {
                "name": "Buccal",
                "badge": "Cheek swelling",
                "hemodynamics": "Buccinator to masseter",
                "summary": "Spreads to temporal or submandibular space (CCP p946)."
            },
            {
                "name": "Masticator",
                "badge": "Trismus",
                "hemodynamics": "Muscles of mastication",
                "summary": "Deep abscess may show no swelling (CCP p946)."
            },
            {
                "name": "Sublingual",
                "badge": "Floor of mouth raised",
                "hemodynamics": "Above mylohyoid",
                "summary": "Little facial swelling (CCP p947)."
            },
            {
                "name": "Submental",
                "badge": "Below the chin",
                "hemodynamics": "Mandibular anterior teeth",
                "summary": "More dangerous as it moves back (CCP p947)."
            },
            {
                "name": "Submandibular",
                "badge": "Submandibular line lost",
                "hemodynamics": "Molars and premolars",
                "summary": "Ludwig's angina if severe (CCP p948)."
            }
        ]
    },
    "surg_ch62_gingival_curettage": {
        "title": "Types of Curettage",
        "types": [
            {
                "name": "Gingival",
                "badge": "Lateral to the wall",
                "hemodynamics": "Horizontal stroke",
                "summary": "Removes inflamed pocket lining (CCP p949, p951)."
            },
            {
                "name": "Subgingival",
                "badge": "Down to the crest",
                "hemodynamics": "Scooping stroke",
                "summary": "Severs the connective tissue attachment (CCP p949)."
            },
            {
                "name": "Inadvertent",
                "badge": "Unintentional",
                "hemodynamics": "During scaling",
                "summary": "Occurs in every scaling and root planing (CCP p949)."
            },
            {
                "name": "ENAP",
                "badge": "Knife",
                "hemodynamics": "Internal bevel",
                "summary": "Definitive subgingival curettage (CCP p951; ECP p390)."
            },
            {
                "name": "Ultrasonic",
                "badge": "Microcauterization",
                "hemodynamics": "Morse tips",
                "summary": "Less inflammation than manual (CCP p952)."
            },
            {
                "name": "Chemical",
                "badge": "Discarded",
                "hemodynamics": "Uncontrolled depth",
                "summary": "Sodium sulfide, Antiformin, phenol (CCP p952)."
            }
        ]
    },
    "surg_ch62_gingivectomy": {
        "title": "Five Steps of Surgical Gingivectomy",
        "types": [
            {
                "name": "Step 1",
                "badge": "Mark",
                "hemodynamics": "Pocket marker",
                "summary": "Bleeding points outline the pocket base (CCP p953)."
            },
            {
                "name": "Step 2",
                "badge": "Incise",
                "hemodynamics": "45 degree bevel",
                "summary": "Apical to the marks, directed coronally (CCP p953)."
            },
            {
                "name": "Step 3",
                "badge": "Remove",
                "hemodynamics": "Inspect the root",
                "summary": "Light band shows where tissue was attached (CCP p953)."
            },
            {
                "name": "Step 4",
                "badge": "Curette",
                "hemodynamics": "Smooth the root",
                "summary": "Granulation tissue, calculus, necrotic cementum (CCP p953)."
            },
            {
                "name": "Step 5",
                "badge": "Cover",
                "hemodynamics": "Surgical pack",
                "summary": "Protects the open wound (CCP p954)."
            },
            {
                "name": "Gingivoplasty",
                "badge": "No pockets",
                "hemodynamics": "Reshape",
                "summary": "Taper, scallop, thin, groove, shape papillae (CCP p954)."
            }
        ]
    },
    "surg_ch62_electrosurgery_laser_chemosurgery": {
        "title": "Nonscalpel Gingivectomy",
        "types": [
            {
                "name": "Electrosection",
                "badge": "Cuts",
                "hemodynamics": "Needle or loop",
                "summary": "Incise, excise and plane (ECP p398)."
            },
            {
                "name": "Electrocoagulation",
                "badge": "Seals",
                "hemodynamics": "Ball electrode",
                "summary": "Pressure first, then a light touch (CCP p955)."
            },
            {
                "name": "Electrofulguration",
                "badge": "High voltage",
                "hemodynamics": "Limited",
                "summary": "Little use in dentistry (ECP p398)."
            },
            {
                "name": "Electrodesiccation",
                "badge": "Dehydrating",
                "hemodynamics": "Dangerous",
                "summary": "Dermatologic and cancer surgery only (ECP p398)."
            },
            {
                "name": "Laser",
                "badge": "10,600 and 1064 nm",
                "hemodynamics": "Infrared",
                "summary": "Delayed healing; protect the eyes (CCP p955)."
            },
            {
                "name": "Chemosurgery",
                "badge": "5% paraformaldehyde",
                "hemodynamics": "Historical",
                "summary": "Depth cannot be controlled (CCP p955; ECP p399)."
            }
        ]
    },
    "surg_ch63_drug_enlargement_treatment": {
        "title": "Drug Enlargement: Decisions and Alternatives",
        "types": [
            {
                "name": "Phenytoin",
                "badge": "Anticonvulsant",
                "hemodynamics": "Substitute",
                "summary": "Carbamazepine or valproic acid (CCP p960)."
            },
            {
                "name": "Nifedipine",
                "badge": "Up to 44%",
                "hemodynamics": "Substitute",
                "summary": "Diltiazem 20%, verapamil 4%, or another class (CCP p960)."
            },
            {
                "name": "Cyclosporine",
                "badge": "Immunosuppressant",
                "hemodynamics": "Substitute",
                "summary": "Tacrolimus; azithromycin may reduce severity (CCP p960)."
            },
            {
                "name": "Gingivectomy",
                "badge": "Up to six teeth",
                "hemodynamics": "No attachment loss",
                "summary": "At least 3 mm of keratinized tissue remains (CCP p960)."
            },
            {
                "name": "Flap",
                "badge": "More than six teeth",
                "hemodynamics": "Osseous defects",
                "summary": "Primary closure and earlier home care (CCP p960, p962)."
            },
            {
                "name": "Maintenance",
                "badge": "3 to 6 months",
                "hemodynamics": "Recurrence risk",
                "summary": "Hygiene, chlorhexidine, recalls, night bite guard (CCP p961-p962)."
            }
        ]
    },
    "surg_ch63_other_enlargements_recurrence": {
        "title": "Treatment by Type of Enlargement",
        "types": [
            {
                "name": "Chronic inflammatory",
                "badge": "Soft or fibrotic",
                "hemodynamics": "Local cause",
                "summary": "Scale if soft; gingivectomy or flap if fibrotic (CCP p958)."
            },
            {
                "name": "Tumorlike inflammatory",
                "badge": "Mass",
                "hemodynamics": "Local cause",
                "summary": "Excise at the base with a #12 blade (CCP p958)."
            },
            {
                "name": "Leukemic",
                "badge": "Acute or subacute",
                "hemodynamics": "Bleeding risk",
                "summary": "Hematologist, staged scaling, antibiotic cover (CCP p963-p964)."
            },
            {
                "name": "Pregnancy",
                "badge": "Hormonal",
                "hemodynamics": "Shrinks later",
                "summary": "Remove irritants early; excise for function or esthetics (CCP p964)."
            },
            {
                "name": "Puberty",
                "badge": "Hormonal",
                "hemodynamics": "Recurs",
                "summary": "Scaling, curettage, plaque control (CCP p964)."
            },
            {
                "name": "Hereditary or idiopathic",
                "badge": "Noninflammatory",
                "hemodynamics": "Recurs",
                "summary": "Prevent secondary inflammation (CCP p965)."
            }
        ]
    },
    "surg_ch64_flap_classification": {
        "title": "Classification of Periodontal Flaps",
        "types": [
            {
                "name": "Full thickness",
                "badge": "Bone exposure",
                "hemodynamics": "Mucoperiosteal",
                "summary": "Periosteum lifted; for resective osseous surgery (CCP p966)."
            },
            {
                "name": "Partial thickness",
                "badge": "Bone exposure",
                "hemodynamics": "Mucosal",
                "summary": "Periosteum left on bone; dehiscence, fenestration (CCP p966; ECP p403)."
            },
            {
                "name": "Nondisplaced",
                "badge": "Placement",
                "hemodynamics": "Original position",
                "summary": "Returned and sutured where it was (CCP p966; ECP p403)."
            },
            {
                "name": "Displaced",
                "badge": "Placement",
                "hemodynamics": "Apical, coronal, lateral",
                "summary": "Not possible with palatal flaps (CCP p966; ECP p403)."
            },
            {
                "name": "Conventional",
                "badge": "Papilla",
                "hemodynamics": "Split",
                "summary": "Narrow spaces or displaced flaps (CCP p967; ECP p403)."
            },
            {
                "name": "Papilla preservation",
                "badge": "Papilla",
                "hemodynamics": "Intact",
                "summary": "Esthetics and regeneration (ECP p403)."
            }
        ]
    },
    "surg_ch64_flap_incisions": {
        "title": "Incisions in Flap Surgery",
        "types": [
            {
                "name": "Internal bevel",
                "badge": "First",
                "hemodynamics": "Reverse bevel",
                "summary": "Removes the lining and thins the margin (CCP p968; ECP p404)."
            },
            {
                "name": "Crevicular",
                "badge": "Second",
                "hemodynamics": "Pocket base to crest",
                "summary": "Completes the V-shaped wedge (CCP p969; ECP p404)."
            },
            {
                "name": "Interdental",
                "badge": "Third",
                "hemodynamics": "Orban knife",
                "summary": "Frees the collar around the tooth (CCP p969; ECP p404)."
            },
            {
                "name": "Vertical",
                "badge": "Releasing",
                "hemodynamics": "Line angle",
                "summary": "Past the mucogingival line (CCP p970; ECP p404)."
            },
            {
                "name": "Thinning",
                "badge": "Other",
                "hemodynamics": "Palate, distal wedge",
                "summary": "From the coronal gingiva to the flap base (ECP p404)."
            },
            {
                "name": "Periosteal releasing",
                "badge": "Other",
                "hemodynamics": "Flap base",
                "summary": "Severs the periosteum for displacement (ECP p404)."
            }
        ]
    },
    "surg_ch64_suturing": {
        "title": "Suturing Techniques",
        "types": [
            {
                "name": "Direct loop",
                "badge": "Interrupted",
                "hemodynamics": "Undersurface",
                "summary": "Best closure; used with bone grafts (CCP p972)."
            },
            {
                "name": "Figure-eight",
                "badge": "Interrupted",
                "hemodynamics": "Outer surface",
                "summary": "Flaps not in close apposition (CCP p972)."
            },
            {
                "name": "Horizontal mattress",
                "badge": "Wide spaces",
                "hemodynamics": "7-8 mm, 4-5 mm",
                "summary": "Holds the papilla against bone (CCP p973; ECP p381)."
            },
            {
                "name": "Vertical mattress",
                "badge": "Interrupted",
                "hemodynamics": "7 mm, 2-3 mm",
                "summary": "In apical to the papilla tip, out near the tip (ECP p381)."
            },
            {
                "name": "Continuous sling",
                "badge": "Many teeth",
                "hemodynamics": "Teeth as anchors",
                "summary": "Flaps independent of each other (CCP p973)."
            },
            {
                "name": "Periosteal",
                "badge": "Split flaps",
                "hemodynamics": "Holding, closing",
                "summary": "Fixes apically displaced flaps (CCP p973)."
            }
        ]
    },
    "surg_ch64_flap_healing": {
        "title": "Healing by Time",
        "types": [
            {
                "name": "0 to 24 hours",
                "badge": "Clot",
                "hemodynamics": "Fibrin",
                "summary": "Connects flap to tooth or bone (CCP p975)."
            },
            {
                "name": "1 to 3 days",
                "badge": "Migration",
                "hemodynamics": "Bone necrosis",
                "summary": "Epithelium crosses the flap border (CCP p975-p976)."
            },
            {
                "name": "4 to 6 days",
                "badge": "Resorption",
                "hemodynamics": "Peak",
                "summary": "Osteoclasts; about 1 mm lost in all (CCP p976)."
            },
            {
                "name": "1 week",
                "badge": "Attachment",
                "hemodynamics": "Hemidesmosomes",
                "summary": "Granulation tissue replaces clot (CCP p975)."
            },
            {
                "name": "2 weeks",
                "badge": "Collagen",
                "hemodynamics": "Weak union",
                "summary": "Fibers parallel to the tooth (CCP p975)."
            },
            {
                "name": "1 month",
                "badge": "Crevice complete",
                "hemodynamics": "Functional fibers",
                "summary": "Bone repair peaks at 3 to 4 weeks (CCP p976)."
            }
        ]
    },
    "surg_ch65_modified_widman_flap": {
        "title": "Three Flap Techniques Compared",
        "types": [
            {
                "name": "Modified Widman",
                "badge": "Lining removed",
                "hemodynamics": "0.5-1 mm",
                "summary": "Access without planned pocket reduction (CCP p977-p978)."
            },
            {
                "name": "Undisplaced",
                "badge": "Wall removed",
                "hemodynamics": "At the pocket base",
                "summary": "Internal bevel gingivectomy (CCP p980; ECP p405)."
            },
            {
                "name": "Apically displaced",
                "badge": "Wall moved",
                "hemodynamics": "0.5-1 mm",
                "summary": "Pocket gone, attached gingiva wider (CCP p977)."
            },
            {
                "name": "Morris",
                "badge": "1965",
                "hemodynamics": "History",
                "summary": "Unrepositioned mucoperiosteal flap (CCP p978)."
            },
            {
                "name": "Ramfjord and Nissle",
                "badge": "1974",
                "hemodynamics": "History",
                "summary": "Modified Widman flap; 7-year comparison (CCP p978, p980)."
            },
            {
                "name": "Landmarks",
                "badge": "Decision",
                "hemodynamics": "Two",
                "summary": "Pocket depth and mucogingival junction (CCP p977)."
            }
        ]
    },
    "surg_ch65_undisplaced_palatal_flap": {
        "title": "Undisplaced and Palatal Flap Steps",
        "types": [
            {
                "name": "Mark",
                "badge": "Step 1",
                "hemodynamics": "Bleeding point",
                "summary": "Shows the pocket bottom on the outer gingiva (CCP p980)."
            },
            {
                "name": "Bevel",
                "badge": "Step 2",
                "hemodynamics": "Scalloped",
                "summary": "Thicker tissue, more apical end point; thin now (CCP p980)."
            },
            {
                "name": "Release the wedge",
                "badge": "Steps 3-6",
                "hemodynamics": "Crevicular, interdental",
                "summary": "Curette removes the triangular wedge (CCP p982)."
            },
            {
                "name": "Seat",
                "badge": "Step 8",
                "hemodynamics": "Root-bone junction",
                "summary": "Rescallop and trim if it does not fit (CCP p982)."
            },
            {
                "name": "Suture",
                "badge": "Step 9",
                "hemodynamics": "Continuous sling",
                "summary": "ECP also allows interrupted (CCP p982; ECP p412)."
            },
            {
                "name": "Palate",
                "badge": "Special",
                "hemodynamics": "Inelastic",
                "summary": "No displacement, no split flap (CCP p982; ECP p412)."
            }
        ]
    },
    "surg_ch65_apically_displaced_flap": {
        "title": "Apically Displaced Flap: Five Steps",
        "types": [
            {
                "name": "Step 1",
                "badge": "Internal bevel",
                "hemodynamics": "About 1 mm",
                "summary": "Unrelated to pocket depth (CCP p983)."
            },
            {
                "name": "Step 2",
                "badge": "Crevicular, interdental",
                "hemodynamics": "Wedge out",
                "summary": "The freed wedge of tissue is removed (CCP p983; ECP p413)."
            },
            {
                "name": "Step 3",
                "badge": "Vertical",
                "hemodynamics": "Past the junction",
                "summary": "Full or split elevation (CCP p983; ECP p413)."
            },
            {
                "name": "Step 4",
                "badge": "Debride, displace",
                "hemodynamics": "Tooth-bone junction",
                "summary": "Osseous surgery if needed (CCP p983; ECP p413)."
            },
            {
                "name": "Step 5",
                "badge": "Suture",
                "hemodynamics": "Sling or periosteal",
                "summary": "Dry foil under the dressing (CCP p983)."
            },
            {
                "name": "Aftercare",
                "badge": "1 week",
                "hemodynamics": "Repack",
                "summary": "Then chlorhexidine 2 or 3 weeks (CCP p983)."
            }
        ]
    },
    "surg_ch65_reconstructive_flaps": {
        "title": "Reconstructive Flap Design",
        "types": [
            {
                "name": "Papilla preservation",
                "badge": "Design of choice",
                "hemodynamics": "Adequate space",
                "summary": "Entire papilla covers the lesion (CCP p985)."
            },
            {
                "name": "Conventional",
                "badge": "Alternative",
                "hemodynamics": "Narrow space",
                "summary": "Crevicular incisions only (CCP p985)."
            },
            {
                "name": "Semilunar incision",
                "badge": "5 mm",
                "hemodynamics": "Palatal or lingual",
                "summary": "Dips apically from the line angles (CCP p985; ECP p405)."
            },
            {
                "name": "Orban knife",
                "badge": "Half to two-thirds",
                "hemodynamics": "Papilla base",
                "summary": "Frees the papilla for lifting (CCP p985)."
            },
            {
                "name": "Thickness",
                "badge": "Keep thick",
                "hemodynamics": "No thinning",
                "summary": "Prevents exposure of graft or membrane (CCP p985)."
            },
            {
                "name": "Outcome",
                "badge": "Least recession",
                "hemodynamics": "Least resorption",
                "summary": "Compared with other flaps (CCP p988)."
            }
        ]
    },
    "surg_ch65_distal_molar_surgery": {
        "title": "Distal Molar Surgery Decisions",
        "types": [
            {
                "name": "Gingivectomy",
                "badge": "Direct",
                "hemodynamics": "No osseous lesion",
                "summary": "Needs adequate attached gingiva (CCP p985)."
            },
            {
                "name": "Flap",
                "badge": "Primary closure",
                "hemodynamics": "Bone access",
                "summary": "Less traumatic afterward (CCP p985)."
            },
            {
                "name": "Parallel incisions",
                "badge": "Two",
                "hemodynamics": "Depth sets width",
                "summary": "Deeper pocket, wider apart (CCP p986; ECP p414)."
            },
            {
                "name": "Transversal incision",
                "badge": "Distal end",
                "hemodynamics": "Rectangle",
                "summary": "Frees a long rectangular piece (CCP p986; ECP p414)."
            },
            {
                "name": "Maxilla",
                "badge": "Midline",
                "hemodynamics": "Tuberosity",
                "summary": "More fibrous attached gingiva (CCP p985, p988)."
            },
            {
                "name": "Mandible",
                "badge": "Follow attached gingiva",
                "hemodynamics": "Retromolar pad",
                "summary": "Distolingual or distofacial (CCP p988-p989)."
            }
        ]
    },
    "surg_ch66_osseous_surgery_principles": {
        "title": "Terms in Osseous Surgery",
        "types": [
            {
                "name": "Osteoplasty",
                "badge": "Shape",
                "hemodynamics": "No support lost",
                "summary": "Reshaping without removing tooth-supporting bone (CCP p992; ECP p418)."
            },
            {
                "name": "Ostectomy",
                "badge": "Support",
                "hemodynamics": "Attachment lost",
                "summary": "Removal of tooth-supporting bone (CCP p992; ECP p419)."
            },
            {
                "name": "Positive architecture",
                "badge": "Goal",
                "hemodynamics": "Interdental higher",
                "summary": "Radicular bone is apical to interdental bone (CCP p992; ECP p419)."
            },
            {
                "name": "Negative architecture",
                "badge": "Reversed",
                "hemodynamics": "Interdental lower",
                "summary": "Leaves widow's peaks; pockets can recur (CCP p992-p993)."
            },
            {
                "name": "Definitive reshaping",
                "badge": "Complete",
                "hemodynamics": "No gain left",
                "summary": "Further reshaping would not improve the result (CCP p993; ECP p419)."
            },
            {
                "name": "Compromise reshaping",
                "badge": "Limited",
                "hemodynamics": "Bone spared",
                "summary": "Improvement would need harmful bone removal (CCP p993; ECP p419)."
            }
        ]
    },
    "surg_ch66_case_selection_examination": {
        "title": "Defect and Treatment Choice",
        "types": [
            {
                "name": "One-wall angular",
                "badge": "Resect",
                "hemodynamics": "Hemiseptal",
                "summary": "Usually recontoured surgically (CCP p990)."
            },
            {
                "name": "Shallow crater",
                "badge": "Resect",
                "hemodynamics": "1-3 mm",
                "summary": "Most common bony defect in periodontitis (CCP p993-p994)."
            },
            {
                "name": "Two-wall angular",
                "badge": "Either",
                "hemodynamics": "By depth and width",
                "summary": "Depends on configuration (CCP p990)."
            },
            {
                "name": "Three-wall, deep and narrow",
                "badge": "Regenerate",
                "hemodynamics": "New attachment",
                "summary": "Treated by reconstruction (CCP p990)."
            },
            {
                "name": "Advanced attachment loss",
                "badge": "Do not resect",
                "hemodynamics": "Tooth survival at risk",
                "summary": "Too much bone would be removed (CCP p993)."
            },
            {
                "name": "Poor oral hygiene",
                "badge": "Do not operate",
                "hemodynamics": "Control first",
                "summary": "Not a good candidate (CCP p994; ECP p420)."
            }
        ]
    },
    "surg_ch66_resection_technique": {
        "title": "Steps and Special Situations",
        "types": [
            {
                "name": "Vertical grooving",
                "badge": "Step 1",
                "hemodynamics": "Osteoplasty",
                "summary": "Thins the alveolar housing (CCP p997; ECP p421)."
            },
            {
                "name": "Radicular blending",
                "badge": "Step 2",
                "hemodynamics": "Osteoplasty",
                "summary": "Smooth surface for flap adaptation (CCP p997; ECP p421)."
            },
            {
                "name": "Flattening interproximal bone",
                "badge": "Step 3",
                "hemodynamics": "Ostectomy",
                "summary": "For one-walled and hemiseptal defects (CCP p997; ECP p421)."
            },
            {
                "name": "Gradualizing marginal bone",
                "badge": "Step 4",
                "hemodynamics": "Ostectomy",
                "summary": "Removes widow's peaks (CCP p1000; ECP p421)."
            },
            {
                "name": "Ramping",
                "badge": "Special",
                "hemodynamics": "Palatal or lingual",
                "summary": "Protects the furcation (CCP p1002)."
            },
            {
                "name": "Orthodontic extrusion",
                "badge": "Special",
                "hemodynamics": "One severe tooth",
                "summary": "Spares bone on neighboring teeth (CCP p1002-p1003)."
            }
        ]
    },
    "surg_ch67_new_attachment_evaluation": {
        "title": "Healing Terms and Evaluation",
        "types": [
            {
                "name": "New attachment",
                "badge": "Diseased root",
                "hemodynamics": "New fibers, new cementum",
                "summary": "On a surface previously denuded by disease (ECP p587)."
            },
            {
                "name": "Reattachment",
                "badge": "Healthy root",
                "hemodynamics": "Not exposed to a pocket",
                "summary": "After surgical detachment or cemental tears (ECP p592)."
            },
            {
                "name": "Regeneration",
                "badge": "Full",
                "hemodynamics": "New tissue and parts",
                "summary": "Growth and differentiation of new cells (ECP p592)."
            },
            {
                "name": "Repair",
                "badge": "Scar",
                "hemodynamics": "Partial",
                "summary": "Architecture or function not fully restored (ECP p592)."
            },
            {
                "name": "Surgical reentry",
                "badge": "Bone only",
                "hemodynamics": "Second operation",
                "summary": "Does not show the type of attachment (CCP p1010; ECP p422)."
            },
            {
                "name": "Histology",
                "badge": "Proof",
                "hemodynamics": "Tooth removed",
                "summary": "The only method that shows attachment type (CCP p1010; ECP p422)."
            }
        ]
    },
    "surg_ch67_nongraft_gtr": {
        "title": "Barrier Membranes and Nongraft Methods",
        "types": [
            {
                "name": "First generation",
                "badge": "Nonresorbable",
                "hemodynamics": "ePTFE, Millipore",
                "summary": "Needs removal at about 5 weeks (ECP p423-p425; CCP p1013)."
            },
            {
                "name": "Second generation",
                "badge": "Resorbable",
                "hemodynamics": "Collagen, polylactide",
                "summary": "No second surgery (ECP p423-p424)."
            },
            {
                "name": "Third generation",
                "badge": "Bioactive",
                "hemodynamics": "Growth factors added",
                "summary": "Resorbable membranes that carry growth factors (ECP p424)."
            },
            {
                "name": "ENAP",
                "badge": "Epithelium removed",
                "hemodynamics": "No flap",
                "summary": "Internal bevel excision (CCP p1012; ECP p423)."
            },
            {
                "name": "Coronally displaced flap",
                "badge": "Epithelium delayed",
                "hemodynamics": "Lower molar furcations",
                "summary": "Increases the distance to the healing area (CCP p1012)."
            },
            {
                "name": "Titanium-reinforced ePTFE",
                "badge": "Space kept",
                "hemodynamics": "Does not collapse",
                "summary": "Protects the clot (CCP p1013)."
            }
        ]
    },
    "surg_ch67_root_biomodification": {
        "title": "Agents That Prepare the Root or Direct Healing",
        "types": [
            {
                "name": "Citric acid",
                "badge": "Conditioner",
                "hemodynamics": "pH 1.0",
                "summary": "2-5 min in CCP, 2-3 min in ECP (CCP p1014; ECP p425)."
            },
            {
                "name": "EDTA",
                "badge": "Conditioner",
                "hemodynamics": "24%, pH 6.7, 15 s",
                "summary": "Preferred before Emdogain (CCP p1015)."
            },
            {
                "name": "Tetracycline",
                "badge": "Conditioner",
                "hemodynamics": "Binds fibronectin",
                "summary": "Favors fibroblasts in vitro (CCP p1014)."
            },
            {
                "name": "Fibronectin",
                "badge": "Glycoprotein",
                "hemodynamics": "Cell attachment",
                "summary": "Needed by fibroblasts to attach (CCP p1014)."
            },
            {
                "name": "Growth factors",
                "badge": "Polypeptides",
                "hemodynamics": "PDGF, IGF, FGF, TGF, BMP",
                "summary": "Regulate wound healing (CCP p1014; ECP p426)."
            },
            {
                "name": "Emdogain",
                "badge": "Enamel matrix",
                "hemodynamics": "90% amelogenin",
                "summary": "Induces acellular cementum (CCP p1014-p1015; ECP p426)."
            }
        ]
    },
    "surg_ch67_bone_grafts_autografts": {
        "title": "Autograft Techniques",
        "types": [
            {
                "name": "Osseous coagulum",
                "badge": "Bone dust and blood",
                "hemodynamics": "Bur #6 or #8",
                "summary": "Robinson; easy but low predictability (CCP p1016-p1017; ECP p428)."
            },
            {
                "name": "Bone blend",
                "badge": "Capsule and pestle",
                "hemodynamics": "60 seconds",
                "summary": "Bone from a predetermined site (CCP p1017; ECP p428)."
            },
            {
                "name": "Cancellous marrow",
                "badge": "Tuberosity, ridge, socket",
                "hemodynamics": "Socket 8-12 weeks",
                "summary": "Use the apical part of the socket (CCP p1017; ECP p429)."
            },
            {
                "name": "Bone swaging",
                "badge": "Pushed bone",
                "hemodynamics": "Edentulous area",
                "summary": "Base must not fracture (CCP p1017; ECP p429)."
            },
            {
                "name": "Iliac autograft",
                "badge": "Extraoral",
                "hemodynamics": "Abandoned",
                "summary": "Root resorption and morbidity (CCP p1017-p1018; ECP p429)."
            }
        ]
    },
    "surg_ch67_allografts_alloplasts_combined": {
        "title": "Allografts, Xenografts and Alloplasts",
        "types": [
            {
                "name": "FDBA",
                "badge": "Allograft",
                "hemodynamics": "Osteoconductive",
                "summary": "Fill above 50% in 67% of defects (CCP p1019)."
            },
            {
                "name": "DFDBA",
                "badge": "Allograft",
                "hemodynamics": "Osteoinductive",
                "summary": "BMPs exposed by demineralization (CCP p1019; ECP p429)."
            },
            {
                "name": "Bio-Oss",
                "badge": "Xenograft",
                "hemodynamics": "Osteoconductive",
                "summary": "Porous anorganic bovine bone (CCP p1020)."
            },
            {
                "name": "Hydroxyapatite",
                "badge": "Alloplast",
                "hemodynamics": "Ca:P 1.67",
                "summary": "Generally nonresorbable (CCP p1022; ECP p430)."
            },
            {
                "name": "Tricalcium phosphate",
                "badge": "Alloplast",
                "hemodynamics": "Ca:P 1.5",
                "summary": "Partially resorbable (CCP p1022; ECP p430)."
            },
            {
                "name": "Bioactive glass",
                "badge": "Alloplast",
                "hemodynamics": "90-170 or 300-355 micrometers",
                "summary": "PerioGlas and BioGran (CCP p1022; ECP p430)."
            }
        ]
    },
    "surg_ch68_furcation_anatomy_etiology": {
        "title": "Cervical Enamel Projections and Anatomic Factors",
        "types": [
            {
                "name": "Enamel projection grade I",
                "badge": "Toward the furcation",
                "hemodynamics": "From the CEJ",
                "summary": "Extends toward the entrance (CCP p1034; ECP p466)."
            },
            {
                "name": "Enamel projection grade II",
                "badge": "Reaches the entrance",
                "hemodynamics": "No horizontal part",
                "summary": "Does not enter the furcation (CCP p1034; ECP p466)."
            },
            {
                "name": "Enamel projection grade III",
                "badge": "Enters",
                "hemodynamics": "Horizontal",
                "summary": "Extends into the furcation (CCP p1034; ECP p467)."
            },
            {
                "name": "Short root trunk",
                "badge": "Early involvement",
                "hemodynamics": "Easier access",
                "summary": "Little attachment loss opens the furcation (CCP p1034; ECP p466)."
            },
            {
                "name": "Long root trunk",
                "badge": "Late involvement",
                "hemodynamics": "Harder access",
                "summary": "May not suit treatment once involved (CCP p1034; ECP p466)."
            },
            {
                "name": "Accessory canals",
                "badge": "Pulp link",
                "hemodynamics": "Endo-perio",
                "summary": "Can cause endoperio communication (ECP p467)."
            }
        ]
    },
    "surg_ch68_furcation_classification_diagnosis": {
        "title": "Classifications of Furcation Involvement",
        "types": [
            {
                "name": "Glickman I",
                "badge": "Incipient",
                "hemodynamics": "Suprabony",
                "summary": "No horizontal component, no radiographic change (CCP p1032; ECP p467)."
            },
            {
                "name": "Glickman II",
                "badge": "Cul-de-sac",
                "hemodynamics": "Partial",
                "summary": "Some bone remains attached (CCP p1032; ECP p467)."
            },
            {
                "name": "Glickman III",
                "badge": "Through",
                "hemodynamics": "Covered",
                "summary": "Opening hidden by soft tissue (CCP p1033; ECP p467)."
            },
            {
                "name": "Glickman IV",
                "badge": "Through",
                "hemodynamics": "Visible",
                "summary": "Gingiva has receded; a tunnel (CCP p1033; ECP p467)."
            },
            {
                "name": "Hamp et al.",
                "badge": "Horizontal",
                "hemodynamics": "3 mm",
                "summary": "Degree I under 3 mm, II over 3 mm, III through (ECP p468)."
            },
            {
                "name": "Tarnow and Fletcher",
                "badge": "Vertical",
                "hemodynamics": "0-3, 4-7, 7+ mm",
                "summary": "Subgroups A, B and C (ECP p467)."
            }
        ]
    },
    "surg_ch68_furcation_treatment": {
        "title": "Treatment by Grade",
        "types": [
            {
                "name": "Grade I",
                "badge": "Conservative",
                "hemodynamics": "Scaling, odontoplasty",
                "summary": "Inflammation control is usually enough (CCP p1035; ECP p469)."
            },
            {
                "name": "Early grade II",
                "badge": "Reshape",
                "hemodynamics": "Flap",
                "summary": "Osteoplasty and odontoplasty (CCP p1035; ECP p469)."
            },
            {
                "name": "Deep grade II",
                "badge": "Regenerate",
                "hemodynamics": "Grafts, GTR",
                "summary": "Best grade for regeneration (ECP p470)."
            },
            {
                "name": "Grades III and IV",
                "badge": "Eliminate",
                "hemodynamics": "Resect or separate",
                "summary": "Nonsurgical care usually ineffective (CCP p1035; ECP p470)."
            },
            {
                "name": "Tunnel preparation",
                "badge": "Abandoned",
                "hemodynamics": "Root caries",
                "summary": "Opened the furcation for access (ECP p470)."
            },
            {
                "name": "Extraction",
                "badge": "Last option",
                "hemodynamics": "Implant",
                "summary": "Advanced loss with poor plaque control (CCP p1039-p1041)."
            }
        ]
    },
    "surg_ch68_root_resection_hemisection": {
        "title": "Resection Procedures and Phases",
        "types": [
            {
                "name": "Root resection",
                "badge": "Root out",
                "hemodynamics": "Crown stays",
                "summary": "Usually the distobuccal root of the upper first molar (CCP p1037; ECP p470)."
            },
            {
                "name": "Hemisection",
                "badge": "Half out (ECP)",
                "hemodynamics": "Lower molar",
                "summary": "CCP uses the word for any split into two (CCP p1036; ECP p470)."
            },
            {
                "name": "Bicuspidization",
                "badge": "Both roots stay",
                "hemodynamics": "Lower molar",
                "summary": "Root separation (CCP p1036; ECP p470)."
            },
            {
                "name": "Endodontic phase",
                "badge": "First",
                "hemodynamics": "Before surgery",
                "summary": "Precise flap closure and recontouring (ECP p470)."
            },
            {
                "name": "Restorative phase",
                "badge": "Second",
                "hemodynamics": "Provisional",
                "summary": "Provisional restoration (ECP p470)."
            },
            {
                "name": "Surgical phase",
                "badge": "Third",
                "hemodynamics": "Flap, cut, elevate",
                "summary": "Then odontoplasty and sutures (CCP p1037-p1039; ECP p470)."
            }
        ]
    },
    "surg_ch69_mucogingival_principles": {
        "title": "Criteria for Selecting a Technique",
        "types": [
            {
                "name": "Clean site",
                "badge": "First",
                "hemodynamics": "Firm tissue",
                "summary": "No plaque, calculus or inflammation (CCP p1065)."
            },
            {
                "name": "Blood supply",
                "badge": "Most significant",
                "hemodynamics": "Pedicle over free graft",
                "summary": "The denuded root has none (CCP p1066)."
            },
            {
                "name": "Anatomy",
                "badge": "Vestibule, donor",
                "hemodynamics": "Thickness and width",
                "summary": "Only a free graft creates a vestibule (CCP p1066)."
            },
            {
                "name": "Stability",
                "badge": "Sutures",
                "hemodynamics": "Few but firm",
                "summary": "Lets vessels join graft and bed (CCP p1066)."
            },
            {
                "name": "Minimal trauma",
                "badge": "Instruments",
                "hemodynamics": "Sharp, fine",
                "summary": "Tears and too many sutures cause necrosis (CCP p1066)."
            }
        ]
    },
    "surg_ch69_attached_gingiva_augmentation": {
        "title": "Techniques to Widen Attached Gingiva",
        "types": [
            {
                "name": "Free gingival autograft",
                "badge": "Bjorn, 1963",
                "hemodynamics": "1.0-1.5 mm",
                "summary": "Predictable for width (CCP p1048-p1049; ECP p434)."
            },
            {
                "name": "Accordion",
                "badge": "Rateitschak",
                "hemodynamics": "Alternate cuts",
                "summary": "Expands the graft (CCP p1050; ECP p438)."
            },
            {
                "name": "Strip",
                "badge": "Han",
                "hemodynamics": "2 or 3 strips",
                "summary": "Donor site heals in 1 week (CCP p1050; ECP p438)."
            },
            {
                "name": "Free connective tissue graft",
                "badge": "Edel",
                "hemodynamics": "Primary closure",
                "summary": "Better color match (CCP p1052-p1053; ECP p438)."
            },
            {
                "name": "Apically displaced flap",
                "badge": "Pocket and width",
                "hemodynamics": "2 mm short of crest",
                "summary": "Needs vestibular depth (CCP p1053-p1054; ECP p440)."
            },
            {
                "name": "Fenestration",
                "badge": "Periosteal separation",
                "hemodynamics": "Scar on bone",
                "summary": "Small isolated areas (CCP p1054; ECP p441)."
            },
            {
                "name": "Vestibular extension",
                "badge": "Edlan and Mejchar",
                "hemodynamics": "Historical",
                "summary": "Nonkeratinized tissue (CCP p1054; ECP p441)."
            }
        ]
    },
    "surg_ch69_recession_pedicle_flaps": {
        "title": "Recession Classes and Pedicle Flaps",
        "types": [
            {
                "name": "Miller I",
                "badge": "Good to excellent",
                "hemodynamics": "Short of junction",
                "summary": "No interdental loss (CCP p1054; ECP p442)."
            },
            {
                "name": "Miller II",
                "badge": "Good to excellent",
                "hemodynamics": "To or beyond",
                "summary": "No interdental loss (CCP p1055; ECP p442)."
            },
            {
                "name": "Miller III",
                "badge": "Partial coverage",
                "hemodynamics": "Interdental loss",
                "summary": "Or malpositioned tooth (CCP p1055; ECP p442)."
            },
            {
                "name": "Miller IV",
                "badge": "Very poor",
                "hemodynamics": "Severe loss",
                "summary": "Or severe malposition (CCP p1055; ECP p442)."
            },
            {
                "name": "Lateral flap",
                "badge": "Grupe and Warren",
                "hemodynamics": "1956",
                "summary": "Isolated denuded root (CCP p1056; ECP p442-p445)."
            },
            {
                "name": "Coronal flap",
                "badge": "Multiple teeth",
                "hemodynamics": "Vertical incisions",
                "summary": "Graft first if gingiva is narrow (CCP p1058-p1059; ECP p449)."
            },
            {
                "name": "Semilunar flap",
                "badge": "Tarnow",
                "hemodynamics": "2-3 mm",
                "summary": "No sutures; maxilla (CCP p1059; ECP p450)."
            }
        ]
    },
    "surg_ch69_connective_tissue_gtr_coverage": {
        "title": "Free Grafts, Tunnels and Membranes",
        "types": [
            {
                "name": "Free gingival graft",
                "badge": "Miller",
                "hemodynamics": "Butt joint",
                "summary": "Color may not match (CCP p1056; ECP p450)."
            },
            {
                "name": "Subepithelial graft",
                "badge": "Langer and Langer",
                "hemodynamics": "1985",
                "summary": "Half to two-thirds covered by the flap (CCP p1059-p1060)."
            },
            {
                "name": "Subpedicle graft",
                "badge": "Nelson",
                "hemodynamics": "1987",
                "summary": "Pedicle over the graft (CCP p1060)."
            },
            {
                "name": "Pouch and tunnel",
                "badge": "Anterior maxilla",
                "hemodynamics": "10-12 mm deep",
                "summary": "Thick, stable margin (CCP p1062)."
            },
            {
                "name": "VISTA",
                "badge": "Multiple teeth",
                "hemodynamics": "Vestibular incision",
                "summary": "Subperiosteal tunnel (ECP p452)."
            },
            {
                "name": "GTR",
                "badge": "Pini-Prato",
                "hemodynamics": "4 weeks",
                "summary": "Better beyond 4.98 mm of recession (CCP p1061)."
            }
        ]
    },
    "surg_ch69_frenum_vestibule_esthetic": {
        "title": "Frenum and Esthetic Procedures",
        "types": [
            {
                "name": "Frenectomy",
                "badge": "Complete",
                "hemodynamics": "With bone attachment",
                "summary": "Abnormal maxillary diastema (CCP p1063; ECP p456)."
            },
            {
                "name": "Frenotomy",
                "badge": "Incision",
                "hemodynamics": "Relocation (ECP)",
                "summary": "Enough for periodontal purposes (CCP p1063; ECP p456)."
            },
            {
                "name": "Clark's vestibuloplasty",
                "badge": "Canine to canine",
                "hemodynamics": "Supraperiosteal",
                "summary": "Mucosa sutured at the depth (ECP p459-p460)."
            },
            {
                "name": "Crown lengthening",
                "badge": "Biologic width",
                "hemodynamics": "Three techniques",
                "summary": "Improves retention and esthetics (ECP p459)."
            },
            {
                "name": "Depigmentation",
                "badge": "Esthetic",
                "hemodynamics": "Laser, cryotherapy",
                "summary": "Removes hyperpigmentation (ECP p458)."
            },
            {
                "name": "Roll technique",
                "badge": "Abrams",
                "hemodynamics": "Palatal split flap",
                "summary": "Moderate ridge loss (ECP p460)."
            }
        ]
    },
    "surg_ch70_microsurgery": {
        "title": "Magnification Systems",
        "types": [
            {
                "name": "Simple loupes",
                "badge": "Up to 1.5x",
                "hemodynamics": "Single meniscus lenses",
                "summary": "Aberration distorts shape and color (CCP p1071)."
            },
            {
                "name": "Compound loupes",
                "badge": "Up to 3x",
                "hemodynamics": "Lenses with air spaces",
                "summary": "Can be achromatic (CCP p1071)."
            },
            {
                "name": "Prism telescopic loupes",
                "badge": "About 4x",
                "hemodynamics": "Folded light path",
                "summary": "Most advanced loupe (CCP p1071; ECP p533)."
            },
            {
                "name": "Surgical microscope",
                "badge": "Over 10x possible",
                "hemodynamics": "Galilean, parallel",
                "summary": "Variable magnification and coaxial light (CCP p1070, p1072)."
            }
        ]
    },
    "surg_ch70_lasers": {
        "title": "Lasers Used in Dentistry",
        "types": [
            {
                "name": "CO2",
                "badge": "10,600 nm",
                "hemodynamics": "Gas",
                "summary": "Soft tissue surgery (CCP p1075-p1076)."
            },
            {
                "name": "Nd:YAG",
                "badge": "1064 nm",
                "hemodynamics": "Solid state",
                "summary": "Soft tissue, sulcular debridement (CCP p1075-p1076)."
            },
            {
                "name": "Diode",
                "badge": "655-980 nm",
                "hemodynamics": "Semiconductor",
                "summary": "Soft tissue; InGaAsP detects caries and calculus (CCP p1075-p1076)."
            },
            {
                "name": "Er:YAG",
                "badge": "2940 nm",
                "hemodynamics": "Solid state",
                "summary": "Soft and hard tissue (CCP p1075-p1076)."
            },
            {
                "name": "Er,Cr:YSGG",
                "badge": "2780 nm",
                "hemodynamics": "Solid state",
                "summary": "High absorption in water (CCP p1075-p1076)."
            },
            {
                "name": "Argon",
                "badge": "438-515 nm",
                "hemodynamics": "Gas",
                "summary": "Composite curing, whitening, soft tissue (CCP p1075-p1076)."
            }
        ]
    },
    "surg_ch70_tissue_engineering": {
        "title": "Elements and Approaches",
        "types": [
            {
                "name": "Cells",
                "badge": "Requirement",
                "hemodynamics": "Stem cells",
                "summary": "Dental or nondental origin (ECP p532)."
            },
            {
                "name": "Scaffolds",
                "badge": "Requirement",
                "hemodynamics": "Space",
                "summary": "Support colonization and growth (ECP p532-p533)."
            },
            {
                "name": "Signaling molecules",
                "badge": "Requirement",
                "hemodynamics": "Growth factors",
                "summary": "PDGF, FGF, BMP, EMD (ECP p532)."
            },
            {
                "name": "Blood supply",
                "badge": "Requirement",
                "hemodynamics": "Fourth element",
                "summary": "Not in the original triad (ECP p532, p543)."
            },
            {
                "name": "Gene therapy",
                "badge": "Approach",
                "hemodynamics": "Vectors",
                "summary": "In vivo or ex vivo (ECP p533)."
            },
            {
                "name": "Cell sheets",
                "badge": "Technique",
                "hemodynamics": "PIPAAm plates",
                "summary": "Released by cooling (ECP p533)."
            }
        ]
    },
    "surg_ch70_platelet_concentrates": {
        "title": "Platelet Concentrates",
        "types": [
            {
                "name": "PRP",
                "badge": "First generation",
                "hemodynamics": "Two spins",
                "summary": "Anticoagulant, thrombin and calcium chloride (ECP p538)."
            },
            {
                "name": "PRF",
                "badge": "Second generation",
                "hemodynamics": "One spin",
                "summary": "3,000 rpm for 10 minutes, nothing added (ECP p538)."
            },
            {
                "name": "PRF membrane",
                "badge": "From PRF",
                "hemodynamics": "Squeezed clot",
                "summary": "Firm structure (ECP p538-p539)."
            },
            {
                "name": "Platelet-poor plasma",
                "badge": "Top layer",
                "hemodynamics": "Acellular",
                "summary": "40% of the PRP tube (ECP p538)."
            }
        ]
    },
    "surg_ch70_photodynamic_nanotechnology": {
        "title": "Photosensitizers and Nanotechnology",
        "types": [
            {
                "name": "Toluidine blue O",
                "badge": "Antimicrobial",
                "hemodynamics": "Blue-violet",
                "summary": "Gram-positive and gram-negative bacteria (ECP p536-p537)."
            },
            {
                "name": "Methylene blue",
                "badge": "Antimicrobial",
                "hemodynamics": "Redox indicator",
                "summary": "Colorless when reduced (ECP p536)."
            },
            {
                "name": "First generation dyes",
                "badge": "Photofrin",
                "hemodynamics": "Hematoporphyrin",
                "summary": "Earlier sensitizers (ECP p536)."
            },
            {
                "name": "Second generation dyes",
                "badge": "5-ALA",
                "hemodynamics": "More singlet oxygen",
                "summary": "Also temoporfin, texaphyrin (ECP p536)."
            },
            {
                "name": "Nanorobotic dentifrice",
                "badge": "Nanotechnology",
                "hemodynamics": "Plaque",
                "summary": "Monitors bacterial load (ECP p542)."
            },
            {
                "name": "Nanofibers",
                "badge": "Nanotechnology",
                "hemodynamics": "Drug delivery",
                "summary": "Also scaffolds (ECP p542)."
            }
        ]
    },
    "etio_ch09_plaque_structure_biofilm": {
        "title": "Types of Dental Plaque",
        "types": [
            {
                "name": "Coronal plaque",
                "badge": "Supragingival",
                "hemodynamics": "Tooth surface only",
                "summary": "Gram-positive, 50% matrix (ECP p92)."
            },
            {
                "name": "Marginal plaque",
                "badge": "Supragingival",
                "hemodynamics": "Gingival margin",
                "summary": "Initiates gingivitis (CCP p178)."
            },
            {
                "name": "Tooth-associated",
                "badge": "Subgingival, attached",
                "hemodynamics": "Gram-positive",
                "summary": "Calculus and root caries (CCP p178; ECP p93)."
            },
            {
                "name": "Epithelium-associated",
                "badge": "Subgingival",
                "hemodynamics": "Gram-negative, motile",
                "summary": "Gingivitis and periodontitis (ECP p93)."
            },
            {
                "name": "Connective tissue-associated",
                "badge": "Subgingival",
                "hemodynamics": "In tissue",
                "summary": "Seen in ANUG and localized aggressive periodontitis (ECP p93)."
            },
            {
                "name": "Unattached",
                "badge": "Subgingival",
                "hemodynamics": "Loose",
                "summary": "Rapid destruction (ECP p94)."
            },
            {
                "name": "Peri-implant plaque",
                "badge": "Third group",
                "hemodynamics": "Around implants",
                "summary": "Flora like that of teeth (ECP p92; CCP p178)."
            }
        ]
    },
    "etio_ch09_plaque_formation": {
        "title": "Microbial Complexes",
        "types": [
            {
                "name": "Independent",
                "badge": "Early",
                "hemodynamics": "A. naeslundii, A. viscosus",
                "summary": "Outside defined complexes (CCP p183)."
            },
            {
                "name": "Purple",
                "badge": "Early",
                "hemodynamics": "A. odontolyticus",
                "summary": "ECP adds Veillonella parvula (CCP p183; ECP p100)."
            },
            {
                "name": "Yellow",
                "badge": "Early",
                "hemodynamics": "Streptococci",
                "summary": "S. sanguis, S. oralis, S. mitis (CCP p183; ECP p100)."
            },
            {
                "name": "Green",
                "badge": "Late",
                "hemodynamics": "E. corrodens, Capnocytophaga",
                "summary": "With Aa serotype a; the ECP list differs (CCP p183)."
            },
            {
                "name": "Orange",
                "badge": "Late",
                "hemodynamics": "Fusobacterium, Prevotella",
                "summary": "With Campylobacter (CCP p183)."
            },
            {
                "name": "Red",
                "badge": "Late",
                "hemodynamics": "P. gingivalis, T. forsythia, T. denticola",
                "summary": "Bleeding on probing (CCP p183)."
            }
        ]
    },
    "etio_ch09_biofilm_behavior_translocation": {
        "title": "Types of Infection and Gene Exchange",
        "types": [
            {
                "name": "Endogenous",
                "badge": "Resident flora",
                "hemodynamics": "Overgrowth",
                "summary": "May infect other organs (ECP p101)."
            },
            {
                "name": "Opportunistic",
                "badge": "Avirulent turns virulent",
                "hemodynamics": "Compromised host",
                "summary": "Local or systemic compromise (ECP p101)."
            },
            {
                "name": "Exogenous",
                "badge": "Not resident",
                "hemodynamics": "Acquired",
                "summary": "Some clones of Aa and P. gingivalis (ECP p101)."
            },
            {
                "name": "Conjugation",
                "badge": "Gene exchange",
                "hemodynamics": "Sex pilus",
                "summary": "Direct interbacterial connection (CCP p191)."
            },
            {
                "name": "Transformation",
                "badge": "Gene exchange",
                "hemodynamics": "DNA from environment",
                "summary": "Enters the chromosome (CCP p191)."
            },
            {
                "name": "Quorum sensing",
                "badge": "Communication",
                "hemodynamics": "Signal threshold",
                "summary": "Switches genes on (CCP p190-p191)."
            }
        ]
    },
    "etio_ch09_microbial_specificity": {
        "title": "Plaque Hypotheses and Criteria",
        "types": [
            {
                "name": "Nonspecific",
                "badge": "Theilade, 1986",
                "hemodynamics": "Bulk of plaque",
                "summary": "Entire flora is noxious (CCP p193; ECP p97)."
            },
            {
                "name": "Specific",
                "badge": "Loesche, 1976",
                "hemodynamics": "Certain organisms",
                "summary": "Accepted after Aa in aggressive disease (CCP p194; ECP p97)."
            },
            {
                "name": "Environmental",
                "badge": "Haffajee, 1991",
                "hemodynamics": "Entire microbiota",
                "summary": "Fits chronic periodontitis best (ECP p97)."
            },
            {
                "name": "Ecological",
                "badge": "Habitat change",
                "hemodynamics": "Overgrowth",
                "summary": "Flora is a result of the environment (CCP p190)."
            },
            {
                "name": "Koch",
                "badge": "1870s",
                "hemodynamics": "Four postulates",
                "summary": "Do not fit mixed infection (CCP p195; ECP p98)."
            },
            {
                "name": "Socransky",
                "badge": "1977",
                "hemodynamics": "Five criteria",
                "summary": "Used for periodontal pathogens (CCP p195; ECP p98)."
            }
        ]
    },
    "etio_ch09_microbiota_health_disease": {
        "title": "Flora by Clinical State",
        "types": [
            {
                "name": "Health",
                "badge": "75% gram-positive",
                "hemodynamics": "S. sanguis, Actinomyces",
                "summary": "Facultative cocci and rods (CCP p195-p196)."
            },
            {
                "name": "Chronic gingivitis",
                "badge": "56% : 44%",
                "hemodynamics": "Mixed",
                "summary": "59% facultative, 41% anaerobic (CCP p196)."
            },
            {
                "name": "Pregnancy gingivitis",
                "badge": "Hormone fed",
                "hemodynamics": "P. intermedia",
                "summary": "Steroids act as growth factors (CCP p196)."
            },
            {
                "name": "Chronic periodontitis",
                "badge": "90% anaerobic",
                "hemodynamics": "P. gingivalis, T. forsythia",
                "summary": "75% gram-negative (CCP p197)."
            },
            {
                "name": "Localized aggressive",
                "badge": "Up to 90%",
                "hemodynamics": "A. actinomycetemcomitans",
                "summary": "Capnophilic rods (CCP p198)."
            },
            {
                "name": "Necrotizing disease",
                "badge": "Tissue invasion",
                "hemodynamics": "Spirochetes",
                "summary": "With P. intermedia (CCP p198)."
            },
            {
                "name": "Periimplantitis",
                "badge": "Complex",
                "hemodynamics": "Pathogens plus staphylococci",
                "summary": "Also Pseudomonas, Candida (CCP p199-p200)."
            }
        ]
    },
    "etio_ch09_key_periodontal_pathogens": {
        "title": "Key Periodontal Pathogens",
        "types": [
            {
                "name": "A. actinomycetemcomitans",
                "badge": "Capnophilic rod",
                "hemodynamics": "Leukotoxin",
                "summary": "Star-shaped colony (CCP p201)."
            },
            {
                "name": "P. gingivalis",
                "badge": "Black pigmented",
                "hemodynamics": "Gingipains",
                "summary": "Capsule and fimbriae (CCP p201; ECP p102)."
            },
            {
                "name": "T. forsythia",
                "badge": "Spindle",
                "hemodynamics": "Sialidase",
                "summary": "14 days to grow (CCP p201; ECP p103)."
            },
            {
                "name": "T. denticola",
                "badge": "Spirochete",
                "hemodynamics": "Msp",
                "summary": "Travels through viscous fluid (CCP p203; ECP p102)."
            },
            {
                "name": "C. rectus",
                "badge": "Motile vibrio",
                "hemodynamics": "Leukotoxin",
                "summary": "Polar flagellum (CCP p202)."
            },
            {
                "name": "F. nucleatum",
                "badge": "Cigar shape",
                "hemodynamics": "Bridge organism",
                "summary": "Apoptosis of leukocytes (CCP p202)."
            },
            {
                "name": "P. micros",
                "badge": "Gram-positive coccus",
                "hemodynamics": "Cell wall",
                "summary": "Rough and smooth types (CCP p202; ECP p104)."
            }
        ]
    },
    "etio_ch10_dental_calculus": {
        "title": "Calculus Crystals and Forms",
        "types": [
            {
                "name": "Hydroxyapatite",
                "badge": "58%",
                "hemodynamics": "Main crystal",
                "summary": "With octacalcium phosphate in 97-100% of supragingival calculus (CCP p212)."
            },
            {
                "name": "Magnesium whitlockite",
                "badge": "21%",
                "hemodynamics": "Posterior",
                "summary": "More in subgingival calculus (CCP p212)."
            },
            {
                "name": "Octacalcium phosphate",
                "badge": "12%",
                "hemodynamics": "Bulk of specimen",
                "summary": "Less in subgingival calculus (CCP p212)."
            },
            {
                "name": "Brushite",
                "badge": "9%",
                "hemodynamics": "Mandibular anterior",
                "summary": "Less in subgingival calculus (CCP p212)."
            },
            {
                "name": "Spicules",
                "badge": "Subgingival form",
                "hemodynamics": "Interdental, line angles",
                "summary": "Small isolated pieces (ECP p108)."
            },
            {
                "name": "Ledges",
                "badge": "Subgingival form",
                "hemodynamics": "Parallel to CEJ",
                "summary": "Larger deposits (ECP p108)."
            },
            {
                "name": "Ring",
                "badge": "Subgingival form",
                "hemodynamics": "Encircles tooth",
                "summary": "Ring-like calculus (ECP p108)."
            }
        ]
    },
    "etio_ch10_calculus_formation": {
        "title": "Theories and Anticalculus Agents",
        "types": [
            {
                "name": "Booster mechanism",
                "badge": "Theory",
                "hemodynamics": "Salivary pH rises",
                "summary": "Loss of carbon dioxide, ammonia formed (ECP p111)."
            },
            {
                "name": "Colloid settling",
                "badge": "Theory",
                "hemodynamics": "Stagnant saliva",
                "summary": "Supersaturation is lost (CCP p215)."
            },
            {
                "name": "Phosphatase",
                "badge": "Theory",
                "hemodynamics": "Free phosphate rises",
                "summary": "Hydrolyzes organic phosphates (CCP p215)."
            },
            {
                "name": "Epitactic concept",
                "badge": "Theory",
                "hemodynamics": "Seeding agents",
                "summary": "Heterogeneous nucleation (CCP p215; ECP p111)."
            },
            {
                "name": "Inhibition theory",
                "badge": "Theory",
                "hemodynamics": "Pyrophosphate",
                "summary": "ECP only (ECP p111)."
            },
            {
                "name": "First generation agents",
                "badge": "Four groups",
                "hemodynamics": "Dissolution to matrix disruption",
                "summary": "Acids, silicones, niddamycin, mucinase (ECP p111)."
            },
            {
                "name": "Second generation agents",
                "badge": "Crystal growth",
                "hemodynamics": "Pyrophosphate, zinc salts",
                "summary": "Inhibitors of crystal growth (ECP p111)."
            }
        ]
    },
    "etio_ch10_iatrogenic_food_impaction": {
        "title": "Iatrogenic Factors",
        "types": [
            {
                "name": "Overhang",
                "badge": "16.5-75%",
                "hemodynamics": "Gram-negative shift",
                "summary": "Removal reduces inflammation (CCP p217)."
            },
            {
                "name": "Subgingival margin",
                "badge": "20-40 micrometer gap",
                "hemodynamics": "More plaque",
                "summary": "Even with high quality work (CCP p217-p218)."
            },
            {
                "name": "Supragingival margin",
                "badge": "Best",
                "hemodynamics": "Like nonrestored teeth",
                "summary": "Healthiest position (CCP p217)."
            },
            {
                "name": "Overcontoured crown",
                "badge": "Plaque",
                "hemodynamics": "Self-cleaning blocked",
                "summary": "Keep flat, not fat (CCP p218; ECP p112)."
            },
            {
                "name": "Removable denture",
                "badge": "Abutment mobility",
                "hemodynamics": "Spirochetes emerge",
                "summary": "Worse if worn at night (CCP p219)."
            },
            {
                "name": "Retraction cord",
                "badge": "Forceful packing",
                "hemodynamics": "Debris",
                "summary": "Foreign body reaction (CCP p220)."
            },
            {
                "name": "Plunger cusp",
                "badge": "Food impaction",
                "hemodynamics": "Open contact",
                "summary": "Seen after unreplaced loss (CCP p218, p220)."
            }
        ]
    },
    "etio_ch10_malocclusion_ortho_habits": {
        "title": "Habits and Injuries",
        "types": [
            {
                "name": "Tongue thrusting",
                "badge": "Neurosis",
                "hemodynamics": "Lateral pressure",
                "summary": "Open bite and migration (CCP p220; ECP p115)."
            },
            {
                "name": "Mouth breathing",
                "badge": "Miscellaneous",
                "hemodynamics": "Shiny gingiva",
                "summary": "Evidence conflicts (CCP p221; ECP p115)."
            },
            {
                "name": "Holding nails",
                "badge": "Occupational",
                "hemodynamics": "Carpenters, cobblers",
                "summary": "Sorren's second group (ECP p115)."
            },
            {
                "name": "Bruxism",
                "badge": "Nocturnal or diurnal",
                "hemodynamics": "Facets",
                "summary": "Stabilization appliance (ECP p117)."
            },
            {
                "name": "Clenching",
                "badge": "Vertical pressure",
                "hemodynamics": "Jaws closed",
                "summary": "Appliance less ideal for it (ECP p117)."
            },
            {
                "name": "Tongue barbell",
                "badge": "2 or more years",
                "hemodynamics": "50% lingual recession",
                "summary": "Chipped teeth in 47% at 4 years (CCP p223)."
            },
            {
                "name": "Toothbrush trauma",
                "badge": "Acute or chronic",
                "hemodynamics": "Ulcer or recession",
                "summary": "Buccal and lingual loss (CCP p224)."
            }
        ]
    },
    "etio_ch10_tobacco_radiation": {
        "title": "Tobacco and Radiation",
        "types": [
            {
                "name": "Moderate smoker",
                "badge": "15-30 pack-years",
                "hemodynamics": "Odds 2.77",
                "summary": "Compared with a nonsmoker (CCP p225)."
            },
            {
                "name": "Heavy smoker",
                "badge": "30 or more pack-years",
                "hemodynamics": "4.75 times",
                "summary": "Compared with a nonsmoker (CCP p225)."
            },
            {
                "name": "Former smoker",
                "badge": "Past damage stays",
                "hemodynamics": "Responds like nonsmoker",
                "summary": "Whatever the years since stopping (CCP p226)."
            },
            {
                "name": "Cigar smoker",
                "badge": "Intermediate",
                "hemodynamics": "Closer to nonsmoker",
                "summary": "Feldman (CCP p226)."
            },
            {
                "name": "Smokeless tobacco",
                "badge": "White lesions 50-60%",
                "hemodynamics": "Recession 25-30%",
                "summary": "Lower anterior facial surfaces (CCP p226)."
            },
            {
                "name": "Head and neck radiation",
                "badge": "5000-8000 cGy",
                "hemodynamics": "Endarteritis",
                "summary": "Saliva lost at 6000 cGy or more (CCP p226-p227)."
            }
        ]
    },
    "etio_ch10_materia_alba_stains": {
        "title": "Stains and Their Causes",
        "types": [
            {
                "name": "Brown",
                "badge": "Extrinsic",
                "hemodynamics": "Tannin",
                "summary": "Upper molar buccal, lower anterior lingual (ECP p118)."
            },
            {
                "name": "Tobacco",
                "badge": "Extrinsic",
                "hemodynamics": "Coal tar products",
                "summary": "Lingual surfaces (ECP p118)."
            },
            {
                "name": "Black",
                "badge": "Extrinsic",
                "hemodynamics": "Actinomyces, P. melaninogenica",
                "summary": "Women, children, good hygiene (ECP p118)."
            },
            {
                "name": "Green",
                "badge": "Extrinsic",
                "hemodynamics": "Fluorescent bacteria, fungi",
                "summary": "Children, maxillary anteriors (ECP p118)."
            },
            {
                "name": "Orange",
                "badge": "Extrinsic",
                "hemodynamics": "Serratia, Flavobacterium",
                "summary": "Anterior teeth (ECP p118)."
            },
            {
                "name": "Chlorhexidine",
                "badge": "Extrinsic",
                "hemodynamics": "Four mechanisms",
                "summary": "Teeth and tongue turn brown (ECP p118)."
            },
            {
                "name": "Tetracycline",
                "badge": "Intrinsic",
                "hemodynamics": "During development",
                "summary": "Endogenous (ECP p119)."
            }
        ]
    },
    "etio_ch11_genetic_study_designs": {
        "title": "Study Designs in Genetics",
        "types": [
            {
                "name": "Segregation analysis",
                "badge": "Families",
                "hemodynamics": "Best-fitting model",
                "summary": "Cannot exclude shared environment (CCP p235)."
            },
            {
                "name": "Classic twin study",
                "badge": "Twins reared together",
                "hemodynamics": "MZ against DZ",
                "summary": "Gives heritability (CCP p235)."
            },
            {
                "name": "Reared-apart twins",
                "badge": "MZ twins",
                "hemodynamics": "No shared home",
                "summary": "Powerful but scarce (CCP p235)."
            },
            {
                "name": "Linkage study",
                "badge": "Pedigrees",
                "hemodynamics": "LOD score",
                "summary": "Within 20-30 centimorgans (CCP p235)."
            },
            {
                "name": "Association study",
                "badge": "Cases and controls",
                "hemodynamics": "Allele frequency",
                "summary": "Chance and ethnicity mislead (CCP p236)."
            }
        ]
    },
    "etio_ch11_aggressive_inherited_disorders": {
        "title": "Inherited Disorders and Their Defects",
        "types": [
            {
                "name": "Papillon-Lefevre",
                "badge": "Autosomal recessive",
                "hemodynamics": "Cathepsin C",
                "summary": "Palmoplantar hyperkeratosis (CCP p237)."
            },
            {
                "name": "LAD type I",
                "badge": "Leukocyte adhesion",
                "hemodynamics": "CD18",
                "summary": "Recurrent infections (CCP p237-p239)."
            },
            {
                "name": "LAD type II",
                "badge": "Leukocyte adhesion",
                "hemodynamics": "CD15",
                "summary": "Fucose metabolism (CCP p237)."
            },
            {
                "name": "Chediak-Higashi",
                "badge": "Phagocyte",
                "hemodynamics": "Lysosome traffic",
                "summary": "Trafficking regulator gene (CCP p237)."
            },
            {
                "name": "Acatalasia",
                "badge": "Phagocyte defense",
                "hemodynamics": "Catalase",
                "summary": "Enzyme missing (CCP p237)."
            },
            {
                "name": "Ehlers-Danlos IV",
                "badge": "Connective tissue",
                "hemodynamics": "Type III collagen",
                "summary": "Type VIII defect unknown (CCP p237)."
            },
            {
                "name": "Hypophosphatasia",
                "badge": "Cementum",
                "hemodynamics": "Alkaline phosphatase",
                "summary": "Early loss of primary teeth (CCP p237)."
            },
            {
                "name": "Kindler",
                "badge": "Actin to matrix",
                "hemodynamics": "KIND-1",
                "summary": "Loss of function mutation (CCP p237)."
            }
        ]
    },
    "etio_ch11_hla_il1_polymorphisms": {
        "title": "Genetic Markers",
        "types": [
            {
                "name": "HLA-A9 and B15",
                "badge": "Aggressive",
                "hemodynamics": "1.5-3.5 times",
                "summary": "Most consistent antigens (CCP p240)."
            },
            {
                "name": "HLA-A2",
                "badge": "Aggressive",
                "hemodynamics": "Less prevalent",
                "summary": "Perhaps protective (CCP p240)."
            },
            {
                "name": "HLA-DR4",
                "badge": "Type 1 diabetes",
                "hemodynamics": "Complications",
                "summary": "Conflicting in periodontitis (CCP p240)."
            },
            {
                "name": "IL-1 composite",
                "badge": "Chronic",
                "hemodynamics": "6.8 times",
                "summary": "In nonsmokers (CCP p245)."
            },
            {
                "name": "TNF-alpha",
                "badge": "Chronic",
                "hemodynamics": "No association",
                "summary": "Raised production with one genotype (CCP p245)."
            },
            {
                "name": "Fc-gamma RIIIb-NA2",
                "badge": "Recurrent disease",
                "hemodynamics": "Neutrophil receptor",
                "summary": "Japanese study (CCP p245)."
            },
            {
                "name": "Vitamin D receptor",
                "badge": "Aggressive",
                "hemodynamics": "Association",
                "summary": "Few such findings verified (CCP p243)."
            }
        ]
    },
    "etio_ch11_chronic_twin_clinical": {
        "title": "Evidence in Chronic Periodontitis",
        "types": [
            {
                "name": "Minnesota twins",
                "badge": "38-82%",
                "hemodynamics": "Genetic variance",
                "summary": "Gingivitis, pockets, attachment loss (CCP p243)."
            },
            {
                "name": "Questionnaire twins",
                "badge": "23% against 8%",
                "hemodynamics": "Concordance",
                "summary": "MZ against DZ (CCP p243)."
            },
            {
                "name": "Attachment loss",
                "badge": "48%",
                "hemodynamics": "Heritability",
                "summary": "Confidence interval 21-71% (CCP p243)."
            },
            {
                "name": "Adolescent flora",
                "badge": "Twins alike",
                "hemodynamics": "Initial colonization",
                "summary": "Effect lost in adults (CCP p243-p244)."
            },
            {
                "name": "IL-1 genotype",
                "badge": "2.7 times",
                "hemodynamics": "Tooth loss",
                "summary": "Maintenance patients (CCP p246)."
            },
            {
                "name": "Genotype with heavy smoking",
                "badge": "Nearly 8 times",
                "hemodynamics": "Tooth loss",
                "summary": "Combined effect (CCP p246)."
            }
        ]
    },
    "etio_ch12_innate_host_defense": {
        "title": "Defenses of Saliva and Crevice",
        "types": [
            {
                "name": "Peroxidase system",
                "badge": "Saliva",
                "hemodynamics": "Hypothiocyanous acid",
                "summary": "Kills bacteria (ECP p122)."
            },
            {
                "name": "Lactoferrin",
                "badge": "Serous glands",
                "hemodynamics": "Binds iron",
                "summary": "Bacteriostatic (ECP p122)."
            },
            {
                "name": "Lysozyme",
                "badge": "Mucous glands",
                "hemodynamics": "Splits cell wall",
                "summary": "Gram-positive bacteria (ECP p122)."
            },
            {
                "name": "Epithelium",
                "badge": "Barrier",
                "hemodynamics": "Keratinization",
                "summary": "Three functions (ECP p122)."
            },
            {
                "name": "Crevicular fluid",
                "badge": "Washing",
                "hemodynamics": "Complement, antibody",
                "summary": "Also protease inhibitors (ECP p122)."
            },
            {
                "name": "Histamine",
                "badge": "Mast cells",
                "hemodynamics": "Vasodilation",
                "summary": "Lets neutrophils marginate (ECP p123)."
            }
        ]
    },
    "etio_ch12_inflammatory_cells": {
        "title": "Immune Cells",
        "types": [
            {
                "name": "Neutrophil",
                "badge": "4000-8000",
                "hemodynamics": "Acute",
                "summary": "14 days in the marrow (CCP p250, p253)."
            },
            {
                "name": "Macrophage",
                "badge": "From monocyte",
                "hemodynamics": "Chronic",
                "summary": "Presents antigen; most cytokines (CCP p253; ECP p127)."
            },
            {
                "name": "Mast cell",
                "badge": "Immediate",
                "hemodynamics": "Histamine, heparin",
                "summary": "C3a, C5a, IgE receptors (CCP p252-p253)."
            },
            {
                "name": "Langerhans cell",
                "badge": "Epithelium",
                "hemodynamics": "Carries antigen",
                "summary": "To lymph node (CCP p253)."
            },
            {
                "name": "CD4 T cell",
                "badge": "400-1600",
                "hemodynamics": "MHC class II",
                "summary": "Helper (CCP p250, p253)."
            },
            {
                "name": "CD8 T cell",
                "badge": "200-800",
                "hemodynamics": "MHC class I",
                "summary": "Cytotoxic (CCP p250, p253)."
            },
            {
                "name": "B cell",
                "badge": "200-800",
                "hemodynamics": "High-affinity receptor",
                "summary": "Plasma or memory cell (CCP p250, p253)."
            },
            {
                "name": "NK cell",
                "badge": "100-500",
                "hemodynamics": "KIR and KAR",
                "summary": "Tumor and virus-infected cells (CCP p250, p254)."
            }
        ]
    },
    "etio_ch12_complement_system": {
        "title": "Complement Fragments",
        "types": [
            {
                "name": "C3",
                "badge": "Center of the system",
                "hemodynamics": "One third of complement",
                "summary": "Thioester bond (CCP p254)."
            },
            {
                "name": "C3a",
                "badge": "Anaphylatoxin",
                "hemodynamics": "Mast cell secretion",
                "summary": "ECP also lists it as chemotactic (CCP p254; ECP p123)."
            },
            {
                "name": "C5a",
                "badge": "Chemotaxin",
                "hemodynamics": "Anaphylatoxin",
                "summary": "Main leukocyte attractant (CCP p256)."
            },
            {
                "name": "iC3b, C3b",
                "badge": "Opsonin",
                "hemodynamics": "Phagocytosis",
                "summary": "iC3b in CCP, C3b in ECP (CCP p254; ECP p123)."
            },
            {
                "name": "C5b-C9",
                "badge": "Membrane attack",
                "hemodynamics": "Lysis",
                "summary": "Large pore (CCP p256)."
            },
            {
                "name": "C2a",
                "badge": "Kinin-like",
                "hemodynamics": "Pain, permeability",
                "summary": "From the classical pathway (CCP p254-p255)."
            },
            {
                "name": "Factor H",
                "badge": "Regulator",
                "hemodynamics": "With factor I",
                "summary": "C3b to iC3b (CCP p256)."
            }
        ]
    },
    "etio_ch12_leukocyte_functions": {
        "title": "Steps of Leukocyte Action",
        "types": [
            {
                "name": "Rolling",
                "badge": "Selectins",
                "hemodynamics": "L, P, E",
                "summary": "Leukocyte pauses (CCP p256; ECP p124)."
            },
            {
                "name": "Arrest",
                "badge": "Integrins",
                "hemodynamics": "LFA-1, ICAM-2",
                "summary": "After IL-8 (CCP p257)."
            },
            {
                "name": "Zipper",
                "badge": "CD31",
                "hemodynamics": "Between cells",
                "summary": "Limits fluid leakage (CCP p257)."
            },
            {
                "name": "Chemotaxis",
                "badge": "Gradient",
                "hemodynamics": "1% detected",
                "summary": "Lamellipod leads (CCP p258)."
            },
            {
                "name": "Phagocytosis",
                "badge": "Opsonins",
                "hemodynamics": "IgG, C3b",
                "summary": "Phagosome forms (CCP p258; ECP p126)."
            },
            {
                "name": "Oxidative killing",
                "badge": "NADPH oxidase",
                "hemodynamics": "Hypochlorous acid",
                "summary": "Needs oxygen (CCP p258-p259)."
            },
            {
                "name": "Nonoxidative killing",
                "badge": "Granules",
                "hemodynamics": "Defensins, lysozyme",
                "summary": "Works without oxygen (CCP p259)."
            }
        ]
    },
    "etio_ch12_specific_immunity": {
        "title": "Immunoglobulin Classes",
        "types": [
            {
                "name": "IgG",
                "badge": "9 mg/ml for IgG1",
                "hemodynamics": "Main opsonin",
                "summary": "Only maternal immunoglobulin (CCP p265; ECP p133)."
            },
            {
                "name": "IgA",
                "badge": "Mucosa",
                "hemodynamics": "Antiinflammatory",
                "summary": "No complement activation (CCP p265)."
            },
            {
                "name": "IgM",
                "badge": "970 kD",
                "hemodynamics": "Primary response",
                "summary": "Strong complement activation (CCP p265)."
            },
            {
                "name": "IgD",
                "badge": "0.03 mg/ml",
                "hemodynamics": "Naive B cell",
                "summary": "Function unknown in ECP (CCP p265; ECP p133)."
            },
            {
                "name": "IgE",
                "badge": "0.00005 mg/ml",
                "hemodynamics": "Mast cell",
                "summary": "Immediate hypersensitivity (CCP p265; ECP p133)."
            },
            {
                "name": "Th1",
                "badge": "High IL-12",
                "hemodynamics": "Intracellular",
                "summary": "Interferon-gamma (CCP p264)."
            },
            {
                "name": "Th2",
                "badge": "Low IL-12",
                "hemodynamics": "Extracellular",
                "summary": "IL-4 (CCP p264)."
            }
        ]
    },
    "etio_ch12_cytokines_hypersensitivity": {
        "title": "Cytokines and Hypersensitivity",
        "types": [
            {
                "name": "IL-1",
                "badge": "Osteoclasts",
                "hemodynamics": "Raises PGE2",
                "summary": "Key mediator (ECP p124, p127)."
            },
            {
                "name": "IL-8",
                "badge": "Chemokine",
                "hemodynamics": "Neutrophils",
                "summary": "Potent chemotaxin (ECP p124)."
            },
            {
                "name": "IL-10",
                "badge": "Antiinflammatory",
                "hemodynamics": "Lymphocytes",
                "summary": "Suppresses cytokines (ECP p124)."
            },
            {
                "name": "Type I",
                "badge": "IgE",
                "hemodynamics": "Mast cell",
                "summary": "Anaphylactic (ECP p130)."
            },
            {
                "name": "Type II",
                "badge": "IgG, IgM",
                "hemodynamics": "Cell-bound antigen",
                "summary": "Cytotoxic (ECP p131)."
            },
            {
                "name": "Type III",
                "badge": "Complexes",
                "hemodynamics": "Arthus",
                "summary": "Around small vessels (ECP p131)."
            },
            {
                "name": "Type IV",
                "badge": "T cells",
                "hemodynamics": "Delayed",
                "summary": "No circulating antibody (ECP p131)."
            }
        ]
    },
    "etio_ch13_virulence_adherence_invasion": {
        "title": "Adhesins and Entry",
        "types": [
            {
                "name": "Fimbriae",
                "badge": "A. viscosus",
                "hemodynamics": "Proline-rich protein",
                "summary": "Attachment to the saliva-coated tooth (CCP p269-p270)."
            },
            {
                "name": "Fimbriae",
                "badge": "P. gingivalis",
                "hemodynamics": "Galactosyl residues",
                "summary": "Attachment to epithelial cells (CCP p270)."
            },
            {
                "name": "Coaggregation",
                "badge": "A. viscosus",
                "hemodynamics": "S. sanguis",
                "summary": "Attachment to preexisting plaque (CCP p269; ECP p163)."
            },
            {
                "name": "Membrane protein",
                "badge": "P. gingivalis",
                "hemodynamics": "Fibrinogen, fibronectin",
                "summary": "Attachment to connective tissue (CCP p270)."
            },
            {
                "name": "Ulcer route",
                "badge": "Between cells",
                "hemodynamics": "Many forms",
                "summary": "Through sulcular or pocket epithelium (CCP p269)."
            },
            {
                "name": "Direct route",
                "badge": "Into cells",
                "hemodynamics": "Four named species",
                "summary": "Significance still not clear (CCP p269)."
            }
        ]
    },
    "etio_ch13_evasion_tissue_damage": {
        "title": "Bacterial Weapons",
        "types": [
            {
                "name": "Leukotoxin",
                "badge": "Exotoxin",
                "hemodynamics": "Kills neutrophils",
                "summary": "A. actinomycetemcomitans (ECP p163-p164)."
            },
            {
                "name": "Endotoxin",
                "badge": "Outer membrane",
                "hemodynamics": "Bone resorption",
                "summary": "All gram-negative bacteria (ECP p163)."
            },
            {
                "name": "IgA, IgG proteases",
                "badge": "Evasion",
                "hemodynamics": "Antibody degraded",
                "summary": "P. gingivalis, P. intermedia and others (CCP p273)."
            },
            {
                "name": "Distending toxin",
                "badge": "Lymphocyte",
                "hemodynamics": "Cell cycle arrest",
                "summary": "A. actinomycetemcomitans (CCP p273)."
            },
            {
                "name": "Hyaluronidase",
                "badge": "Permeability",
                "hemodynamics": "Epithelium moves apically",
                "summary": "High in pockets (ECP p163)."
            },
            {
                "name": "Peptidoglycan",
                "badge": "Cell wall",
                "hemodynamics": "Complement",
                "summary": "Macrophage prostaglandin and collagenases (ECP p163)."
            }
        ]
    },
    "etio_ch13_innate_neutrophil_control": {
        "title": "Neutrophil Disorders",
        "types": [
            {
                "name": "Neutropenia",
                "badge": "Low count",
                "hemodynamics": "Severe disease",
                "summary": "Cyclic form: below 1500/mm3 (CCP p276-p277)."
            },
            {
                "name": "Chediak-Higashi",
                "badge": "LYST gene",
                "hemodynamics": "Megabodies",
                "summary": "Oral ulceration too (CCP p276)."
            },
            {
                "name": "Papillon-Lefevre",
                "badge": "Cathepsin C gene",
                "hemodynamics": "Multiple defects",
                "summary": "May involve both dentitions (CCP p276)."
            },
            {
                "name": "LAD-1",
                "badge": "CD18 lacking",
                "hemodynamics": "Migration, phagocytosis",
                "summary": "Homozygous individuals (CCP p276)."
            },
            {
                "name": "LAD-2",
                "badge": "CD15 lacking",
                "hemodynamics": "Selectin binding",
                "summary": "Young age (CCP p276)."
            }
        ]
    },
    "etio_ch13_tissue_destruction_mediators": {
        "title": "Destructive Mediators",
        "types": [
            {
                "name": "MMP-8",
                "badge": "Neutrophil",
                "hemodynamics": "Collagenase",
                "summary": "Raised in chronic periodontitis (CCP p278, p282)."
            },
            {
                "name": "MMP-1",
                "badge": "Resident cells",
                "hemodynamics": "Collagenase",
                "summary": "Predominant in the localized aggressive form (CCP p278, p284)."
            },
            {
                "name": "Elastase",
                "badge": "Neutrophil",
                "hemodynamics": "Active loss",
                "summary": "Possible marker of progression (CCP p279)."
            },
            {
                "name": "IL-1",
                "badge": "Macrophage",
                "hemodynamics": "Potent",
                "summary": "Osteoclast stimulation (CCP p279)."
            },
            {
                "name": "TNF-alpha",
                "badge": "Macrophage",
                "hemodynamics": "Less potent",
                "summary": "Similar effects on osteoclasts (CCP p279)."
            },
            {
                "name": "IL-6",
                "badge": "Lymphocytes, fibroblasts",
                "hemodynamics": "Osteoclast formation",
                "summary": "High at poorly responding sites (CCP p279; ECP p166)."
            },
            {
                "name": "PGE2",
                "badge": "COX-2",
                "hemodynamics": "MMP, bone",
                "summary": "Macrophages and fibroblasts (CCP p279; ECP p166)."
            }
        ]
    },
    "etio_ch13_healing_processes": {
        "title": "Healing Factors",
        "types": [
            {
                "name": "IL-1ra",
                "badge": "Macrophage",
                "hemodynamics": "Shutdown",
                "summary": "Blocks osteoclast activation as well (CCP p280)."
            },
            {
                "name": "TGF-beta",
                "badge": "Propeptide",
                "hemodynamics": "Needs acid",
                "summary": "Stimulates osteoblasts, inhibits osteoclasts (CCP p280)."
            },
            {
                "name": "PDGF",
                "badge": "Five isoforms",
                "hemodynamics": "Fibroblast, osteoblast",
                "summary": "Protein synthesis (CCP p280)."
            },
            {
                "name": "VEGF",
                "badge": "Glycoprotein",
                "hemodynamics": "Endothelium",
                "summary": "Angiogenesis (CCP p280)."
            },
            {
                "name": "Interferon-gamma",
                "badge": "NK, Th1, macrophage",
                "hemodynamics": "Osteoclast",
                "summary": "Inhibits activation (CCP p280)."
            },
            {
                "name": "IGF-I",
                "badge": "With PDGF",
                "hemodynamics": "Regeneration",
                "summary": "New bone and cementum in primates (CCP p280)."
            }
        ]
    },
    "etio_ch13_health_gingivitis_chronic": {
        "title": "Disease States",
        "types": [
            {
                "name": "Health",
                "badge": "Gram-positive",
                "hemodynamics": "Lymphocytes few",
                "summary": "Low serum antibody (CCP p280-p281)."
            },
            {
                "name": "Gingivitis",
                "badge": "Gram-negative shift",
                "hemodynamics": "T, then B cells",
                "summary": "Reversible (CCP p281)."
            },
            {
                "name": "Pregnancy gingivitis",
                "badge": "P. intermedia",
                "hemodynamics": "Hormones",
                "summary": "Resolves postpartum (CCP p281)."
            },
            {
                "name": "Chronic periodontitis",
                "badge": "Several species",
                "hemodynamics": "MMP-8",
                "summary": "Alternative complement pathway (CCP p282)."
            },
            {
                "name": "Refractory periodontitis",
                "badge": "S. intermedius and others",
                "hemodynamics": "Smoking",
                "summary": "No response to treatment (CCP p283)."
            }
        ]
    },
    "etio_ch13_aggressive_necrotizing_abscess": {
        "title": "Aggressive and Acute Disease",
        "types": [
            {
                "name": "Localized aggressive",
                "badge": "A. actinomycetemcomitans",
                "hemodynamics": "IgG2, MMP-1",
                "summary": "First molars and incisors (CCP p283-p284)."
            },
            {
                "name": "Generalized aggressive",
                "badge": "P. gingivalis and others",
                "hemodynamics": "Weak antibody",
                "summary": "Neutrophil or monocyte defects (CCP p283-p285)."
            },
            {
                "name": "NUG",
                "badge": "Spirochetes",
                "hemodynamics": "Necrosis, pain, bleeding",
                "summary": "Punched-out papillae (CCP p285)."
            },
            {
                "name": "NUP",
                "badge": "As NUG",
                "hemodynamics": "Attachment loss",
                "summary": "Rapid with HIV infection (CCP p285)."
            },
            {
                "name": "Abscess",
                "badge": "P. intermedia, F. nucleatum",
                "hemodynamics": "Purulent",
                "summary": "Also from an impacted foreign object (CCP p285)."
            }
        ]
    },
    "etio_ch14_smoking_prevalence": {
        "title": "Classification of Smokers",
        "types": [
            {
                "name": "Current smoker",
                "badge": "CDC",
                "hemodynamics": "100 or more, still smoking",
                "summary": "Four times the risk (CCP p292)."
            },
            {
                "name": "Former smoker",
                "badge": "CDC",
                "hemodynamics": "100 or more, has stopped",
                "summary": "1.68 times the risk (CCP p292)."
            },
            {
                "name": "Nonsmoker",
                "badge": "CDC",
                "hemodynamics": "Fewer than 100 in a lifetime",
                "summary": "Reference group (CCP p292)."
            },
            {
                "name": "Heavy smoker",
                "badge": "Per day",
                "hemodynamics": "20 or more",
                "summary": "ECP: more than 20 (CCP p295; ECP p177)."
            },
            {
                "name": "Light smoker",
                "badge": "Per day",
                "hemodynamics": "19 or fewer",
                "summary": "ECP: less than 19 (CCP p295; ECP p177)."
            }
        ]
    },
    "etio_ch14_smoking_pathogenesis": {
        "title": "Pathways of Damage",
        "types": [
            {
                "name": "Microbiology",
                "badge": "Quality of plaque",
                "hemodynamics": "Red and orange complexes",
                "summary": "Shallow sites colonized (CCP p293)."
            },
            {
                "name": "Weaker defense",
                "badge": "Neutrophils, IgG2",
                "hemodynamics": "Function altered, IgG2 low",
                "summary": "Less protection (CCP p294)."
            },
            {
                "name": "Stronger destruction",
                "badge": "Mediators",
                "hemodynamics": "TNF-alpha, PGE2, MMP-8",
                "summary": "Raised in GCF (CCP p294)."
            },
            {
                "name": "Blood vessels",
                "badge": "Physiology",
                "hemodynamics": "Less flow and bleeding",
                "summary": "Signs are masked (CCP p294-p295)."
            },
            {
                "name": "Repair",
                "badge": "Nicotine",
                "hemodynamics": "Fibroblasts and osteoblasts",
                "summary": "Less collagen (ECP p178)."
            }
        ]
    },
    "etio_ch14_smoking_response_to_therapy": {
        "title": "Therapy in Smokers",
        "types": [
            {
                "name": "Nonsurgical",
                "badge": "Root planing",
                "hemodynamics": "1.9 against 2.5 mm",
                "summary": "Better with good plaque control (CCP p295)."
            },
            {
                "name": "GTR",
                "badge": "Regeneration",
                "hemodynamics": "2.1 against 5.2 mm",
                "summary": "Membrane exposed in all smokers (CCP p295-p296)."
            },
            {
                "name": "Open flap",
                "badge": "Surgery",
                "hemodynamics": "16% against 47% closed",
                "summary": "Six months (CCP p296)."
            },
            {
                "name": "Implants",
                "badge": "Conflicting data",
                "hemodynamics": "Stop before placement",
                "summary": "Success reduced in several studies (CCP p296)."
            },
            {
                "name": "Maintenance",
                "badge": "3-month recall",
                "hemodynamics": "Deeper pockets for 7 years",
                "summary": "Independent of frequency (CCP p296)."
            }
        ]
    },
    "etio_ch15_tlr_innate_signaling": {
        "title": "Toll-Like Receptors and Ligands",
        "types": [
            {
                "name": "TLR-2",
                "badge": "Gram-positive PAMPs",
                "hemodynamics": "Peptidoglycan, lipoproteins",
                "summary": "Also P. gingivalis LPS (CCP p300)."
            },
            {
                "name": "TLR-3",
                "badge": "Viral pattern",
                "hemodynamics": "Double-stranded RNA",
                "summary": "As listed (CCP p300)."
            },
            {
                "name": "TLR-4",
                "badge": "Gram-negative PAMPs",
                "hemodynamics": "LPS, heat-shock proteins",
                "summary": "Works with MD-2 (CCP p300-p302)."
            },
            {
                "name": "TLR-5",
                "badge": "Motile bacteria",
                "hemodynamics": "Flagellin",
                "summary": "As listed (CCP p300)."
            },
            {
                "name": "TLR-9",
                "badge": "Bacterial DNA",
                "hemodynamics": "CpG motifs",
                "summary": "Found on B cells (CCP p300, p305)."
            }
        ]
    },
    "etio_ch15_pamp_effects_on_cells": {
        "title": "Cells and Their Response to PAMPs",
        "types": [
            {
                "name": "Epithelial cell",
                "badge": "First stimulated",
                "hemodynamics": "IL-8, ICAM-1, MMPs",
                "summary": "Calls neutrophils (CCP p302)."
            },
            {
                "name": "Dendritic cell",
                "badge": "Sentinel",
                "hemodynamics": "MHC class II",
                "summary": "Th1 or Th2 (CCP p302)."
            },
            {
                "name": "Endothelial cell",
                "badge": "Vessel wall",
                "hemodynamics": "E-selectin, ICAM-1, VCAM-1",
                "summary": "Monocytes adhere (CCP p304)."
            },
            {
                "name": "Fibroblast",
                "badge": "Most abundant",
                "hemodynamics": "Cytokines, PGE2",
                "summary": "Gingival type raises OPG (CCP p303)."
            },
            {
                "name": "Cementoblast",
                "badge": "Root surface",
                "hemodynamics": "RANKL down, OPG up",
                "summary": "Protective (CCP p304)."
            },
            {
                "name": "Osteoblast",
                "badge": "Bone",
                "hemodynamics": "RANKL up, OPG down",
                "summary": "Favors resorption (CCP p304)."
            },
            {
                "name": "Monocyte",
                "badge": "Nonresident",
                "hemodynamics": "Becomes osteoclast",
                "summary": "Even without osteoblasts (CCP p305)."
            }
        ]
    },
    "etio_ch15_bone_destruction_rankl": {
        "title": "Agents Against Bone Resorption",
        "types": [
            {
                "name": "NSAIDs, p38 and NF-kappa B inhibitors",
                "badge": "Early step",
                "hemodynamics": "Pre-osteoclast formation",
                "summary": "Signal blocked (CCP p309)."
            },
            {
                "name": "OPG, anti-RANKL",
                "badge": "Differentiation",
                "hemodynamics": "RANKL-RANK",
                "summary": "Decoy or antibody (CCP p309)."
            },
            {
                "name": "Estrogen, SERMs",
                "badge": "Activity",
                "hemodynamics": "Osteoclast life span",
                "summary": "May promote apoptosis (CCP p309)."
            },
            {
                "name": "Bisphosphonates",
                "badge": "Survival",
                "hemodynamics": "Osteoclast apoptosis",
                "summary": "Shorter life (CCP p309)."
            },
            {
                "name": "Modified tetracyclines",
                "badge": "Matrix",
                "hemodynamics": "Protease breakdown",
                "summary": "Such as doxycycline (CCP p309)."
            },
            {
                "name": "Anti-integrins",
                "badge": "Adhesion",
                "hemodynamics": "Osteoclast to matrix",
                "summary": "First contact blocked (CCP p309)."
            }
        ]
    },
    "etio_ch16_host_response_balance": {
        "title": "The Periodontal Balance",
        "types": [
            {
                "name": "Risk factors",
                "badge": "Toward disease",
                "hemodynamics": "Genetics, smoking, diabetes",
                "summary": "Reduce where possible (CCP p318)."
            },
            {
                "name": "Destructive mediators",
                "badge": "Toward disease",
                "hemodynamics": "IL-1, IL-6, PGE2, TNF-alpha, MMPs",
                "summary": "Overproduced (CCP p318)."
            },
            {
                "name": "Subgingival bioburden",
                "badge": "Toward disease",
                "hemodynamics": "Poor plaque control",
                "summary": "Starts the process (CCP p318)."
            },
            {
                "name": "Protective mediators",
                "badge": "Toward health",
                "hemodynamics": "IL-4, IL-10, IL-1ra, TIMPs",
                "summary": "Keep the response in check (CCP p318)."
            },
            {
                "name": "Treatment",
                "badge": "Toward health",
                "hemodynamics": "Hygiene, root planing, HMT",
                "summary": "Lowers challenge and response (CCP p318)."
            }
        ]
    },
    "etio_ch16_hmt_risk_systemic": {
        "title": "Risk Factors and Their Management",
        "types": [
            {
                "name": "Smoking",
                "badge": "Hard to change",
                "hemodynamics": "Record frequency",
                "summary": "Cessation (CCP p319)."
            },
            {
                "name": "Diabetes",
                "badge": "Systemic",
                "hemodynamics": "Duration and control",
                "summary": "Work with the physician (CCP p319)."
            },
            {
                "name": "Heredity",
                "badge": "Unchangeable",
                "hemodynamics": "Family history, PST",
                "summary": "Chemotherapeutics (CCP p319)."
            },
            {
                "name": "Medications",
                "badge": "Acquired",
                "hemodynamics": "Dilantin, cyclosporin",
                "summary": "Change with the physician (CCP p319)."
            },
            {
                "name": "Faulty dentistry",
                "badge": "Local",
                "hemodynamics": "Overhangs",
                "summary": "Corrective dentistry (CCP p319)."
            }
        ]
    },
    "sys_ch17_diabetes_periodontium": {
        "title": "Types of Diabetes",
        "types": [
            {
                "name": "Type 1",
                "badge": "5% to 10%",
                "hemodynamics": "Beta-cell destruction",
                "summary": "Needs insulin (CCP p325)."
            },
            {
                "name": "Type 2",
                "badge": "90% to 95%",
                "hemodynamics": "Insulin resistance",
                "summary": "Often obese adults (CCP p325)."
            },
            {
                "name": "Gestational",
                "badge": "2% to 5% of pregnancies",
                "hemodynamics": "Ends after delivery",
                "summary": "Later type 2 risk (CCP p325)."
            },
            {
                "name": "Other types",
                "badge": "Secondary",
                "hemodynamics": "Pancreas, drugs, endocrine",
                "summary": "Acromegaly, Cushing (CCP p325; ECP p149)."
            }
        ]
    },
    "sys_ch17_female_sex_hormones": {
        "title": "Hormonal Gingival Conditions",
        "types": [
            {
                "name": "Puberty gingivitis",
                "badge": "Exaggerated response",
                "hemodynamics": "Bluish red, enlarged",
                "summary": "Preventable by hygiene (CCP p328)."
            },
            {
                "name": "Menstrual changes",
                "badge": "Occasional",
                "hemodynamics": "More exudate if inflamed",
                "summary": "No active treatment (CCP p328; ECP p152)."
            },
            {
                "name": "Pregnancy gingivitis",
                "badge": "50% to 100%",
                "hemodynamics": "Bleeds easily",
                "summary": "Peak in month 8 (CCP p328)."
            },
            {
                "name": "Pregnancy tumor",
                "badge": "Localized",
                "hemodynamics": "Tumorlike mass",
                "summary": "Excision and scaling (CCP p329; ECP p152)."
            },
            {
                "name": "Contraceptive effect",
                "badge": "Over 1.5 years",
                "hemodynamics": "More destruction",
                "summary": "Not related to brand content (CCP p329-p330)."
            },
            {
                "name": "Menopausal gingivostomatitis",
                "badge": "Uncommon",
                "hemodynamics": "Dry, burning, atrophic",
                "summary": "Senile atrophic gingivitis (CCP p330)."
            }
        ]
    },
    "sys_ch17_hematologic_disorders": {
        "title": "Blood Disorders and Their Sign",
        "types": [
            {
                "name": "Acute monocytic leukemia",
                "badge": "White cell",
                "hemodynamics": "Gingival enlargement",
                "summary": "66.7% (CCP p332)."
            },
            {
                "name": "Chronic leukemia",
                "badge": "White cell",
                "hemodynamics": "Oral signs rare",
                "summary": "Avoid surgery (CCP p335; ECP p147)."
            },
            {
                "name": "Thrombocytopenic purpura",
                "badge": "Platelet",
                "hemodynamics": "Petechiae, bleeding",
                "summary": "80,000 for surgery (ECP p148)."
            },
            {
                "name": "Pernicious anemia",
                "badge": "Red cell",
                "hemodynamics": "Smooth red tongue",
                "summary": "75% (CCP p336)."
            },
            {
                "name": "Sickle cell anemia",
                "badge": "Red cell",
                "hemodynamics": "Stepladder trabeculae",
                "summary": "Infection may cause crisis (CCP p336)."
            },
            {
                "name": "Aplastic anemia",
                "badge": "Marrow",
                "hemodynamics": "Pallor, infection",
                "summary": "Neutropenia also (CCP p336)."
            }
        ]
    },
    "sys_ch17_leukocyte_antibody_disorders": {
        "title": "Leukocyte Disorders",
        "types": [
            {
                "name": "Neutropenia",
                "badge": "Number",
                "hemodynamics": "Under 1500 per microliter",
                "summary": "Severe under 500 (CCP p337)."
            },
            {
                "name": "Cyclic neutropenia",
                "badge": "Number",
                "hemodynamics": "19 to 21 days",
                "summary": "Ulcers, bone loss (ECP p146)."
            },
            {
                "name": "Agranulocytosis",
                "badge": "Number",
                "hemodynamics": "Drug idiosyncrasy",
                "summary": "Necrosis without inflammation (CCP p337)."
            },
            {
                "name": "Chediak-Higashi",
                "badge": "Killing",
                "hemodynamics": "Giant lysosomes",
                "summary": "Partial albinism (CCP p338)."
            },
            {
                "name": "LAD",
                "badge": "Adhesion",
                "hemodynamics": "CD18 lacking",
                "summary": "Begins with primary teeth (CCP p338)."
            },
            {
                "name": "Lazy leukocyte",
                "badge": "Chemotaxis",
                "hemodynamics": "Defective movement",
                "summary": "Early tooth loss (CCP p338)."
            },
            {
                "name": "Papillon-Lefevre",
                "badge": "Syndrome",
                "hemodynamics": "Palms and soles",
                "summary": "Edentulous by 15 (CCP p338)."
            }
        ]
    },
    "sys_ch17_stress_psychosomatic": {
        "title": "Paths From Stress to Breakdown",
        "types": [
            {
                "name": "Behavior",
                "badge": "Indirect",
                "hemodynamics": "Hygiene, smoking, clenching",
                "summary": "Less dental care (CCP p341)."
            },
            {
                "name": "Cortisol",
                "badge": "Hormonal",
                "hemodynamics": "ACTH to adrenal cortex",
                "summary": "Neutrophils, IgG, IgA fall (CCP p341)."
            },
            {
                "name": "Neurotransmitters",
                "badge": "Neural",
                "hemodynamics": "Substance P and others",
                "summary": "Leukocytes destroy more (CCP p341)."
            },
            {
                "name": "Self-injury",
                "badge": "Habit",
                "hemodynamics": "Fingers, objects",
                "summary": "Recession (CCP p341-p342)."
            }
        ]
    },
    "sys_ch17_nutrition": {
        "title": "Deficiency and Oral Sign",
        "types": [
            {
                "name": "Vitamin C",
                "badge": "Scurvy",
                "hemodynamics": "Swollen bleeding gingiva",
                "summary": "Collagen defect (CCP p343)."
            },
            {
                "name": "Riboflavin",
                "badge": "Ariboflavinosis",
                "hemodynamics": "Magenta tongue",
                "summary": "Angular cheilitis (CCP p343)."
            },
            {
                "name": "Niacin",
                "badge": "Pellagra",
                "hemodynamics": "NUG, glossitis",
                "summary": "Dermatitis, diarrhea, dementia (CCP p343)."
            },
            {
                "name": "Folic acid",
                "badge": "Macrocytic anemia",
                "hemodynamics": "Stomatitis",
                "summary": "Also from methotrexate (CCP p343)."
            },
            {
                "name": "Vitamin D",
                "badge": "Rickets, osteomalacia",
                "hemodynamics": "Lamina dura lost",
                "summary": "Like hyperparathyroidism (CCP p342)."
            },
            {
                "name": "Protein",
                "badge": "Hypoproteinemia",
                "hemodynamics": "Osteoporosis",
                "summary": "Less bone formed (CCP p344)."
            }
        ]
    },
    "sys_ch17_other_systemic_conditions": {
        "title": "Other Conditions and Key Sign",
        "types": [
            {
                "name": "Hyperparathyroidism",
                "badge": "Endocrine",
                "hemodynamics": "Lamina dura absent",
                "summary": "Brown tumors (CCP p330)."
            },
            {
                "name": "Hypophosphatasia",
                "badge": "Enzyme",
                "hemodynamics": "Primary incisors lost",
                "summary": "Little cementum (CCP p345)."
            },
            {
                "name": "Tetralogy of Fallot",
                "badge": "Heart",
                "hemodynamics": "Purplish red gingiva",
                "summary": "Normal after surgery (CCP p345)."
            },
            {
                "name": "Bismuth",
                "badge": "Metal",
                "hemodynamics": "Bluish black line",
                "summary": "Bismuth sulfide (CCP p346)."
            },
            {
                "name": "Lead",
                "badge": "Metal",
                "hemodynamics": "Steel gray line",
                "summary": "Burtonian line (CCP p346)."
            },
            {
                "name": "Mercury",
                "badge": "Metal",
                "hemodynamics": "Mercuric sulfide line",
                "summary": "Ptyalism (CCP p346)."
            }
        ]
    },
    "sys_ch18_periodontal_medicine_concept": {
        "title": "Levels of Evidence",
        "types": [
            {
                "name": "Case report",
                "badge": "Weakest",
                "hemodynamics": "Anecdotal",
                "summary": "Suggests further study (CCP p354)."
            },
            {
                "name": "Cross-sectional study",
                "badge": "Stronger",
                "hemodynamics": "One point in time",
                "summary": "Cannot show cause (CCP p354, p356)."
            },
            {
                "name": "Longitudinal study",
                "badge": "Stronger still",
                "hemodynamics": "Follows over time",
                "summary": "Best with controls (CCP p354)."
            },
            {
                "name": "Randomized intervention trial",
                "badge": "Strongest",
                "hemodynamics": "Changes the factor",
                "summary": "Difficult and costly (CCP p354)."
            }
        ]
    },
    "sys_ch18_cardiovascular_stroke": {
        "title": "Steps of Atherosclerosis",
        "types": [
            {
                "name": "Adhesion",
                "badge": "Step 1",
                "hemodynamics": "ICAM-1, ELAM-1, VCAM-1",
                "summary": "Raised by LPS (CCP p358)."
            },
            {
                "name": "Foam cell",
                "badge": "Step 2",
                "hemodynamics": "Oxidized LDL taken up",
                "summary": "Under the intima (CCP p358)."
            },
            {
                "name": "Cytokines",
                "badge": "Step 3",
                "hemodynamics": "IL-1, TNF-alpha, PGE2",
                "summary": "Propagate the lesion (CCP p358)."
            },
            {
                "name": "Wall thickening",
                "badge": "Step 4",
                "hemodynamics": "Growth factors",
                "summary": "Smooth muscle and collagen (CCP p358)."
            },
            {
                "name": "Plaque rupture",
                "badge": "Step 5",
                "hemodynamics": "Platelets and fibrin",
                "summary": "Thrombus, embolus (CCP p358)."
            }
        ]
    },
    "sys_ch18_glycemic_control": {
        "title": "Therapy and Glycemic Control",
        "types": [
            {
                "name": "Scaling with doxycycline",
                "badge": "14 days",
                "hemodynamics": "Better at 3 months",
                "summary": "Baseline by 6 months (CCP p361)."
            },
            {
                "name": "Mechanical therapy alone",
                "badge": "No antibiotic",
                "hemodynamics": "Usually no glycemic change",
                "summary": "Periodontium improves (CCP p361)."
            },
            {
                "name": "Doxycycline 20 mg",
                "badge": "Host modulation",
                "hemodynamics": "Lowers MMPs",
                "summary": "No antibiotic effect (CCP p361)."
            }
        ]
    },
    "sys_ch18_pregnancy_outcome": {
        "title": "Risk Figures in Pregnancy",
        "types": [
            {
                "name": "Low birth weight",
                "badge": "7.5-fold",
                "hemodynamics": "Attachment loss over 3 mm",
                "summary": "60% of sites (CCP p364)."
            },
            {
                "name": "Birth before 35 weeks",
                "badge": "5-fold",
                "hemodynamics": "Generalized periodontitis",
                "summary": "Over 1300 women (CCP p364)."
            },
            {
                "name": "Birth before 32 weeks",
                "badge": "7-fold",
                "hemodynamics": "Generalized periodontitis",
                "summary": "Same study (CCP p364)."
            },
            {
                "name": "Preeclampsia",
                "badge": "2 to 2.5-fold",
                "hemodynamics": "Hypertensive disorder",
                "summary": "5% to 10% of pregnancies (CCP p364)."
            }
        ]
    },
    "sys_ch18_respiratory_disease": {
        "title": "Respiratory Links",
        "types": [
            {
                "name": "COPD",
                "badge": "Insufficient evidence",
                "hemodynamics": "Smoking as modifier",
                "summary": "Shared neutrophil damage (CCP p364-p365)."
            },
            {
                "name": "Community pneumonia",
                "badge": "No link",
                "hemodynamics": "Aerosol or aspiration",
                "summary": "S. pneumoniae, H. influenzae (CCP p365)."
            },
            {
                "name": "Hospital pneumonia",
                "badge": "Linked",
                "hemodynamics": "Aspiration of PRPs",
                "summary": "20% to 50% die (CCP p365)."
            }
        ]
    },
    "sys_ch19_halitosis_classification_pathogenesis": {
        "title": "Types of Halitosis",
        "types": [
            {
                "name": "Physiologic",
                "badge": "Genuine",
                "hemodynamics": "Foods, morning breath",
                "summary": "No disease (CCP p370; ECP p157)."
            },
            {
                "name": "Pathologic oral",
                "badge": "Genuine",
                "hemodynamics": "Tongue, pockets",
                "summary": "85% to 90% (CCP p370; ECP p157)."
            },
            {
                "name": "Pathologic extraoral",
                "badge": "Genuine",
                "hemodynamics": "Sinus, lung, metabolism",
                "summary": "Refer (ECP p157, p159)."
            },
            {
                "name": "Pseudohalitosis",
                "badge": "Not perceived",
                "hemodynamics": "Patient complains",
                "summary": "Counseling (ECP p157)."
            },
            {
                "name": "Halitophobia",
                "badge": "Belief persists",
                "hemodynamics": "After treatment",
                "summary": "Psychologic help (ECP p157; CCP p371)."
            }
        ]
    },
    "sys_ch19_causes_of_malodor": {
        "title": "Characteristic Odors",
        "types": [
            {
                "name": "Rotten eggs",
                "badge": "Sulfur gases",
                "hemodynamics": "Oral cause",
                "summary": "Volatile sulfur compounds (CCP p375)."
            },
            {
                "name": "Rotten apples",
                "badge": "Ketones",
                "hemodynamics": "Diabetes",
                "summary": "Uncontrolled (CCP p375; ECP p157)."
            },
            {
                "name": "Dead mice, sweet",
                "badge": "Aliphatic acids",
                "hemodynamics": "Liver insufficiency",
                "summary": "Also sulfur gases (CCP p375)."
            },
            {
                "name": "Fish",
                "badge": "Trimethylamine",
                "hemodynamics": "Kidney or trimethylaminuria",
                "summary": "Rare enzyme defect (CCP p373, p375)."
            },
            {
                "name": "Acid, sweet",
                "badge": "Not stated",
                "hemodynamics": "Acute rheumatic fever",
                "summary": "Table 11.1 (ECP p157)."
            }
        ]
    },
    "sys_ch19_diagnosis_of_malodor": {
        "title": "Tests for Malodor",
        "types": [
            {
                "name": "Organoleptic",
                "badge": "Gold standard",
                "hemodynamics": "Trained judge",
                "summary": "Scale 0 to 5 (CCP p374)."
            },
            {
                "name": "Halimeter",
                "badge": "Sulfides together",
                "hemodynamics": "100 ppb or lower is normal",
                "summary": "Alcohol disturbs it (CCP p375; ECP p158)."
            },
            {
                "name": "Gas chromatography",
                "badge": "Each gas",
                "hemodynamics": "Nonoral causes",
                "summary": "OralChroma is portable (CCP p375)."
            },
            {
                "name": "BANA",
                "badge": "Trypsin-like enzyme",
                "hemodynamics": "Color change",
                "summary": "Three anaerobes (ECP p158-p159)."
            },
            {
                "name": "Chemiluminescence",
                "badge": "Mercury compound",
                "hemodynamics": "Fluorescence",
                "summary": "Very sensitive (ECP p159)."
            },
            {
                "name": "Diamond probe",
                "badge": "Sulfur sensor",
                "hemodynamics": "Pocket or tongue",
                "summary": "Michigan O tip (ECP p159)."
            }
        ]
    },
    "sys_ch19_treatment_of_malodor": {
        "title": "Treatment and Its Effect",
        "types": [
            {
                "name": "Tooth and tongue brushing",
                "badge": "Mechanical",
                "hemodynamics": "73% less gas",
                "summary": "Up to 1 hour (CCP p378)."
            },
            {
                "name": "Full-mouth disinfection",
                "badge": "Mechanical, chemical",
                "hemodynamics": "Up to 90%",
                "summary": "Organoleptic (CCP p378)."
            },
            {
                "name": "Chlorhexidine 0.2%",
                "badge": "Chemical",
                "hemodynamics": "43% less gas",
                "summary": "High substantivity (CCP p378)."
            },
            {
                "name": "Zinc chloride",
                "badge": "Conversion",
                "hemodynamics": "About 80%",
                "summary": "3 hours (CCP p379)."
            },
            {
                "name": "Mint lozenge",
                "badge": "Masking",
                "hemodynamics": "Short term",
                "summary": "No cure (CCP p380)."
            }
        ]
    },
    "dx_ch35_principles_history_first_visit": {
        "title": "Types of Periodontitis at a Glance (Table 35-1)",
        "types": [
            {
                "name": "Chronic",
                "badge": "35 years and over",
                "hemodynamics": "Slow, much calculus",
                "summary": "Very good response (CCP p581)."
            },
            {
                "name": "Aggressive",
                "badge": "20 to 35 years",
                "hemodynamics": "Rapid, no fixed pattern",
                "summary": "Variable response (CCP p581)."
            },
            {
                "name": "Prepubertal",
                "badge": "Under 11 years",
                "hemodynamics": "Primary molars and incisors",
                "summary": "Poor response (CCP p581)."
            },
            {
                "name": "Localized aggressive",
                "badge": "11 to 19 years",
                "hemodynamics": "First molars and incisors",
                "summary": "Good response (CCP p581)."
            },
            {
                "name": "Necrotizing ulcerative",
                "badge": "15 to 35 years",
                "hemodynamics": "Rapid, scanty calculus",
                "summary": "Variable response (CCP p581)."
            }
        ]
    },
    "dx_ch35_examination_of_teeth": {
        "title": "Grades of Tooth Mobility and Wasting",
        "types": [
            {
                "name": "Grade I",
                "badge": "Mobility",
                "hemodynamics": "Slightly more than normal",
                "summary": "Hold with two instruments (CCP p586)."
            },
            {
                "name": "Grade II",
                "badge": "Mobility",
                "hemodynamics": "Moderately more than normal",
                "summary": "Usually faciolingual (CCP p586)."
            },
            {
                "name": "Grade III",
                "badge": "Mobility",
                "hemodynamics": "Severe, with vertical displacement",
                "summary": "Faciolingual and mesiodistal (CCP p586)."
            },
            {
                "name": "Erosion",
                "badge": "Wasting",
                "hemodynamics": "Cervical wedge",
                "summary": "Cause unknown (CCP p584)."
            },
            {
                "name": "Abrasion",
                "badge": "Wasting",
                "hemodynamics": "Toothbrush, clasps",
                "summary": "Starts on cementum (CCP p585)."
            },
            {
                "name": "Attrition",
                "badge": "Wasting",
                "hemodynamics": "Facets",
                "summary": "Tooth contact (CCP p585)."
            },
            {
                "name": "Abfraction",
                "badge": "Wasting",
                "hemodynamics": "Tooth flexure",
                "summary": "Cervical microfractures (CCP p586)."
            }
        ]
    },
    "dx_ch35_pocket_probing_attachment": {
        "title": "What Each Clinical Measurement Tells You",
        "types": [
            {
                "name": "Probing depth",
                "badge": "Margin to probe tip",
                "hemodynamics": "0.75 N force",
                "summary": "Changes with the margin (CCP p592)."
            },
            {
                "name": "Attachment level",
                "badge": "Junction to pocket base",
                "hemodynamics": "Fixed point",
                "summary": "True destruction (CCP p593)."
            },
            {
                "name": "Bleeding on probing",
                "badge": "Recheck 30 to 60 seconds",
                "hemodynamics": "Absence means stability",
                "summary": "Early sign (CCP p593)."
            },
            {
                "name": "Recession",
                "badge": "Junction to gingival crest",
                "hemodynamics": "Add to pocket depth",
                "summary": "Measured with a probe (CCP p594)."
            },
            {
                "name": "Attached gingiva",
                "badge": "Gingiva minus pocket",
                "hemodynamics": "Stretch the lip",
                "summary": "Insufficient if margin moves (CCP p594)."
            },
            {
                "name": "Suppuration",
                "badge": "3% to 5% of sites",
                "hemodynamics": "Roll finger to crown",
                "summary": "Weak indicator alone (CCP p594)."
            }
        ]
    },
    "dx_ch35_abscess_laboratory_psr": {
        "title": "PSR Codes",
        "types": [
            {
                "name": "Code 0",
                "badge": "Band visible",
                "hemodynamics": "Healthy",
                "summary": "Preventive care (CCP p598)."
            },
            {
                "name": "Code 1",
                "badge": "Band visible",
                "hemodynamics": "Bleeding only",
                "summary": "Plaque removal, hygiene (CCP p598)."
            },
            {
                "name": "Code 2",
                "badge": "Band visible",
                "hemodynamics": "Calculus or defective margin",
                "summary": "Remove and correct (CCP p598-p599)."
            },
            {
                "name": "Code 3",
                "badge": "Band partly hidden",
                "hemodynamics": "Chart the sextant",
                "summary": "Two sextants: full mouth (CCP p599)."
            },
            {
                "name": "Code 4",
                "badge": "Band disappears",
                "hemodynamics": "Over 5.5 mm",
                "summary": "Full-mouth examination (CCP p599)."
            },
            {
                "name": "Asterisk",
                "badge": "Added to the code",
                "hemodynamics": "Furcation, mobility, mucogingival, recession",
                "summary": "3.5 mm or more (CCP p599)."
            }
        ]
    },
    "dx_ch36_normal_septa_technique": {
        "title": "Which Film for Which Purpose",
        "types": [
            {
                "name": "Periapical",
                "badge": "Long-cone paralleling",
                "hemodynamics": "Root, apex, bone",
                "summary": "Can distort crest level (CCP p602)."
            },
            {
                "name": "Bite-wing",
                "badge": "Beam at right angles",
                "hemodynamics": "Crest to junction",
                "summary": "No distortion (CCP p602)."
            },
            {
                "name": "Vertical bite-wing",
                "badge": "Severe bone loss",
                "hemodynamics": "Larger area",
                "summary": "More than two films (CCP p602)."
            },
            {
                "name": "Panoramic",
                "badge": "Survey",
                "hemodynamics": "Whole arch",
                "summary": "Underestimates minor change (ECP p324)."
            }
        ]
    },
    "dx_ch36_changes_in_periodontitis": {
        "title": "Radiographic Sequence in Periodontitis",
        "types": [
            {
                "name": "Stage 1",
                "badge": "Lamina dura",
                "hemodynamics": "Fuzzy, broken at the crest",
                "summary": "Earliest change (CCP p605)."
            },
            {
                "name": "Stage 2",
                "badge": "Wedge",
                "hemodynamics": "Apex toward the root",
                "summary": "Widened ligament (CCP p607-p608)."
            },
            {
                "name": "Stage 3",
                "badge": "Fingers",
                "hemodynamics": "Radiolucent projections",
                "summary": "Eroded trabeculae (CCP p608)."
            },
            {
                "name": "Stage 4",
                "badge": "Height",
                "hemodynamics": "Septum shortened",
                "summary": "Severe loss (CCP p608)."
            }
        ]
    },
    "dx_ch36_tfo_skeletal_disturbances": {
        "title": "Systemic Disease on the Jaw Film",
        "types": [
            {
                "name": "Hyperparathyroidism",
                "badge": "Lamina dura lost",
                "hemodynamics": "Mottling, brown tumor",
                "summary": "Reversible (CCP p614)."
            },
            {
                "name": "Paget's disease",
                "badge": "Lamina dura lost",
                "hemodynamics": "Hazy fine meshwork",
                "summary": "Or radiopaque zones (CCP p614)."
            },
            {
                "name": "Fibrous dysplasia",
                "badge": "Lamina dura lost",
                "hemodynamics": "Ground glass",
                "summary": "Enlarged spaces (CCP p614)."
            },
            {
                "name": "Osteopetrosis",
                "badge": "Dense bone",
                "hemodynamics": "Roots obscured",
                "summary": "Marble-bone disease (CCP p615)."
            },
            {
                "name": "Scleroderma",
                "badge": "Wide ligament",
                "hemodynamics": "Uniform",
                "summary": "At expense of bone (CCP p615)."
            },
            {
                "name": "Osteosarcoma",
                "badge": "Wide ligament",
                "hemodynamics": "Uniform, early",
                "summary": "Malignant (CCP p615)."
            }
        ]
    },
    "dx_ch36_panoramic_digital_radiography": {
        "title": "Digital and Special Radiographs",
        "types": [
            {
                "name": "CCD or CMOS",
                "badge": "Wired sensor",
                "hemodynamics": "Real time",
                "summary": "Moved site to site (CCP p616)."
            },
            {
                "name": "PSP plate",
                "badge": "Laser scanned",
                "hemodynamics": "Like film",
                "summary": "Stores energy (CCP p616)."
            },
            {
                "name": "Xeroradiography",
                "badge": "Selenium plate",
                "hemodynamics": "No darkroom",
                "summary": "Edge enhancement (ECP p324)."
            },
            {
                "name": "Panoramic",
                "badge": "Survey",
                "hemodynamics": "Magnification",
                "summary": "Misses minor change (ECP p324)."
            }
        ]
    },
    "dx_ch37_clinical_advances_probes": {
        "title": "Generations of Periodontal Probes",
        "types": [
            {
                "name": "First",
                "badge": "Conventional",
                "hemodynamics": "Handheld",
                "summary": "Marquis, UNC-15, WHO (ECP p322)."
            },
            {
                "name": "Second",
                "badge": "Pressure sensitive",
                "hemodynamics": "Controlled force",
                "summary": "Yeaple, Hunton (ECP p322)."
            },
            {
                "name": "Third",
                "badge": "Computerized",
                "hemodynamics": "Stored data",
                "summary": "Florida, Foster-Miller (ECP p322; CCP p623)."
            },
            {
                "name": "Fourth",
                "badge": "Three-dimensional",
                "hemodynamics": "Sequential positions",
                "summary": "Under development (ECP p322)."
            },
            {
                "name": "Fifth",
                "badge": "Ultrasound added",
                "hemodynamics": "Noninvasive",
                "summary": "Watts, 2000 (ECP p322)."
            }
        ]
    },
    "dx_ch37_radiographic_advances": {
        "title": "Advanced Imaging Methods",
        "types": [
            {
                "name": "Subtraction",
                "badge": "Two digital films",
                "hemodynamics": "Light gain, dark loss",
                "summary": "Needs identical alignment (CCP p625-p626)."
            },
            {
                "name": "CADIA",
                "badge": "Video camera",
                "hemodynamics": "Gray levels",
                "summary": "More sensitive (CCP p627)."
            },
            {
                "name": "Iodine-125",
                "badge": "Gamma beam",
                "hemodynamics": "Bone mass",
                "summary": "Poor posteriorly (ECP p325)."
            },
            {
                "name": "Photodensitometry",
                "badge": "Aluminum scale",
                "hemodynamics": "Furcations",
                "summary": "Density of film (ECP p325)."
            },
            {
                "name": "CT",
                "badge": "Three planes",
                "hemodynamics": "Osseous defects",
                "summary": "Three-dimensional (ECP p325)."
            },
            {
                "name": "Bone scan",
                "badge": "Diphosphonate",
                "hemodynamics": "Metabolism",
                "summary": "Earliest stage (ECP p325)."
            }
        ]
    },
    "dx_ch37_microbiologic_analysis": {
        "title": "Microbiologic Tests",
        "types": [
            {
                "name": "Culture",
                "badge": "Gold standard",
                "hemodynamics": "Live bacteria only",
                "summary": "Tests antibiotics (CCP p629)."
            },
            {
                "name": "Microscopy",
                "badge": "Morphotypes",
                "hemodynamics": "Motility",
                "summary": "No species (CCP p630)."
            },
            {
                "name": "Immunofluorescence",
                "badge": "Labeled antibody",
                "hemodynamics": "No live cells needed",
                "summary": "82% to 100% sensitive (CCP p631)."
            },
            {
                "name": "ELISA",
                "badge": "Enzyme color",
                "hemodynamics": "Serum antibodies",
                "summary": "Evalusite is chairside (CCP p631)."
            },
            {
                "name": "Latex",
                "badge": "Clumping",
                "hemodynamics": "2 to 5 minutes",
                "summary": "Research only (CCP p631)."
            },
            {
                "name": "BANA",
                "badge": "Trypsinlike enzyme",
                "hemodynamics": "Orange red",
                "summary": "Group test (CCP p631)."
            }
        ]
    },
    "dx_ch37_molecular_techniques": {
        "title": "Molecular Tests",
        "types": [
            {
                "name": "Whole genomic probe",
                "badge": "DMDx, Omnigene",
                "hemodynamics": "Cross-reaction",
                "summary": "96% and 86% for one species (CCP p632)."
            },
            {
                "name": "Oligonucleotide probe",
                "badge": "20 to 30 bases",
                "hemodynamics": "16S rRNA gene",
                "summary": "More specific (CCP p632-p633)."
            },
            {
                "name": "Checkerboard",
                "badge": "40 species",
                "hemodynamics": "10,000 cells",
                "summary": "Research tool (CCP p633)."
            },
            {
                "name": "Standard PCR",
                "badge": "Presence only",
                "hemodynamics": "25 to 100 cells",
                "summary": "Qualitative (CCP p635)."
            },
            {
                "name": "Real-time PCR",
                "badge": "Quantity",
                "hemodynamics": "Fluorescence",
                "summary": "Expensive (CCP p635)."
            }
        ]
    },
    "dx_ch37_host_response_markers": {
        "title": "Host Markers in GCF",
        "types": [
            {
                "name": "AST",
                "badge": "Dead cells",
                "hemodynamics": "Periogard",
                "summary": "Not specific to loss (CCP p637)."
            },
            {
                "name": "Elastase",
                "badge": "Neutrophil granules",
                "hemodynamics": "Periocheck",
                "summary": "Short-term value (CCP p637)."
            },
            {
                "name": "Beta-glucuronidase",
                "badge": "Neutrophil granules",
                "hemodynamics": "Risk of loss",
                "summary": "Two studies (CCP p637)."
            },
            {
                "name": "MMP-8",
                "badge": "Collagenase-2",
                "hemodynamics": "Chairside stick",
                "summary": "Falls after therapy (CCP p638)."
            },
            {
                "name": "PGE2",
                "badge": "Mediator",
                "hemodynamics": "Active phases",
                "summary": "Fivefold (CCP p637; ECP p329)."
            },
            {
                "name": "Hydroxyproline",
                "badge": "Breakdown product",
                "hemodynamics": "Collagen",
                "summary": "Raised (CCP p638)."
            }
        ]
    },
    "dx_ch38_terminology_risk_factors": {
        "title": "Categories of Risk",
        "types": [
            {
                "name": "Risk factor",
                "badge": "Longitudinal",
                "hemodynamics": "Modifiable",
                "summary": "Smoking, diabetes (CCP p642-p643)."
            },
            {
                "name": "Risk determinant",
                "badge": "Background",
                "hemodynamics": "Not modifiable",
                "summary": "Age, gender, genetics (CCP p642-p643)."
            },
            {
                "name": "Risk indicator",
                "badge": "Cross-sectional",
                "hemodynamics": "Putative",
                "summary": "HIV, osteoporosis (CCP p642-p643)."
            },
            {
                "name": "Risk marker",
                "badge": "Predictor",
                "hemodynamics": "Not a cause",
                "summary": "Bleeding, past disease (CCP p642-p643)."
            }
        ]
    },
    "dx_ch38_determinants_clinical_assessment": {
        "title": "Evidence on Each Risk Element",
        "types": [
            {
                "name": "Genetics",
                "badge": "Determinant",
                "hemodynamics": "IL-1, IgG2",
                "summary": "One of several changes (CCP p644)."
            },
            {
                "name": "Age",
                "badge": "Determinant",
                "hemodynamics": "Cumulative exposure",
                "summary": "Not inevitable (CCP p644)."
            },
            {
                "name": "Stress",
                "badge": "Determinant",
                "hemodynamics": "Coping",
                "summary": "Text calls it putative (CCP p645)."
            },
            {
                "name": "HIV/AIDS",
                "badge": "Indicator",
                "hemodynamics": "Immune dysfunction",
                "summary": "Not conclusive (CCP p645)."
            },
            {
                "name": "Osteoporosis",
                "badge": "Indicator",
                "hemodynamics": "Bone mass",
                "summary": "Aggravates (CCP p645)."
            },
            {
                "name": "Bleeding",
                "badge": "Marker",
                "hemodynamics": "With depth",
                "summary": "Excellent predictor (CCP p645)."
            }
        ]
    },
    "dx_ch39_levels_of_significance": {
        "title": "The Four Levels",
        "types": [
            {
                "name": "Level 1",
                "badge": "Tangible",
                "hemodynamics": "Large",
                "summary": "Vitamin C for scurvy (CCP p650-p651)."
            },
            {
                "name": "Level 2",
                "badge": "Tangible",
                "hemodynamics": "Small",
                "summary": "Penciclovir cream (CCP p651)."
            },
            {
                "name": "Level 3",
                "badge": "Intangible",
                "hemodynamics": "Large",
                "summary": "HAART lowering viral load (CCP p651)."
            },
            {
                "name": "Level 4",
                "badge": "Intangible",
                "hemodynamics": "Small",
                "summary": "Small pocket reduction (CCP p652)."
            }
        ]
    },
    "dx_ch40_types_overall_individual": {
        "title": "Types of Prognosis",
        "types": [
            {
                "name": "Excellent",
                "badge": "No bone loss",
                "hemodynamics": "No furcation listed",
                "summary": "All favorable (CCP p654)."
            },
            {
                "name": "Good",
                "badge": "Adequate bone",
                "hemodynamics": "Systemic factors controlled",
                "summary": "Maintainable (CCP p654)."
            },
            {
                "name": "Fair",
                "badge": "Some mobility",
                "hemodynamics": "Grade I",
                "summary": "Acceptable cooperation (CCP p654)."
            },
            {
                "name": "Poor",
                "badge": "Moderate to advanced loss",
                "hemodynamics": "Grade I and II",
                "summary": "Doubtful cooperation (CCP p654-p655)."
            },
            {
                "name": "Questionable",
                "badge": "Advanced loss",
                "hemodynamics": "Grade II and III",
                "summary": "Inaccessible areas (CCP p655)."
            },
            {
                "name": "Hopeless",
                "badge": "Advanced loss",
                "hemodynamics": "Extraction",
                "summary": "Uncontrolled factors (CCP p655)."
            }
        ]
    },
    "dx_ch40_factors_in_prognosis": {
        "title": "Anatomic Factors in Numbers",
        "types": [
            {
                "name": "Enamel projection",
                "badge": "28.6% and 17%",
                "hemodynamics": "Furcation",
                "summary": "Blocks attachment (CCP p659)."
            },
            {
                "name": "Enamel pearl",
                "badge": "1.1% to 5.7%",
                "hemodynamics": "Maxillary third molar",
                "summary": "Round (CCP p659)."
            },
            {
                "name": "Bifurcation ridge",
                "badge": "73%",
                "hemodynamics": "Mandibular first molar",
                "summary": "Mesial to distal (CCP p659)."
            },
            {
                "name": "Palatogingival groove",
                "badge": "5.6%",
                "hemodynamics": "Maxillary lateral",
                "summary": "Plaque trap (CCP p660)."
            },
            {
                "name": "Furcation entrance",
                "badge": "58%",
                "hemodynamics": "First molars",
                "summary": "Narrower than a curette (CCP p660)."
            }
        ]
    },
    "dx_ch40_diagnosis_and_prognosis": {
        "title": "Diagnosis and Expected Prognosis",
        "types": [
            {
                "name": "Plaque gingivitis",
                "badge": "Good",
                "hemodynamics": "Cooperation",
                "summary": "Reversible (CCP p662)."
            },
            {
                "name": "Chronic, moderate",
                "badge": "Good",
                "hemodynamics": "Local factors",
                "summary": "Control inflammation (CCP p663)."
            },
            {
                "name": "Localized aggressive",
                "badge": "Excellent if early",
                "hemodynamics": "Antibiotics",
                "summary": "Strong antibody (CCP p663)."
            },
            {
                "name": "Generalized aggressive",
                "badge": "Fair to questionable",
                "hemodynamics": "Poor antibody",
                "summary": "Under 30 (CCP p663)."
            },
            {
                "name": "Systemic disease",
                "badge": "Fair to poor",
                "hemodynamics": "Host defect",
                "summary": "Treat the disease (CCP p663)."
            },
            {
                "name": "NUG",
                "badge": "Good",
                "hemodynamics": "Secondary factors",
                "summary": "Fair if repeated (CCP p664)."
            }
        ]
    },
    "dx_ch41_plan_extract_or_preserve": {
        "title": "Tooth Decisions",
        "types": [
            {
                "name": "Retain",
                "badge": "Minimal doubt",
                "hemodynamics": "Wide safety margin",
                "summary": "Basis of the plan (CCP p666-p667)."
            },
            {
                "name": "Retain temporarily",
                "badge": "Posterior stops",
                "hemodynamics": "Until replaced",
                "summary": "Also anterior esthetics (CCP p667)."
            },
            {
                "name": "Extract",
                "badge": "Painful mobility",
                "hemodynamics": "Acute abscess",
                "summary": "No use in plan (CCP p667)."
            }
        ]
    },
    "dx_ch41_phases_and_sequence": {
        "title": "Phases of Therapy",
        "types": [
            {
                "name": "Preliminary",
                "badge": "Emergencies",
                "hemodynamics": "Hopeless teeth",
                "summary": "First (CCP p668)."
            },
            {
                "name": "Phase I",
                "badge": "Etiotropic",
                "hemodynamics": "Scaling, plaque control",
                "summary": "Stops progression (CCP p667-p668)."
            },
            {
                "name": "Phase IV",
                "badge": "Maintenance",
                "hemodynamics": "Recall",
                "summary": "Starts right after Phase I (CCP p667)."
            },
            {
                "name": "Phase II",
                "badge": "Surgical",
                "hemodynamics": "Flaps, implants",
                "summary": "From maintenance (CCP p667-p668)."
            },
            {
                "name": "Phase III",
                "badge": "Restorative",
                "hemodynamics": "Final prosthesis",
                "summary": "After surgery (CCP p667-p668)."
            }
        ]
    },
    "dx_ch42_objectives_and_healing_factors": {
        "title": "Factors in Healing",
        "types": [
            {
                "name": "Plaque",
                "badge": "Local",
                "hemodynamics": "Delays",
                "summary": "Commonest deterrent (CCP p672)."
            },
            {
                "name": "Debridement",
                "badge": "Local",
                "hemodynamics": "Improves",
                "summary": "With immobilization (CCP p672)."
            },
            {
                "name": "Diabetes",
                "badge": "Systemic",
                "hemodynamics": "Delays",
                "summary": "Also infections (CCP p672)."
            },
            {
                "name": "Cortisone",
                "badge": "Hormone",
                "hemodynamics": "Delays",
                "summary": "Less collagen (CCP p672)."
            },
            {
                "name": "Vitamin C",
                "badge": "Nutrient",
                "hemodynamics": "Needed",
                "summary": "Also protein (CCP p672)."
            }
        ]
    },
    "dx_ch42_regeneration_repair_attachment": {
        "title": "Who Reaches the Root First",
        "types": [
            {
                "name": "Epithelium",
                "badge": "Fastest",
                "hemodynamics": "Long junctional epithelium",
                "summary": "No new fibers (CCP p674)."
            },
            {
                "name": "Connective tissue",
                "badge": "Parallel fibers",
                "hemodynamics": "No cementum attachment",
                "summary": "Bone remodels (CCP p674)."
            },
            {
                "name": "Bone",
                "badge": "Resorption",
                "hemodynamics": "Ankylosis",
                "summary": "Unwanted (CCP p674)."
            },
            {
                "name": "Ligament",
                "badge": "New cementum",
                "hemodynamics": "New ligament",
                "summary": "The key, Melcher (CCP p674)."
            }
        ]
    },
    "emerg_ch43_puberty_menses": {
        "title": "Life Stage Effects I",
        "types": [
            {
                "name": "Puberty",
                "badge": "Ages 11 to 14",
                "hemodynamics": "P. intermedia, Capnocytophaga",
                "summary": "Hyperplastic gingivitis without more plaque (CCP p676-p677)."
            },
            {
                "name": "Follicular phase",
                "badge": "Estradiol rises",
                "hemodynamics": "Peak 2 days before ovulation",
                "summary": "Indices higher at ovulation (CCP p677-p678)."
            },
            {
                "name": "Luteal phase",
                "badge": "Progesterone 10 ng/ml",
                "hemodynamics": "Permeable vessels",
                "summary": "Aphthae, herpes, candida, reflux (CCP p677-p678)."
            },
            {
                "name": "Premenstrual syndrome",
                "badge": "7 to 10 days before",
                "hemodynamics": "Low serotonin, GABA",
                "summary": "Gag reflex, pain sensitivity (CCP p678)."
            }
        ]
    },
    "emerg_ch43_pregnancy_manifestations": {
        "title": "Mechanisms in Pregnancy",
        "types": [
            {
                "name": "Plaque change",
                "badge": "P. intermedia 2.2% to 10.1%",
                "hemodynamics": "Hormone replaces vitamin K",
                "summary": "Second trimester bleeding without more plaque (CCP p680)."
            },
            {
                "name": "Immune change",
                "badge": "Lower CD4/CD8",
                "hemodynamics": "PMN chemotaxis falls",
                "summary": "Fetus tolerated as an allograft (CCP p680)."
            },
            {
                "name": "Hormone level",
                "badge": "Progesterone 100 ng/ml",
                "hemodynamics": "Estradiol 30 times",
                "summary": "Edema, bleeding, folate loss (CCP p681)."
            }
        ]
    },
    "emerg_ch43_pregnancy_management": {
        "title": "Trimester Guide",
        "types": [
            {
                "name": "First trimester",
                "badge": "Organogenesis",
                "hemodynamics": "Plaque control only",
                "summary": "Avoid elective care (CCP p682)."
            },
            {
                "name": "Second trimester",
                "badge": "Safest",
                "hemodynamics": "Control active disease",
                "summary": "Routine care (CCP p682)."
            },
            {
                "name": "Late third trimester",
                "badge": "Premature delivery hazard",
                "hemodynamics": "Supine hypotension",
                "summary": "Avoid long chair time (CCP p682)."
            },
            {
                "name": "Postpartum",
                "badge": "After delivery",
                "hemodynamics": "Major surgery",
                "summary": "Drugs just after nursing (CCP p682-p683)."
            }
        ]
    },
    "emerg_ch43_contraceptives_menopause": {
        "title": "Life Stage Effects II",
        "types": [
            {
                "name": "Oral contraceptives",
                "badge": "Chronic inflammation",
                "hemodynamics": "Bacteroides 16-fold",
                "summary": "Ask, inform, control plaque (CCP p683-p684)."
            },
            {
                "name": "Perimenopause",
                "badge": "FSH and LH rise",
                "hemodynamics": "Sporadic ovulation",
                "summary": "Hormones fluctuate (CCP p685)."
            },
            {
                "name": "Menopause",
                "badge": "Estrogen deficiency",
                "hemodynamics": "Less collagen",
                "summary": "Thin mucosa, recession, burning (CCP p686)."
            },
            {
                "name": "Osteoporosis",
                "badge": "Low bone mass",
                "hemodynamics": "Fracture risk",
                "summary": "Calcium 1500 mg/day without estrogen (CCP p686)."
            }
        ]
    },
    "emerg_ch44_cardiovascular": {
        "title": "Cardiovascular Conditions",
        "types": [
            {
                "name": "Hypertension",
                "badge": "Limit 180/110",
                "hemodynamics": "Epinephrine 1:100,000 or weaker",
                "summary": "Afternoon, low stress (CCP p691-p692)."
            },
            {
                "name": "Angina",
                "badge": "Nitroglycerin 0.3 to 0.6 mg",
                "hemodynamics": "Unstable: emergencies only",
                "summary": "Three tablets, then hospital (CCP p693-p694)."
            },
            {
                "name": "Myocardial infarction",
                "badge": "6 months",
                "hemodynamics": "Peak early mortality",
                "summary": "Then as stable angina (CCP p694)."
            },
            {
                "name": "Heart failure",
                "badge": "Orthopnea",
                "hemodynamics": "Ventricular arrhythmia",
                "summary": "Upright chair, oxygen (CCP p694)."
            },
            {
                "name": "Stroke",
                "badge": "6 months",
                "hemodynamics": "Anticoagulants",
                "summary": "Treat infection aggressively (CCP p696-p697)."
            }
        ]
    },
    "emerg_ch44_endocarditis_prophylaxis": {
        "title": "Prophylaxis Regimens",
        "types": [
            {
                "name": "Standard oral",
                "badge": "Amoxicillin 2.0 g",
                "hemodynamics": "1 hour before",
                "summary": "First choice (CCP p696)."
            },
            {
                "name": "Allergic",
                "badge": "Clindamycin 600 mg",
                "hemodynamics": "Azithromycin 500 mg",
                "summary": "1 hour before (CCP p696)."
            },
            {
                "name": "Cannot swallow",
                "badge": "Ampicillin 2.0 g",
                "hemodynamics": "IM or IV",
                "summary": "Within 30 minutes (CCP p696)."
            },
            {
                "name": "Allergic, cannot swallow",
                "badge": "Clindamycin 600 mg IV",
                "hemodynamics": "Cefazolin 1.0 g",
                "summary": "Within 30 minutes (CCP p696)."
            }
        ]
    },
    "emerg_ch44_diabetes_management": {
        "title": "Insulin Types",
        "types": [
            {
                "name": "Rapid",
                "badge": "Lispro, aspart",
                "hemodynamics": "Peak 30 to 90 min",
                "summary": "Onset 15 minutes (CCP p699)."
            },
            {
                "name": "Short",
                "badge": "Regular",
                "hemodynamics": "Peak 2 to 3 h",
                "summary": "Onset 30 to 60 minutes (CCP p699)."
            },
            {
                "name": "Intermediate",
                "badge": "NPH, lente",
                "hemodynamics": "Peak 4 to 12 h",
                "summary": "Onset 2 to 4 hours (CCP p699)."
            },
            {
                "name": "Long",
                "badge": "Ultralente, glargine",
                "hemodynamics": "12 to 16 h or none",
                "summary": "Lasts over 20 hours (CCP p699)."
            }
        ]
    },
    "emerg_ch44_endocrine_renal_liver_lung": {
        "title": "System by System",
        "types": [
            {
                "name": "Thyrotoxicosis",
                "badge": "No treatment",
                "hemodynamics": "No epinephrine",
                "summary": "Stabilize first (CCP p700)."
            },
            {
                "name": "Adrenal crisis",
                "badge": "Hydrocortisone 100 mg",
                "hemodynamics": "Supine, oxygen",
                "summary": "Rare but serious (CCP p700-p701)."
            },
            {
                "name": "Hemodialysis",
                "badge": "Day after",
                "hemodynamics": "Heparin gone",
                "summary": "Protect the shunt (CCP p701-p702)."
            },
            {
                "name": "Liver disease",
                "badge": "PT and PTT",
                "hemodynamics": "Fewer clotting factors",
                "summary": "Screen hepatitis B and C (CCP p702)."
            },
            {
                "name": "Lung disease",
                "badge": "No bilateral block",
                "hemodynamics": "Keep airway clear",
                "summary": "Inhaler at hand (CCP p702)."
            }
        ]
    },
    "emerg_ch44_cancer_leukemia": {
        "title": "Cancer Care Timing",
        "types": [
            {
                "name": "Before radiation",
                "badge": "Extract 2 weeks earlier",
                "hemodynamics": "Primary closure",
                "summary": "Decide on doubtful teeth (CCP p704)."
            },
            {
                "name": "During radiation",
                "badge": "Weekly prophylaxis",
                "hemodynamics": "Fluoride trays",
                "summary": "Unless mucositis (CCP p704)."
            },
            {
                "name": "After radiation",
                "badge": "No flaps or extraction",
                "hemodynamics": "ORN lifelong",
                "summary": "3-month recall (CCP p703-p704)."
            },
            {
                "name": "Chemotherapy",
                "badge": "Day before cycle",
                "hemodynamics": "White cells over 2000",
                "summary": "Ask the oncologist (CCP p703)."
            },
            {
                "name": "Leukemia",
                "badge": "10 days before drugs",
                "hemodynamics": "Antibiotic cover",
                "summary": "Acute: emergencies only (CCP p708)."
            }
        ]
    },
    "emerg_ch44_hemorrhagic_disorders": {
        "title": "Bleeding Limits",
        "types": [
            {
                "name": "Scaling",
                "badge": "INR under 3.0",
                "hemodynamics": "Platelets over 60,000",
                "summary": "Infiltration allowed (CCP p707-p708)."
            },
            {
                "name": "Minor surgery",
                "badge": "INR under 2.0 to 2.5",
                "hemodynamics": "Platelets over 80,000",
                "summary": "Block, simple extraction (CCP p707-p708)."
            },
            {
                "name": "Complex surgery",
                "badge": "INR under 1.5 to 2.0",
                "hemodynamics": "Platelets over 80,000",
                "summary": "Physician first (CCP p707-p708)."
            },
            {
                "name": "Hemophilia A",
                "badge": "Factor VIII 30%",
                "hemodynamics": "PTT prolonged",
                "summary": "DDAVP or concentrate (CCP p705-p707)."
            }
        ]
    },
    "emerg_ch44_infectious_diseases": {
        "title": "Hepatitis Viruses",
        "types": [
            {
                "name": "A and E",
                "badge": "Fecal-oral",
                "hemodynamics": "Never chronic",
                "summary": "Recovered: routine care (CCP p709-p711)."
            },
            {
                "name": "B",
                "badge": "50 to 160 days",
                "hemodynamics": "Adults 5% to 10% chronic",
                "summary": "Vaccine, immune globulin (CCP p709-p711)."
            },
            {
                "name": "C",
                "badge": "85% chronic",
                "hemodynamics": "No vaccine",
                "summary": "Cirrhosis, carcinoma (CCP p709-p710)."
            },
            {
                "name": "D",
                "badge": "Needs B",
                "hemodynamics": "Over 70% chronic in carriers",
                "summary": "HBV vaccine protects (CCP p709-p710)."
            }
        ]
    },
    "emerg_ch45_aging_periodontium": {
        "title": "Tissue Changes with Age",
        "types": [
            {
                "name": "Epithelium",
                "badge": "Thin",
                "hemodynamics": "Less keratin",
                "summary": "Slower renewal from fewer progenitor cells (CCP p716)."
            },
            {
                "name": "Ligament",
                "badge": "Fewer fibers",
                "hemodynamics": "Less vascular",
                "summary": "Elasticity and mucopolysaccharides fall (CCP p716)."
            },
            {
                "name": "Bone",
                "badge": "Less dense",
                "hemodynamics": "Less vascular",
                "summary": "Resorption increases (CCP p716)."
            },
            {
                "name": "Cementum",
                "badge": "Thicker",
                "hemodynamics": "Exception",
                "summary": "The one tissue that gains (CCP p716)."
            }
        ]
    },
    "emerg_ch45_older_adult_status": {
        "title": "Functional Categories",
        "types": [
            {
                "name": "Functionally independent",
                "badge": "Little or no help",
                "hemodynamics": "Majority",
                "summary": "Uses dental services like younger adults (CCP p718)."
            },
            {
                "name": "Frail",
                "badge": "Some help",
                "hemodynamics": "Homebound included",
                "summary": "Bathing, dressing and transport are limited (CCP p718)."
            },
            {
                "name": "Functionally dependent",
                "badge": "Total help",
                "hemodynamics": "Institutional care",
                "summary": "Depends on others for basic activities (CCP p718)."
            }
        ]
    },
    "emerg_ch45_xerostomia_assessment": {
        "title": "Dry Mouth and Candida",
        "types": [
            {
                "name": "Normal flow",
                "badge": "0.5-1.2 ml/min",
                "hemodynamics": "Unstimulated",
                "summary": "Stimulated 1.0-2.0 (CCP p727)."
            },
            {
                "name": "Xerostomia",
                "badge": "0.0-0.2 ml/min",
                "hemodynamics": "Drugs, radiation",
                "summary": "Caries, candidiasis, dysphagia (CCP p724-p727)."
            },
            {
                "name": "Pseudomembranous",
                "badge": "White, wipes off",
                "hemodynamics": "HIV, diabetes",
                "summary": "Leaves erythema (CCP p724)."
            },
            {
                "name": "Chronic atrophic",
                "badge": "Red under denture",
                "hemodynamics": "Poor hygiene",
                "summary": "Angular cheilitis may coexist (CCP p724)."
            }
        ]
    },
    "emerg_ch45_treatment_prevention": {
        "title": "Choosing Care in Older Adults",
        "types": [
            {
                "name": "Healthy, good hygiene",
                "badge": "Nonsurgical first",
                "hemodynamics": "Surgery allowed",
                "summary": "Implants are reliable (CCP p729)."
            },
            {
                "name": "Frail or dependent",
                "badge": "Palliative supportive care",
                "hemodynamics": "Caregiver training",
                "summary": "Comfort and function lead (CCP p729)."
            },
            {
                "name": "Dry mouth",
                "badge": "Fluoride, substitutes, xylitol",
                "hemodynamics": "Avoid alcohol rinses",
                "summary": "Root caries risk (CCP p730)."
            },
            {
                "name": "Smoker or drinker",
                "badge": "Ask, advise, assist, arrange",
                "hemodynamics": "CAGE score 2",
                "summary": "Refer for support (CCP p730)."
            }
        ]
    },
    "emerg_ch46_aggressive_surgical": {
        "title": "Surgical Choice",
        "types": [
            {
                "name": "Vertical, many walls",
                "badge": "Regenerate",
                "hemodynamics": "Graft or membrane",
                "summary": "80% fill in one case report (CCP p735)."
            },
            {
                "name": "Healthy neighbor",
                "badge": "Resection limited",
                "hemodynamics": "Height discrepancy",
                "summary": "Accept a less than ideal result (CCP p735)."
            },
            {
                "name": "Horizontal, mobile",
                "badge": "Nonsurgical",
                "hemodynamics": "Surgery raises mobility",
                "summary": "Weigh risk and benefit (CCP p735)."
            },
            {
                "name": "Hopeless tooth",
                "badge": "Extract early",
                "hemodynamics": "Keeps bone",
                "summary": "Plan an implant (CCP p740)."
            }
        ]
    },
    "emerg_ch46_aggressive_antimicrobials": {
        "title": "Antibiotic by Flora",
        "types": [
            {
                "name": "Gram-positive",
                "badge": "Amoxicillin-clavulanate",
                "hemodynamics": "Augmentin",
                "summary": "Refractory cases too (CCP p739, p741)."
            },
            {
                "name": "A. actinomycetemcomitans",
                "badge": "Metronidazole-amoxicillin",
                "hemodynamics": "Tetracycline",
                "summary": "Combination if resistant (CCP p738-p739)."
            },
            {
                "name": "Pseudomonads, enteric rods",
                "badge": "Ciprofloxacin",
                "hemodynamics": "With metronidazole",
                "summary": "Nonoral organisms (CCP p739, p742)."
            },
            {
                "name": "P. gingivalis",
                "badge": "Azithromycin",
                "hemodynamics": "Tetracycline",
                "summary": "Also in refractory disease (CCP p739, p742)."
            }
        ]
    },
    "emerg_ch46_restorative_maintenance": {
        "title": "Maintenance Guide",
        "types": [
            {
                "name": "Stable, early",
                "badge": "Up to 3 months",
                "hemodynamics": "Full visit protocol",
                "summary": "No signs, no pathogens (CCP p740)."
            },
            {
                "name": "Active",
                "badge": "3 to 4 weeks",
                "hemodynamics": "Retreat",
                "summary": "Microbial test if it persists (CCP p741)."
            },
            {
                "name": "Young patient",
                "badge": "More often",
                "hemodynamics": "Faster disease",
                "summary": "Adjust with control (CCP p741)."
            }
        ]
    },
    "emerg_ch46_refractory_nup_treatment": {
        "title": "Nonresponding Case",
        "types": [
            {
                "name": "Calculus left",
                "badge": "Retreat",
                "hemodynamics": "Inspect roots",
                "summary": "First condition to rule out (CCP p741)."
            },
            {
                "name": "Plaque",
                "badge": "Reinforce hygiene",
                "hemodynamics": "Compliance",
                "summary": "Essential to success (CCP p741)."
            },
            {
                "name": "Pulp infection",
                "badge": "Endodontic care",
                "hemodynamics": "Localized recurrence",
                "summary": "Rule out early (CCP p741)."
            },
            {
                "name": "True refractory",
                "badge": "Antibiotic, culture",
                "hemodynamics": "Physician",
                "summary": "Diabetes or immune defect (CCP p742)."
            }
        ]
    },
    "emerg_ch47_nug_treatment_visits": {
        "title": "NUG Visit Guide",
        "types": [
            {
                "name": "First visit",
                "badge": "Swab, ultrasonic",
                "hemodynamics": "Superficial only",
                "summary": "No curettage, no surgery (CCP p747)."
            },
            {
                "name": "Second visit",
                "badge": "1-2 days",
                "hemodynamics": "Gentle scaling",
                "summary": "No pseudomembrane now (CCP p747)."
            },
            {
                "name": "Third visit",
                "badge": "About 5 days later",
                "hemodynamics": "Root planing",
                "summary": "Stop peroxide, teach plaque control (CCP p747)."
            },
            {
                "name": "Surgery",
                "badge": "After 4 weeks",
                "hemodynamics": "Symptom free",
                "summary": "Antibiotic cover if an emergency (CCP p747)."
            }
        ]
    },
    "emerg_ch47_nug_healing_recurrence": {
        "title": "Recurrent NUG Review",
        "types": [
            {
                "name": "Wrong diagnosis",
                "badge": "Look for skin lesions",
                "hemodynamics": "Biopsy",
                "summary": "Desquamative gingivitis (CCP p750)."
            },
            {
                "name": "Systemic disease",
                "badge": "HIV, lymphoproliferative",
                "hemodynamics": "Physician",
                "summary": "Counsel on testing (CCP p750)."
            },
            {
                "name": "Local factors",
                "badge": "Calculus, pockets",
                "hemodynamics": "Third molar flap",
                "summary": "Finish the treatment (CCP p750)."
            },
            {
                "name": "Compliance",
                "badge": "Tobacco, stress, diet",
                "hemodynamics": "Counsel, refer",
                "summary": "Check plaque control (CCP p750)."
            }
        ]
    },
    "emerg_ch47_pericoronitis_treatment": {
        "title": "Pericoronal Flap Decisions",
        "types": [
            {
                "name": "Mild, acute",
                "badge": "Flush, lift, clean",
                "hemodynamics": "Warm water",
                "summary": "Review occlusion (CCP p750)."
            },
            {
                "name": "Fluctuant",
                "badge": "Incise front to back",
                "hemodynamics": "No. 15 blade",
                "summary": "Gauze wick in ECP (CCP p750; ECP p237)."
            },
            {
                "name": "Severe or toxic",
                "badge": "Add antibiotic",
                "hemodynamics": "Watch spread",
                "summary": "Diffuse infiltration (CCP p750)."
            },
            {
                "name": "Settled",
                "badge": "Retain or extract",
                "hemodynamics": "Eruption outlook",
                "summary": "Excise flap with distal tissue (CCP p750-p751)."
            }
        ]
    },
    "emerg_ch47_herpetic_treatment": {
        "title": "Herpetic Gingivostomatitis Plan",
        "types": [
            {
                "name": "Within 3 days",
                "badge": "Acyclovir 15 mg/kg",
                "hemodynamics": "Five times, 7 days",
                "summary": "Plus palliative care (CCP p751)."
            },
            {
                "name": "After 3 days",
                "badge": "Palliative care",
                "hemodynamics": "NSAID, fluids and food",
                "summary": "Acyclovir of limited value (CCP p751)."
            },
            {
                "name": "Immunocompromised",
                "badge": "Watch infection",
                "hemodynamics": "Antibiotic sometimes",
                "summary": "Physician involved (CCP p751)."
            },
            {
                "name": "Beyond 2 weeks",
                "badge": "Refer",
                "hemodynamics": "Medical consultation",
                "summary": "Unusual course (CCP p751)."
            }
        ]
    },
    "emerg_ch48_abscess_classification": {
        "title": "Types of Abscess",
        "types": [
            {
                "name": "Gingival",
                "badge": "Margin or papilla",
                "hemodynamics": "Foreign body",
                "summary": "Red, smooth, fluctuant (CCP p754)."
            },
            {
                "name": "Periodontal",
                "badge": "Beside a pocket",
                "hemodynamics": "Residual calculus",
                "summary": "Bone may be destroyed (CCP p754)."
            },
            {
                "name": "Pericoronal",
                "badge": "Operculum",
                "hemodynamics": "Lower third molar",
                "summary": "Plaque, food, trauma (CCP p754)."
            },
            {
                "name": "Chronic",
                "badge": "Fistulous tract",
                "hemodynamics": "Dull or no pain",
                "summary": "Intermittent exudate (CCP p757)."
            }
        ]
    },
    "emerg_ch48_abscess_differential": {
        "title": "Tell Them Apart",
        "types": [
            {
                "name": "Vital, wide pocket",
                "badge": "Periodontal",
                "hemodynamics": "Angular bone loss",
                "summary": "Pain localized (CCP p757)."
            },
            {
                "name": "Nonvital, narrow tract",
                "badge": "Pulpal",
                "hemodynamics": "Apical swelling",
                "summary": "Pain hard to localize (CCP p757)."
            },
            {
                "name": "Healthy site, sudden",
                "badge": "Gingival",
                "hemodynamics": "Foreign object",
                "summary": "No bone loss (ECP p214)."
            },
            {
                "name": "Fistula, odd findings",
                "badge": "Fracture or perforation",
                "hemodynamics": "Probe and flap",
                "summary": "Look for a crack (CCP p756-p757)."
            }
        ]
    },
    "emerg_ch48_acute_abscess_treatment": {
        "title": "Acute Abscess Steps",
        "types": [
            {
                "name": "Small, accessible",
                "badge": "Drain by pocket",
                "hemodynamics": "Scale at once",
                "summary": "No antibiotic if localized (CCP p758)."
            },
            {
                "name": "Fluctuant",
                "badge": "Vertical incision",
                "hemodynamics": "No. 15 blade",
                "summary": "Express, moist gauze (CCP p759)."
            },
            {
                "name": "Large, not draining",
                "badge": "Antibiotic first",
                "hemodynamics": "Delay debridement",
                "summary": "Short term, high dose (CCP p758-p759)."
            },
            {
                "name": "Fever or nodes",
                "badge": "Amoxicillin 1 g then 500 mg",
                "hemodynamics": "3 days",
                "summary": "Re-evaluate (CCP p758)."
            }
        ]
    },
    "emerg_ch48_other_abscess_treatment": {
        "title": "Definitive Care",
        "types": [
            {
                "name": "Chronic, shallow access",
                "badge": "Scaling and root planing",
                "hemodynamics": "Closed",
                "summary": "Like a pocket (CCP p759)."
            },
            {
                "name": "Chronic, deep vertical",
                "badge": "Flap surgery",
                "hemodynamics": "Full thickness",
                "summary": "Smooth restorations too (CCP p759-p760)."
            },
            {
                "name": "Gingival",
                "badge": "Remove object",
                "hemodynamics": "Warm water",
                "summary": "Review in 24 hours (CCP p759)."
            },
            {
                "name": "Pericoronal",
                "badge": "Lift flap, saline",
                "hemodynamics": "Then excise or extract",
                "summary": "Antibiotic if nodes (CCP p759)."
            }
        ]
    },
    "resto_ch71_sequence_active_disease": {
        "title": "Disease Control Steps",
        "types": [
            {
                "name": "Emergency",
                "badge": "Step 1",
                "hemodynamics": "Endodontic or periodontal",
                "summary": "Relieve symptoms, stabilize infection (CCP p1081)."
            },
            {
                "name": "Hopeless teeth",
                "badge": "Step 2",
                "hemodynamics": "Extract, provisionalize",
                "summary": "Protects adjacent bone (CCP p1081)."
            },
            {
                "name": "Hygiene and root planing",
                "badge": "Steps 3 and 4",
                "hemodynamics": "Reduce inflammation",
                "summary": "Works even in deep pockets (CCP p1081)."
            },
            {
                "name": "Reevaluation",
                "badge": "Step 5",
                "hemodynamics": "4 weeks",
                "summary": "Over 5 mm, consider surgery (CCP p1081)."
            }
        ]
    },
    "resto_ch71_preprosthetic_surgery": {
        "title": "Which Preprosthetic Procedure?",
        "types": [
            {
                "name": "Thin attached gingiva",
                "badge": "Mucogingival graft",
                "hemodynamics": "Heal 2 months",
                "summary": "Before a crown or partial denture (CCP p1083)."
            },
            {
                "name": "Tooth to be extracted",
                "badge": "Ridge preservation",
                "hemodynamics": "Socket graft",
                "summary": "Ovate pontic 2 mm in socket (CCP p1083)."
            },
            {
                "name": "Short crown",
                "badge": "Crown lengthening",
                "hemodynamics": "3 mm rule",
                "summary": "Gingivectomy or flap with bone (CCP p1085)."
            },
            {
                "name": "Ridge defect",
                "badge": "Reconstruction",
                "hemodynamics": "Soft or hard tissue",
                "summary": "Hard tissue for implants (CCP p1087)."
            }
        ]
    },
    "resto_ch72_biologic_width_margins": {
        "title": "Violation: Find and Fix",
        "types": [
            {
                "name": "Suspect",
                "badge": "Inflamed gingiva at a crown",
                "hemodynamics": "Margin 2 mm or less from bone",
                "summary": "No other cause evident (CCP p1091)."
            },
            {
                "name": "Confirm",
                "badge": "Sound to bone",
                "hemodynamics": "Less than 2 mm",
                "summary": "One or more sites (CCP p1092)."
            },
            {
                "name": "Surgery",
                "badge": "Faster",
                "hemodynamics": "Width plus 0.5 mm",
                "summary": "If a longer crown looks better (CCP p1092)."
            },
            {
                "name": "Extrusion",
                "badge": "Interproximal site",
                "hemodynamics": "Slow or rapid",
                "summary": "Protects the papilla (CCP p1093)."
            }
        ]
    },
    "resto_ch72_margin_placement_retraction": {
        "title": "Pick the Rule",
        "types": [
            {
                "name": "1.0 to 1.5 mm",
                "badge": "Rule 1",
                "hemodynamics": "0.5 mm below crest",
                "summary": "Two cords (CCP p1094-p1095)."
            },
            {
                "name": "Over 1.5 mm",
                "badge": "Rule 2",
                "hemodynamics": "Half the sulcus",
                "summary": "Three cords (CCP p1094, p1097)."
            },
            {
                "name": "Over 2 mm, facial",
                "badge": "Rule 3",
                "hemodynamics": "Gingivectomy to 1.5 mm",
                "summary": "Then Rule 1 (CCP p1094)."
            },
            {
                "name": "Any depth",
                "badge": "Healthy tissue first",
                "hemodynamics": "No inflammation",
                "summary": "Then measure (CCP p1094)."
            }
        ]
    },
    "resto_ch72_contour_fit_materials": {
        "title": "Red Gingiva around a Crown: Why?",
        "types": [
            {
                "name": "Bulky crown",
                "badge": "Overcontour",
                "hemodynamics": "Underprepared tooth",
                "summary": "Remake with proper reduction (CCP p1098)."
            },
            {
                "name": "Foreign body",
                "badge": "Retained cement or cord",
                "hemodynamics": "Explorer in sulcus",
                "summary": "Remove and monitor (CCP p1098)."
            },
            {
                "name": "Rough margin",
                "badge": "Plaque retention",
                "hemodynamics": "Any material",
                "summary": "Polish; smoothness is essential (CCP p1098-p1099)."
            },
            {
                "name": "Nickel alloy",
                "badge": "Hypersensitivity",
                "hemodynamics": "Uncommon",
                "summary": "Change to precious alloy (CCP p1098)."
            }
        ]
    },
    "resto_ch72_embrasure_papilla": {
        "title": "Contact to Bone Distance",
        "types": [
            {
                "name": "5 mm or less",
                "badge": "Papilla always fills",
                "hemodynamics": "Safe",
                "summary": "Keep contact here (CCP p1099)."
            },
            {
                "name": "6 mm",
                "badge": "56% fill",
                "hemodynamics": "Uncertain",
                "summary": "Warn the patient (extra); figure from CCP p1099."
            },
            {
                "name": "7 mm",
                "badge": "37% fill",
                "hemodynamics": "Black triangle likely",
                "summary": "Move the contact apically (CCP p1099-p1100)."
            },
            {
                "name": "Narrow embrasure",
                "badge": "Col, inflammation",
                "hemodynamics": "Papilla squeezed",
                "summary": "Widen the space (CCP p1099)."
            }
        ]
    },
    "resto_ch72_pontic_design": {
        "title": "Four Pontics",
        "types": [
            {
                "name": "Sanitary",
                "badge": "3 mm above ridge",
                "hemodynamics": "Easiest hygiene",
                "summary": "Unesthetic, rarely used (CCP p1101)."
            },
            {
                "name": "Full ridge-lap",
                "badge": "Saddle",
                "hemodynamics": "Uncleanable",
                "summary": "Outdated (CCP p1102-p1103)."
            },
            {
                "name": "Modified ridge-lap",
                "badge": "Lingual open",
                "hemodynamics": "Adequate hygiene",
                "summary": "If ridge is inadequate (CCP p1103)."
            },
            {
                "name": "Ovate",
                "badge": "Receptor site",
                "hemodynamics": "Ideal",
                "summary": "2 mm of tissue over bone (CCP p1101-p1102)."
            }
        ]
    },
    "resto_ch72_occlusion_resected_esthetic": {
        "title": "Occlusal Goals",
        "types": [
            {
                "name": "Closure",
                "badge": "Even contacts",
                "hemodynamics": "All teeth together",
                "summary": "Spreads force (CCP p1104)."
            },
            {
                "name": "Movement",
                "badge": "Anterior guidance",
                "hemodynamics": "Posterior disclusion",
                "summary": "One-ninth of molar force (CCP p1104)."
            },
            {
                "name": "Height",
                "badge": "Stable vertical dimension",
                "hemodynamics": "Elevator length",
                "summary": "Excess is undone by intrusion (CCP p1104)."
            },
            {
                "name": "Reference",
                "badge": "Centric relation",
                "hemodynamics": "Most superior condyle",
                "summary": "Reproducible (CCP p1104)."
            }
        ]
    },
    "resto_ecp46_splints": {
        "title": "Splint Decision",
        "types": [
            {
                "name": "Inflamed, mobile",
                "badge": "Do not splint yet",
                "hemodynamics": "Control plaque",
                "summary": "Recheck mobility (CCP p1105)."
            },
            {
                "name": "Occlusal trauma",
                "badge": "Do not splint yet",
                "hemodynamics": "Adjust the bite",
                "summary": "Always first (CCP p1105; ECP p484)."
            },
            {
                "name": "Still mobile, uncomfortable",
                "badge": "Splint",
                "hemodynamics": "Enough firm teeth",
                "summary": "Double root area (CCP p1105; ECP p483)."
            },
            {
                "name": "One sextant weak",
                "badge": "Around the arch",
                "hemodynamics": "Cross into the next sextant",
                "summary": "Prevents collapse (ECP p483)."
            }
        ]
    },
    "impl_ch73_geometry_macrodesign": {
        "title": "Implant Families",
        "types": [
            {
                "name": "Screw",
                "badge": "Endosseous",
                "hemodynamics": "Most common",
                "summary": "Threads spread force (CCP p1114)."
            },
            {
                "name": "Blade, pins, disk",
                "badge": "Endosseous",
                "hemodynamics": "Mostly abandoned",
                "summary": "Necrosis and scar (CCP p1114)."
            },
            {
                "name": "Subperiosteal",
                "badge": "Frame on bone",
                "hemodynamics": "Rare",
                "summary": "Infection and resorption (CCP p1115)."
            },
            {
                "name": "Transmandibular",
                "badge": "Lower jaw",
                "hemodynamics": "Rare",
                "summary": "Skin incision, general anesthesia (CCP p1115)."
            }
        ]
    },
    "impl_ch73_surface_microdesign": {
        "title": "Surface Choices",
        "types": [
            {
                "name": "Turned",
                "badge": "Machined",
                "hemodynamics": "Not truly smooth",
                "summary": "99% at 15 years in good bone (CCP p1119)."
            },
            {
                "name": "Etched or blasted",
                "badge": "Subtractive",
                "hemodynamics": "Micro-rough",
                "summary": "Faster bone apposition (CCP p1117-p1118)."
            },
            {
                "name": "Thick oxide, fluoride",
                "badge": "Additive",
                "hemodynamics": "Chemical change",
                "summary": "Nucleates mineral (CCP p1115)."
            },
            {
                "name": "Hydroxyapatite",
                "badge": "Additive coat",
                "hemodynamics": "Macroscopically rough",
                "summary": "Long-term results not encouraging (CCP p1119)."
            }
        ]
    },
    "impl_ch73_osseointegration_stability": {
        "title": "Threats to Osseointegration",
        "types": [
            {
                "name": "Heat",
                "badge": "47 degrees C, 1 minute",
                "hemodynamics": "Necrosis",
                "summary": "Cool, sharp, moderate speed (CCP p1116)."
            },
            {
                "name": "Movement",
                "badge": "Over 150 micrometers",
                "hemodynamics": "Fibrous scar",
                "summary": "No early overload (CCP p1116)."
            },
            {
                "name": "Infection",
                "badge": "Contamination",
                "hemodynamics": "Poor repair",
                "summary": "Strict asepsis (CCP p1116)."
            },
            {
                "name": "Low oxygen",
                "badge": "Irradiated bone",
                "hemodynamics": "Fibroblasts form",
                "summary": "Consider hyperbaric oxygen (CCP p1116)."
            }
        ]
    },
    "impl_ch73_soft_tissue_interface": {
        "title": "Tooth or Implant?",
        "types": [
            {
                "name": "Ligament present",
                "badge": "Tooth",
                "hemodynamics": "Resilient",
                "summary": "Adapts by moving (CCP p1124)."
            },
            {
                "name": "Fibers parallel",
                "badge": "Implant",
                "hemodynamics": "Never embedded",
                "summary": "Weak barrier to a probe (CCP p1123-p1124)."
            },
            {
                "name": "Epithelium",
                "badge": "Both",
                "hemodynamics": "Hemidesmosomes",
                "summary": "No difference (CCP p1122)."
            },
            {
                "name": "Growing patient",
                "badge": "Avoid implant",
                "hemodynamics": "Teeth erupt",
                "summary": "Implant stays behind (CCP p1124)."
            }
        ]
    },
    "impl_ch74_case_types": {
        "title": "Choose the Prosthesis",
        "types": [
            {
                "name": "Edentulous, good lip support",
                "badge": "Fixed hybrid",
                "hemodynamics": "Five to six implants",
                "summary": "No flange (CCP p1128)."
            },
            {
                "name": "Edentulous, much ridge loss",
                "badge": "Overdenture",
                "hemodynamics": "Two or more implants",
                "summary": "Flange supports the lip (CCP p1129)."
            },
            {
                "name": "Several teeth missing",
                "badge": "Freestanding bridge",
                "hemodynamics": "Enough implants",
                "summary": "Not two for many units (CCP p1129-p1130)."
            },
            {
                "name": "One tooth missing",
                "badge": "Implant crown",
                "hemodynamics": "Wide, internal connection",
                "summary": "Neighbors untouched (CCP p1130)."
            }
        ]
    },
    "impl_ch74_pretreatment_evaluation": {
        "title": "Space Rules",
        "types": [
            {
                "name": "6 mm",
                "badge": "One narrow implant",
                "hemodynamics": "3.25 mm",
                "summary": "Between teeth (CCP p1135)."
            },
            {
                "name": "7 mm",
                "badge": "One standard implant",
                "hemodynamics": "4.0 to 4.1 mm",
                "summary": "Between teeth (CCP p1134-p1135)."
            },
            {
                "name": "8 to 9 mm",
                "badge": "One wide implant",
                "hemodynamics": "5.0 or 6.0 mm",
                "summary": "Between teeth (CCP p1135)."
            },
            {
                "name": "14 mm",
                "badge": "Two standard implants",
                "hemodynamics": "2 mm apart",
                "summary": "Less: use one (CCP p1134-p1135)."
            }
        ]
    },
    "impl_ch74_risk_factors": {
        "title": "Is the Patient Suitable?",
        "types": [
            {
                "name": "Diabetes",
                "badge": "Relative",
                "hemodynamics": "Control first",
                "summary": "Late failures rise (CCP p1138)."
            },
            {
                "name": "Radiation over 60 Gy",
                "badge": "Relative or absolute",
                "hemodynamics": "Osteoradionecrosis",
                "summary": "Hyperbaric oxygen debated (CCP p1139)."
            },
            {
                "name": "Smoker",
                "badge": "Relative",
                "hemodynamics": "Early failure",
                "summary": "Advise cessation (CCP p1139)."
            },
            {
                "name": "Unrealistic or uncooperative",
                "badge": "Absolute",
                "hemodynamics": "Not biologic",
                "summary": "Do not start (CCP p1138-p1139)."
            }
        ]
    },
    "impl_ch74_posttreatment_maintenance": {
        "title": "Recall Findings",
        "types": [
            {
                "name": "3 mm, no bleeding",
                "badge": "Healthy",
                "hemodynamics": "Stable",
                "summary": "Continue recall (CCP p1140)."
            },
            {
                "name": "Red, bleeding",
                "badge": "Inflamed",
                "hemodynamics": "Probe goes deeper",
                "summary": "Plaque control (CCP p1140-p1141)."
            },
            {
                "name": "Radiolucency",
                "badge": "Suspect failure",
                "hemodynamics": "Good predictive value",
                "summary": "Test mobility (CCP p1141)."
            },
            {
                "name": "Mobile",
                "badge": "Failed",
                "hemodynamics": "High specificity",
                "summary": "Cardinal sign (CCP p1141)."
            }
        ]
    },
    "impl_ch75_standard_projections": {
        "title": "Which Standard Film?",
        "types": [
            {
                "name": "Retained root tip",
                "badge": "Periapical",
                "hemodynamics": "Highest detail",
                "summary": "Small area (CCP p1146)."
            },
            {
                "name": "Whole-jaw screening",
                "badge": "Panoramic",
                "hemodynamics": "25% average magnification",
                "summary": "Do not measure (CCP p1148)."
            },
            {
                "name": "Width of mandible",
                "badge": "Occlusal",
                "hemodynamics": "Cross-sectional view",
                "summary": "Resorbed mandible (CCP p1147)."
            },
            {
                "name": "Midline ridge",
                "badge": "Lateral cephalometric",
                "hemodynamics": "Predictable magnification",
                "summary": "Midline only (CCP p1148)."
            }
        ]
    },
    "impl_ch75_cross_sectional_imaging": {
        "title": "Choose the Cross Section",
        "types": [
            {
                "name": "One or two sites",
                "badge": "Conventional tomography",
                "hemodynamics": "Low dose, area of interest",
                "summary": "Blurring (CCP p1150)."
            },
            {
                "name": "Many sites",
                "badge": "CBCT",
                "hemodynamics": "Whole arch, low dose",
                "summary": "Limited soft tissue contrast (CCP p1151)."
            },
            {
                "name": "Many metal restorations",
                "badge": "Caution with CT",
                "hemodynamics": "Ring artifacts",
                "summary": "Impaired image (CCP p1151)."
            },
            {
                "name": "Grafting planned",
                "badge": "Simulation software",
                "hemodynamics": "Needs CT or CBCT data",
                "summary": "Measures the volume needed (CCP p1151)."
            }
        ]
    },
    "impl_ch75_evaluation_guides_selection": {
        "title": "Steps before Implants",
        "types": [
            {
                "name": "1. Clinical examination",
                "badge": "History, mucosa, opening",
                "hemodynamics": "No film first",
                "summary": "Then screening (CCP p1157)."
            },
            {
                "name": "2. Screening films",
                "badge": "Periapical, panoramic",
                "hemodynamics": "Exclude pathology",
                "summary": "Treat disease (CCP p1157)."
            },
            {
                "name": "3. Guide",
                "badge": "Clear acrylic, tooth-shaped markers",
                "hemodynamics": "No metal for CT",
                "summary": "From casts (CCP p1157)."
            },
            {
                "name": "4. Cross section",
                "badge": "Tomography, CT or CBCT",
                "hemodynamics": "Perpendicular to the jaw",
                "summary": "ALARA (CCP p1158)."
            }
        ]
    },
    "impl_ch76_principles_surgery": {
        "title": "Choose Implant and Protocol",
        "types": [
            {
                "name": "Simple case, good bone",
                "badge": "One-stage",
                "hemodynamics": "Healing abutment",
                "summary": "No second surgery (CCP p1163)."
            },
            {
                "name": "Grafting at placement",
                "badge": "Two-stage",
                "hemodynamics": "Cover screw, closed flap",
                "summary": "Protected healing (CCP p1164)."
            },
            {
                "name": "Anterior socket",
                "badge": "Tapered threaded",
                "hemodynamics": "Immediate placement",
                "summary": "Less fenestration (CCP p1161)."
            },
            {
                "name": "Poor-quality bone",
                "badge": "Altered microtopography",
                "hemodynamics": "Longer healing",
                "summary": "Better success (CCP p1161, p1164)."
            }
        ]
    },
    "impl_ch76_first_stage_surgery": {
        "title": "Drilling Decisions",
        "types": [
            {
                "name": "Dense bone",
                "badge": "Tap, small drill steps",
                "hemodynamics": "3.0, 3.3, 4.2, 5.0 mm",
                "summary": "Avoid binding (CCP p1167-p1168)."
            },
            {
                "name": "Soft bone",
                "badge": "Underprepare, no tap",
                "hemodynamics": "Final drill half depth",
                "summary": "More tightness (CCP p1168)."
            },
            {
                "name": "Temporary denture worn",
                "badge": "Countersink",
                "hemodynamics": "Cover screw below crest",
                "summary": "Avoid exposure (CCP p1167)."
            },
            {
                "name": "Narrow crest, low height",
                "badge": "Keep the bone",
                "hemodynamics": "Augment width",
                "summary": "Less than 10 mm (CCP p1164)."
            }
        ]
    },
    "impl_ch76_second_stage_one_stage": {
        "title": "Uncovering the Implant",
        "types": [
            {
                "name": "Wide keratinized tissue",
                "badge": "Punch",
                "hemodynamics": "Healing abutment",
                "summary": "Simple (CCP p1169)."
            },
            {
                "name": "About 2 mm",
                "badge": "Partial-thickness flap",
                "hemodynamics": "Suture facially to periosteum",
                "summary": "Widens the band (CCP p1169, p1171)."
            },
            {
                "name": "Less than 2 mm",
                "badge": "Start lingually",
                "hemodynamics": "Move the band facially",
                "summary": "Split thickness (CCP p1169)."
            },
            {
                "name": "Abutment not clearly seen",
                "badge": "Periapical film",
                "hemodynamics": "Confirms seating",
                "summary": "Before restoring (CCP p1171)."
            }
        ]
    },
    "surg_ecp53_physical_sterilization": {
        "title": "Choose the Method",
        "types": [
            {
                "name": "Gowns, rubber, dressings",
                "badge": "Autoclave",
                "hemodynamics": "121 C, 15 psi, 15 minutes",
                "summary": "Let air escape (ECP p525)."
            },
            {
                "name": "Glass syringes, oils, powders",
                "badge": "Hot air oven",
                "hemodynamics": "160 C for 2 hours",
                "summary": "Must be dry (ECP p524)."
            },
            {
                "name": "Serum, antibiotic solution",
                "badge": "Filtration",
                "hemodynamics": "Membrane or Seitz filter",
                "summary": "Heat damages them (ECP p526)."
            },
            {
                "name": "Plastic disposables",
                "badge": "Gamma radiation",
                "hemodynamics": "Cold sterilization",
                "summary": "Commercial (ECP p526)."
            }
        ]
    },
    "surg_ecp53_chemical_disinfectants": {
        "title": "Match the Agent",
        "types": [
            {
                "name": "Skin before injection",
                "badge": "Povidone iodine",
                "hemodynamics": "Iodophor",
                "summary": "Surface antiseptic (ECP p527)."
            },
            {
                "name": "Endoscope",
                "badge": "2% glutaraldehyde",
                "hemodynamics": "CIDEX",
                "summary": "Less irritant than formalin (ECP p527)."
            },
            {
                "name": "Heart-lung machine",
                "badge": "Ethylene oxide",
                "hemodynamics": "Kills spores",
                "summary": "Hazardous gas (ECP p527, p530)."
            },
            {
                "name": "Operation theatre air",
                "badge": "Formaldehyde gas",
                "hemodynamics": "Permanganate plus formalin",
                "summary": "Fumigation (ECP p527)."
            }
        ]
    },
    "surg_ecp53_instruments_waste": {
        "title": "Sort the Item",
        "types": [
            {
                "name": "Extraction forceps",
                "badge": "Critical",
                "hemodynamics": "Sterilize",
                "summary": "Autoclave (ECP p528)."
            },
            {
                "name": "Impression tray",
                "badge": "Semicritical",
                "hemodynamics": "High level disinfection",
                "summary": "Enters the mouth (ECP p528)."
            },
            {
                "name": "Used needle",
                "badge": "Sharps, blue",
                "hemodynamics": "Disinfect and shred",
                "summary": "Category 4 (ECP p529)."
            },
            {
                "name": "Blood-stained gauze",
                "badge": "Soiled, red",
                "hemodynamics": "Incinerate or autoclave",
                "summary": "Category 6 (ECP p529)."
            }
        ]
    },
    "impl_ecp47_definitions_classification": {
        "title": "Name the Implant",
        "types": [
            {
                "name": "Screw within bone",
                "badge": "Endosteal, root form",
                "hemodynamics": "Rotation symmetry",
                "summary": "Most used shape group (ECP p489)."
            },
            {
                "name": "Flat plate within bone",
                "badge": "Endosteal, blade",
                "hemodynamics": "Extension implant",
                "summary": "Conventional or vented (ECP p489)."
            },
            {
                "name": "Frame on the bone",
                "badge": "Subperiosteal",
                "hemodynamics": "Under the periosteum",
                "summary": "Listed form (ECP p489)."
            },
            {
                "name": "Insert in mucosa",
                "badge": "Intramucosal",
                "hemodynamics": "Submucosal or subdermal",
                "summary": "Listed form (ECP p489)."
            }
        ]
    },
    "impl_ecp47_interface_healing": {
        "title": "Bone Type and Waiting Time",
        "types": [
            {
                "name": "Type I",
                "badge": "All compact bone",
                "hemodynamics": "About 5 months",
                "summary": "Less blood supply (ECP p491)."
            },
            {
                "name": "Type II",
                "badge": "Thick cortex, dense core",
                "hemodynamics": "3 to 4 months",
                "summary": "Shortest (ECP p491)."
            },
            {
                "name": "Type III",
                "badge": "Thin cortex, dense core",
                "hemodynamics": "6 months",
                "summary": "Before loading (ECP p491)."
            },
            {
                "name": "Type IV",
                "badge": "Thin cortex, sparse core",
                "hemodynamics": "8 months",
                "summary": "Longest (ECP p491)."
            }
        ]
    },
    "impl_ecp47_planning_surgery": {
        "title": "Can an Implant Be Placed?",
        "types": [
            {
                "name": "7 mm between two teeth",
                "badge": "One standard implant",
                "hemodynamics": "1 to 1.5 mm bone around",
                "summary": "Minimum space (ECP p493)."
            },
            {
                "name": "14 mm between two teeth",
                "badge": "Two standard implants",
                "hemodynamics": "4.0 mm diameter",
                "summary": "MCQ 2 (ECP p496)."
            },
            {
                "name": "Poor bone quality",
                "badge": "Two-stage surgery",
                "hemodynamics": "Buried healing",
                "summary": "Preferred (ECP p491)."
            },
            {
                "name": "Uncontrolled diabetes",
                "badge": "Contraindicated",
                "hemodynamics": "Relative in CCP p1138",
                "summary": "Absolute in ECP (ECP p490)."
            }
        ]
    },
    "impl_ch77_guided_bone_regeneration": {
        "title": "Which Graft Property?",
        "types": [
            {
                "name": "Autograft",
                "badge": "Conductive, inductive, osteogenic",
                "hemodynamics": "Same individual",
                "summary": "The only one with all three (CCP p1175)."
            },
            {
                "name": "Allograft",
                "badge": "Conductive, perhaps inductive",
                "hemodynamics": "Same species",
                "summary": "Young donors keep more BMP (CCP p1175)."
            },
            {
                "name": "Xenograft",
                "badge": "Conductive only",
                "hemodynamics": "Different species",
                "summary": "Scaffold (CCP p1175)."
            },
            {
                "name": "Alloplast",
                "badge": "Conductive only",
                "hemodynamics": "Synthetic",
                "summary": "Scaffold (CCP p1175)."
            }
        ]
    },
    "impl_ch77_ridge_augmentation": {
        "title": "Match the Defect to the Repair",
        "types": [
            {
                "name": "Small dehiscence, stable implant",
                "badge": "Membrane and graft now",
                "hemodynamics": "Simultaneous",
                "summary": "Predictable (CCP p1180)."
            },
            {
                "name": "Implant would lie outside bone",
                "badge": "Augment first",
                "hemodynamics": "6 months or longer",
                "summary": "Staged (CCP p1177, p1180)."
            },
            {
                "name": "Walled defect",
                "badge": "Particulate graft",
                "hemodynamics": "Fast vessels",
                "summary": "Contained (CCP p1177)."
            },
            {
                "name": "Narrow ridge, no walls",
                "badge": "Monocortical block",
                "hemodynamics": "Two screws",
                "summary": "Horizontal gain (CCP p1178)."
            }
        ]
    },
    "impl_ch77_extraction_management": {
        "title": "Choose the Timing",
        "types": [
            {
                "name": "Good bone, no infection",
                "badge": "Immediate possible",
                "hemodynamics": "At extraction",
                "summary": "Shortest treatment (CCP p1184-p1185)."
            },
            {
                "name": "Subacute infection",
                "badge": "Not immediate",
                "hemodynamics": "Delayed or staged",
                "summary": "Let it resolve (CCP p1185)."
            },
            {
                "name": "No facial bone",
                "badge": "Graft at extraction",
                "hemodynamics": "Staged",
                "summary": "Holds the ridge (CCP p1186)."
            },
            {
                "name": "Soft tissue short",
                "badge": "Delayed",
                "hemodynamics": "About 2 months",
                "summary": "Site closes itself (CCP p1185)."
            }
        ]
    },
    "impl_ch78_sinus_anatomy_planning": {
        "title": "Plan by Bone Height",
        "types": [
            {
                "name": "10 mm or more",
                "badge": "No sinus lift needed",
                "hemodynamics": "Standard implant",
                "summary": "Indication starts below 10 mm (CCP p1189)."
            },
            {
                "name": "5 mm to under 10 mm",
                "badge": "Lift with implant",
                "hemodynamics": "Same surgery",
                "summary": "Stable in native bone (CCP p1191)."
            },
            {
                "name": "Under 5 mm",
                "badge": "Lift, then implant",
                "hemodynamics": "About 6 months later",
                "summary": "Some place with 1 mm (CCP p1191)."
            },
            {
                "name": "Active sinus infection",
                "badge": "Contraindicated",
                "hemodynamics": "Treat first",
                "summary": "Local factor (CCP p1189)."
            }
        ]
    },
    "impl_ch78_sinus_techniques": {
        "title": "Pick the Approach",
        "types": [
            {
                "name": "8 mm, flat floor",
                "badge": "Osteotome",
                "hemodynamics": "Gain up to about 4 mm",
                "summary": "Crestal approach (CCP p1191)."
            },
            {
                "name": "8 mm, septum at the site",
                "badge": "Lateral window",
                "hemodynamics": "Osteotome contraindicated",
                "summary": "Floor will not fracture (CCP p1191)."
            },
            {
                "name": "3 mm of bone",
                "badge": "Lateral window",
                "hemodynamics": "Large graft",
                "summary": "More height (CCP p1191, p1195)."
            },
            {
                "name": "Extensive tear",
                "badge": "Abort and close",
                "hemodynamics": "Retry later",
                "summary": "Do not graft (CCP p1196)."
            }
        ]
    },
    "impl_ch78_vertical_augmentation": {
        "title": "Ways to Gain Height",
        "types": [
            {
                "name": "Up to 3 mm short",
                "badge": "GBR",
                "hemodynamics": "Membrane, graft",
                "summary": "Predictable (CCP p1197)."
            },
            {
                "name": "No donor site wanted",
                "badge": "Distraction",
                "hemodynamics": "Stretching",
                "summary": "Native crest (CCP p1199)."
            },
            {
                "name": "Induce bone",
                "badge": "rhBMP-2",
                "hemodynamics": "On a carrier",
                "summary": "TGF-beta family (CCP p1199)."
            },
            {
                "name": "Enrich an autograft",
                "badge": "PRP",
                "hemodynamics": "Centrifuged blood",
                "summary": "Growth factors (CCP p1199)."
            }
        ]
    },
    "impl_ch79_cais_steps": {
        "title": "Which Step Is It?",
        "types": [
            {
                "name": "Scan with marker stent",
                "badge": "Data acquisition",
                "hemodynamics": "CT or CBCT",
                "summary": "Step 1 (CCP p1202)."
            },
            {
                "name": "Touching markers with a probe",
                "badge": "Identification",
                "hemodynamics": "Tracked probe",
                "summary": "Step 2 (CCP p1202)."
            },
            {
                "name": "Software finds the match",
                "badge": "Registration",
                "hemodynamics": "Three nonaligned points",
                "summary": "Step 3 (CCP p1202-p1203)."
            },
            {
                "name": "Drill stops by itself",
                "badge": "Feedback",
                "hemodynamics": "Deviation from plan",
                "summary": "Step 6 (CCP p1202)."
            }
        ]
    },
    "impl_ch79_navigation_tracking": {
        "title": "Choose the Tracker",
        "types": [
            {
                "name": "Several instruments",
                "badge": "Optical",
                "hemodynamics": "Cameras and markers",
                "summary": "Dependable (CCP p1203)."
            },
            {
                "name": "Steel drill motors nearby",
                "badge": "Not magnetic",
                "hemodynamics": "Field distorted",
                "summary": "Impractical (CCP p1203)."
            },
            {
                "name": "One instrument only",
                "badge": "Mechanical",
                "hemodynamics": "Six-axis arm",
                "summary": "Highly accurate (CCP p1203)."
            },
            {
                "name": "Loose teeth",
                "badge": "Bone screws as markers",
                "hemodynamics": "Stable reference",
                "summary": "Cortical screws (CCP p1204)."
            }
        ]
    },
    "impl_ch80_biomechanics_overload": {
        "title": "Spot the Overload Risk",
        "types": [
            {
                "name": "Implant tilted 25 degrees",
                "badge": "Load magnified",
                "hemodynamics": "Neck stress",
                "summary": "Limit is about 20 degrees (CCP p1211)."
            },
            {
                "name": "Distal cantilever pontic",
                "badge": "Contraindicated",
                "hemodynamics": "Torque on the last implant",
                "summary": "Posterior unilateral (CCP p1210)."
            },
            {
                "name": "Three in a line",
                "badge": "Less stable",
                "hemodynamics": "Stagger them",
                "summary": "Resists lateral load (CCP p1209)."
            },
            {
                "name": "Two implants for four molars and premolars",
                "badge": "Too few",
                "hemodynamics": "One per tooth",
                "summary": "Posterior maxilla (CCP p1209)."
            }
        ]
    },
    "impl_ch80_edentulous_planning": {
        "title": "Choose the Prosthesis",
        "types": [
            {
                "name": "Atrophic lower ridge",
                "badge": "Two-implant overdenture",
                "hemodynamics": "Bar or ball",
                "summary": "Treatment of choice (CCP p1214)."
            },
            {
                "name": "Gagging on the palate",
                "badge": "Palateless overdenture",
                "hemodynamics": "Four implants",
                "summary": "Adequate spread (CCP p1212)."
            },
            {
                "name": "Poor upper lip support",
                "badge": "Overdenture",
                "hemodynamics": "Not fixed",
                "summary": "Flange fills the lip (CCP p1212)."
            },
            {
                "name": "Wants fixed lower teeth",
                "badge": "Four to six implants",
                "hemodynamics": "1 cm spread",
                "summary": "Implant supported (CCP p1215)."
            }
        ]
    },
    "impl_ch80_posterior_overload_prevention": {
        "title": "Posterior Decisions",
        "types": [
            {
                "name": "Missing first molar, sound neighbors",
                "badge": "Wide implant",
                "hemodynamics": "10 mm or longer",
                "summary": "Conservative (CCP p1217)."
            },
            {
                "name": "Missing last molar",
                "badge": "Two standard implants",
                "hemodynamics": "Close together",
                "summary": "Splinted (CCP p1217)."
            },
            {
                "name": "Implant beside a loose tooth",
                "badge": "Keep separate",
                "hemodynamics": "Independent crowns",
                "summary": "No tooth link (CCP p1219)."
            },
            {
                "name": "Bone only 7 mm high",
                "badge": "Graft or partial denture",
                "hemodynamics": "Not a short implant",
                "summary": "Below 10 mm (CCP p1216, p1218)."
            }
        ]
    },
    "impl_ch81_success_surgical_complications": {
        "title": "Name the Complication",
        "types": [
            {
                "name": "Tongue rising after a front implant",
                "badge": "Sublingual hematoma",
                "hemodynamics": "Airway first",
                "summary": "Lingual perforation (CCP p1225)."
            },
            {
                "name": "Numb lip, sometimes phantom pain",
                "badge": "Hypoesthesia",
                "hemodynamics": "Nerve injury",
                "summary": "May or may not recover (CCP p1225)."
            },
            {
                "name": "Firm implant never restored",
                "badge": "Sleeper",
                "hemodynamics": "Survives, but fails",
                "summary": "Not a success (CCP p1223)."
            },
            {
                "name": "Bruise under the chin at day 3",
                "badge": "Normal",
                "hemodynamics": "7 to 14 days",
                "summary": "Reassure (CCP p1225)."
            }
        ]
    },
    "impl_ch81_periimplant_diseases": {
        "title": "Read the Implant",
        "types": [
            {
                "name": "Red swollen mucosa, bone normal",
                "badge": "Mucositis",
                "hemodynamics": "Soft tissue only",
                "summary": "Clean and re-motivate (ECP p494)."
            },
            {
                "name": "Pus and a trough on the film",
                "badge": "Peri-implantitis",
                "hemodynamics": "Bone loss",
                "summary": "Treat infection and load (CCP p1228)."
            },
            {
                "name": "Swelling soon after cementing",
                "badge": "Trapped cement",
                "hemodynamics": "Remove it",
                "summary": "Resolves quickly (CCP p1226)."
            },
            {
                "name": "Implant moves",
                "badge": "Implant lost",
                "hemodynamics": "Remove",
                "summary": "Rebuild the ridge (CCP p1228)."
            }
        ]
    },
    "impl_ch81_failure_technical_esthetic": {
        "title": "Early, Late or Technical?",
        "types": [
            {
                "name": "Loose at second-stage surgery",
                "badge": "Early failure",
                "hemodynamics": "Never integrated",
                "summary": "Before restoration (CCP p1228)."
            },
            {
                "name": "Bone loss after 4 years in a bruxer",
                "badge": "Late failure",
                "hemodynamics": "Overload",
                "summary": "After restoration (ECP p495)."
            },
            {
                "name": "Single molar crown rotates",
                "badge": "Loose screw",
                "hemodynamics": "Retighten",
                "summary": "Check the load (CCP p1228)."
            },
            {
                "name": "Whistling with a full fixed upper",
                "badge": "Phonetic problem",
                "hemodynamics": "Spaces below",
                "summary": "Overdenture is better (CCP p1230)."
            }
        ]
    },
    "maint_ch82_rationale_recall_program": {
        "title": "Maintenance Decisions",
        "types": [
            {
                "name": "Phase I just completed",
                "badge": "Start maintenance",
                "hemodynamics": "Do not wait",
                "summary": "Surgery comes during it (CCP p1235)."
            },
            {
                "name": "Healthy 2 mm sulcus",
                "badge": "Do not root plane",
                "hemodynamics": "Attachment loss",
                "summary": "Polish only (CCP p1240)."
            },
            {
                "name": "Pocket still 6 mm at recall",
                "badge": "Scale, local antimicrobial",
                "hemodynamics": "Remaining pocket",
                "summary": "Irrigate or place agent (CCP p1240)."
            },
            {
                "name": "Medically unfit for active therapy",
                "badge": "Compromised maintenance",
                "hemodynamics": "Third category",
                "summary": "Schallhorn and Snider (ECP p499)."
            }
        ]
    },
    "maint_ch82_recurrence_merin_classification": {
        "title": "Give the Merin Class",
        "types": [
            {
                "name": "No pockets, excellent hygiene for 2 years",
                "badge": "Class A",
                "hemodynamics": "6 months to 1 year",
                "summary": "General dentist (CCP p1243)."
            },
            {
                "name": "Good result, some pockets, smoker",
                "badge": "Class B",
                "hemodynamics": "3-4 months",
                "summary": "Alternate visits (CCP p1243)."
            },
            {
                "name": "Many pockets, surgery refused for cost",
                "badge": "Class C",
                "hemodynamics": "1-3 months",
                "summary": "Specialist (CCP p1243)."
            },
            {
                "name": "Routine case, 4 months after therapy",
                "badge": "First year",
                "hemodynamics": "3 months",
                "summary": "Not yet A, B or C (CCP p1243)."
            }
        ]
    },
    "maint_ch82_implant_special_recall": {
        "title": "Special Recall",
        "types": [
            {
                "name": "Calculus on an abutment",
                "badge": "Plastic curette",
                "hemodynamics": "No ultrasonic",
                "summary": "Titanium scratches (CCP p1242)."
            },
            {
                "name": "Refused flap surgery",
                "badge": "Shorter recall",
                "hemodynamics": "More root work",
                "summary": "Harder to instrument (ECP p500)."
            },
            {
                "name": "In hospital for weeks",
                "badge": "Scale in hospital",
                "hemodynamics": "If fit",
                "summary": "Hygienist visits (ECP p500)."
            },
            {
                "name": "Sudden breakdown at one molar",
                "badge": "Check health, re-treat",
                "hemodynamics": "3-month recall",
                "summary": "Flap curettage, antibiotic (ECP p500)."
            }
        ]
    },
    "maint_ch83_prevention_attachment_loss": {
        "title": "Which Study?",
        "types": [
            {
                "name": "Students stop brushing",
                "badge": "Loe, experimental gingivitis",
                "hemodynamics": "9 to 21 days",
                "summary": "Reversible (CCP p1246)."
            },
            {
                "name": "Tea laborers, no care",
                "badge": "Loe, Sri Lanka",
                "hemodynamics": "Natural history",
                "summary": "8, 81 and 11% (CCP p1247)."
            },
            {
                "name": "Telephone workers",
                "badge": "Suomi, California",
                "hemodynamics": "0.08 against 0.30 mm",
                "summary": "3 years (CCP p1248)."
            },
            {
                "name": "75 advanced cases, strict plaque control",
                "badge": "Lindhe and Nyman",
                "hemodynamics": "Healthy at 14 years",
                "summary": "Most sites (CCP p1248)."
            }
        ]
    },
    "maint_ch83_tooth_mortality": {
        "title": "Predict the Outcome",
        "types": [
            {
                "name": "Maintained, furcation molar",
                "badge": "Likely kept 10 years",
                "hemodynamics": "14% lost",
                "summary": "Do not extract early (CCP p1251)."
            },
            {
                "name": "Moderate disease, refuses care",
                "badge": "About 5 to 6 teeth lost",
                "hemodynamics": "Per 10 years",
                "summary": "Untreated (CCP p1252)."
            },
            {
                "name": "Lost 12 teeth over 22 years",
                "badge": "Extreme downhill",
                "hemodynamics": "10-23 teeth",
                "summary": "Few patients (CCP p1252)."
            },
            {
                "name": "Lost 1 tooth over 22 years",
                "badge": "Well maintained",
                "hemodynamics": "83% of patients",
                "summary": "Fewer than 3 (CCP p1251)."
            }
        ]
    }
}

COMPARISON_PAIRS = [
    {
        "id": "comp_attached_gingiva_alveolar_mucosa",
        "title": "Attached Gingiva vs Alveolar Mucosa",
        "table": [
            ["**Color**", "Coral pink", "Darker / more reddish"],
            ["**Surface texture**", "Stippled, firm, immobile", "Smooth, shiny, loose, movable"],
            [
                "**Epithelium**",
                "Thicker, keratinized/parakeratinized, **rete pegs present**",
                "Thinner, nonkeratinized, **no rete pegs**"
            ],
            [
                "**Connective tissue**",
                "Densely packed collagen, moderate vessels, fewer elastic fibers",
                "Loosely arranged, **more blood vessels**, **more elastic fibers**"
            ]
        ]
    },
    {
        "id": "comp_oral_sulcular_junctional",
        "title": "Oral vs Sulcular vs Junctional Epithelium",
        "table": [
            [
                "**Keratinization**",
                "Ortho- or parakeratinized",
                "Nonkeratinized *(can keratinize)*",
                "Nonkeratinized"
            ],
            [
                "**Strata**",
                "4 (basale, spinosum, granulosum, corneum)",
                "2 (basale, spinosum) — no granulosum/corneum",
                "2 (basale, suprabasal) — no granulosum/corneum"
            ],
            ["**Rete pegs**", "**Present**", "Absent *(form in inflammation)*", "Absent"],
            ["**Cell size / IC space**", "Smaller / narrow", "Intermediate", "**Larger / wide IC spaces**"],
            ["**Odland bodies / Acid Phos**", "Present / strong", "Absent / negative", "Absent / negative"],
            [
                "**Cytokeratins**",
                "K1, K2, K10–12, K5/14, K6/16 *(±K19)*",
                "K4/13, K19",
                "**K5/14, K19** *(no K4/13, no K6/16)*"
            ],
            ["**Langerhans cells**", "Present", "Fewer", "Probably absent"],
            [
                "**Permeability / PMNs**",
                "Low / rare",
                "Semipermeable / low",
                "**High / heavy PMN traffic**"
            ],
            ["**Turnover `[CCP p96]`**", "10–12 days", "Fast", "**1–6 days (fastest)**"]
        ]
    },
    {
        "id": "comp_fenestration_dehiscence",
        "title": "Fenestration vs Dehiscence",
        "table": [
            [
                "**Marginal bone**",
                "**Intact** (bridge of bone coronally)",
                "**Denuded** (defect extends through margin)"
            ],
            ["**Root covering**", "Periosteum + gingiva only", "Periosteum + gingiva only"],
            ["**Shape**", "Window-like isolated defect", "Cleft/V-shaped extending from margin"],
            [
                "**Common site**",
                "Facial, anterior, bilateral (~20% teeth combined)",
                "Facial, anterior, bilateral (~20% teeth combined)"
            ]
        ]
    },
    {
        "id": "comp_pdl_fiber_groups",
        "title": "Principal Fiber Groups of the Periodontal Ligament",
        "table": [
            [
                "**PDL (6 groups)** `[CCP p110; ECP p48]`",
                "**Transseptal** (*interdental ligament*)",
                "Cementum to cementum interproximally",
                "Interproximal support; **reconstructs after bone loss**"
            ],
            [
                "",
                "**Alveolar crest**",
                "Obliquely apically: cementum → crest/periosteum",
                "**Prevents extrusion**, resists lateral movement"
            ],
            ["", "**Horizontal**", "Right angles: cementum → alveolar bone", "Resists lateral forces"],
            [
                "",
                "**Oblique** *(**LARGEST**)*",
                "Obliquely coronally: cementum → bone",
                "Bears **vertical masticatory load** (compression→tension)"
            ],
            [
                "",
                "**Apical**",
                "Radiates at apex *(absent on incomplete roots)*",
                "Resists tipping; **resists rotation** `[ECP p48]`"
            ],
            [
                "",
                "**Interradicular**",
                "Furcation cementum → interradicular bone",
                "Resists torque/vertical forces in multirooted teeth"
            ]
        ]
    },
    {
        "id": "comp_ccp_ecp_conflict_log",
        "title": "Where the Books Differ: The Answer to Give",
        "table": [
            [
                "**Free gingival groove prevalence**",
                "**~50%** of cases `[p86]`",
                "**30–40%** of adults `[p35]`",
                "**About 50%** is the usual figure; 30-40% is the lower estimate"
            ],
            [
                "**Gingival sulcus relation to JE**",
                "**Coronal** to JE attachment `[p96]`",
                "Prints \"**apical** to JE\" `[p35]`",
                "**Coronal**; ECP \"apical\" is a slip"
            ],
            [
                "**Gingival margin position**",
                "\"Just coronal to CEJ\" `[p86]`",
                "\"**1 mm above CEJ**\" `[p38]`",
                "Consistent clinically"
            ],
            [
                "**Posterior interdental papilla**",
                "Flattened buccolingually `[p102]`",
                "Tent-shaped `[p38]` / flattened `[p37]`",
                "**Tent-shaped with a col**; the tip flattens buccolingually"
            ],
            [
                "**Basal lamina collagen**",
                "Lamina densa = **type IV** `[p92]`",
                "`[p43]` says **type II**; `[p48]` says **type IV**",
                "**Type IV**"
            ],
            [
                "**Anchoring fibrils size**",
                "**750 nm length** `[p92]`",
                "**20–40 nm diameter** `[p42]`",
                "Different dimensions measured"
            ],
            [
                "**JE layers (adult)**",
                "**10–20 layers** (coronal 10–29 cells wide) `[p93]`",
                "**15–20 layers** `[p41]`",
                "Close overlap"
            ],
            [
                "**Gingival epithelial turnover**",
                "**10–12 days** (JE: **1–6 days**; palate/cheek/tongue: **5–6 days**) `[p96]`",
                "**~1 month** transit time `[p40]`",
                "Experimental animals vs human estimate"
            ],
            [
                "**Gingival fiber classification**",
                "**3 groups** + Page et al. (2) `[p97–p98]`",
                "**5 principal** + \"6 sets\" secondary (**8 listed**) `[p43–p44]`",
                "**Use both:** 3 groups for the main answer, then the secondary fibers"
            ],
            [
                "**Elastin in PDL**",
                "**Absent** (oxytalan & elaunin only) `[p110]`",
                "`[p44]` says **present**; `[p49]` says **absent**",
                "**No mature elastin**; only oxytalan and elaunin"
            ],
            [
                "**Nonkeratinocytes list**",
                "3 cell types (no % stated) `[p89]`",
                "**~10%**; adds **inflammatory cells/lymphocytes** `[p42]`",
                "Complementary"
            ],
            [
                "**Average PDL width**",
                "**~0.2 mm** `[p108]`",
                "**0.25 mm ± 50%** (0.15–0.38 mm) `[p46]`",
                "**About 0.2 mm**, range 0.15-0.38 mm"
            ],
            [
                "**Coolidge mid-age bracket**",
                "**32–50 yrs** (avg 0.18 mm) `[p113]`",
                "**32–52 yrs** (avg 0.18 mm) `[p46]`",
                "**32-50 years**; the width is the same in both"
            ],
            [
                "**PDL apical fiber function**",
                "Irregular radiating `[p110]`",
                "Adds \"**resist rotation**\" `[p48]`",
                "Complementary"
            ],
            [
                "**Coiled nerve endings (midroot)**",
                "**Meissner's mechanoreceptors** `[p114]`",
                "`[p51]` unknown; `[p52]` Meissner's",
                "**Meissner's corpuscles**"
            ],
            [
                "**CEJ-to-alveolar crest distance**",
                "Young adults **0.75–1.49 mm (avg 1.08 mm)**; old **2.81 mm** `[p123]`",
                "Usually **2 mm below CEJ** `[p53]`",
                "**1 to 2 mm in health**; more than 2 mm suggests bone loss"
            ],
            [
                "**Alveolar bone composition**",
                "**2/3 inorganic, 1/3 organic** `[p121]` *(65% on p116)*",
                "**65% inorganic, 35% organic** `[p53]`",
                "Effectively ~65/35"
            ],
            [
                "**Missing cancellous septum rule**",
                "Study % (15% mand, 20.8% max) `[p122–p123]`",
                "Interdental space **<5 mm** (\"kissing roots\") `[p53]`",
                "Complementary"
            ],
            [
                "**Cementum inorganic %**",
                "**45–50%** `[p116]`",
                "`[p57]` **46%**; `[p59]` **45–50%**",
                "Agree within range"
            ],
            [
                "**Cementum classification author**",
                "**Schroeder** `[p115]`",
                "**Schroeder & Page** `[p56]`",
                "**Schroeder and Page**; often shortened to Schroeder"
            ],
            [
                "**Bone resorption acids/enzymes**",
                "Proton pump; **acid phosphatase, cathepsin** `[p121–p122]`",
                "Adds **citric/lactic acids**, **collagenase, cathepsin B** `[p55]`",
                "Complementary"
            ]
        ]
    },
    {
        "id": "comp_gcf_intrasulcular_extrasulcular",
        "title": "Intrasulcular vs Extrasulcular GCF Collection",
        "table": [
            [
                "**Placement**",
                "Into the pocket until resistance (Brill)",
                "At or over the entrance (Loe and Holm-Pedersen)"
            ],
            [
                "**Contact with sulcular epithelium**",
                "Yes; irritation can trigger flow",
                "No"
            ],
            [
                "**Source**",
                "CCP p385; ECP p190",
                "CCP p385; ECP p190"
            ]
        ]
    },
    {
        "id": "comp_initial_early_established_lesion",
        "title": "Initial vs Early vs Established Lesion of Gingivitis",
        "table": [
            [
                "**Time**",
                "Initial 2-4 days; early 4-7 days",
                "Established 14-21 days (classic lesion may exceed 6 months)"
            ],
            [
                "**Predominant cell**",
                "Initial PMNs; early lymphocytes (75%, mostly T)",
                "Plasma cells (B cells IgG1, IgG3)"
            ],
            [
                "**Clinical**",
                "Initial subclinical; early erythema and bleeding on probing",
                "Bluish hue; color, size and texture changes"
            ],
            [
                "**Source**",
                "CCP p395-p398",
                "CCP p395, p399-p400"
            ]
        ]
    },
    {
        "id": "comp_stillman_cleft_mccall_festoon",
        "title": "Stillman's Cleft vs McCall Festoon",
        "table": [
            [
                "**Shape**",
                "Narrow triangular (CCP); apostrophe-shaped, simple or compound (ECP)",
                "Rolled thickened band (CCP); life preserver-shaped (ECP)"
            ],
            [
                "**Site**",
                "Facial gingival margin",
                "Facial of canines and premolars"
            ],
            [
                "**Cause**",
                "Inflammatory change; occlusal trauma never proved (CCP p410)",
                "Inflammatory change; occlusal trauma never proved (CCP p410)"
            ]
        ]
    },
    {
        "id": "comp_miller_recession_classes",
        "title": "Miller Recession: Class I-II vs Class III-IV",
        "table": [
            [
                "**Extent**",
                "I short of MGJ; II to or beyond MGJ",
                "Both to or beyond MGJ"
            ],
            [
                "**Interdental bone / soft tissue**",
                "No loss",
                "III loss or malposition; IV severe loss or severe malposition"
            ],
            [
                "**Root coverage**",
                "Good to excellent",
                "III partial; IV poor"
            ]
        ]
    },
    {
        "id": "comp_drug_induced_idiopathic_enlargement",
        "title": "Drug-Induced vs Idiopathic Gingival Enlargement",
        "table": [
            [
                "**Extent**",
                "Margin and papillae",
                "Includes attached gingiva (diffuse)"
            ],
            [
                "**Surface**",
                "Minutely lobulated, mulberry-like; linear groove at margin",
                "Minutely pebbled, leathery"
            ],
            [
                "**Cause**",
                "Phenytoin, cyclosporine, calcium channel blockers",
                "Unknown; autosomal dominant or recessive in some"
            ]
        ]
    },
    {
        "id": "comp_pregnancy_tumor_pyogenic_granuloma",
        "title": "Pregnancy Tumor vs Pyogenic Granuloma",
        "table": [
            [
                "**Factor**",
                "Pregnancy hormones; after 3rd month; 1.8-5%",
                "Minor trauma; recurrence about 15%"
            ],
            [
                "**Look**",
                "Mushroomlike, dusky red, pinpoint markings",
                "Pedunculated to keloidlike, bright red or purple, ulcerated"
            ],
            [
                "**Diagnosis**",
                "History",
                "History"
            ]
        ]
    },
    {
        "id": "comp_nug_herpetic_gingivostomatitis",
        "title": "NUG vs Primary Herpetic Gingivostomatitis",
        "table": [
            [
                "**Etiology**",
                "Host-bacteria interaction, fusospirochetes",
                "Herpes simplex virus"
            ],
            [
                "**Lesion and site**",
                "Punched-out marginal necrosis, pseudomembrane",
                "Diffuse erythema, vesicles, round ulcers incl. lips and mucosa"
            ],
            [
                "**Age, duration**",
                "Uncommon in children; no definite duration",
                "Children; 7-10 days"
            ],
            [
                "**Contagion, immunity**",
                "Not demonstrated; none",
                "Contagious; some immunity"
            ]
        ]
    },
    {
        "id": "comp_nug_diphtheria_syphilis",
        "title": "NUG vs Diphtheria vs Secondary Syphilis (Key Points)",
        "table": [
            [
                "**Membrane**",
                "NUG: removed easily",
                "Diphtheria: removal difficult; syphilis: not detachable"
            ],
            [
                "**Serology**",
                "NUG and diphtheria normal",
                "Syphilis abnormal (Wassermann, Kahn, VDRL)"
            ],
            [
                "**Antibiotics**",
                "NUG: relieve symptoms",
                "Diphtheria minimal effect; syphilis excellent"
            ]
        ]
    },
    {
        "id": "comp_gingivitis_children_adults",
        "title": "Gingivitis in Children vs Adults",
        "table": [
            [
                "**Infiltrate**",
                "T cells dominate; 7 lymphocytes per plasma cell (ECP)",
                "More plasma cells"
            ],
            [
                "**Clinical**",
                "Color change, swelling; less bleeding and pocketing",
                "Bleeding and pockets commoner"
            ],
            [
                "**Progression**",
                "Rarely to periodontitis",
                "In susceptible persons"
            ]
        ]
    },
    {
        "id": "comp_pemphigus_pemphigoid",
        "title": "Pemphigus Vulgaris vs Mucous Membrane Pemphigoid",
        "table": [
            [
                "**Split**",
                "Suprabasal, acantholysis, tombstone basal cells",
                "Subepithelial, intact basal layer"
            ],
            [
                "**DIF / IIF**",
                "Intercellular IgG; IIF at least 90%",
                "Linear IgG, C3 at BMZ; IIF under 25%"
            ],
            [
                "**Risk**",
                "10% mortality; dermatologist referral",
                "Eyes: symblepharon, blindness; ophthalmologist"
            ]
        ]
    },
    {
        "id": "comp_linear_iga_dermatitis_herpetiformis",
        "title": "Linear IgA Disease vs Dermatitis Herpetiformis",
        "table": [
            [
                "**IgA pattern**",
                "Linear at BMZ",
                "Granular in dermal papillae"
            ],
            [
                "**Association**",
                "ACE inhibitors",
                "Celiac disease"
            ],
            [
                "**Treatment**",
                "Sulfones, dapsone, prednisone 10-30 mg",
                "Gluten-free diet, dapsone"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_periodontal_pocket",
        "title": "Gingival Pocket (Pseudopocket) vs Periodontal Pocket (True)",
        "table": [
            [
                "**Mechanism**",
                "Increased gingival bulk; margin moves coronally",
                "Apical migration of JE; attachment loss"
            ],
            [
                "**Supporting tissues**",
                "Not destroyed",
                "Destroyed; loosening and exfoliation"
            ],
            [
                "**ECP probing rule**",
                "Probe does not pass the CEJ",
                "Probe passes beyond the CEJ"
            ]
        ]
    },
    {
        "id": "comp_suprabony_intrabony_pocket",
        "title": "Suprabony vs Intrabony Pocket",
        "table": [
            [
                "**Base**",
                "Coronal to alveolar bone",
                "Apical to the crest"
            ],
            [
                "**Bone loss**",
                "Horizontal",
                "Vertical (angular)"
            ],
            [
                "**Transseptal fibers**",
                "Horizontal",
                "Oblique over the crest"
            ],
            [
                "**Facial and lingual PDL**",
                "Normal horizontal-oblique",
                "Follow the angular bone"
            ],
            [
                "**Regeneration (ECP)**",
                "Not suitable",
                "Only these respond"
            ]
        ]
    },
    {
        "id": "comp_edematous_fibrotic_pocket_wall",
        "title": "Edematous vs Fibrotic Pocket Wall",
        "table": [
            [
                "**Predominates**",
                "Exudate and degeneration",
                "New connective tissue cells and fibers"
            ],
            [
                "**Clinical**",
                "Bluish red, soft, spongy, friable, shiny",
                "Firm, pink"
            ],
            [
                "**Nature**",
                "Extreme of the same process",
                "Extreme of the same process"
            ]
        ]
    },
    {
        "id": "comp_active_inactive_pocket",
        "title": "Active vs Inactive Pocket",
        "table": [
            [
                "**Clinical**",
                "Bleeding, more exudate, pus",
                "Reduced inflammatory response"
            ],
            [
                "**Bone and attachment**",
                "Lost as the pocket deepens",
                "Little or none lost"
            ],
            [
                "**Bacteria**",
                "Gram-negative motile anaerobes, spirochetes",
                "Gram-positive proliferate"
            ]
        ]
    },
    {
        "id": "comp_periodontal_abscess_cyst",
        "title": "Periodontal Abscess vs Periodontal Cyst",
        "table": [
            [
                "**Nature**",
                "Localized purulent inflammation",
                "Uncommon lesion with epithelial lining"
            ],
            [
                "**Site**",
                "Lateral root; pocket wall",
                "Lateral root, mandibular canine-premolar area"
            ],
            [
                "**Radiograph**",
                "Radiolucent area",
                "Radiolucent with radiopaque border; same as abscess"
            ]
        ]
    },
    {
        "id": "comp_horizontal_vertical_bone_loss",
        "title": "Horizontal vs Vertical (Angular) Bone Loss",
        "table": [
            [
                "**Margin**",
                "Roughly perpendicular to the tooth",
                "Oblique trough beside the root"
            ],
            [
                "**Pocket**",
                "Suprabony",
                "Intrabony (always an angular defect beneath)"
            ],
            [
                "**Frequency**",
                "Most common",
                "Increases with age; about 60% single defect"
            ]
        ]
    },
    {
        "id": "comp_one_two_three_wall_defect",
        "title": "One-wall vs Two-wall vs Three-wall Defect",
        "table": [
            [
                "**Walls**",
                "One (hemiseptum)",
                "Two",
                "Three (intrabony)"
            ],
            [
                "**Site**",
                "-",
                "Interdental",
                "Mesial of molars"
            ],
            [
                "**Source**",
                "CCP p502",
                "CCP p500-p502",
                "CCP p502; ECP p274"
            ]
        ]
    },
    {
        "id": "comp_rapid_moderate_minimal_progression",
        "title": "Rapid vs Moderate vs Minimal Progression (Loe et al.)",
        "table": [
            [
                "**Share**",
                "About 8%",
                "About 81%",
                "About 11%"
            ],
            [
                "**Yearly loss**",
                "0.1-1.0 mm",
                "0.05-0.5 mm",
                "0.05-0.09 mm"
            ],
            [
                "**Plan**",
                "Prompt surgical",
                "Standard",
                "Maintenance"
            ]
        ]
    },
    {
        "id": "comp_stimulators_inhibitors_resorption",
        "title": "Stimulators vs Inhibitors of Bone Resorption (ECP)",
        "table": [
            [
                "**Examples**",
                "IL-1, IL-6, PTH, PGE2, RANKL, vitamin D",
                "OPG, calcitonin, estrogen, androgen"
            ],
            [
                "**Effect**",
                "More osteoclast activity",
                "Block osteoclast formation or differentiation"
            ]
        ]
    },
    {
        "id": "comp_furcation_grades",
        "title": "Furcation Grades I-IV (CCP)",
        "table": [
            [
                "**Bone loss**",
                "I incipient",
                "II partial (cul-de-sac)",
                "III total, through-and-through",
                "IV as III"
            ],
            [
                "**Recession**",
                "No",
                "No",
                "No",
                "Yes"
            ]
        ]
    },
    {
        "id": "comp_primary_secondary_tfo",
        "title": "Primary vs Secondary Trauma from Occlusion",
        "table": [
            ["**Cause**", "Altered occlusal force", "Reduced tissue resistance"],
            ["**Bone height**", "Normal", "Reduced by marginal inflammation"],
            ["**Attachment and pockets**", "No change; no pocket", "Periodontitis present"],
            ["**Examples**", "High filling, prosthesis, drifting, orthodontic movement", "Periodontitis; systemic disorders (experimental)"]
        ]
    },
    {
        "id": "comp_glickman_waerhaug",
        "title": "Glickman vs Waerhaug (Role of TFO)",
        "table": [
            ["**Role of TFO**", "Co-destructive; alters the pathway of inflammation", "No role in the spread of the lesion"],
            ["**Angular defects and infrabony pockets**", "Seen where TFO acts", "Often at teeth not affected by TFO"],
            ["**Explanation**", "Zones of irritation and co-destruction", "Plaque level of neighbor; bone volume around roots"]
        ]
    },
    {
        "id": "comp_pressure_tension_pdl",
        "title": "Pressure vs Tension Side of the PDL",
        "table": [
            ["**Slight force**", "PDL widened, bone resorbed", "Fibers elongated, bone apposed"],
            ["**Severe force**", "Hyalinization and necrosis", "Thrombosis, hemorrhage, tearing"],
            ["**Vessels (slight force)**", "Numerous but small", "Enlarged"]
        ]
    },
    {
        "id": "comp_drifting_pathologic_migration",
        "title": "Drifting vs Pathologic Migration",
        "table": [
            ["**Periodontal destruction**", "Not the cause", "Caused by periodontal disease"],
            ["**Typical trigger**", "Unreplaced missing teeth", "Weakened support with force imbalance"],
            ["**Direction**", "Mesial; premolars distal", "Any direction, with mobility and rotation"]
        ]
    },
    {
        "id": "comp_reciprocal_click_closed_lock",
        "title": "Reciprocal Click vs Closed Lock",
        "table": [
            ["**On opening**", "Disc reduces onto the condyle with a click", "Disc stays anterior: no reduction"],
            ["**Opening range**", "Click at some stage of opening", "Limited; disc misshapen in translation"],
            ["**Sounds**", "Click on opening and closing", "History of sounds; may be silent"]
        ]
    },
    {
        "id": "comp_bruxism_clenching",
        "title": "Bruxism vs Clenching",
        "table": [
            ["**Definition**", "Grinding of the teeth", "Holding the teeth firmly together with significant force"],
            ["**Sign**", "Excessive tooth wear", "Distinguished from grinding"],
            ["**Association with disorders**", "Less often", "Seems more often"]
        ]
    },
    {
        "id": "comp_muscle_disorders_mastication",
        "title": "Myofascial Pain vs Myospasm vs Myofibrotic Contracture",
        "table": [
            ["**Cause**", "Taut band, trigger point", "Sustained involuntary contraction", "Fibrosis after prolonged limited movement"],
            ["**Pain**", "Yes, often referred", "Yes, with dramatic shortening", "Painless"],
            ["**Mandibular movement**", "Variable", "Greatly limited; sudden occlusal change", "Limited"]
        ]
    },
    {
        "id": "comp_mri_ct_panoramic_tmj",
        "title": "MRI vs CT vs Panoramic Radiography of the TMJ",
        "table": [
            ["**Best for**", "Soft tissue, articular disc", "Hard tissue: condyle, temporal bone", "General relationships, gross anatomy"],
            ["**Use**", "Difficult or strategic diagnoses", "Difficult or strategic diagnoses", "Screening only"],
            ["**Availability**", "Specialized", "Specialized", "Most readily available"]
        ]
    },
    {
        "id": "comp_localized_generalized_chronic_perio",
        "title": "Localized vs Generalized Chronic Periodontitis",
        "table": [
            ["**Sites with attachment and bone loss**", "Under 30%", "30% or more (CCP); more than 30% (ECP)"],
            ["**Typical figure**", "Vertical angular defect distal to a molar", "Severe horizontal loss with molars lost"]
        ]
    },
    {
        "id": "comp_chronic_progression_models",
        "title": "Continuous vs Random Burst vs Asynchronous Multiple-Burst Models",
        "table": [
            ["**Pattern**", "Slow, constant destruction", "Short bursts then no destruction", "Defined periods then remission"],
            ["**Timing**", "Throughout the disease", "Random for site and time", "Asynchronous between teeth"],
            ["**ECP example**", "Not responsive to treatment", "Chronic adult periodontitis", "Juvenile periodontitis"]
        ]
    },
    {
        "id": "comp_smokers_nonsmokers_chronic_perio",
        "title": "Smokers vs Nonsmokers with Chronic Periodontitis",
        "table": [
            ["**Attachment and bone loss**", "More", "Less"],
            ["**Furcation involvement**", "More", "Less"],
            ["**Calculus**", "More supragingival, less subgingival", "Less supragingival, more subgingival"],
            ["**Bleeding on probing**", "Less", "More"]
        ]
    },
    {
        "id": "comp_chronic_severity_ccp_ecp",
        "title": "Severity of Chronic Periodontitis: CCP vs ECP",
        "table": [
            ["**Slight**", "1 to 2 mm", "1 to 2 mm; bone loss under 20%"],
            ["**Moderate**", "3 to 4 mm", "3 to 4 mm; bone loss up to 40%"],
            ["**Severe**", "5 mm or more", "7 mm or more; bone loss over 40%"]
        ]
    },
    {
        "id": "comp_nug_nup",
        "title": "NUG vs NUP",
        "table": [
            [
                "**Attachment and bone loss**",
                "Classically absent",
                "Present"
            ],
            [
                "**Bone lesion**",
                "None",
                "Deep interdental craters"
            ],
            [
                "**Pocket**",
                "Not a feature",
                "No conventional pocket; recession"
            ],
            [
                "**Advanced result**",
                "Confined to gingiva",
                "Mobility and tooth loss"
            ]
        ]
    },
    {
        "id": "comp_recurrent_refractory",
        "title": "Recurrent vs Refractory Periodontitis",
        "table": [
            [
                "**Response**",
                "Treated, then returns",
                "Does not respond"
            ],
            [
                "**Phase at fault**",
                "Maintenance",
                "Active treatment or other factors"
            ],
            [
                "**Immune system**",
                "Immunocompetent",
                "May not be immunocompetent"
            ],
            [
                "**Antibiotics**",
                "Not usually needed",
                "Usually needed"
            ]
        ]
    },
    {
        "id": "comp_nup_flora_murray_cobb",
        "title": "Flora of HIV-Associated NUP: Murray vs Cobb",
        "table": [
            [
                "**Spirochetes**",
                "Low or variable",
                "Dense in 87.5%"
            ],
            [
                "**Resembles**",
                "Chronic periodontitis",
                "NUG"
            ]
        ]
    },
    {
        "id": "comp_lap_gap",
        "title": "Localized vs Generalized Aggressive Periodontitis",
        "table": [
            [
                "**Onset**",
                "Circumpubertal",
                "Mostly under 30 years"
            ],
            [
                "**Organism**",
                "A. actinomycetemcomitans",
                "P. gingivalis"
            ],
            [
                "**Antibody**",
                "Robust",
                "Poor"
            ],
            [
                "**Teeth**",
                "First molars and incisors",
                "At least three others"
            ],
            [
                "**Course**",
                "Rapid and severe",
                "Episodic"
            ]
        ]
    },
    {
        "id": "comp_lap_chronic",
        "title": "Localized Aggressive vs Chronic Periodontitis",
        "table": [
            [
                "**Onset**",
                "About puberty",
                "Usually significant in the mid-30s or later"
            ],
            [
                "**Rate**",
                "Three to four times faster",
                "Slow"
            ],
            [
                "**Local factors**",
                "Minimal",
                "Abundant plaque and calculus"
            ]
        ]
    },
    {
        "id": "comp_gap_gingival_response",
        "title": "Two Gingival Responses in GAP",
        "table": [
            [
                "**Color**",
                "Fiery red",
                "Pink"
            ],
            [
                "**Stage**",
                "Destructive",
                "Quiescent"
            ],
            [
                "**Bone**",
                "Actively lost",
                "Stationary"
            ]
        ]
    },
    {
        "id": "comp_candidiasis_ohl",
        "title": "Pseudomembranous Candidiasis vs Oral Hairy Leukoplakia",
        "table": [
            [
                "**Site**",
                "Palate, buccal and labial mucosa",
                "Lateral tongue borders"
            ],
            [
                "**Rubs off**",
                "Yes",
                "No"
            ],
            [
                "**Agent**",
                "Candida albicans mostly",
                "EBV (CCP); HPV (ECP)"
            ],
            [
                "**Treatment**",
                "Antifungals",
                "Usually none; HIV drugs, acyclovir"
            ]
        ]
    },
    {
        "id": "comp_ks_ba",
        "title": "Kaposi's Sarcoma vs Bacillary Angiomatosis",
        "table": [
            [
                "**Nature**",
                "Vascular neoplasm",
                "Infectious vascular proliferation"
            ],
            [
                "**Agent**",
                "HHV-8 associated",
                "Rickettsia-like organisms"
            ],
            [
                "**Treatment**",
                "Vinblastine, laser, radiation",
                "Erythromycin or doxycycline"
            ]
        ]
    },
    {
        "id": "comp_lge_nug_nup_nus",
        "title": "LGE vs NUG vs NUP vs NUS",
        "table": [
            [
                "**Necrosis**",
                "None",
                "Papilla and margin",
                "Papilla, margin, bone",
                "Beyond the gingiva"
            ],
            [
                "**Attachment loss**",
                "None",
                "Soft tissue only",
                "Rapid",
                "Extensive"
            ],
            [
                "**Key treatment**",
                "Scaling, irrigation, fluconazole if persistent",
                "Gentle debridement, chlorhexidine",
                "Debridement, irrigation, metronidazole",
                "Metronidazole, bone removal"
            ]
        ]
    },
    {
        "id": "comp_ebdm_traditional",
        "title": "Evidence-Based vs Traditional Decision Making",
        "table": [
            [
                "**Basis**",
                "Scientific evidence, expertise, patient values",
                "Intuition, unsystematic experience, pathophysiologic rationale"
            ],
            [
                "**Rules**",
                "Formal rules for interpreting research",
                "Individual experience or authorities"
            ],
            [
                "**Authority**",
                "Lower value",
                "Relied upon"
            ]
        ]
    },
    {
        "id": "comp_sr_literature_review",
        "title": "Systematic Review vs Literature Review",
        "table": [
            [
                "**Focus**",
                "Specific, narrow",
                "Range of issues, broad"
            ],
            [
                "**Conducted by**",
                "Multidisciplinary team",
                "Individual"
            ],
            [
                "**Selection**",
                "Preestablished criteria",
                "Criteria not preestablished"
            ],
            [
                "**Synthesis**",
                "May combine results statistically",
                "Descriptive"
            ]
        ]
    },
    {
        "id": "comp_cohort_case_control",
        "title": "Cohort vs Case-Control Study",
        "table": [
            [
                "**Starts from**",
                "Exposure",
                "Endpoint"
            ],
            [
                "**Compares**",
                "Endpoint frequency",
                "Prevalence of exposure"
            ],
            [
                "**Level**",
                "2",
                "3"
            ]
        ]
    },
    {
        "id": "comp_true_surrogate",
        "title": "True vs Surrogate Endpoint",
        "table": [
            [
                "**Nature**",
                "Tangible",
                "Intangible substitute"
            ],
            [
                "**Example**",
                "Tooth loss",
                "Probing depth"
            ],
            [
                "**Value**",
                "Shows real benefit",
                "Benefit may not follow"
            ]
        ]
    },
    {
        "id": "comp_type1_type2",
        "title": "Type I vs Type II Error",
        "table": [
            [
                "**Conclusion**",
                "Effect claimed, none exists",
                "Effect missed"
            ],
            [
                "**Result**",
                "False-positive",
                "False-negative"
            ],
            [
                "**Usual rate**",
                "1% or 5%",
                "10% or 20%"
            ]
        ]
    },
    {
        "id": "comp_linear_four_step",
        "title": "Linear vs Four-Step Decision Process",
        "table": [
            [
                "**Sequence**",
                "Condition, treatment, outcome",
                "Condition, diagnosis, decision, outcome"
            ],
            [
                "**Diagnosis**",
                "Skipped",
                "Attempted first"
            ],
            [
                "**Risk**",
                "Overtreatment",
                "Long-term outcomes weighed"
            ]
        ]
    },
    {
        "id": "comp_young_old_periodontium",
        "title": "Young vs Older Periodontal Patient",
        "table": [
            [
                "**Gingivitis response**",
                "Less",
                "Greater"
            ],
            [
                "**Treatment response**",
                "Same",
                "Same"
            ],
            [
                "**Maintenance compliance**",
                "Lower",
                "Greater"
            ]
        ]
    },
    {
        "id": "comp_age_hygiene_risk",
        "title": "Age vs Poor Oral Hygiene as Factors",
        "table": [
            [
                "**Odds ratio**",
                "1.24",
                "20.52"
            ],
            [
                "**Status**",
                "Background or associated factor",
                "Major determinant"
            ]
        ]
    },
    {
        "id": "comp_1989_1999",
        "title": "AAP 1989 vs AAP 1999 Classification",
        "table": [
            [
                "**Slow form**",
                "Adult periodontitis",
                "Chronic periodontitis"
            ],
            [
                "**Rapid form**",
                "Early-onset periodontitis",
                "Aggressive periodontitis"
            ],
            [
                "**Refractory**",
                "Separate form",
                "Not a separate entity"
            ],
            [
                "**Gingival disease**",
                "Absent",
                "Separate section"
            ]
        ]
    },
    {
        "id": "comp_plaque_nonplaque",
        "title": "Plaque-Induced vs Non-Plaque-Induced Gingival Disease",
        "table": [
            [
                "**Frequency**",
                "Most common",
                "Rare"
            ],
            [
                "**Groups**",
                "Four",
                "Eight"
            ],
            [
                "**Example**",
                "Pregnancy gingivitis",
                "Herpetic gingivostomatitis"
            ]
        ]
    },
    {
        "id": "comp_endo_perio",
        "title": "Endodontic-Periodontal vs Periodontal-Endodontic Lesion",
        "table": [
            [
                "**First event**",
                "Pulpal necrosis",
                "Periodontal pocket"
            ],
            [
                "**Route**",
                "Ligament or accessory canal",
                "Accessory canal or apical foramen"
            ],
            [
                "**Treatment (ECP)**",
                "Endodontic alone",
                "Endodontic and periodontal, or extraction"
            ]
        ]
    },
    {
        "id": "comp_prev_incid",
        "title": "Prevalence vs Incidence",
        "table": [
            [
                "**Cases**",
                "New and old",
                "New only"
            ],
            [
                "**Study**",
                "Cross-sectional",
                "Longitudinal"
            ],
            [
                "**ECP key**",
                "Proportion",
                "Rate"
            ]
        ]
    },
    {
        "id": "comp_sens_spec",
        "title": "Sensitivity vs Specificity",
        "table": [
            [
                "**Subjects**",
                "With disease",
                "Without disease"
            ],
            [
                "**Formula**",
                "A / (A + C)",
                "D / (B + D)"
            ],
            [
                "**Most informative**",
                "When negative",
                "When positive"
            ]
        ]
    },
    {
        "id": "comp_pi_pdi",
        "title": "Russell's PI vs Ramfjord's PDI",
        "table": [
            [
                "**Teeth**",
                "All present",
                "Six selected"
            ],
            [
                "**Probe**",
                "No",
                "Yes"
            ],
            [
                "**Scores**",
                "0, 1, 2, (4), 6, 8",
                "0 to 6"
            ]
        ]
    },
    {
        "id": "comp_limited_comprehensive_plaque_instruction",
        "title": "Limited vs Comprehensive Plaque Control Instruction",
        "table": [
            [
                "**Step**",
                "1, first appointment",
                "5, after calculus, restorations and caries"
            ],
            [
                "**Aids**",
                "Toothbrush only",
                "Brush, floss and other aids"
            ],
            [
                "**Surfaces**",
                "Smooth and regular",
                "All supragingival areas"
            ]
        ]
    },
    {
        "id": "comp_manual_powered_toothbrush",
        "title": "Manual vs Powered Toothbrush",
        "table": [
            [
                "**Technique**",
                "Must be learnt",
                "Systematic placement only"
            ],
            [
                "**Plaque removal**",
                "Good",
                "As good, if not slightly better"
            ],
            [
                "**Best for**",
                "Most patients",
                "Children, disabled, caregivers, orthodontic patients"
            ]
        ]
    },
    {
        "id": "comp_bass_stillman_charters",
        "title": "Bass vs Modified Stillman vs Charters",
        "table": [
            [
                "**Bristles**",
                "Into the sulcus",
                "Apical, half on gingiva",
                "Toward the crown"
            ],
            [
                "**Part used**",
                "Tips",
                "Sides",
                "Sides"
            ],
            [
                "**Use**",
                "Routine periodontal",
                "Recession",
                "After surgery"
            ]
        ]
    },
    {
        "id": "comp_floss_interdental_brush",
        "title": "Dental Floss vs Interdental Brush",
        "table": [
            [
                "**Embrasure**",
                "Type 1",
                "Type 2"
            ],
            [
                "**Root**",
                "Flat or convex",
                "Concave, furcations"
            ],
            [
                "**Plaque in periodontitis**",
                "Slightly less removed",
                "Slightly more removed"
            ]
        ]
    },
    {
        "id": "comp_chlorhexidine_essential_oil",
        "title": "Chlorhexidine vs Essential Oil Rinse",
        "table": [
            [
                "**Plaque reduction**",
                "45-61%",
                "20-35%"
            ],
            [
                "**Gingivitis reduction**",
                "27-67%",
                "25-35%"
            ],
            [
                "**Access**",
                "Prescription",
                "Nonprescription"
            ],
            [
                "**Side effects**",
                "Brown stain, taste change",
                "Fewer"
            ]
        ]
    },
    {
        "id": "comp_supragingival_subgingival_irrigation",
        "title": "Supragingival vs Subgingival Irrigation",
        "table": [
            [
                "**Tip**",
                "Plastic nozzle, 90-degree bend",
                "Soft rubber tip"
            ],
            [
                "**Placement**",
                "Across the papilla, 10-15 seconds",
                "3 mm into the pocket, a few seconds"
            ],
            [
                "**Antibiotic premedication patients**",
                "Allowed",
                "Avoid"
            ]
        ]
    },
    {
        "id": "comp_plaque_record_bleeding_index",
        "title": "Plaque Control Record vs Bleeding Points Index",
        "table": [
            [
                "**Shows**",
                "Compliance",
                "Control of inflammation"
            ],
            [
                "**Needs**",
                "Disclosing agent",
                "Probe, 30 seconds"
            ],
            [
                "**Goal**",
                "10% or fewer",
                "10% or fewer; 0 ideal"
            ]
        ]
    },
    {
        "id": "comp_gracey_universal_curette",
        "title": "Gracey vs Universal Curette",
        "table": [
            [
                "**Area**",
                "Specific",
                "All"
            ],
            [
                "**Edges used**",
                "One, outer",
                "Both"
            ],
            [
                "**Curvature**",
                "Two planes",
                "One plane"
            ],
            [
                "**Blade to shank**",
                "60-70 degrees",
                "90 degrees"
            ]
        ]
    },
    {
        "id": "comp_sickle_curette",
        "title": "Sickle Scaler vs Curette",
        "table": [
            [
                "**Section**",
                "Triangular",
                "Semicircular"
            ],
            [
                "**End**",
                "Pointed tip",
                "Rounded toe"
            ],
            [
                "**Main use**",
                "Supragingival",
                "Subgingival, root planing"
            ]
        ]
    },
    {
        "id": "comp_magnetostrictive_piezoelectric",
        "title": "Magnetostrictive vs Piezoelectric Scaler",
        "table": [
            [
                "**Motion**",
                "Elliptic",
                "Linear"
            ],
            [
                "**Active sides**",
                "All",
                "Two"
            ],
            [
                "**Tip heat**",
                "Yes",
                "Frictional only"
            ]
        ]
    },
    {
        "id": "comp_hand_ultrasonic_scaling",
        "title": "Hand vs Ultrasonic Instruments",
        "table": [
            [
                "**Tactile sense**",
                "Superior",
                "Poorer"
            ],
            [
                "**Aerosol**",
                "None",
                "Contaminated"
            ],
            [
                "**Time**",
                "Longer",
                "Shorter"
            ]
        ]
    },
    {
        "id": "comp_scaling_root_planing",
        "title": "Scaling vs Root Planing",
        "table": [
            [
                "**Removes**",
                "Plaque and calculus",
                "Embedded calculus and portions of cementum"
            ],
            [
                "**Stroke**",
                "Short, powerful",
                "Longer, lighter"
            ],
            [
                "**Surface**",
                "Crown and root",
                "Root"
            ]
        ]
    },
    {
        "id": "comp_cavitation_acoustic_streaming",
        "title": "Cavitation vs Acoustic Streaming",
        "table": [
            [
                "**Event**",
                "Bubbles collapse",
                "Continuous stream under pressure"
            ],
            [
                "**Effect**",
                "Lysis of cell wall",
                "Acts on gram-negative rods"
            ]
        ]
    },
    {
        "id": "comp_sharpen_universal_gracey",
        "title": "Sharpening Universal vs Gracey Curettes",
        "table": [
            [
                "**Edges**",
                "Both",
                "Outer only"
            ],
            [
                "**Stone path**",
                "Straight",
                "Turned along the curve"
            ],
            [
                "**Stone to face**",
                "100-110 degrees",
                "100-110 degrees"
            ]
        ]
    },
    {
        "id": "comp_antiseptic_vs_antibiotic",
        "title": "Antiseptic vs Antibiotic",
        "table": [
            [
                "**Feature**",
                "**Antiseptic**",
                "**Antibiotic**"
            ],
            [
                "**Origin**",
                "Chemical antimicrobial agent",
                "Natural, semisynthetic or synthetic (CCP); from microorganisms (ECP)"
            ],
            [
                "**Applied**",
                "Topically or subgingivally",
                "Systemically or locally"
            ],
            [
                "**Spectrum**",
                "Destroys microorganisms, inhibits reproduction or metabolism",
                "Selective microorganisms at low concentration"
            ],
            [
                "**Example**",
                "Chlorhexidine",
                "Doxycycline"
            ]
        ]
    },
    {
        "id": "comp_systemic_vs_local_administration_of_antimicrobials",
        "title": "Systemic vs Local Administration of Antimicrobials",
        "table": [
            [
                "**Feature**",
                "**Systemic**",
                "**Local**"
            ],
            [
                "**Tissue-invading bacteria**",
                "Reached",
                "Extrapocket sites unaffected"
            ],
            [
                "**Sites**",
                "Multiple, simultaneously",
                "Few localized sites"
            ],
            [
                "**Concentration in the pocket**",
                "Lower",
                "Greater, with reduced dose"
            ],
            [
                "**Side effects**",
                "Gastrointestinal upset, resistance, interactions",
                "Systemic effects reduced; superinfection or hypersensitivity possible"
            ],
            [
                "**Compliance**",
                "Depends on the patient",
                "Independent, if professionally placed"
            ]
        ]
    },
    {
        "id": "comp_tetracycline_vs_metronidazole",
        "title": "Tetracycline vs Metronidazole",
        "table": [
            [
                "**Feature**",
                "**Tetracycline**",
                "**Metronidazole**"
            ],
            [
                "**Action**",
                "Bacteriostatic",
                "Bactericidal to anaerobes"
            ],
            [
                "**Main target**",
                "A. actinomycetemcomitans; gram positive more than gram negative",
                "P. gingivalis, P. intermedia, spirochetes"
            ],
            [
                "**Main use**",
                "Localized aggressive periodontitis",
                "NUG, refractory periodontitis (combined)"
            ],
            [
                "**Extra property**",
                "Anticollagenase, inhibits bone resorption",
                "None described"
            ],
            [
                "**Warning**",
                "Pregnancy, food and antacids",
                "Alcohol, warfarin, lithium"
            ]
        ]
    },
    {
        "id": "comp_amoxicillin_vs_augmentin",
        "title": "Amoxicillin vs Augmentin",
        "table": [
            [
                "**Feature**",
                "**Amoxicillin**",
                "**Augmentin**"
            ],
            [
                "**Content**",
                "Amoxicillin",
                "Amoxicillin with clavulanate potassium"
            ],
            [
                "**Penicillinase**",
                "Susceptible",
                "Resistant"
            ],
            [
                "**Dose**",
                "500 mg three times daily, 8 days (CCP) or 1 week (ECP)",
                "375 mg three times or 625 mg twice daily, 1 week"
            ]
        ]
    },
    {
        "id": "comp_tetracycline_fiber_vs_chlorhexidine_chip",
        "title": "Tetracycline Fiber vs Chlorhexidine Chip",
        "table": [
            [
                "**Feature**",
                "**Tetracycline fiber**",
                "**Chlorhexidine chip**"
            ],
            [
                "**Agent**",
                "Antibiotic, 12.7 mg per 9 inches",
                "Antiseptic, 2.5 mg"
            ],
            [
                "**Carrier**",
                "Ethylene/vinyl acetate",
                "Hydrolyzed gelatin with glutaraldehyde"
            ],
            [
                "**Level in crevicular fluid**",
                "Over 1300 micrograms/ml, 10 days",
                "Over 100 micrograms/ml, at least 7 days"
            ],
            [
                "**Removal**",
                "Second visit at 10 days",
                "None; degrades in 7 to 10 days"
            ],
            [
                "**Problem**",
                "10 minutes or more per tooth; candidiasis",
                "Slight pain and swelling in 24 hours"
            ]
        ]
    },
    {
        "id": "comp_antimicrobial_vs_subantimicrobial_doxycycline",
        "title": "Antimicrobial vs Subantimicrobial Doxycycline",
        "table": [
            [
                "**Feature**",
                "**Antimicrobial dose**",
                "**Subantimicrobial dose**"
            ],
            [
                "**Dose**",
                "100 mg twice on day 1, then 100 mg daily",
                "20 mg twice daily"
            ],
            [
                "**Target**",
                "Bacteria",
                "Host collagenase"
            ],
            [
                "**Resistance**",
                "Possible",
                "Not seen"
            ],
            [
                "**Product**",
                "Generic doxycycline",
                "Periostat"
            ]
        ]
    },
    {
        "id": "comp_cox_1_vs_cox_2",
        "title": "COX-1 vs COX-2",
        "table": [
            [
                "**Feature**",
                "**COX-1**",
                "**COX-2**"
            ],
            [
                "**Expression**",
                "Constitutive",
                "Induced by cytokines, growth factors, lipopolysaccharide"
            ],
            [
                "**Function**",
                "Antithrombogenic and cytoprotective",
                "Inflammatory prostaglandins"
            ],
            [
                "**Inhibition**",
                "Ulceration and impaired hemostasis",
                "Reduced inflammation"
            ],
            [
                "**Inhibitors (ECP)**",
                "Indomethacin, naproxen, flurbiprofen",
                "Rofecoxib"
            ]
        ]
    },
    {
        "id": "comp_antimicrobial_vs_host_modulatory_therapy",
        "title": "Antimicrobial vs Host Modulatory Therapy",
        "table": [
            [
                "**Feature**",
                "**Antimicrobial therapy**",
                "**Host modulatory therapy**"
            ],
            [
                "**Target**",
                "Bacterial challenge",
                "Host response"
            ],
            [
                "**Examples**",
                "Root planing, local or systemic antibiotics",
                "SDD, Emdogain"
            ],
            [
                "**Limitation**",
                "Recolonization, resistance",
                "Not a substitute for plaque control"
            ]
        ]
    },
    {
        "id": "comp_one_month_vs_three_month_sdd_regimen",
        "title": "One-Month vs Three-Month SDD Regimen",
        "table": [
            [
                "**Feature**",
                "**1 month**",
                "**3 months**"
            ],
            [
                "**Collagenase during therapy**",
                "Reduced",
                "Reduced by 47.3%"
            ],
            [
                "**After stopping**",
                "Rapid rebound to placebo levels",
                "No rebound to baseline"
            ],
            [
                "**Verdict**",
                "Insufficient",
                "Minimum effective course"
            ]
        ]
    },
    {
        "id": "comp_local_antibiotic_vs_sdd",
        "title": "Local Antibiotic vs SDD",
        "table": [
            [
                "**Feature**",
                "**Local antibiotic**",
                "**SDD**"
            ],
            [
                "**Route**",
                "Into the pocket",
                "Systemic, 20 mg twice daily"
            ],
            [
                "**Action**",
                "Antibacterial concentration at the site",
                "Host response modulation"
            ],
            [
                "**Sites**",
                "Specific residual pockets",
                "Whole dentition"
            ],
            [
                "**Together**",
                "Complementary",
                "Complementary"
            ]
        ]
    },
    {
        "id": "comp_magnetostrictive_vs_piezoelectric_ccp_ch_54",
        "title": "Magnetostrictive vs Piezoelectric (CCP Ch 54)",
        "table": [
            [
                "**Feature**",
                "**Magnetostrictive**",
                "**Piezoelectric**"
            ],
            [
                "**Transducer**",
                "Metal stack",
                "Ceramic discs"
            ],
            [
                "**Tip motion**",
                "Elliptic or orbital",
                "Linear"
            ],
            [
                "**Active surfaces**",
                "Four",
                "Two"
            ],
            [
                "**Tip change**",
                "Insert seated in the handpiece",
                "Screwed in with a wrench"
            ],
            [
                "**Pacemaker**",
                "Avoid",
                "Not specified in this chapter; ECP key includes it"
            ]
        ]
    },
    {
        "id": "comp_manual_tuned_vs_auto_tuned_ultrasonic_units",
        "title": "Manual-Tuned vs Auto-Tuned Ultrasonic Units",
        "table": [
            [
                "**Feature**",
                "**Manual-tuned**",
                "**Auto-tuned**"
            ],
            [
                "**Knobs**",
                "Three: water, tuning, power",
                "Two: water, power"
            ],
            [
                "**Frequency**",
                "Adjusted by the clinician",
                "Kept stable by feedback"
            ]
        ]
    },
    {
        "id": "comp_hand_vs_power_driven_instruments_ccp_ch_54",
        "title": "Hand vs Power-Driven Instruments (CCP Ch 54)",
        "table": [
            [
                "**Feature**",
                "**Hand**",
                "**Power-driven**"
            ],
            [
                "**Clinical outcome**",
                "Similar",
                "Similar"
            ],
            [
                "**Time per tooth**",
                "5.9 minutes",
                "3.9 minutes (ultrasonic)"
            ],
            [
                "**Class II and III furcations**",
                "Less effective",
                "More effective"
            ],
            [
                "**Root loss**",
                "108.9 micrometers",
                "11.6 ultrasonic, 93.5 sonic"
            ],
            [
                "**Aerosol**",
                "Less",
                "More, with blood"
            ],
            [
                "**Infectious disease**",
                "Preferred",
                "Avoid"
            ]
        ]
    },
    {
        "id": "comp_professional_vs_home_irrigation",
        "title": "Professional vs Home Irrigation",
        "table": [
            [
                "**Feature**",
                "**Professional**",
                "**Home**"
            ],
            [
                "**When**",
                "Therapy phase, once or a few times",
                "Daily, maintenance phase"
            ],
            [
                "**Instrument**",
                "Blunt cannula, 1 to 3 mm into the pocket",
                "Pulsating irrigator with jet or soft tip"
            ],
            [
                "**Penetration**",
                "70% to 95%",
                "50% jet tip; 64% to 90% subgingival tip"
            ],
            [
                "**Benefit**",
                "None or minimal beyond root planing",
                "Less gingivitis, bleeding and pathogens"
            ]
        ]
    },
    {
        "id": "comp_standard_jet_tip_vs_subgingival_tip",
        "title": "Standard Jet Tip vs Subgingival Tip",
        "table": [
            [
                "**Feature**",
                "**Standard jet tip**",
                "**Subgingival tip**"
            ],
            [
                "**Position**",
                "At or coronal to the margin",
                "Slightly below the margin"
            ],
            [
                "**Penetration**",
                "About 50%",
                "90% to 6 mm; 64% deeper"
            ],
            [
                "**Use**",
                "Full mouth",
                "Deep pocket, furcation, implant, bridge"
            ]
        ]
    },
    {
        "id": "comp_irrigation_vs_rinsing_with_chlorhexidine",
        "title": "Irrigation vs Rinsing With Chlorhexidine",
        "table": [
            [
                "**Feature**",
                "**Irrigation 0.06%**",
                "**Rinsing 0.12%**"
            ],
            [
                "**Marginal bleeding reduction**",
                "46.5%",
                "26.4%"
            ],
            [
                "**Bleeding on probing reduction**",
                "35.4%",
                "15%"
            ],
            [
                "**Subgingival pathogens**",
                "Reduced (0.04% in Chaves et al.)",
                "Not reduced"
            ]
        ]
    },
    {
        "id": "comp_physiologic_vs_traumatic_occlusion",
        "title": "Physiologic vs Traumatic Occlusion",
        "table": [
            [
                "**Feature**",
                "**Physiologic**",
                "**Nonphysiologic (traumatic)**"
            ],
            [
                "**Disease or dysfunction**",
                "Absent",
                "Present, from tissue injury"
            ],
            [
                "**Signs**",
                "Stable closure, axial loading, comfort",
                "Mobility, fremitus, widened ligament, pain"
            ],
            [
                "**Treatment**",
                "None",
                "May be indicated"
            ]
        ]
    },
    {
        "id": "comp_working_vs_nonworking_side",
        "title": "Working vs Nonworking Side",
        "table": [
            [
                "**Feature**",
                "**Working side**",
                "**Nonworking side**"
            ],
            [
                "**Mandible moves**",
                "Away from the midline",
                "Toward the midline"
            ],
            [
                "**Other name**",
                "None given",
                "Balancing side"
            ]
        ]
    },
    {
        "id": "comp_interocclusal_appliance_vs_occlusal_adjustment",
        "title": "Interocclusal Appliance vs Occlusal Adjustment",
        "table": [
            [
                "**Feature**",
                "**Interocclusal appliance**",
                "**Occlusal adjustment**"
            ],
            [
                "**Reversibility**",
                "Reversible",
                "Irreversible"
            ],
            [
                "**Method**",
                "Hard acrylic or composite resin covering an arch",
                "Selective reshaping of occlusal surfaces"
            ],
            [
                "**Bruxism**",
                "Effective in management",
                "No evidence of benefit"
            ],
            [
                "**Order**",
                "First",
                "After, if still needed"
            ]
        ]
    },
    {
        "id": "comp_primary_vs_secondary_occlusal_trauma_management",
        "title": "Primary vs Secondary Occlusal Trauma: Management",
        "table": [
            [
                "**Feature**",
                "**Primary**",
                "**Secondary**"
            ],
            [
                "**Support**",
                "Adequate",
                "Reduced"
            ],
            [
                "**Force**",
                "Excessive",
                "Normal"
            ],
            [
                "**Therapy**",
                "Conservative; grinding and night guard if mobility progresses",
                "Advanced therapy, grinding and splinting"
            ]
        ]
    },
    {
        "id": "comp_pressure_side_vs_tension_side",
        "title": "Pressure Side vs Tension Side",
        "table": [
            [
                "**Feature**",
                "**Pressure side**",
                "**Tension side**"
            ],
            [
                "**Ligament**",
                "Compressed",
                "Stretched"
            ],
            [
                "**Bone**",
                "Resorption",
                "Formation"
            ],
            [
                "**With heavy force**",
                "Ischemia and hyalinization",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_short_term_vs_long_term_effects_of_orthodontic_ban",
        "title": "Short-Term vs Long-Term Effects of Orthodontic Bands",
        "table": [
            [
                "**Feature**",
                "**Short term**",
                "**Long term**"
            ],
            [
                "**Gingiva**",
                "Gingivitis and hyperplasia",
                "Not described"
            ],
            [
                "**Attachment**",
                "Mostly no loss",
                "Loss, or no effect"
            ],
            [
                "**Root**",
                "Not described",
                "Resorption possible"
            ]
        ]
    },
    {
        "id": "comp_osseous_crater_vs_hemiseptal_defect",
        "title": "Osseous Crater vs Hemiseptal Defect",
        "table": [
            [
                "**Feature**",
                "**Osseous crater**",
                "**Hemiseptal defect**"
            ],
            [
                "**Walls**",
                "Two",
                "One or two"
            ],
            [
                "**Typical site**",
                "Interproximal",
                "Tipped or supererupted tooth"
            ],
            [
                "**Orthodontics**",
                "Does not help",
                "Usually eliminates it"
            ],
            [
                "**Surgery**",
                "Before orthodontics, if needed",
                "Rarely needed"
            ]
        ]
    },
    {
        "id": "comp_bracket_placement_healthy_vs_reduced_bone",
        "title": "Bracket Placement: Healthy vs Reduced Bone",
        "table": [
            [
                "**Feature**",
                "**Healthy periodontium**",
                "**Advanced horizontal bone loss**"
            ],
            [
                "**Guide**",
                "Incisal edges and marginal ridges",
                "Bone level"
            ],
            [
                "**Crown reduction**",
                "Not described",
                "Often considerable"
            ],
            [
                "**Aim**",
                "Level crowns and junctions",
                "Better bone form and crown-to-root ratio"
            ]
        ]
    },
    {
        "id": "comp_rapid_vs_slow_eruption",
        "title": "Rapid vs Slow Eruption",
        "table": [
            [
                "**Feature**",
                "**Rapid**",
                "**Slow**"
            ],
            [
                "**Bone**",
                "Left behind temporarily",
                "Follows the root"
            ],
            [
                "**Procedure**",
                "Circumferential fiberotomy",
                "Crown lengthening"
            ]
        ]
    },
    {
        "id": "comp_extrusion_vs_intrusion_of_an_incisor",
        "title": "Extrusion vs Intrusion of an Incisor",
        "table": [
            [
                "**Feature**",
                "**Extrusion**",
                "**Intrusion**"
            ],
            [
                "**Gingival margin moves**",
                "Coronally",
                "Apically"
            ],
            [
                "**Incisal edge**",
                "Equilibrated",
                "Restored"
            ],
            [
                "**Used for**",
                "Fractured root; longer central incisor",
                "Abraded, overerupted incisor"
            ]
        ]
    },
    {
        "id": "comp_reversible_vs_irreversible_pulpitis",
        "title": "Reversible vs Irreversible Pulpitis",
        "table": [
            [
                "**Feature**",
                "**Reversible**",
                "**Irreversible**"
            ],
            [
                "**Pain**",
                "Brief, on stimulation",
                "Prolonged or spontaneous"
            ],
            [
                "**Heat**",
                "Short response",
                "Immediate, prolonged pain"
            ],
            [
                "**Outcome**",
                "Recovers",
                "Necrosis"
            ]
        ]
    },
    {
        "id": "comp_retrograde_periodontitis_vs_retrograde_pulpitis",
        "title": "Retrograde Periodontitis vs Retrograde Pulpitis",
        "table": [
            [
                "**Feature**",
                "**Retrograde periodontitis**",
                "**Retrograde pulpitis**"
            ],
            [
                "**Origin**",
                "Pulp",
                "Periodontium"
            ],
            [
                "**Direction**",
                "Pulp to periodontal tissues",
                "Pocket to pulp"
            ],
            [
                "**Frequency**",
                "Well documented effect of pulpal disease",
                "Quite rare, if it exists"
            ]
        ]
    },
    {
        "id": "comp_periodontal_vs_periapical_abscess",
        "title": "Periodontal vs Periapical Abscess",
        "table": [
            [
                "**Feature**",
                "**Periodontal**",
                "**Periapical**"
            ],
            [
                "**Pulp**",
                "Vital; normal response",
                "No response"
            ],
            [
                "**Pain**",
                "Dull or absent; usually not severe",
                "Dull, continuous; may be extreme"
            ],
            [
                "**Percussion**",
                "Usually normal",
                "Sensitive"
            ],
            [
                "**Pockets**",
                "Throughout the mouth",
                "Single"
            ]
        ]
    },
    {
        "id": "comp_primary_endodontic_vs_primary_periodontal_lesion",
        "title": "Primary Endodontic vs Primary Periodontal Lesion",
        "table": [
            [
                "**Feature**",
                "**Primary endodontic**",
                "**Primary periodontal**"
            ],
            [
                "**Vitality**",
                "Negative",
                "Vital"
            ],
            [
                "**Treatment**",
                "Root canal therapy only",
                "Periodontal therapy"
            ],
            [
                "**Prognosis**",
                "Excellent, 3-6 months",
                "Depends on periodontal therapy"
            ]
        ]
    },
    {
        "id": "comp_resective_vs_regenerative_pocket_surgery",
        "title": "Resective vs Regenerative Pocket Surgery",
        "table": [
            [
                "**Feature**",
                "**Resective**",
                "**Regenerative**"
            ],
            [
                "**Techniques**",
                "Gingivectomy, apically displaced flap, undisplaced flap",
                "Flaps with grafts and membranes"
            ],
            [
                "**How depth is reduced**",
                "Pocket wall removed or displaced, with or without osseous resection",
                "Lost tissue re-formed"
            ]
        ]
    },
    {
        "id": "comp_active_vs_inactive_pocket",
        "title": "Active vs Inactive Pocket",
        "table": [
            [
                "**Feature**",
                "**Active**",
                "**Inactive**"
            ],
            [
                "**Bone**",
                "Being lost",
                "Quiescent"
            ],
            [
                "**Bleeding**",
                "Spontaneous or on probing",
                "Inflammatory changes subsided"
            ],
            [
                "**When seen**",
                "Before therapy",
                "After Phase I therapy"
            ],
            [
                "**Outlook**",
                "Progression",
                "May recur; may heal with long junctional epithelium"
            ]
        ]
    },
    {
        "id": "comp_pocket_therapy_vs_correction_of_morphologic_defects",
        "title": "Pocket Therapy vs Correction of Morphologic Defects",
        "table": [
            [
                "**Feature**",
                "**Pocket reduction surgery**",
                "**Correction of morphologic defects**"
            ],
            [
                "**Aim**",
                "Treats diseased pocket walls",
                "Corrects defects that may predispose to disease"
            ],
            [
                "**Tissue state**",
                "Pockets present",
                "Noninflamed, no pockets"
            ],
            [
                "**Examples**",
                "Gingivectomy, flaps",
                "Grafts, root coverage, crown lengthening"
            ]
        ]
    },
    {
        "id": "comp_edematous_vs_fibrotic_pocket_wall",
        "title": "Edematous vs Fibrotic Pocket Wall",
        "table": [
            [
                "**Feature**",
                "**Edematous**",
                "**Fibrotic**"
            ],
            [
                "**Response to scaling**",
                "Shrinks; depth reduced or eliminated",
                "Not appreciably reduced"
            ],
            [
                "**Treatment of choice**",
                "Scaling and root planing",
                "Surgery: gingivectomy or modified flap"
            ]
        ]
    },
    {
        "id": "comp_pocket_surgery_anterior_vs_posterior_teeth",
        "title": "Pocket Surgery: Anterior vs Posterior Teeth",
        "table": [
            [
                "**Feature**",
                "**Anterior**",
                "**Posterior**"
            ],
            [
                "**Roots and access**",
                "Single rooted, easy",
                "Furcations, difficult"
            ],
            [
                "**Esthetics**",
                "Important",
                "Usually no problem"
            ],
            [
                "**Osseous defects**",
                "Less often",
                "More often"
            ],
            [
                "**First therapy**",
                "Scaling and root planing",
                "Surgery frequently indicated"
            ],
            [
                "**If reconstruction is possible**",
                "Papilla preservation flap",
                "Papilla preservation flap"
            ],
            [
                "**Bone contouring**",
                "Infrequent: apically displaced flap",
                "Common for craters"
            ]
        ]
    },
    {
        "id": "comp_oxidized_cellulose_vs_oxidized_regenerated_cellulose",
        "title": "Oxidized Cellulose vs Oxidized Regenerated Cellulose",
        "table": [
            [
                "**Feature**",
                "**Oxidized cellulose (Oxycel)**",
                "**Oxidized regenerated cellulose (Surgicel)**"
            ],
            [
                "**Form**",
                "Modified surgical gauze, friable",
                "Cloth or thin gauze, more uniform"
            ],
            [
                "**Surface dressing**",
                "No: inhibits epithelialization",
                "Yes: does not impair epithelialization"
            ],
            [
                "**Bone**",
                "Do not place adjacent to bone",
                "Not in deep wounds; may interfere with bone formation"
            ],
            [
                "**Special property**",
                "Forms an artificial clot",
                "Bactericidal"
            ]
        ]
    },
    {
        "id": "comp_office_vs_hospital_periodontal_surgery",
        "title": "Office vs Hospital Periodontal Surgery",
        "table": [
            [
                "**Feature**",
                "**Office**",
                "**Hospital**"
            ],
            [
                "**Extent**",
                "Sextant or quadrant",
                "Full mouth in one session"
            ],
            [
                "**Anesthesia**",
                "Local, with or without sedation",
                "Local, or general plus local"
            ],
            [
                "**Pack**",
                "1 week per area, repeated",
                "1 week in total"
            ],
            [
                "**Indication**",
                "Routine",
                "Apprehension, convenience, protection"
            ]
        ]
    },
    {
        "id": "comp_eugenol_vs_noneugenol_periodontal_packs",
        "title": "Eugenol vs Noneugenol Periodontal Packs",
        "table": [
            [
                "**Feature**",
                "**Zinc oxide-eugenol**",
                "**Noneugenol (Coe-Pak)**"
            ],
            [
                "**Reaction**",
                "Zinc oxide with eugenol",
                "Metallic oxide with fatty acids"
            ],
            [
                "**Supplied as**",
                "Powder and liquid",
                "Two tubes of paste"
            ],
            [
                "**Allergy**",
                "Eugenol: redness, burning",
                "No eugenol or asbestos; rosin allergy reported"
            ],
            [
                "**Fracture strength**",
                "Lower",
                "Better"
            ],
            [
                "**Example**",
                "Wondr-Pak",
                "Coe-Pak, Periocare, Perioputty"
            ]
        ]
    },
    {
        "id": "comp_postoperative_swelling_reaction_vs_needs_antibiotics",
        "title": "Postoperative Swelling: Reaction vs Needs Antibiotics",
        "table": [
            [
                "**Feature**",
                "**Usual inflammatory reaction**",
                "**Needs antibiotics**"
            ],
            [
                "**Pain**",
                "Soft and painless",
                "Increased pain or worsening"
            ],
            [
                "**Course**",
                "First 2 days, gone by the fourth",
                "Persists"
            ],
            [
                "**Treatment**",
                "None; keep the pack",
                "Amoxicillin 500 mg every 8 hours for 1 week, moist heat"
            ]
        ]
    },
    {
        "id": "comp_desensitizing_agents_home_vs_office",
        "title": "Desensitizing Agents: Home vs Office",
        "table": [
            [
                "**Feature**",
                "**Used by the patient**",
                "**Used in the office**"
            ],
            [
                "**Agents**",
                "Strontium chloride, potassium nitrate, sodium citrate",
                "Oxalates, fluorides, varnishes, resins, bonding agents"
            ],
            [
                "**Form**",
                "Dentifrice",
                "Solution, coating or restoration"
            ],
            [
                "**Action**",
                "Crystalline salts block tubules",
                "Crystals or a coating block tubules"
            ],
            [
                "**Limitation**",
                "At least 2 weeks of continuous use",
                "Often short lived; can be repeated"
            ]
        ]
    },
    {
        "id": "comp_kirkland_vs_orban_knife",
        "title": "Kirkland vs Orban Knife",
        "table": [
            [
                "**Feature**",
                "**Kirkland**",
                "**Orban**"
            ],
            [
                "**Shape**",
                "Kidney",
                "Spear"
            ],
            [
                "**Cutting edge**",
                "Entire periphery",
                "Both sides of the blade"
            ],
            [
                "**Use**",
                "Gingivectomy",
                "Interdental areas"
            ]
        ]
    },
    {
        "id": "comp_electrosection_vs_electrocoagulation",
        "title": "Electrosection vs Electrocoagulation",
        "table": [
            [
                "**Feature**",
                "**Electrosection**",
                "**Electrocoagulation**"
            ],
            [
                "**Use**",
                "Incise, excise, plane",
                "Control hemorrhage"
            ],
            [
                "**Electrode**",
                "Fine single wire or loop",
                "Heavy and bulky"
            ],
            [
                "**Limit**",
                "Keep the tip moving",
                "Needs pressure first; cannot stop flowing blood"
            ]
        ]
    },
    {
        "id": "comp_incisive_canal_vs_greater_palatine_foramen",
        "title": "Incisive Canal vs Greater Palatine Foramen",
        "table": [
            [
                "**Feature**",
                "**Incisive canal**",
                "**Greater palatine foramen**"
            ],
            [
                "**Site**",
                "Midline, anterior palate",
                "3 to 4 mm anterior to the posterior border of the hard palate"
            ],
            [
                "**Contents**",
                "Nasopalatine nerve and vessels",
                "Greater palatine nerve and vessels"
            ],
            [
                "**If cut**",
                "Little consequence",
                "Profuse hemorrhage"
            ]
        ]
    },
    {
        "id": "comp_mental_nerve_vs_lingual_nerve_in_periodontal_surgery",
        "title": "Mental Nerve vs Lingual Nerve in Periodontal Surgery",
        "table": [
            [
                "**Feature**",
                "**Mental nerve**",
                "**Lingual nerve**"
            ],
            [
                "**Danger area**",
                "Premolars, buccal",
                "Third molar, lingual"
            ],
            [
                "**Injured by**",
                "Implants and mucogingival surgery",
                "Injections, extractions, partial-thickness flaps, releasing incisions"
            ]
        ]
    },
    {
        "id": "comp_sublingual_vs_submandibular_space",
        "title": "Sublingual vs Submandibular Space",
        "table": [
            [
                "**Feature**",
                "**Sublingual**",
                "**Submandibular**"
            ],
            [
                "**Relation to mylohyoid**",
                "Above",
                "Below"
            ],
            [
                "**Main contents**",
                "Sublingual gland, Wharton's duct, lingual and hypoglossal nerves",
                "Submandibular gland, lymph nodes"
            ],
            [
                "**Infection**",
                "Raised floor of mouth, little facial swelling",
                "Submandibular line obliterated"
            ]
        ]
    },
    {
        "id": "comp_buccal_vs_masticator_space_infection",
        "title": "Buccal vs Masticator Space Infection",
        "table": [
            [
                "**Feature**",
                "**Buccal**",
                "**Masticator**"
            ],
            [
                "**Site**",
                "Between buccinator and masseter",
                "Around the ramus, with the muscles of mastication"
            ],
            [
                "**Main sign**",
                "Cheek swelling",
                "Severe trismus and pain"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_subgingival_curettage",
        "title": "Gingival vs Subgingival Curettage",
        "table": [
            [
                "**Feature**",
                "**Gingival**",
                "**Subgingival**"
            ],
            [
                "**Tissue removed**",
                "Inflamed tissue lateral to the pocket wall",
                "Junctional epithelium and attachment apical to it"
            ],
            [
                "**Extent**",
                "Pocket wall only",
                "Down to the osseous crest"
            ],
            [
                "**Stroke**",
                "Horizontal",
                "Scooping toward the tooth"
            ]
        ]
    },
    {
        "id": "comp_basic_curettage_vs_enap",
        "title": "Basic Curettage vs ENAP",
        "table": [
            [
                "**Feature**",
                "**Basic curettage**",
                "**ENAP**"
            ],
            [
                "**Instrument**",
                "Curette",
                "Knife"
            ],
            [
                "**Incision**",
                "None",
                "Internal bevel to below the pocket"
            ],
            [
                "**Closure**",
                "Finger pressure; sutures if needed",
                "Sutures and pack"
            ]
        ]
    },
    {
        "id": "comp_gingivectomy_vs_gingivoplasty",
        "title": "Gingivectomy vs Gingivoplasty",
        "table": [
            [
                "**Feature**",
                "**Gingivectomy**",
                "**Gingivoplasty**"
            ],
            [
                "**Purpose**",
                "Eliminate pockets; includes reshaping",
                "Reshape only"
            ],
            [
                "**Pockets**",
                "Present",
                "Absent"
            ],
            [
                "**Typical use**",
                "Suprabony pockets, enlargement",
                "Craters, clefts, thick margins"
            ],
            [
                "**Instruments**",
                "Kirkland and Orban knives",
                "Knives, scalpel, diamond stones, electrodes"
            ]
        ]
    },
    {
        "id": "comp_gingivectomy_vs_gingival_curettage",
        "title": "Gingivectomy vs Gingival Curettage",
        "table": [
            [
                "**Feature**",
                "**Gingivectomy**",
                "**Curettage**"
            ],
            [
                "**What is removed**",
                "Whole pocket wall",
                "Inner diseased lining"
            ],
            [
                "**Depth reduced by**",
                "Excision",
                "Shrinkage"
            ],
            [
                "**Sulcus or surface epithelium**",
                "5 to 14 days",
                "2 to 7 days"
            ],
            [
                "**Healing**",
                "Secondary intention",
                "Long junctional epithelium"
            ]
        ]
    },
    {
        "id": "comp_scalpel_vs_electrosurgery_vs_laser_vs_chemical_gingivectomy",
        "title": "Scalpel vs Electrosurgery vs Laser vs Chemical Gingivectomy",
        "table": [
            [
                "**Feature**",
                "**Scalpel**",
                "**Electrosurgery**",
                "**Laser**",
                "**Chemical**"
            ],
            [
                "**Bleeding**",
                "Controlled by pack",
                "Controlled by current",
                "Not stated",
                "Not stated"
            ],
            [
                "**Depth control**",
                "Good",
                "Risk near bone",
                "Beam reflection risk",
                "None"
            ],
            [
                "**Healing**",
                "Standard",
                "Similar if shallow, poor if deep",
                "Delayed",
                "Slower"
            ],
            [
                "**Status**",
                "Recommended",
                "Superficial procedures only",
                "Excision of overgrowth",
                "Not recommended"
            ]
        ]
    },
    {
        "id": "comp_gingivectomy_vs_flap_for_gingival_enlargement",
        "title": "Gingivectomy vs Flap for Gingival Enlargement",
        "table": [
            [
                "**Feature**",
                "**Gingivectomy**",
                "**Periodontal flap**"
            ],
            [
                "**Teeth involved**",
                "Up to six",
                "More than six"
            ],
            [
                "**Attachment loss, bone defects**",
                "Absent",
                "Present"
            ],
            [
                "**Keratinized tissue left**",
                "At least 3 mm",
                "Can be limited"
            ],
            [
                "**Bevel**",
                "External",
                "Internal, scalloped"
            ],
            [
                "**Bleeding and discomfort**",
                "More",
                "Less"
            ],
            [
                "**Difficulty**",
                "Simple, quick",
                "More demanding"
            ]
        ]
    },
    {
        "id": "comp_leukemic_vs_pregnancy_enlargement_treatment",
        "title": "Leukemic vs Pregnancy Enlargement: Treatment",
        "table": [
            [
                "**Feature**",
                "**Leukemic**",
                "**Pregnancy**"
            ],
            [
                "**Consult**",
                "Hematologist",
                "Not stated in this chapter"
            ],
            [
                "**First step**",
                "Control acute gingival involvement",
                "Remove all local irritants early"
            ],
            [
                "**Main treatment**",
                "Staged scaling under topical anesthesia, small areas",
                "Scaling and curettage; excision if tumorlike"
            ],
            [
                "**Antibiotics**",
                "Evening before and 48 hours after",
                "Not stated in this chapter"
            ],
            [
                "**Outcome**",
                "Inflammatory component controlled",
                "Shrinks after pregnancy, usually does not disappear"
            ]
        ]
    },
    {
        "id": "comp_full_thickness_vs_partial_thickness_flap",
        "title": "Full-Thickness vs Partial-Thickness Flap",
        "table": [
            [
                "**Feature**",
                "**Full thickness**",
                "**Partial thickness**"
            ],
            [
                "**Other name**",
                "Mucoperiosteal",
                "Mucosal, split-thickness"
            ],
            [
                "**Periosteum**",
                "Lifted with the flap",
                "Left on the bone"
            ],
            [
                "**Dissection**",
                "Blunt, periosteal elevator",
                "Sharp, scalpel"
            ],
            [
                "**Main use**",
                "Resective osseous surgery",
                "Apical placement, dehiscence, fenestration"
            ],
            [
                "**Blood supply to flap**",
                "Significant",
                "Decreased"
            ]
        ]
    },
    {
        "id": "comp_conventional_vs_papilla_preservation_flap",
        "title": "Conventional vs Papilla Preservation Flap",
        "table": [
            [
                "**Feature**",
                "**Conventional**",
                "**Papilla preservation**"
            ],
            [
                "**Papilla**",
                "Split",
                "Kept whole in one flap"
            ],
            [
                "**Interdental space**",
                "Narrow",
                "Must be adequate"
            ],
            [
                "**Displacement**",
                "Suitable",
                "Not the aim"
            ],
            [
                "**Best for**",
                "Pocket reduction, displaced flaps",
                "Esthetics, regeneration"
            ]
        ]
    },
    {
        "id": "comp_the_three_horizontal_incisions",
        "title": "The Three Horizontal Incisions",
        "table": [
            [
                "**Feature**",
                "**Internal bevel**",
                "**Crevicular**",
                "**Interdental**"
            ],
            [
                "**Order**",
                "First",
                "Second",
                "Third"
            ],
            [
                "**Start**",
                "Distance from the margin",
                "Base of the pocket",
                "After the flap is raised"
            ],
            [
                "**Ends at**",
                "At or near the crest",
                "Crest of the bone",
                "Frees the collar between teeth"
            ],
            [
                "**Blade (CCP)**",
                "#11 or #15",
                "#12D",
                "Orban knife"
            ],
            [
                "**Blade (ECP)**",
                "No. 15 and No. 12",
                "No. 12B",
                "Orban knife"
            ]
        ]
    },
    {
        "id": "comp_direct_loop_vs_figure_eight_suture",
        "title": "Direct Loop vs Figure-Eight Suture",
        "table": [
            [
                "**Feature**",
                "**Direct loop**",
                "**Figure-eight**"
            ],
            [
                "**Opposite flap entered from**",
                "Undersurface",
                "Outer surface"
            ],
            [
                "**Thread between the flap edges**",
                "Not described",
                "Yes"
            ],
            [
                "**Papillary closure**",
                "Better",
                "Less close"
            ],
            [
                "**Use**",
                "Bone grafts, scalloped incisions",
                "Apical position, nonscalloped incisions"
            ],
            [
                "**Ease**",
                "Less simple",
                "Simpler"
            ]
        ]
    },
    {
        "id": "comp_resorbable_vs_nonresorbable_sutures",
        "title": "Resorbable vs Nonresorbable Sutures",
        "table": [
            [
                "**Feature**",
                "**Resorbable**",
                "**Nonresorbable**"
            ],
            [
                "**Examples**",
                "Plain gut, chromic gut, polyglycolic",
                "Silk, nylon, ePTFE, polyester"
            ],
            [
                "**Removal visit**",
                "Not needed",
                "Needed"
            ],
            [
                "**Most common**",
                "Plain and chromic gut",
                "Braided silk in the past; ePTFE widely used today"
            ]
        ]
    },
    {
        "id": "comp_interdental_vs_radicular_bone_after_flap_surgery",
        "title": "Interdental vs Radicular Bone After Flap Surgery",
        "table": [
            [
                "**Feature**",
                "**Interdental bone**",
                "**Radicular bone**"
            ],
            [
                "**Structure**",
                "Cancellous",
                "Often thin, unsupported by cancellous bone"
            ],
            [
                "**Initial loss**",
                "Present",
                "Present"
            ],
            [
                "**Repair**",
                "Total restitution",
                "Marginal bone is lost"
            ]
        ]
    },
    {
        "id": "comp_modified_widman_vs_undisplaced_vs_apically_displaced_flap",
        "title": "Modified Widman vs Undisplaced vs Apically Displaced Flap",
        "table": [
            [
                "**Feature**",
                "**Modified Widman**",
                "**Undisplaced**",
                "**Apically displaced**"
            ],
            [
                "**Pocket wall**",
                "Kept; lining removed",
                "Removed",
                "Kept and moved apically"
            ],
            [
                "**First incision**",
                "0.5-1 mm from the margin",
                "Near the projected pocket base",
                "0.5-1 mm, close to the tooth"
            ],
            [
                "**Pocket depth**",
                "Shrinkage only",
                "Reduced or eliminated",
                "Eliminated"
            ],
            [
                "**Attached gingiva**",
                "Not a goal",
                "Needs enough beforehand",
                "Widened"
            ],
            [
                "**Vertical incisions**",
                "Usually not needed",
                "Usually not needed",
                "Needed, past the mucogingival junction"
            ]
        ]
    },
    {
        "id": "comp_gingivectomy_vs_undisplaced_flap",
        "title": "Gingivectomy vs Undisplaced Flap",
        "table": [
            [
                "**Feature**",
                "**Gingivectomy**",
                "**Undisplaced flap**"
            ],
            [
                "**Pocket wall**",
                "Removed",
                "Removed"
            ],
            [
                "**Bevel**",
                "External",
                "Internal"
            ],
            [
                "**Access to bone**",
                "None; bone stays covered",
                "Flap raised, bone seen"
            ],
            [
                "**Healing**",
                "Secondary intention, open wound",
                "Primary closure"
            ],
            [
                "**Attached gingiva**",
                "Must be adequate",
                "Must be adequate"
            ]
        ]
    },
    {
        "id": "comp_full_vs_split_thickness_apically_displaced_flap",
        "title": "Full- vs Split-Thickness Apically Displaced Flap",
        "table": [
            [
                "**Feature**",
                "**Full thickness**",
                "**Split thickness**"
            ],
            [
                "**Elevation**",
                "Blunt, periosteal elevator",
                "Sharp, Bard-Parker knife"
            ],
            [
                "**Left on bone**",
                "Nothing",
                "Connective tissue and periosteum"
            ],
            [
                "**Suture**",
                "Sling around the tooth",
                "Loop, or loop and anchor, to periosteum"
            ],
            [
                "**Demands**",
                "Less",
                "More precision, time and tissue thickness"
            ],
            [
                "**Position**",
                "Less exact",
                "More accurate"
            ]
        ]
    },
    {
        "id": "comp_resective_vs_reconstructive_flap_handling",
        "title": "Resective vs Reconstructive Flap Handling",
        "table": [
            [
                "**Feature**",
                "**Resective**",
                "**Reconstructive**"
            ],
            [
                "**Thickness**",
                "Thinned",
                "Kept as thick as possible"
            ],
            [
                "**First incision**",
                "Internal bevel",
                "Crevicular only"
            ],
            [
                "**Papilla**",
                "Split and scalloped",
                "Kept whole if space allows"
            ],
            [
                "**Aim**",
                "Flap edge at the root-bone junction",
                "Cover the graft or membrane"
            ]
        ]
    },
    {
        "id": "comp_maxillary_vs_mandibular_distal_molar_surgery",
        "title": "Maxillary vs Mandibular Distal Molar Surgery",
        "table": [
            [
                "**Feature**",
                "**Maxillary**",
                "**Mandibular**"
            ],
            [
                "**Area**",
                "Tuberosity",
                "Retromolar pad"
            ],
            [
                "**Attached gingiva**",
                "More, fibrous",
                "Less, may be distolingual or distofacial"
            ],
            [
                "**Limiting anatomy**",
                "Abruptly ascending tuberosity",
                "Ascending ramus"
            ],
            [
                "**Direction of incisions**",
                "Midline of the tuberosity",
                "Toward the greatest attached gingiva"
            ],
            [
                "**Difficulty**",
                "Usually simpler",
                "Harder"
            ]
        ]
    },
    {
        "id": "comp_osteoplasty_vs_ostectomy",
        "title": "Osteoplasty vs Ostectomy",
        "table": [
            [
                "**Feature**",
                "**Osteoplasty**",
                "**Ostectomy**"
            ],
            [
                "**Tooth-supporting bone**",
                "Not removed",
                "Removed"
            ],
            [
                "**Steps**",
                "Vertical grooving, radicular blending",
                "Flattening interproximal bone, gradualizing marginal bone"
            ],
            [
                "**Attachment**",
                "Kept",
                "Some is lost"
            ],
            [
                "**Order**",
                "Usually first",
                "Usually second"
            ],
            [
                "**Instruments**",
                "Rotary instruments are useful",
                "Hand instruments are most precise and safe"
            ],
            [
                "**Examples**",
                "Tori, exostoses, ledges, grade I furcation",
                "Hemiseptal defects, widow's peaks, crown lengthening"
            ]
        ]
    },
    {
        "id": "comp_additive_vs_subtractive_osseous_surgery",
        "title": "Additive vs Subtractive Osseous Surgery",
        "table": [
            [
                "**Feature**",
                "**Additive**",
                "**Subtractive**"
            ],
            [
                "**Aim**",
                "Restore bone to its original level",
                "Restore form at the present level or slightly apical"
            ],
            [
                "**Attachment**",
                "Regained more coronally",
                "Healthy but more apical"
            ],
            [
                "**Best defect**",
                "Narrow, deep three-wall",
                "One-wall; shallow craters"
            ],
            [
                "**Predictability**",
                "Used where feasible",
                "Most predictable pocket reduction"
            ]
        ]
    },
    {
        "id": "comp_positive_vs_negative_vs_flat_architecture",
        "title": "Positive vs Negative vs Flat Architecture",
        "table": [
            [
                "**Feature**",
                "**Positive**",
                "**Negative**",
                "**Flat**"
            ],
            [
                "**Interdental bone**",
                "Coronal to radicular bone",
                "Apical to radicular bone",
                "Same height"
            ],
            [
                "**Widow's peaks**",
                "Removed",
                "Remain at line angles",
                "Not described"
            ],
            [
                "**Result**",
                "Uniform, thin soft tissue; easy care",
                "Tissue rebounds; pocket can recur",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_defects_suited_to_resection_vs_regeneration",
        "title": "Defects Suited to Resection vs Regeneration",
        "table": [
            [
                "**Feature**",
                "**Resection**",
                "**Regeneration**"
            ],
            [
                "**Walls**",
                "One wall, shallow two-wall craters",
                "Three walls, deep multiwalled"
            ],
            [
                "**Depth**",
                "1-3 mm",
                "Deep and narrow"
            ],
            [
                "**Bone loss**",
                "Early to moderate, 2-3 mm",
                "Advanced intrabony"
            ],
            [
                "**Root trunk**",
                "Moderate to long",
                "Not the deciding factor here"
            ],
            [
                "**Result**",
                "Shallow sulcus at an apical level",
                "New attachment and bone"
            ]
        ]
    },
    {
        "id": "comp_routine_probing_vs_transgingival_probing",
        "title": "Routine Probing vs Transgingival Probing",
        "table": [
            [
                "**Feature**",
                "**Routine probing**",
                "**Transgingival probing (sounding)**"
            ],
            [
                "**Anesthesia**",
                "Not stated",
                "Local anesthesia needed"
            ],
            [
                "**Path**",
                "Within the pocket",
                "Along the tissue-tooth interface and horizontally through tissue"
            ],
            [
                "**Shows**",
                "Depth, pocket base, walls, furcations",
                "Thickness, height and shape of bone"
            ],
            [
                "**When**",
                "At examination",
                "Just before flap reflection"
            ],
            [
                "**Limit**",
                "Can miss intrabony pockets",
                "Still blind"
            ]
        ]
    },
    {
        "id": "comp_the_four_steps_of_osseous_resection",
        "title": "The Four Steps of Osseous Resection",
        "table": [
            [
                "**Feature**",
                "**Vertical grooving**",
                "**Radicular blending**",
                "**Flattening**",
                "**Gradualizing**"
            ],
            [
                "**Type**",
                "Osteoplasty",
                "Osteoplasty",
                "Ostectomy",
                "Ostectomy"
            ],
            [
                "**Aim**",
                "Thin the housing",
                "Smooth the radicular bone",
                "Level interproximal bone",
                "Remove widow's peaks"
            ],
            [
                "**Indication**",
                "Thick margins, shallow craters",
                "Thick radicular ledges",
                "One-walled, hemiseptal defects",
                "Line-angle discrepancies"
            ],
            [
                "**Avoid when**",
                "Close roots, thin housing",
                "Bone thin or fenestrated",
                "Large, advanced lesions",
                "Take care if bone is thin"
            ]
        ]
    },
    {
        "id": "comp_regeneration_vs_repair_vs_new_attachment_vs_reattachment",
        "title": "Regeneration vs Repair vs New Attachment vs Reattachment",
        "table": [
            [
                "**Feature**",
                "**Regeneration**",
                "**Repair**",
                "**New attachment**",
                "**Reattachment**"
            ],
            [
                "**What forms**",
                "New tissue and parts like the original",
                "Scar; architecture not fully restored",
                "New ligament fibers in new cementum",
                "Reunion of detached tissue"
            ],
            [
                "**Root surface**",
                "Not specified",
                "Sulcus at the level of the old pocket base",
                "Previously denuded by disease",
                "Not previously exposed to the pocket"
            ],
            [
                "**Example**",
                "New bone, cementum and ligament",
                "Normal sulcus re-formed at the same level",
                "After reconstructive surgery",
                "After surgical detachment or cemental tear"
            ]
        ]
    },
    {
        "id": "comp_four_methods_of_evaluating_reconstruction",
        "title": "Four Methods of Evaluating Reconstruction",
        "table": [
            [
                "**Feature**",
                "**Clinical**",
                "**Radiographic**",
                "**Reentry**",
                "**Histologic**"
            ],
            [
                "**Shows**",
                "Depth, attachment level, bone level",
                "Bone beside the tooth",
                "Bone crest directly",
                "Type of attachment"
            ],
            [
                "**Main limit**",
                "1.2 mm error; angulation",
                "Not the entire topography",
                "Second operation",
                "Tooth must be removed"
            ],
            [
                "**Aid**",
                "Grooved stent; bone probing",
                "Subtraction, linear-CADIA",
                "Models from impressions",
                "Notch on the root"
            ]
        ]
    },
    {
        "id": "comp_nonresorbable_vs_resorbable_membranes",
        "title": "Nonresorbable vs Resorbable Membranes",
        "table": [
            [
                "**Feature**",
                "**Nonresorbable (first generation)**",
                "**Resorbable (second generation)**"
            ],
            [
                "**Examples**",
                "ePTFE, dPTFE, Millipore",
                "Collagen, polylactide, polyglycolide"
            ],
            [
                "**Second surgery**",
                "Needed",
                "Not needed"
            ],
            [
                "**Control of duration**",
                "Clinician removes it at about 5 weeks",
                "No control over biodegradation"
            ],
            [
                "**If infected**",
                "Can be removed",
                "Hard to retrieve"
            ],
            [
                "**Patient acceptance**",
                "Lower",
                "Higher"
            ]
        ]
    },
    {
        "id": "comp_enap_vs_modified_widman_flap",
        "title": "ENAP vs Modified Widman Flap",
        "table": [
            [
                "**Feature**",
                "**ENAP**",
                "**Modified Widman flap**"
            ],
            [
                "**First incision**",
                "Internal bevel",
                "Internal bevel"
            ],
            [
                "**Flap elevated**",
                "No",
                "Yes"
            ],
            [
                "**Exposure**",
                "Limited",
                "Better"
            ],
            [
                "**Epithelium**",
                "Removed with the excised tissue",
                "Removed with the internal bevel incision"
            ]
        ]
    },
    {
        "id": "comp_citric_acid_vs_tetracycline_vs_fibronectin_on_the_root",
        "title": "Citric Acid vs Tetracycline vs Fibronectin on the Root",
        "table": [
            [
                "**Feature**",
                "**Citric acid**",
                "**Tetracycline**",
                "**Fibronectin**"
            ],
            [
                "**Nature**",
                "Acid, pH 1.0",
                "Antibiotic",
                "Glycoprotein"
            ],
            [
                "**Main action**",
                "Demineralizes; exposes collagen",
                "Binds fibronectin; favors fibroblasts",
                "Needed for fibroblast attachment"
            ],
            [
                "**Smear layer**",
                "Removed",
                "Amorphous layer removed",
                "Not described"
            ],
            [
                "**Human results**",
                "Contradictory",
                "Trend only; better alone",
                "No added benefit shown"
            ]
        ]
    },
    {
        "id": "comp_citric_acid_vs_edta_before_emdogain",
        "title": "Citric Acid vs EDTA Before Emdogain",
        "table": [
            [
                "**Feature**",
                "**Citric acid**",
                "**EDTA**"
            ],
            [
                "**Strength**",
                "pH 1.0",
                "24%, pH 6.7"
            ],
            [
                "**Time**",
                "2-5 min (CCP), 2-3 min (ECP) as a separate treatment",
                "15 seconds"
            ],
            [
                "**Choice before Emdogain**",
                "Acceptable",
                "Preferred"
            ]
        ]
    },
    {
        "id": "comp_osteogenesis_vs_osteoinduction_vs_osteoconduction",
        "title": "Osteogenesis vs Osteoinduction vs Osteoconduction",
        "table": [
            [
                "**Feature**",
                "**Osteogenesis**",
                "**Osteoinduction**",
                "**Osteoconduction**"
            ],
            [
                "**Agent**",
                "Living cells in the graft",
                "Molecules in the graft (BMPs)",
                "Matrix of the graft"
            ],
            [
                "**Nature**",
                "Cellular",
                "Chemical process",
                "Physical effect"
            ],
            [
                "**What happens**",
                "Graft cells form bone",
                "Neighboring cells become osteoblasts",
                "Outside cells grow into the scaffold"
            ],
            [
                "**Example**",
                "Fresh autograft",
                "DFDBA",
                "FDBA, alloplasts, Bio-Oss"
            ]
        ]
    },
    {
        "id": "comp_osseous_coagulum_vs_bone_blend",
        "title": "Osseous Coagulum vs Bone Blend",
        "table": [
            [
                "**Feature**",
                "**Osseous coagulum**",
                "**Bone blend**"
            ],
            [
                "**Material**",
                "Bone dust and blood",
                "Bone chips triturated with saline"
            ],
            [
                "**Instrument**",
                "Carbide bur #6 or #8",
                "Chisel or rongeur; capsule and pestle"
            ],
            [
                "**Aspiration**",
                "Cannot be used",
                "Possible"
            ],
            [
                "**Quality of bone**",
                "Unknown",
                "From a predetermined site"
            ]
        ]
    },
    {
        "id": "comp_fdba_vs_dfdba",
        "title": "FDBA vs DFDBA",
        "table": [
            [
                "**Feature**",
                "**FDBA**",
                "**DFDBA**"
            ],
            [
                "**Mineral**",
                "Kept",
                "Removed with cold dilute hydrochloric acid"
            ],
            [
                "**Action**",
                "Osteoconductive",
                "Osteoinductive"
            ],
            [
                "**BMPs**",
                "Not exposed",
                "Exposed"
            ],
            [
                "**Osteogenic potential**",
                "Lower",
                "Higher; preferred"
            ]
        ]
    },
    {
        "id": "comp_hydroxyapatite_vs_tricalcium_phosphate",
        "title": "Hydroxyapatite vs Tricalcium Phosphate",
        "table": [
            [
                "**Feature**",
                "**Hydroxyapatite**",
                "**Tricalcium phosphate**"
            ],
            [
                "**Calcium-to-phosphate ratio**",
                "1.67",
                "1.5"
            ],
            [
                "**Resorption**",
                "Generally nonresorbable",
                "At least partially resorbable"
            ],
            [
                "**Mineral form**",
                "Similar to bone",
                "Beta-whitlockite"
            ],
            [
                "**Action**",
                "Osteoconductive",
                "Osteoconductive"
            ]
        ]
    },
    {
        "id": "comp_short_vs_long_root_trunk",
        "title": "Short vs Long Root Trunk",
        "table": [
            [
                "**Feature**",
                "**Short root trunk**",
                "**Long root trunk**"
            ],
            [
                "**Furcation involved**",
                "Early",
                "Late"
            ],
            [
                "**Attachment lost first**",
                "Little",
                "Much; with short roots, most of it"
            ],
            [
                "**Access after exposure**",
                "Easier",
                "Harder"
            ],
            [
                "**Surgery**",
                "Some procedures are easier",
                "May not be suitable for treatment"
            ]
        ]
    },
    {
        "id": "comp_glickman_s_grades_i_to_iv",
        "title": "Glickman's Grades I to IV",
        "table": [
            [
                "**Feature**",
                "**Grade I**",
                "**Grade II**",
                "**Grade III**",
                "**Grade IV**"
            ],
            [
                "**Name**",
                "Incipient",
                "Cul-de-sac",
                "Through, covered",
                "Through, visible"
            ],
            [
                "**Interradicular bone**",
                "Slight loss",
                "Partly lost",
                "Completely lost",
                "Completely lost"
            ],
            [
                "**Probe**",
                "No horizontal entry",
                "Partial entry",
                "Through, may be blocked",
                "Passes readily"
            ],
            [
                "**Gingiva**",
                "Covers",
                "Covers",
                "Covers or fills opening",
                "Receded"
            ],
            [
                "**Radiograph**",
                "No change",
                "May or may not show",
                "Radiolucent",
                "Radiolucent"
            ]
        ]
    },
    {
        "id": "comp_glickman_vs_hamp_vs_tarnow_and_fletcher",
        "title": "Glickman vs Hamp vs Tarnow and Fletcher",
        "table": [
            [
                "**Feature**",
                "**Glickman (1953)**",
                "**Hamp et al. (1975)**",
                "**Tarnow and Fletcher (1984)**"
            ],
            [
                "**Basis**",
                "Horizontal spread and visibility",
                "Horizontal loss in millimeters",
                "Vertical loss from the roof"
            ],
            [
                "**Classes**",
                "Grades I to IV",
                "Degrees I to III",
                "Subgroups A, B, C"
            ],
            [
                "**Cut-off**",
                "None in millimeters",
                "3 mm",
                "3 mm and 7 mm"
            ]
        ]
    },
    {
        "id": "comp_treatment_of_furcations_by_grade",
        "title": "Treatment of Furcations by Grade",
        "table": [
            [
                "**Feature**",
                "**Grade I**",
                "**Grade II**",
                "**Grades III and IV**"
            ],
            [
                "**Mainstay**",
                "Hygiene, scaling, root planing",
                "Flap, osteoplasty, odontoplasty",
                "Resection, separation or extraction"
            ],
            [
                "**Regeneration**",
                "Not needed",
                "Best chance of success",
                "Limited success"
            ],
            [
                "**Nonsurgical care alone**",
                "Effective",
                "Not enough in advanced defects",
                "Usually ineffective"
            ],
            [
                "**Extra step**",
                "Remove overhangs, grooves, enamel projections",
                "Grafts, GTR, citric acid with coronal flap",
                "Endodontics and restoration"
            ]
        ]
    },
    {
        "id": "comp_traditional_vs_regenerative_furcation_therapy",
        "title": "Traditional vs Regenerative Furcation Therapy",
        "table": [
            [
                "**Feature**",
                "**Traditional**",
                "**Regenerative**"
            ],
            [
                "**Aim**",
                "Stop progression, allow plaque control",
                "Rebuild lost periodontium"
            ],
            [
                "**Methods**",
                "Scaling, odontoplasty, osteoplasty, resection",
                "Grafts, GTR, root conditioning"
            ],
            [
                "**Best grade**",
                "All",
                "Grade II"
            ]
        ]
    },
    {
        "id": "comp_root_resection_vs_hemisection_vs_bicuspidization",
        "title": "Root Resection vs Hemisection vs Bicuspidization",
        "table": [
            [
                "**Feature**",
                "**Root resection**",
                "**Hemisection**",
                "**Bicuspidization**"
            ],
            [
                "**What is removed**",
                "Root only",
                "Root with its part of the crown (ECP)",
                "Nothing"
            ],
            [
                "**What is kept**",
                "Crown and other roots",
                "Other half of the tooth",
                "Both halves"
            ],
            [
                "**Usual tooth**",
                "Maxillary first molar, distobuccal root",
                "Mandibular molar",
                "Mandibular molar"
            ],
            [
                "**Cut**",
                "Oblique; horizontal if vital",
                "Vertical, faciolingual",
                "Vertical, faciolingual"
            ],
            [
                "**CCP usage**",
                "Same",
                "Same word for any split into two",
                "Same as hemisection"
            ]
        ]
    },
    {
        "id": "comp_vital_vs_endodontically_treated_root_resection",
        "title": "Vital vs Endodontically Treated Root Resection",
        "table": [
            [
                "**Feature**",
                "**Vital**",
                "**Endodontically treated**"
            ],
            [
                "**Preference**",
                "Only if unavoidable",
                "Preferred"
            ],
            [
                "**Cut**",
                "More horizontal",
                "Oblique"
            ],
            [
                "**Pulp exposed**",
                "Less with a horizontal cut",
                "Already treated"
            ],
            [
                "**Root removal**",
                "Harder",
                "Easier"
            ],
            [
                "**Stump**",
                "Removed later by odontoplasty",
                "Shaped at surgery"
            ]
        ]
    },
    {
        "id": "comp_mucogingival_surgery_vs_mucogingival_therapy",
        "title": "Mucogingival Surgery vs Mucogingival Therapy",
        "table": [
            [
                "**Feature**",
                "**Mucogingival (periodontal plastic) surgery**",
                "**Mucogingival therapy**"
            ],
            [
                "**Scope**",
                "Surgical procedures only",
                "Surgical and nonsurgical procedures"
            ],
            [
                "**Example**",
                "Root coverage, frenectomy",
                "Also papilla reconstruction by orthodontic or restorative means"
            ],
            [
                "**Relation**",
                "A part of mucogingival therapy",
                "The broader term"
            ]
        ]
    },
    {
        "id": "comp_free_gingival_vs_free_connective_tissue_autograft",
        "title": "Free Gingival vs Free Connective Tissue Autograft",
        "table": [
            [
                "**Feature**",
                "**Free gingival autograft**",
                "**Free connective tissue autograft**"
            ],
            [
                "**Tissue**",
                "Epithelium with thin connective tissue",
                "Connective tissue only"
            ],
            [
                "**Donor wound**",
                "Open; packed for 1 week",
                "Closed primarily; first intention"
            ],
            [
                "**Discomfort**",
                "Greater",
                "Less"
            ],
            [
                "**Color match**",
                "Lighter; may not match",
                "Better"
            ],
            [
                "**First described by**",
                "Bjorn, 1963",
                "Edel"
            ]
        ]
    },
    {
        "id": "comp_free_gingival_graft_on_periosteum_vs_on_bone",
        "title": "Free Gingival Graft on Periosteum vs on Bone",
        "table": [
            [
                "**Feature**",
                "**On periosteum**",
                "**On denuded bone**"
            ],
            [
                "**Shrinkage at 24 weeks**",
                "50%",
                "25%"
            ],
            [
                "**Mobility and swelling**",
                "More",
                "Less"
            ],
            [
                "**Hemostasis**",
                "Less good",
                "Better"
            ],
            [
                "**Early healing**",
                "Normal pace",
                "Lag for the first 2 weeks"
            ]
        ]
    },
    {
        "id": "comp_laterally_vs_coronally_displaced_flap",
        "title": "Laterally vs Coronally Displaced Flap",
        "table": [
            [
                "**Feature**",
                "**Laterally displaced**",
                "**Coronally displaced**"
            ],
            [
                "**Donor tissue**",
                "Beside the defect",
                "Apical to the defect"
            ],
            [
                "**Number of teeth**",
                "One or two",
                "Multiple areas"
            ],
            [
                "**Adjacent tooth**",
                "Involved; may recede",
                "Not involved"
            ],
            [
                "**Needs**",
                "Adjacent attached gingiva and vestibular depth",
                "Keratinized gingiva apical to the defect, or a graft first"
            ],
            [
                "**Described by**",
                "Grupe and Warren, 1956",
                "Semilunar variation: Tarnow"
            ]
        ]
    },
    {
        "id": "comp_subepithelial_connective_tissue_graft_vs_gtr_for_root_coverage",
        "title": "Subepithelial Connective Tissue Graft vs GTR for Root Coverage",
        "table": [
            [
                "**Feature**",
                "**Subepithelial connective tissue graft**",
                "**GTR**"
            ],
            [
                "**Second (donor) site**",
                "Palate",
                "None"
            ],
            [
                "**Added cost**",
                "None for donor tissue",
                "Membrane"
            ],
            [
                "**Second operation**",
                "No",
                "Yes, unless the membrane is resorbable"
            ],
            [
                "**Best suited to**",
                "Large or multiple defects, esthetics",
                "Single wide, deep recession"
            ],
            [
                "**Described by**",
                "Langer and Langer, 1985",
                "Pini-Prato et al."
            ]
        ]
    },
    {
        "id": "comp_frenectomy_vs_frenotomy",
        "title": "Frenectomy vs Frenotomy",
        "table": [
            [
                "**Feature**",
                "**Frenectomy**",
                "**Frenotomy**"
            ],
            [
                "**Extent**",
                "Complete removal",
                "Incision; ECP adds relocation"
            ],
            [
                "**Attachment to bone**",
                "Removed",
                "Not removed"
            ],
            [
                "**Main use**",
                "Abnormal diastema between maxillary central incisors",
                "Periodontal purposes; it generally suffices"
            ],
            [
                "**Result**",
                "Frenum gone",
                "Zone of attached gingiva between margin and frenum"
            ]
        ]
    },
    {
        "id": "comp_loupes_vs_surgical_microscope",
        "title": "Loupes vs Surgical Microscope",
        "table": [
            [
                "**Feature**",
                "**Loupes**",
                "**Surgical microscope**"
            ],
            [
                "**Optics**",
                "Keplerian, convergent",
                "Galilean, parallel axes"
            ],
            [
                "**Eyes**",
                "Converge; strain and fatigue",
                "Relaxed"
            ],
            [
                "**Magnification**",
                "1.5x to 6x, limited",
                "Higher, and easily changed"
            ],
            [
                "**Light**",
                "Often needs a headlamp",
                "Coaxial, no shadows"
            ],
            [
                "**Training**",
                "Simpler",
                "Needs training and practice"
            ],
            [
                "**Documentation**",
                "Not described",
                "Camera or video by beam splitter"
            ]
        ]
    },
    {
        "id": "comp_co2_nd_yag_and_diode_vs_erbium_lasers",
        "title": "CO2, Nd:YAG and Diode vs Erbium Lasers",
        "table": [
            [
                "**Feature**",
                "**CO2, Nd:YAG, diode**",
                "**Er:YAG, Er,Cr:YSGG**"
            ],
            [
                "**Target**",
                "Soft tissue",
                "Soft and hard tissue"
            ],
            [
                "**Absorption in water**",
                "Lower",
                "Highest of all dental lasers"
            ],
            [
                "**On root and bone**",
                "Carbonization, thermal damage",
                "Promising; needs more research"
            ],
            [
                "**Typical use**",
                "Gingivectomy, frenectomy, depigmentation",
                "Root scaling, osseous and implant uses"
            ]
        ]
    },
    {
        "id": "comp_in_vivo_vs_ex_vivo_gene_transfer",
        "title": "In Vivo vs Ex Vivo Gene Transfer",
        "table": [
            [
                "**Feature**",
                "**In vivo**",
                "**Ex vivo**"
            ],
            [
                "**Where the gene enters**",
                "Directly in the body, at the target site",
                "In harvested cells outside the body"
            ],
            [
                "**Biopsy**",
                "Not needed",
                "Needed"
            ],
            [
                "**Reimplantation**",
                "No",
                "Yes, after expansion and transduction"
            ]
        ]
    },
    {
        "id": "comp_platelet_rich_plasma_vs_platelet_rich_fibrin",
        "title": "Platelet-Rich Plasma vs Platelet-Rich Fibrin",
        "table": [
            [
                "**Feature**",
                "**PRP**",
                "**PRF**"
            ],
            [
                "**Generation**",
                "First",
                "Second"
            ],
            [
                "**Developed by**",
                "Whitman et al.",
                "Choukroun et al."
            ],
            [
                "**Blood**",
                "10-20 mL",
                "10 mL"
            ],
            [
                "**Anticoagulant**",
                "Citrate-phosphate-dextrose",
                "None"
            ],
            [
                "**Centrifugation**",
                "Two: soft, then hard",
                "One: 3,000 rpm, 10 minutes"
            ],
            [
                "**Activator**",
                "Bovine thrombin and calcium chloride",
                "None described"
            ],
            [
                "**Form**",
                "Gel",
                "Firm clot or membrane"
            ]
        ]
    },
    {
        "id": "comp_type_1_vs_type_2_photodynamic_reaction",
        "title": "Type 1 vs Type 2 Photodynamic Reaction",
        "table": [
            [
                "**Feature**",
                "**Type 1**",
                "**Type 2**"
            ],
            [
                "**Transfer**",
                "Electron",
                "Energy"
            ],
            [
                "**Product**",
                "Superoxide, hydrogen peroxide, hydroxyl radical",
                "Singlet oxygen"
            ],
            [
                "**Starts from**",
                "Triplet state",
                "Triplet state"
            ]
        ]
    },
    {
        "id": "comp_supragingival_vs_subgingival_plaque",
        "title": "Supragingival vs Subgingival Plaque",
        "table": [
            [
                "**Feature**",
                "**Supragingival plaque**",
                "**Subgingival plaque**"
            ],
            [
                "**Position**",
                "At or above the gingival margin",
                "Below the margin, in sulcus or pocket"
            ],
            [
                "**Matrix**",
                "50%",
                "Little or none"
            ],
            [
                "**Flora**",
                "Mostly gram-positive",
                "Mostly gram-negative"
            ],
            [
                "**Motility and oxygen**",
                "Few motile; aerobic unless thick",
                "Motile common; anaerobic areas"
            ],
            [
                "**Metabolism**",
                "Carbohydrates",
                "Proteins"
            ],
            [
                "**Minerals from**",
                "Saliva",
                "Crevicular fluid"
            ]
        ]
    },
    {
        "id": "comp_tooth_associated_vs_tissue_associated_subgingival_",
        "title": "Tooth-Associated vs Tissue-Associated Subgingival Plaque",
        "table": [
            [
                "**Feature**",
                "**Tooth-associated**",
                "**Tissue-associated**"
            ],
            [
                "**Matrix**",
                "Adherent, similar to supragingival",
                "No definite matrix, loose"
            ],
            [
                "**Flora**",
                "Gram-positive rods and cocci, filaments",
                "Gram-negative rods, flagellates, spirochetes"
            ],
            [
                "**Reaches junctional epithelium**",
                "No",
                "Yes"
            ],
            [
                "**Penetrates**",
                "Cementum",
                "Epithelium and connective tissue"
            ],
            [
                "**Result**",
                "Calculus, root caries",
                "Tissue destruction"
            ]
        ]
    },
    {
        "id": "comp_early_vs_late_plaque_colonizers",
        "title": "Early vs Late Plaque Colonizers",
        "table": [
            [
                "**Feature**",
                "**Early (primary)**",
                "**Late (secondary)**"
            ],
            [
                "**Examples**",
                "S. sanguis, A. viscosus",
                "P. intermedia, F. nucleatum, P. gingivalis"
            ],
            [
                "**Gram and oxygen**",
                "Gram-positive, facultative",
                "Gram-negative, anaerobic"
            ],
            [
                "**Bind to**",
                "Pellicle receptors",
                "Bacteria already in plaque"
            ],
            [
                "**Complex**",
                "Independent, yellow, purple",
                "Green, orange, red"
            ],
            [
                "**Energy**",
                "Sugars",
                "Amino acids and peptides"
            ]
        ]
    },
    {
        "id": "comp_reversible_vs_irreversible_bacterial_adhesion",
        "title": "Reversible vs Irreversible Bacterial Adhesion",
        "table": [
            [
                "**Feature**",
                "**Reversible**",
                "**Irreversible**"
            ],
            [
                "**Position**",
                "Secondary minimum, 5-20 nm",
                "Primary minimum, under 2 nm"
            ],
            [
                "**Forces**",
                "Van der Waals and electrostatic",
                "Hydrogen bonds, ion pairs, steric interaction"
            ],
            [
                "**Strength**",
                "Weak",
                "Firm"
            ],
            [
                "**Favored by**",
                "Smooth surface under shear",
                "Rough surface that shelters bacteria"
            ]
        ]
    },
    {
        "id": "comp_biofilm_vs_planktonic_bacteria",
        "title": "Biofilm vs Planktonic Bacteria",
        "table": [
            [
                "**Feature**",
                "**Biofilm**",
                "**Planktonic**"
            ],
            [
                "**State**",
                "Adherent to a surface, in a matrix",
                "Free floating in saliva or crevicular fluid"
            ],
            [
                "**Antibiotic resistance**",
                "1000 to 1500 times higher",
                "Baseline"
            ],
            [
                "**Growth**",
                "Slower",
                "Faster"
            ],
            [
                "**Communication and gene exchange**",
                "Easy, signals stay concentrated",
                "Signals dissolve in the surroundings"
            ]
        ]
    },
    {
        "id": "comp_one_stage_full_mouth_disinfection_vs_quadrant_root",
        "title": "One-Stage Full-Mouth Disinfection vs Quadrant Root Planing",
        "table": [
            [
                "**Feature**",
                "**One-stage full-mouth**",
                "**Quadrant by quadrant**"
            ],
            [
                "**Time**",
                "Within 24 hours",
                "2-week intervals"
            ],
            [
                "**Niches treated**",
                "Pockets, tongue, mucosa, saliva, tonsils",
                "Pockets of one quadrant"
            ],
            [
                "**Chlorhexidine**",
                "1% gel in all pockets, antiseptic brushing and rinsing",
                "Not described"
            ],
            [
                "**Result**",
                "Better attachment, depth and flora",
                "Risk of recolonization from untreated sites"
            ]
        ]
    },
    {
        "id": "comp_nonspecific_vs_specific_plaque_hypothesis",
        "title": "Nonspecific vs Specific Plaque Hypothesis",
        "table": [
            [
                "**Feature**",
                "**Nonspecific**",
                "**Specific**"
            ],
            [
                "**Proposed by (ECP)**",
                "Theilade, 1986",
                "Loesche, 1976"
            ],
            [
                "**Pathogenic plaque**",
                "All plaque, equally",
                "Only certain plaque"
            ],
            [
                "**Decided by**",
                "Total bulk",
                "Specific microorganisms"
            ],
            [
                "**Treatment**",
                "Reduce plaque to a minimum",
                "Eliminate or reduce specific pathogens"
            ],
            [
                "**Status**",
                "Discarded, but basis of daily treatment",
                "Accepted in its place"
            ]
        ]
    },
    {
        "id": "comp_koch_s_postulates_vs_socransky_s_criteria",
        "title": "Koch's Postulates vs Socransky's Criteria",
        "table": [
            [
                "**Feature**",
                "**Koch**",
                "**Socransky**"
            ],
            [
                "**Association**",
                "Routinely isolated from diseased individuals",
                "Increased at diseased sites"
            ],
            [
                "**Culture**",
                "Pure culture required",
                "Not required"
            ],
            [
                "**Animals**",
                "Similar disease and recovery of the organism",
                "Capable of causing disease in animal models"
            ],
            [
                "**Extra criteria**",
                "None",
                "Elimination, host response, virulence factors"
            ],
            [
                "**Suits**",
                "Single-organism infection, such as caries by S. mutans",
                "Mixed infection of periodontitis"
            ]
        ]
    },
    {
        "id": "comp_microbiota_of_chronic_vs_localized_aggressive_peri",
        "title": "Microbiota of Chronic vs Localized Aggressive Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Chronic periodontitis**",
                "**Localized aggressive periodontitis**"
            ],
            [
                "**Signature**",
                "P. gingivalis, T. forsythia, Treponema",
                "A. actinomycetemcomitans, up to 90% of the flora"
            ],
            [
                "**Flora**",
                "90% anaerobic, 75% gram-negative",
                "Capnophilic and anaerobic gram-negative rods"
            ],
            [
                "**P. gingivalis (Table 9-2)**",
                "Over 50% of patients",
                "Occasionally isolated"
            ],
            [
                "**Host**",
                "Broad susceptibility factors",
                "Neutrophil defects common"
            ],
            [
                "**Therapy point**",
                "Debridement and hygiene",
                "Debridement with systemic antibiotics"
            ]
        ]
    },
    {
        "id": "comp_flora_of_healthy_vs_diseased_implants",
        "title": "Flora of Healthy vs Diseased Implants",
        "table": [
            [
                "**Feature**",
                "**Healthy periimplant pocket**",
                "**Periimplantitis**"
            ],
            [
                "**Cells**",
                "Mostly coccoid",
                "Rods, motile organisms, spirochetes"
            ],
            [
                "**Oxygen**",
                "Low anaerobic to aerobic ratio",
                "Mostly anaerobic gram-negative"
            ],
            [
                "**Pathogens**",
                "Low detection",
                "Conventional periodontal pathogens"
            ],
            [
                "**Unusual species**",
                "Staphylococci also reported on implants",
                "Pseudomonas, enterobacteria, Candida, staphylococci"
            ]
        ]
    },
    {
        "id": "comp_p_gingivalis_vs_a_actinomycetemcomitans",
        "title": "P. gingivalis vs A. actinomycetemcomitans",
        "table": [
            [
                "**Feature**",
                "**P. gingivalis**",
                "**A. actinomycetemcomitans**"
            ],
            [
                "**Oxygen**",
                "Obligate anaerobe",
                "Capnophilic, 5-10% carbon dioxide"
            ],
            [
                "**Colony**",
                "Black-brown on blood agar",
                "White, translucent, star-shaped center"
            ],
            [
                "**Energy**",
                "Strongly proteolytic",
                "Saccharolytic"
            ],
            [
                "**Main weapon**",
                "Gingipains, capsule, fimbriae",
                "Leukotoxin"
            ],
            [
                "**Typing**",
                "Capsule types",
                "Serotypes a to e"
            ],
            [
                "**Disease**",
                "Chronic periodontitis",
                "Localized aggressive periodontitis"
            ]
        ]
    },
    {
        "id": "comp_supragingival_vs_subgingival_calculus",
        "title": "Supragingival vs Subgingival Calculus",
        "table": [
            [
                "**Feature**",
                "**Supragingival calculus**",
                "**Subgingival calculus**"
            ],
            [
                "**Synonym**",
                "Salivary calculus",
                "Serumal calculus"
            ],
            [
                "**Color**",
                "White or whitish yellow",
                "Dark brown or greenish black"
            ],
            [
                "**Consistency**",
                "Hard, claylike",
                "Hard, dense, flint like"
            ],
            [
                "**Attachment**",
                "Easily detached",
                "Firmly attached"
            ],
            [
                "**Minerals from**",
                "Saliva",
                "Gingival crevicular fluid"
            ],
            [
                "**Crystals**",
                "More brushite and octacalcium phosphate",
                "More magnesium whitlockite"
            ],
            [
                "**Salivary proteins**",
                "Present",
                "Absent"
            ]
        ]
    },
    {
        "id": "comp_booster_mechanism_vs_epitactic_concept",
        "title": "Booster Mechanism vs Epitactic Concept",
        "table": [
            [
                "**Feature**",
                "**Mineral precipitation (booster)**",
                "**Epitactic concept**"
            ],
            [
                "**Idea**",
                "Local rise in saturation of calcium and phosphate",
                "Seeding agents start small foci"
            ],
            [
                "**Trigger**",
                "pH rise, settling colloids, phosphatase, esterase",
                "Matrix, carbohydrate-protein complexes"
            ],
            [
                "**Other name**",
                "Booster mechanism for the pH effect",
                "Heterogeneous nucleation"
            ]
        ]
    },
    {
        "id": "comp_subgingival_vs_supragingival_restoration_margins",
        "title": "Subgingival vs Supragingival Restoration Margins",
        "table": [
            [
                "**Feature**",
                "**Subgingival margin**",
                "**Supragingival margin**"
            ],
            [
                "**Plaque**",
                "Large amounts",
                "Like nonrestored surfaces"
            ],
            [
                "**Gingiva**",
                "More severe gingivitis, more fluid",
                "Near health"
            ],
            [
                "**Pockets**",
                "Deeper",
                "Like nonrestored surfaces"
            ],
            [
                "**Access**",
                "Inaccessible to scaling instruments",
                "Not discussed"
            ]
        ]
    },
    {
        "id": "comp_occlusal_vs_lateral_food_impaction",
        "title": "Occlusal vs Lateral Food Impaction",
        "table": [
            [
                "**Feature**",
                "**Occlusal**",
                "**Lateral**"
            ],
            [
                "**Force**",
                "Occlusal force, plunger cusp",
                "Lips, cheeks and tongue"
            ],
            [
                "**Defect**",
                "Open or light contact, uneven wear",
                "Enlarged gingival embrasure"
            ],
            [
                "**Common cause**",
                "Missing tooth, caries, poor restoration",
                "Periodontitis or recession"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_chronic_toothbrush_trauma",
        "title": "Acute vs Chronic Toothbrush Trauma",
        "table": [
            [
                "**Feature**",
                "**Acute**",
                "**Chronic**"
            ],
            [
                "**Surface**",
                "Scuffed, denuded, ulcerated",
                "Recession with bare root"
            ],
            [
                "**Symptoms**",
                "Painful ulcer or vesicles",
                "Not described"
            ],
            [
                "**Margin**",
                "Erythema, puncture lesions",
                "May look piled up"
            ],
            [
                "**When**",
                "Often on first use of a new brush",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_bruxism_vs_clenching",
        "title": "Bruxism vs Clenching",
        "table": [
            [
                "**Feature**",
                "**Bruxism**",
                "**Clenching**"
            ],
            [
                "**Definition**",
                "Clenching or grinding when not chewing or swallowing",
                "Closure of the jaws under vertical pressure"
            ],
            [
                "**Types**",
                "Nocturnal (non-stress), diurnal (stress)",
                "Daytime habit"
            ],
            [
                "**Sign**",
                "Facet patterns",
                "Not described"
            ],
            [
                "**Appliance**",
                "Works best for nocturnal bruxism",
                "Less ideal for daytime clenching"
            ]
        ]
    },
    {
        "id": "comp_cigarette_smoking_vs_smokeless_tobacco",
        "title": "Cigarette Smoking vs Smokeless Tobacco",
        "table": [
            [
                "**Feature**",
                "**Cigarette smoking**",
                "**Smokeless tobacco**"
            ],
            [
                "**Pattern**",
                "More deep pockets, attachment loss and bone loss",
                "Localized facial recession, lower anteriors"
            ],
            [
                "**Mucosa**",
                "Smoker's palate, leukoplakia",
                "White lesions in 50-60%"
            ],
            [
                "**Healing**",
                "Impaired",
                "97.5% of lesions resolve in 6 weeks after stopping"
            ],
            [
                "**Special name**",
                "Nicotinic stomatitis",
                "Gingivitis toxica (chewing)"
            ]
        ]
    },
    {
        "id": "comp_extrinsic_vs_intrinsic_stains",
        "title": "Extrinsic vs Intrinsic Stains",
        "table": [
            [
                "**Feature**",
                "**Extrinsic**",
                "**Intrinsic**"
            ],
            [
                "**Site**",
                "External surface",
                "Within tooth substance"
            ],
            [
                "**Removal**",
                "Brushing, scaling, polishing",
                "Not removable by scaling and polishing"
            ],
            [
                "**Examples**",
                "Black, green, tobacco, chlorhexidine",
                "Tetracycline, fluorosis, amalgam, nonvital tooth"
            ],
            [
                "**Reference page**",
                "ECP p117-p118",
                "ECP p117-p119"
            ]
        ]
    },
    {
        "id": "comp_black_stain_vs_green_stain",
        "title": "Black Stain vs Green Stain",
        "table": [
            [
                "**Feature**",
                "**Black stain**",
                "**Green stain**"
            ],
            [
                "**Who**",
                "Women, children, excellent hygiene",
                "Children, slightly more boys"
            ],
            [
                "**Where**",
                "Thin line near the gingival margin",
                "Gingival half of maxillary anteriors"
            ],
            [
                "**Cause**",
                "Actinomyces, P. melaninogenica",
                "Fluorescent bacteria, Penicillium, Aspergillus"
            ],
            [
                "**Attachment**",
                "Firm, recurs",
                "In remnants of enamel cuticle"
            ],
            [
                "**Reference page**",
                "ECP p118",
                "ECP p118"
            ]
        ]
    },
    {
        "id": "comp_linkage_vs_association_studies",
        "title": "Linkage vs Association Studies",
        "table": [
            [
                "**Feature**",
                "**Linkage study**",
                "**Association study**"
            ],
            [
                "**Subjects**",
                "Families with several affected members",
                "Cases and controls from one population"
            ],
            [
                "**Compares**",
                "Marker and disease passing together",
                "Allele frequencies"
            ],
            [
                "**Statistic or idea**",
                "LOD score",
                "Linkage disequilibrium"
            ],
            [
                "**Range or limit**",
                "Within 20-30 centimorgans",
                "Chance, race and environment can mislead"
            ]
        ]
    },
    {
        "id": "comp_monogenic_vs_multifactorial_disease",
        "title": "Monogenic vs Multifactorial Disease",
        "table": [
            [
                "**Feature**",
                "**Monogenic disease**",
                "**Multifactorial disease**"
            ],
            [
                "**Example**",
                "Huntington's disease",
                "Periodontitis"
            ],
            [
                "**Genes are called**",
                "Causative",
                "Susceptibility genes or alleles"
            ],
            [
                "**Effect of the gene**",
                "Almost everyone with it is affected",
                "Disease only with a harmful environment"
            ],
            [
                "**Environment**",
                "Minor role",
                "Major role"
            ]
        ]
    },
    {
        "id": "comp_leukocyte_adhesion_deficiency_type_i_vs_type_ii",
        "title": "Leukocyte Adhesion Deficiency Type I vs Type II",
        "table": [
            [
                "**Feature**",
                "**Type I**",
                "**Type II**"
            ],
            [
                "**Molecule**",
                "CD18, beta-2 integrin chain",
                "CD15, ligand for E and P selectins"
            ],
            [
                "**Basic fault**",
                "Integrin of the LFA molecule",
                "Inborn error in fucose metabolism"
            ],
            [
                "**Result**",
                "Leukocytes cannot adhere to endothelium",
                "Leukocytes cannot adhere to endothelium"
            ]
        ]
    },
    {
        "id": "comp_papillon_lefevre_syndrome_vs_hypophosphatasia",
        "title": "Papillon-Lefevre Syndrome vs Hypophosphatasia",
        "table": [
            [
                "**Feature**",
                "**Papillon-Lefevre syndrome**",
                "**Hypophosphatasia**"
            ],
            [
                "**Defect**",
                "Cathepsin C",
                "Tissue-nonspecific alkaline phosphatase"
            ],
            [
                "**Inheritance**",
                "Autosomal recessive",
                "Autosomal dominant and recessive forms"
            ],
            [
                "**Outside the mouth**",
                "Palmoplantar hyperkeratosis",
                "Skeletal anomalies"
            ],
            [
                "**Teeth**",
                "Aggressive periodontitis, both dentitions",
                "Cementum hypoplasia, early loss of primary teeth"
            ]
        ]
    },
    {
        "id": "comp_hla_markers_vs_il_1_genotype",
        "title": "HLA Markers vs IL-1 Genotype",
        "table": [
            [
                "**Feature**",
                "**HLA antigens**",
                "**IL-1 genotype**"
            ],
            [
                "**Chromosome**",
                "6",
                "2, long arm"
            ],
            [
                "**Main association**",
                "Aggressive periodontitis (A9, B15)",
                "Severe chronic periodontitis"
            ],
            [
                "**Size of risk**",
                "About 1.5-3.5 times",
                "6.8 times in nonsmokers"
            ],
            [
                "**Protective marker**",
                "A2 perhaps",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_genetics_of_aggressive_vs_chronic_periodontitis",
        "title": "Genetics of Aggressive vs Chronic Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Aggressive periodontitis**",
                "**Chronic periodontitis**"
            ],
            [
                "**Main evidence**",
                "Family segregation, inherited disorders",
                "Twin studies"
            ],
            [
                "**Likely model**",
                "A major gene; mode disputed",
                "Heritability about 50%"
            ],
            [
                "**Markers**",
                "HLA-A9, B15; 1q25",
                "Composite IL-1 genotype"
            ],
            [
                "**Resistance marker**",
                "HLA-A2 perhaps",
                "HLA-B5 in one study"
            ]
        ]
    },
    {
        "id": "comp_innate_vs_acquired_immunity",
        "title": "Innate vs Acquired Immunity",
        "table": [
            [
                "**Feature**",
                "**Innate immunity**",
                "**Acquired immunity**"
            ],
            [
                "**Line**",
                "First",
                "Second"
            ],
            [
                "**Specificity**",
                "Nonspecific",
                "Specific to the pathogen"
            ],
            [
                "**Speed**",
                "Quick",
                "Slower"
            ],
            [
                "**Memory**",
                "None",
                "Present"
            ],
            [
                "**Cells**",
                "Neutrophils, monocytes, macrophages",
                "T and B lymphocytes"
            ]
        ]
    },
    {
        "id": "comp_lactoferrin_vs_lysozyme",
        "title": "Lactoferrin vs Lysozyme",
        "table": [
            [
                "**Feature**",
                "**Lactoferrin**",
                "**Lysozyme**"
            ],
            [
                "**Salivary gland**",
                "Serous",
                "Mainly mucous"
            ],
            [
                "**Action**",
                "Binds iron",
                "Degrades cell wall mucopeptides"
            ],
            [
                "**Effect**",
                "Bacteriostatic",
                "Lysis of gram-positive bacteria"
            ]
        ]
    },
    {
        "id": "comp_neutrophil_vs_macrophage",
        "title": "Neutrophil vs Macrophage",
        "table": [
            [
                "**Feature**",
                "**Neutrophil**",
                "**Macrophage**"
            ],
            [
                "**Stage**",
                "Acute inflammation",
                "Chronic inflammation"
            ],
            [
                "**Maturation**",
                "In marrow, 14 days",
                "In tissue, after 2 days in marrow"
            ],
            [
                "**Antigen presentation**",
                "No",
                "Yes, with MHC class II"
            ],
            [
                "**Special role**",
                "First cellular defense in the crevice",
                "Links inflammation and immunity"
            ]
        ]
    },
    {
        "id": "comp_cd4_vs_cd8_t_cells",
        "title": "CD4 vs CD8 T Cells",
        "table": [
            [
                "**Feature**",
                "**CD4 T cell**",
                "**CD8 T cell**"
            ],
            [
                "**Name**",
                "Helper",
                "Cytotoxic (suppressor-cytotoxic in ECP)"
            ],
            [
                "**Scans**",
                "MHC class II",
                "MHC class I"
            ],
            [
                "**Partner cell**",
                "Dendritic cell, macrophage, B cell",
                "All cells"
            ],
            [
                "**Task**",
                "Growth and differentiation signals",
                "Kills cells with intracellular antigen"
            ]
        ]
    },
    {
        "id": "comp_classical_vs_alternative_pathway_of_complement",
        "title": "Classical vs Alternative Pathway of Complement",
        "table": [
            [
                "**Feature**",
                "**Classical pathway**",
                "**Alternative pathway**"
            ],
            [
                "**Trigger**",
                "Antigen-antibody complex",
                "Spontaneous C3 hydrolysis, endotoxin"
            ],
            [
                "**Starts at**",
                "C1",
                "C3"
            ],
            [
                "**C3 convertase**",
                "C4bC2b",
                "C3bBb"
            ],
            [
                "**End**",
                "Membrane attack complex",
                "Membrane attack complex"
            ]
        ]
    },
    {
        "id": "comp_oxidative_vs_nonoxidative_killing",
        "title": "Oxidative vs Nonoxidative Killing",
        "table": [
            [
                "**Feature**",
                "**Oxidative**",
                "**Nonoxidative**"
            ],
            [
                "**Needs**",
                "Oxygen and suitable redox potential",
                "Phagosome-lysosome fusion"
            ],
            [
                "**Agents**",
                "Superoxide, hydrogen peroxide, hypochlorous acid",
                "Defensins, lysozyme, lactoferrin, elastase"
            ],
            [
                "**In the pocket**",
                "May be suboptimal",
                "Of particular importance"
            ]
        ]
    },
    {
        "id": "comp_selectin_phase_vs_integrin_phase",
        "title": "Selectin Phase vs Integrin Phase",
        "table": [
            [
                "**Feature**",
                "**Selectin-dependent**",
                "**Integrin-dependent**"
            ],
            [
                "**Event**",
                "Rolling and margination",
                "Firm adhesion and diapedesis"
            ],
            [
                "**On leukocyte**",
                "L-selectin",
                "LFA-1, Mac-1, CD11c/CD18"
            ],
            [
                "**On endothelium**",
                "P-selectin, E-selectin",
                "ICAM-2, ICAM-1"
            ]
        ]
    },
    {
        "id": "comp_th1_vs_th2_cells",
        "title": "Th1 vs Th2 Cells",
        "table": [
            [
                "**Feature**",
                "**Th1**",
                "**Th2**"
            ],
            [
                "**Favored by**",
                "High IL-12, interferon-gamma",
                "Low IL-12, IL-4"
            ],
            [
                "**Cytokines**",
                "IL-2, interferon-gamma",
                "IL-4, IL-10"
            ],
            [
                "**Target**",
                "Intracellular antigens, altered cells",
                "Extracellular antigens"
            ],
            [
                "**In the gingiva (ECP)**",
                "Regulates cell-mediated activity",
                "Controls local antibody"
            ]
        ]
    },
    {
        "id": "comp_primary_vs_secondary_immune_response",
        "title": "Primary vs Secondary Immune Response",
        "table": [
            [
                "**Feature**",
                "**Primary response**",
                "**Secondary response**"
            ],
            [
                "**Exposure**",
                "First",
                "Later, same antigen"
            ],
            [
                "**Onset**",
                "8-14 days",
                "1-3 days"
            ],
            [
                "**Titer**",
                "Lower",
                "Higher"
            ],
            [
                "**Immunoglobulin**",
                "IgM",
                "IgG, IgE or IgA from memory cells"
            ]
        ]
    },
    {
        "id": "comp_mhc_class_i_vs_class_ii",
        "title": "MHC Class I vs Class II",
        "table": [
            [
                "**Feature**",
                "**Class I**",
                "**Class II**"
            ],
            [
                "**Found on**",
                "All cells",
                "Professional antigen-presenting cells"
            ],
            [
                "**Antigen**",
                "Intracellular",
                "Extracellular"
            ],
            [
                "**Presents to**",
                "CD8 T cells, NK cells",
                "CD4 T cells"
            ]
        ]
    },
    {
        "id": "comp_humoral_vs_cell_mediated_response",
        "title": "Humoral vs Cell-Mediated Response",
        "table": [
            [
                "**Feature**",
                "**Humoral**",
                "**Cell-mediated**"
            ],
            [
                "**Cells**",
                "B lymphocytes, plasma cells",
                "T lymphocytes"
            ],
            [
                "**Weapon**",
                "Antibody",
                "Direct contact"
            ],
            [
                "**Good against**",
                "Bacteria and toxins",
                "Persistent antigen, virus-infected and tumor cells"
            ],
            [
                "**Local control**",
                "Type 2 helper cells",
                "Type 1 helper cells"
            ]
        ]
    },
    {
        "id": "comp_localized_vs_generalized_juvenile_periodontitis_im",
        "title": "Localized vs Generalized Juvenile Periodontitis: Immune Findings",
        "table": [
            [
                "**Feature**",
                "**Localized**",
                "**Generalized**"
            ],
            [
                "**Neutrophils**",
                "Chemotactic defect, depressed phagocytosis",
                "Chemotactic defect, depressed phagocytosis"
            ],
            [
                "**Antibody to**",
                "A. actinomycetemcomitans",
                "P. gingivalis"
            ],
            [
                "**Receptor**",
                "GP110 defect",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_virulence_factors_of_p_gingivalis_vs_a_actinomycet",
        "title": "Virulence Factors of P. gingivalis vs A. actinomycetemcomitans",
        "table": [
            [
                "**Feature**",
                "**P. gingivalis**",
                "**A. actinomycetemcomitans**"
            ],
            [
                "**Attachment**",
                "Fimbriae",
                "Adhesins, fimbriae, membrane vesicles"
            ],
            [
                "**Collagenase**",
                "Present",
                "Present"
            ],
            [
                "**Against neutrophils**",
                "Capsule resists phagocytosis",
                "Leukotoxin kills; chemotaxis inhibitor"
            ],
            [
                "**Against complement and antibody**",
                "Proteases degrade both",
                "Fc binding protein; factors that inhibit IgG and IgM production"
            ],
            [
                "**Endotoxin**",
                "Activates cytokines",
                "Bone resorption"
            ],
            [
                "**Special factor**",
                "Gingipains",
                "Bacteriocin; cytotoxin"
            ]
        ]
    },
    {
        "id": "comp_exotoxin_vs_endotoxin_in_periodontal_disease",
        "title": "Exotoxin vs Endotoxin in Periodontal Disease",
        "table": [
            [
                "**Feature**",
                "**Exotoxin (leukotoxin)**",
                "**Endotoxin**"
            ],
            [
                "**Producer**",
                "A. actinomycetemcomitans",
                "All gram-negative bacteria"
            ],
            [
                "**Nature**",
                "Toxin produced by the organism",
                "Lipooligosaccharide or lipopolysaccharide of the outer membrane"
            ],
            [
                "**Main target**",
                "Neutrophils",
                "Tissues directly, and host responses"
            ],
            [
                "**Effect**",
                "May enable evasion of host defense",
                "Leukopenia, factor XII, complement, Shwartzman phenomenon, bone resorption"
            ]
        ]
    },
    {
        "id": "comp_leukocyte_adhesion_deficiency_type_1_vs_type_2",
        "title": "Leukocyte Adhesion Deficiency Type 1 vs Type 2",
        "table": [
            [
                "**Feature**",
                "**LAD-1**",
                "**LAD-2**"
            ],
            [
                "**Missing molecule**",
                "Integrin beta-2 subunit (CD18)",
                "Selectin ligand (CD15)"
            ],
            [
                "**Defect**",
                "Impaired migration and phagocytosis",
                "Impaired transendothelial migration"
            ],
            [
                "**Periodontal picture**",
                "Aggressive periodontitis at an early age, both dentitions",
                "Aggressive periodontitis at a young age"
            ],
            [
                "**Note**",
                "Homozygous for the defective gene",
                "Binding to P- and E-selectins fails"
            ]
        ]
    },
    {
        "id": "comp_role_of_neutrophils_vs_chronic_inflammatory_cells",
        "title": "Role of Neutrophils vs Chronic Inflammatory Cells",
        "table": [
            [
                "**Feature**",
                "**Neutrophils**",
                "**Macrophages and lymphocytes**"
            ],
            [
                "**Site**",
                "Crevice and junctional epithelium",
                "Subjacent connective tissue"
            ],
            [
                "**Protects**",
                "Local tissues",
                "The entire host"
            ],
            [
                "**Main work**",
                "Phagocytosis and killing",
                "Orchestrate adaptive responses, repair and opsonic antibody"
            ],
            [
                "**Price**",
                "Release of tissue-degrading enzymes",
                "Sacrifice of local tissues"
            ]
        ]
    },
    {
        "id": "comp_mmp_8_vs_mmp_1",
        "title": "MMP-8 vs MMP-1",
        "table": [
            [
                "**Feature**",
                "**MMP-8**",
                "**MMP-1**"
            ],
            [
                "**Class**",
                "Collagenase",
                "Collagenase"
            ],
            [
                "**Predominant in**",
                "Chronic periodontitis",
                "Localized aggressive periodontitis"
            ],
            [
                "**TIMP-1 level**",
                "Not elevated",
                "Elevated"
            ],
            [
                "**Reference**",
                "CCP p278, p282",
                "CCP p278, p284"
            ]
        ]
    },
    {
        "id": "comp_il_1_vs_tnf_alpha_in_periodontal_destruction",
        "title": "IL-1 vs TNF-alpha in Periodontal Destruction",
        "table": [
            [
                "**Feature**",
                "**IL-1**",
                "**TNF-alpha**"
            ],
            [
                "**Main source**",
                "Activated macrophages or lymphocytes",
                "Activated macrophages"
            ],
            [
                "**Forms in the family**",
                "IL-1 alpha and IL-1 beta",
                "TNF-alpha and TNF-beta"
            ],
            [
                "**Osteoclast stimulation**",
                "Potent",
                "Similar but much less potent"
            ],
            [
                "**Proteinase induction**",
                "Yes",
                "Yes"
            ]
        ]
    },
    {
        "id": "comp_periodontal_regeneration_vs_repair_host_response_v",
        "title": "Periodontal Regeneration vs Repair: Host Response View",
        "table": [
            [
                "**Feature**",
                "**Regeneration**",
                "**Repair**"
            ],
            [
                "**New tissue**",
                "Identical to the original",
                "Another tissue, such as fibrous connective tissue"
            ],
            [
                "**Function**",
                "Same as the original",
                "May not be the same"
            ],
            [
                "**In the periodontium**",
                "Limited capacity",
                "Overlapping phases of shutdown, angiogenesis and fibrogenesis"
            ]
        ]
    },
    {
        "id": "comp_traumatic_wound_vs_postinflammatory_periodontal_he",
        "title": "Traumatic Wound vs Postinflammatory Periodontal Healing",
        "table": [
            [
                "**Feature**",
                "**Traumatic or surgical wound**",
                "**Periodontal healing in disease**"
            ],
            [
                "**Clot**",
                "Platelet-rich matrix",
                "Not normally produced"
            ],
            [
                "**Signals from**",
                "Platelet-derived cytokines",
                "Cells other than platelets, mainly leukocytes"
            ],
            [
                "**Setting**",
                "Part of the immediate and acute response",
                "Postinflammatory"
            ]
        ]
    },
    {
        "id": "comp_experimental_vs_naturally_occurring_gingivitis",
        "title": "Experimental vs Naturally Occurring Gingivitis",
        "table": [
            [
                "**Feature**",
                "**Experimental gingivitis**",
                "**Naturally occurring gingivitis**"
            ],
            [
                "**Start**",
                "Abstinence from oral hygiene; soft diet in animals",
                "Occurs naturally with plaque"
            ],
            [
                "**Flora**",
                "Increasing gram-negative anaerobes",
                "About equal gram-positive facultative and gram-negative anaerobic"
            ],
            [
                "**Shift to gram-negatives**",
                "Smaller",
                "Greater"
            ]
        ]
    },
    {
        "id": "comp_microbiology_and_immunology_gingivitis_vs_chronic_",
        "title": "Microbiology and Immunology: Gingivitis vs Chronic Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Gingivitis**",
                "**Chronic periodontitis**"
            ],
            [
                "**Attachment and bone loss**",
                "Absent",
                "Present"
            ],
            [
                "**Collagen loss in tissue**",
                "Present histologically",
                "Net loss with attachment"
            ],
            [
                "**Crevicular collagenase**",
                "Lower",
                "As much as sixfold greater"
            ],
            [
                "**Outcome of plaque removal**",
                "Reversible",
                "Majority managed by conventional treatment"
            ]
        ]
    },
    {
        "id": "comp_pathogenesis_of_chronic_vs_localized_aggressive_pe",
        "title": "Pathogenesis of Chronic vs Localized Aggressive Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Chronic periodontitis**",
                "**Localized aggressive periodontitis**"
            ],
            [
                "**Rate**",
                "Slow to moderate, with possible rapid periods",
                "Rapid"
            ],
            [
                "**Deposits**",
                "Consistent with destruction",
                "Often inconsistent with destruction"
            ],
            [
                "**Bacteria**",
                "Variable pattern of several species",
                "Predominantly A. actinomycetemcomitans"
            ],
            [
                "**Collagenase**",
                "MMP-8; TIMP-1 not raised",
                "MMP-1; TIMP-1 raised"
            ],
            [
                "**Host feature**",
                "Variable response; systemic and environmental modifiers",
                "Neutrophil chemotaxis defect in about 75%; IgG2"
            ]
        ]
    },
    {
        "id": "comp_nug_vs_nup_microbial_and_host_view",
        "title": "NUG vs NUP: Microbial and Host View",
        "table": [
            [
                "**Feature**",
                "**NUG**",
                "**NUP**"
            ],
            [
                "**Attachment and bone loss**",
                "Absent",
                "Present"
            ],
            [
                "**Etiologic factors**",
                "P. intermedia, Fusobacterium, spirochetes; host compromise",
                "Similar to NUG"
            ],
            [
                "**In immunosuppression**",
                "A predisposing factor",
                "Rapid, extensive necrosis of tissue and bone"
            ]
        ]
    },
    {
        "id": "comp_periodontal_findings_current_former_and_never_smokers",
        "title": "Periodontal Findings: Current, Former and Never Smokers",
        "table": [
            [
                "**Feature**",
                "**Current smoker**",
                "**Former smoker**",
                "**Never smoker**"
            ],
            [
                "**CDC criterion**",
                "100 or more cigarettes, still smoking",
                "100 or more, has stopped",
                "Fewer than 100"
            ],
            [
                "**Risk of periodontitis**",
                "4 times",
                "1.68 times, falling with time",
                "Reference"
            ],
            [
                "**Gingival bleeding**",
                "Reduced",
                "Returns after stopping",
                "Reflects the plaque"
            ],
            [
                "**Response to nonsurgical care**",
                "Poorer",
                "Equal to nonsmoker",
                "Good"
            ]
        ]
    },
    {
        "id": "comp_smoked_vs_smokeless_tobacco",
        "title": "Smoked vs Smokeless Tobacco",
        "table": [
            [
                "**Feature**",
                "**Cigarette, cigar, pipe**",
                "**Smokeless tobacco**"
            ],
            [
                "**Periodontal effect**",
                "Generalized increase in periodontitis",
                "Localized attachment loss and recession at the site"
            ],
            [
                "**Mucosal effect**",
                "Hyperkeratosis and gray gingiva",
                "Leukoplakia and carcinoma"
            ]
        ]
    },
    {
        "id": "comp_smoker_vs_nonsmoker_host_and_flora",
        "title": "Smoker vs Nonsmoker: Host and Flora",
        "table": [
            [
                "**Feature**",
                "**Smoker**",
                "**Nonsmoker**"
            ],
            [
                "**Rate of plaque formation**",
                "Same",
                "Same"
            ],
            [
                "**Shallow sites**",
                "More red and orange complex species",
                "Fewer"
            ],
            [
                "**Neutrophils**",
                "Altered chemotaxis, phagocytosis, oxidative burst",
                "Normal function"
            ],
            [
                "**IgG2 to pathogens**",
                "Reduced",
                "Higher"
            ],
            [
                "**GCF flow and bleeding in inflammation**",
                "Smaller rise",
                "Full rise"
            ],
            [
                "**Subgingival temperature**",
                "Lower",
                "Higher"
            ]
        ]
    },
    {
        "id": "comp_results_of_therapy_smokers_vs_nonsmokers",
        "title": "Results of Therapy: Smokers vs Nonsmokers",
        "table": [
            [
                "**Procedure**",
                "**Smokers**",
                "**Nonsmokers**"
            ],
            [
                "**Root planing, 7 mm pockets**",
                "1.9 mm reduction",
                "2.5 mm reduction"
            ],
            [
                "**GTR attachment gain**",
                "2.1 mm",
                "5.2 mm"
            ],
            [
                "**GTR membrane exposure**",
                "10 of 10",
                "15 of 28"
            ],
            [
                "**DFDBA pocket reduction**",
                "41.9%",
                "48.3%"
            ],
            [
                "**Flap: deep pockets closed**",
                "16%",
                "47%"
            ]
        ]
    },
    {
        "id": "comp_innate_vs_acquired_immunity_time_course",
        "title": "Innate vs Acquired Immunity: Time Course",
        "table": [
            [
                "**Feature**",
                "**Innate**",
                "**Acquired**"
            ],
            [
                "**Onset**",
                "Within minutes",
                "At least 7 to 10 days"
            ],
            [
                "**Specificity**",
                "Believed nonspecific; uses PRRs",
                "Specific"
            ],
            [
                "**Main agents**",
                "Cellular and humoral components",
                "T and B lymphocytes"
            ]
        ]
    },
    {
        "id": "comp_tlr_2_vs_tlr_4",
        "title": "TLR-2 vs TLR-4",
        "table": [
            [
                "**Feature**",
                "**TLR-2**",
                "**TLR-4**"
            ],
            [
                "**General target**",
                "Gram-positive PAMPs",
                "Gram-negative PAMPs"
            ],
            [
                "**Ligands**",
                "Peptidoglycan, lipoproteins, atypical LPS, zymosan",
                "LPS, heat-shock proteins"
            ],
            [
                "**Oral examples**",
                "P. gingivalis LPS and fimbriae, treponemes",
                "A. actinomycetemcomitans and F. nucleatum LPS"
            ],
            [
                "**Special adapter**",
                "TIRAP (Mal)",
                "TIRAP (Mal) and MD-2"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_pdl_fibroblasts_under_bacterial_challenge",
        "title": "Gingival vs PDL Fibroblasts Under Bacterial Challenge",
        "table": [
            [
                "**Feature**",
                "**Gingival fibroblast**",
                "**PDL fibroblast**"
            ],
            [
                "**CD14**",
                "Disputed; some express it",
                "Reported to lack it; 5% to 22.9% positive in one study"
            ],
            [
                "**TLR-2**",
                "Lower",
                "Higher"
            ],
            [
                "**IL-8 after LPS**",
                "Higher",
                "Lower"
            ],
            [
                "**IL-8 after peptidoglycan**",
                "Lower",
                "Higher"
            ],
            [
                "**Alkaline phosphatase**",
                "Not described",
                "Present"
            ]
        ]
    },
    {
        "id": "comp_th1_vs_th2_drive_by_p_gingivalis_components",
        "title": "Th1 vs Th2 Drive by P. gingivalis Components",
        "table": [
            [
                "**Feature**",
                "**Toward Th1**",
                "**Toward Th2**"
            ],
            [
                "**Stimulus**",
                "Fimbriated organism; LPS with IL-12",
                "LPS without co-stimulation"
            ],
            [
                "**Key cytokines**",
                "IL-12, IFN-gamma",
                "IL-10"
            ],
            [
                "**Immunity**",
                "Cell mediated",
                "Not stated here"
            ]
        ]
    },
    {
        "id": "comp_rankl_vs_osteoprotegerin",
        "title": "RANKL vs Osteoprotegerin",
        "table": [
            [
                "**Feature**",
                "**RANKL**",
                "**Osteoprotegerin**"
            ],
            [
                "**Nature**",
                "Ligand of the TNF family",
                "Soluble decoy receptor"
            ],
            [
                "**Made by**",
                "Stromal cells, osteoblasts, T cells",
                "Osteoblasts, marrow stromal cells, others"
            ],
            [
                "**Effect on bone**",
                "Osteoclasts form and survive",
                "Osteoclast formation blocked"
            ],
            [
                "**Effect of LPS on osteoblasts**",
                "Raised",
                "Lowered"
            ]
        ]
    },
    {
        "id": "comp_tnf_receptor_1_vs_tnf_receptor_2",
        "title": "TNF Receptor 1 vs TNF Receptor 2",
        "table": [
            [
                "**Feature**",
                "**TNF-R1 (p55)**",
                "**TNF-R2 (p75)**"
            ],
            [
                "**Distribution**",
                "Multiple cell types",
                "Endothelial and hematopoietic cells"
            ],
            [
                "**Effect**",
                "Upregulates inflammation",
                "Appears to dampen it"
            ]
        ]
    },
    {
        "id": "comp_destructive_vs_protective_host_mediators",
        "title": "Destructive vs Protective Host Mediators",
        "table": [
            [
                "**Feature**",
                "**Destructive**",
                "**Protective**"
            ],
            [
                "**Cytokines**",
                "IL-1, IL-6, TNF-alpha",
                "IL-4, IL-10, IL-1ra"
            ],
            [
                "**Enzymes or inhibitors**",
                "MMPs",
                "TIMPs"
            ],
            [
                "**Prostanoid**",
                "PGE2",
                "Not listed"
            ],
            [
                "**In excess**",
                "Connective tissue and bone loss",
                "Response kept in check"
            ],
            [
                "**Aim of therapy**",
                "Reduce",
                "Raise or mimic"
            ]
        ]
    },
    {
        "id": "comp_modifiable_vs_nonmodifiable_periodontal_risk_factors",
        "title": "Modifiable vs Nonmodifiable Periodontal Risk Factors",
        "table": [
            [
                "**Feature**",
                "**Can be changed**",
                "**Hard or impossible to change**"
            ],
            [
                "**Examples**",
                "Oral hygiene, faulty restorations, medication",
                "Genetic susceptibility; smoking and diabetes often"
            ],
            [
                "**Management**",
                "Correct the factor",
                "Host modulation, frequent visits"
            ]
        ]
    },
    {
        "id": "comp_type_1_vs_type_2_diabetes_for_the_periodontist",
        "title": "Type 1 vs Type 2 Diabetes for the Periodontist",
        "table": [
            [
                "**Feature**",
                "**Type 1**",
                "**Type 2**"
            ],
            [
                "**Cause**",
                "Autoimmune beta-cell destruction",
                "Insulin resistance"
            ],
            [
                "**Share**",
                "5% to 10%",
                "90% to 95%"
            ],
            [
                "**Patient**",
                "Young, thin or normal",
                "Adult, obese"
            ],
            [
                "**Ketosis**",
                "Marked tendency",
                "Uncommon"
            ],
            [
                "**Periodontal data**",
                "9.8% at 13 to 18 years; 39% at 19 or older",
                "Threefold risk in Pima Indians"
            ]
        ]
    },
    {
        "id": "comp_controlled_vs_uncontrolled_diabetes_periodontal_view",
        "title": "Controlled vs Uncontrolled Diabetes: Periodontal View",
        "table": [
            [
                "**Feature**",
                "**Well controlled**",
                "**Uncontrolled**"
            ],
            [
                "**Tissue response**",
                "Normal",
                "Exaggerated, abscesses"
            ],
            [
                "**Neutrophils**",
                "Normal defense",
                "Impaired"
            ],
            [
                "**Collagen**",
                "Not described as altered",
                "More collagenase, AGE cross-links"
            ],
            [
                "**Periodontal treatment**",
                "The state in which to treat",
                "Contraindicated until controlled"
            ]
        ]
    },
    {
        "id": "comp_pubertal_pregnancy_and_menopausal_gingival_conditions",
        "title": "Pubertal, Pregnancy and Menopausal Gingival Conditions",
        "table": [
            [
                "**Feature**",
                "**Puberty**",
                "**Pregnancy**",
                "**Menopause**"
            ],
            [
                "**Color**",
                "Bluish red",
                "Bright red to bluish red",
                "Pale to red, dry and shiny"
            ],
            [
                "**Epithelium**",
                "Not described here",
                "Hyperplastic",
                "Atrophic"
            ],
            [
                "**Main complaint**",
                "Swelling",
                "Bleeding",
                "Burning, altered taste"
            ],
            [
                "**Frequency**",
                "Increased, not universal",
                "50% to 100%",
                "Uncommon"
            ],
            [
                "**Local plaque needed**",
                "Yes",
                "Yes",
                "Hormonal change is the basis"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_chronic_leukemia_oral_view",
        "title": "Acute vs Chronic Leukemia: Oral View",
        "table": [
            [
                "**Feature**",
                "**Acute**",
                "**Chronic**"
            ],
            [
                "**Cells in blood**",
                "Primitive blasts",
                "More mature forms"
            ],
            [
                "**Age**",
                "Under 20",
                "Over 40"
            ],
            [
                "**Gingival enlargement**",
                "Present, most in monocytic",
                "Not found"
            ],
            [
                "**Oral bleeding at presentation**",
                "17.7%",
                "4.4%"
            ],
            [
                "**Periodontal care**",
                "Control bleeding and infection",
                "Scaling allowed, avoid surgery"
            ]
        ]
    },
    {
        "id": "comp_oral_signs_of_pernicious_and_sickle_cell_anemia",
        "title": "Oral Signs of Pernicious and Sickle Cell Anemia",
        "table": [
            [
                "**Feature**",
                "**Pernicious anemia**",
                "**Sickle cell anemia**"
            ],
            [
                "**Cause**",
                "Vitamin B12 not absorbed",
                "Hereditary hemolytic"
            ],
            [
                "**Tongue**",
                "Smooth, red, atrophic",
                "Not described"
            ],
            [
                "**Gingiva or mucosa**",
                "Marked pallor",
                "Pallor, yellowish"
            ],
            [
                "**Bone**",
                "Not described",
                "Osteoporosis, stepladder trabeculae"
            ]
        ]
    },
    {
        "id": "comp_papillon_lefevre_syndrome_vs_leukocyte_adhesion_deficiency",
        "title": "Papillon-Lefevre Syndrome vs Leukocyte Adhesion Deficiency",
        "table": [
            [
                "**Feature**",
                "**Papillon-Lefevre syndrome**",
                "**Leukocyte adhesion deficiency**"
            ],
            [
                "**Onset**",
                "Before age 4",
                "At eruption of primary teeth"
            ],
            [
                "**Outside the periodontium**",
                "Hyperkeratosis of palms and soles",
                "Respiratory infection, otitis media"
            ],
            [
                "**Defect in blood leukocytes**",
                "None significant reported",
                "CD18 lacking"
            ],
            [
                "**Healing after extraction**",
                "Uneventful",
                "Not described"
            ],
            [
                "**Survival**",
                "Not described",
                "Many children die"
            ]
        ]
    },
    {
        "id": "comp_problem_focused_vs_emotion_focused_coping",
        "title": "Problem-Focused vs Emotion-Focused Coping",
        "table": [
            [
                "**Feature**",
                "**Problem focused**",
                "**Emotion focused**"
            ],
            [
                "**Other names**",
                "Practical, active",
                "Avoidance, defensive"
            ],
            [
                "**Behavior**",
                "Tries to control the situation",
                "Averts blame, plays the condition down"
            ],
            [
                "**Periodontal disease**",
                "Less",
                "More"
            ]
        ]
    },
    {
        "id": "comp_scorbutic_gingivitis_vs_plaque_induced_gingivitis",
        "title": "Scorbutic Gingivitis vs Plaque-Induced Gingivitis",
        "table": [
            [
                "**Feature**",
                "**Vitamin C deficiency**",
                "**Plaque-induced**"
            ],
            [
                "**Initiating factor**",
                "Plaque, aggravated by deficiency",
                "Plaque"
            ],
            [
                "**Gingiva**",
                "Brilliant red to purple, spongy, bleeds spontaneously",
                "Microscopically quite different from deficiency"
            ],
            [
                "**Without plaque**",
                "Minimal change, if any",
                "Does not occur"
            ],
            [
                "**General signs**",
                "Petechiae at hair follicles, joint and muscle hemorrhage",
                "Not described"
            ]
        ]
    },
    {
        "id": "comp_bone_loss_in_vitamin_d_vs_protein_deficiency",
        "title": "Bone Loss in Vitamin D vs Protein Deficiency",
        "table": [
            [
                "**Feature**",
                "**Vitamin D deficiency**",
                "**Protein deficiency**"
            ],
            [
                "**Osteoid**",
                "Formed but not calcified",
                "Less formed"
            ],
            [
                "**Osteoclasts**",
                "Severe resorption in osteomalacia",
                "Not increased"
            ],
            [
                "**Osteoblasts**",
                "Osteoid at a normal rate",
                "Reduced in number"
            ]
        ]
    },
    {
        "id": "comp_bismuth_vs_lead_vs_mercury_line",
        "title": "Bismuth vs Lead vs Mercury Line",
        "table": [
            [
                "**Feature**",
                "**Bismuth**",
                "**Lead**",
                "**Mercury**"
            ],
            [
                "**Color or name**",
                "Bluish black",
                "Steel gray, burtonian line",
                "Linear, mercuric sulfide"
            ],
            [
                "**Taste**",
                "Metallic",
                "Sweetish",
                "Metallic"
            ],
            [
                "**Saliva**",
                "Not noted",
                "Increased",
                "Pronounced ptyalism"
            ],
            [
                "**Tissue damage**",
                "Ulcerative gingivostomatitis",
                "Ulceration",
                "Ulceration and bone destruction"
            ]
        ]
    },
    {
        "id": "comp_tetralogy_of_fallot_vs_eisenmenger_s_syndrome",
        "title": "Tetralogy of Fallot vs Eisenmenger's Syndrome",
        "table": [
            [
                "**Feature**",
                "**Tetralogy of Fallot**",
                "**Eisenmenger's syndrome**"
            ],
            [
                "**Origin**",
                "Four congenital defects",
                "Large septal defect with rising lung resistance"
            ],
            [
                "**Cyanosis**",
                "Severe, often at birth",
                "Gradual, milder"
            ],
            [
                "**Periodontium**",
                "Severe marginal gingivitis",
                "Severe generalized periodontitis reported"
            ]
        ]
    },
    {
        "id": "comp_focal_infection_theory_vs_periodontal_medicine",
        "title": "Focal Infection Theory vs Periodontal Medicine",
        "table": [
            [
                "**Feature**",
                "**Focal infection theory**",
                "**Periodontal medicine**"
            ],
            [
                "**Period**",
                "From 1900 to about 1950",
                "Since the early 1990s"
            ],
            [
                "**Evidence**",
                "Case reports, anecdotes",
                "Graded studies, plausible mechanisms"
            ],
            [
                "**Claim**",
                "Oral sepsis causes disease",
                "Periodontal infection may be a risk factor"
            ],
            [
                "**Treatment**",
                "Extraction",
                "Periodontal therapy and prevention"
            ]
        ]
    },
    {
        "id": "comp_direct_vs_indirect_vascular_effects_of_periodontal_infection",
        "title": "Direct vs Indirect Vascular Effects of Periodontal Infection",
        "table": [
            [
                "**Feature**",
                "**Direct**",
                "**Indirect**"
            ],
            [
                "**Agent**",
                "Bacteria and LPS in blood",
                "Acute-phase proteins, CRP and fibrinogen"
            ],
            [
                "**Site**",
                "Endothelium, platelets, arterial wall",
                "Liver, then whole circulation"
            ],
            [
                "**Result**",
                "Atheroma formation",
                "Raised coagulability and inflammation"
            ]
        ]
    },
    {
        "id": "comp_mechanical_therapy_with_and_without_doxycycline_in_diabetes",
        "title": "Mechanical Therapy With and Without Doxycycline in Diabetes",
        "table": [
            [
                "**Feature**",
                "**With systemic doxycycline**",
                "**Without**"
            ],
            [
                "**Periodontal status**",
                "Improved",
                "Improved"
            ],
            [
                "**P. gingivalis**",
                "Greater, longer reduction",
                "Less reduction"
            ],
            [
                "**Glycemic control**",
                "Better at 3 months, baseline by 6",
                "Usually no change"
            ],
            [
                "**Best candidate**",
                "Poor control, severe periodontitis",
                "Well-controlled patient"
            ]
        ]
    },
    {
        "id": "comp_ascending_vs_hematogenous_route_to_the_amniotic_fluid",
        "title": "Ascending vs Hematogenous Route to the Amniotic Fluid",
        "table": [
            [
                "**Feature**",
                "**Ascending**",
                "**Hematogenous**"
            ],
            [
                "**Origin**",
                "Vagina and endocervix",
                "Oral cavity, periodontal pocket"
            ],
            [
                "**Typical organisms**",
                "Those of bacterial vaginosis",
                "F. nucleatum, Capnocytophaga"
            ],
            [
                "**Support**",
                "Same species in vaginosis and amniotic fluid",
                "Strains match subgingival plaque"
            ]
        ]
    },
    {
        "id": "comp_copd_vs_periodontitis_shared_pathogenesis",
        "title": "COPD vs Periodontitis: Shared Pathogenesis",
        "table": [
            [
                "**Feature**",
                "**COPD**",
                "**Periodontitis**"
            ],
            [
                "**Chronic challenge**",
                "Cigarette smoke",
                "Bacteria"
            ],
            [
                "**Main cell**",
                "Neutrophil",
                "Neutrophil"
            ],
            [
                "**Tissue damage**",
                "Oxidative and hydrolytic enzymes",
                "Oxidative and hydrolytic enzymes"
            ]
        ]
    },
    {
        "id": "comp_genuine_halitosis_vs_pseudohalitosis_vs_halitophobia",
        "title": "Genuine Halitosis vs Pseudohalitosis vs Halitophobia",
        "table": [
            [
                "**Feature**",
                "**Genuine halitosis**",
                "**Pseudohalitosis**",
                "**Halitophobia**"
            ],
            [
                "**Odor noticed by others**",
                "Yes",
                "No",
                "No longer, after treatment"
            ],
            [
                "**Patient's belief**",
                "Correct",
                "Complains stubbornly",
                "Persists after treatment"
            ],
            [
                "**Management**",
                "Treat the cause",
                "Counseling, simple hygiene",
                "Psychologist or psychiatrist (CCP)"
            ]
        ]
    },
    {
        "id": "comp_intraoral_vs_extraoral_malodor",
        "title": "Intraoral vs Extraoral Malodor",
        "table": [
            [
                "**Feature**",
                "**Intraoral**",
                "**Extraoral**"
            ],
            [
                "**Share**",
                "85% (CCP); at least 90% (ECP)",
                "The minority; 10% (ECP)"
            ],
            [
                "**Main sources**",
                "Tongue coating, pockets",
                "Sinus, tonsils, lungs, metabolism"
            ],
            [
                "**Main gases**",
                "Volatile sulfur compounds",
                "Ketones, ammonium, trimethylamine"
            ],
            [
                "**Who treats**",
                "Dentist or periodontist",
                "Concerned specialist"
            ]
        ]
    },
    {
        "id": "comp_organoleptic_rating_vs_halimeter_vs_gas_chromatography",
        "title": "Organoleptic Rating vs Halimeter vs Gas Chromatography",
        "table": [
            [
                "**Feature**",
                "**Organoleptic**",
                "**Halimeter**",
                "**Gas chromatography**"
            ],
            [
                "**Detects**",
                "All odors",
                "Sulfides, not separated",
                "Each volatile compound"
            ],
            [
                "**Objective**",
                "No, judge dependent",
                "Yes, in ppb",
                "Yes, most detailed"
            ],
            [
                "**Availability**",
                "Any clinic",
                "Portable",
                "Centers; OralChroma is portable"
            ],
            [
                "**Main weakness**",
                "Needs a tested judge, repeated visits",
                "Misses diamines; alcohol interferes",
                "Elaborate"
            ]
        ]
    },
    {
        "id": "comp_chlorhexidine_vs_zinc_rinses_for_malodor",
        "title": "Chlorhexidine vs Zinc Rinses for Malodor",
        "table": [
            [
                "**Feature**",
                "**Chlorhexidine**",
                "**Zinc salts**"
            ],
            [
                "**Action**",
                "Kills bacteria by membrane disruption",
                "Binds sulfur, gas becomes nonvolatile"
            ],
            [
                "**Effect on sulfur gas**",
                "43% lower (0.2%)",
                "About 80% lower for 3 hours"
            ],
            [
                "**Special merit**",
                "High substantivity",
                "Nontoxic, noncumulative, no discoloration"
            ],
            [
                "**Together**",
                "Synergistic in Halita",
                "Synergistic in Halita"
            ]
        ]
    },
    {
        "id": "comp_provisional_vs_differential_vs_final_diagnosis",
        "title": "Provisional vs Differential vs Final Diagnosis",
        "table": [
            [
                "**Feature**",
                "**Provisional**",
                "**Differential**",
                "**Final**"
            ],
            [
                "**Based on**",
                "History and clinical examination",
                "Shared clinical findings",
                "History, examination, laboratory data"
            ],
            [
                "**Purpose**",
                "Working label",
                "Separate similar conditions",
                "Nature and cause of the disease"
            ]
        ]
    },
    {
        "id": "comp_sensitivity_vs_specificity_of_a_diagnostic_test",
        "title": "Sensitivity vs Specificity of a Diagnostic Test",
        "table": [
            [
                "**Feature**",
                "**Sensitivity**",
                "**Specificity**"
            ],
            [
                "**Ability**",
                "Detect the disease whenever present",
                "Clearly differentiate one disease from another"
            ]
        ]
    },
    {
        "id": "comp_intraoral_series_vs_panoramic_radiograph_in_periodontal_diagnosis",
        "title": "Intraoral Series vs Panoramic Radiograph in Periodontal Diagnosis",
        "table": [
            [
                "**Feature**",
                "**Intraoral series**",
                "**Panoramic**"
            ],
            [
                "**Films**",
                "At least 14 plus 4 bite-wings",
                "One survey view"
            ],
            [
                "**Best use**",
                "Periodontal diagnosis and treatment planning",
                "Anomalies, lesions, fractures, mass screening"
            ],
            [
                "**Bone loss**",
                "In detail",
                "Overall distribution and severity only"
            ]
        ]
    },
    {
        "id": "comp_erosion_vs_abrasion_vs_attrition_vs_abfraction",
        "title": "Erosion vs Abrasion vs Attrition vs Abfraction",
        "table": [
            [
                "**Feature**",
                "**Erosion**",
                "**Abrasion**",
                "**Attrition**",
                "**Abfraction**"
            ],
            [
                "**Cause**",
                "Unknown; acids, friction suggested",
                "Mechanical wear other than mastication",
                "Functional contact with opposing teeth",
                "Occlusal load, tooth flexure"
            ],
            [
                "**Site**",
                "Cervical, facial",
                "Exposed cementum near the cementoenamel junction",
                "Incisal, occlusal, approximal",
                "Cervical"
            ],
            [
                "**Shape**",
                "Sharply defined wedge",
                "Saucer or wedge, ditching",
                "Flat facets, cupped-out surface",
                "Microfractures and substance loss"
            ]
        ]
    },
    {
        "id": "comp_initial_vs_secondary_stage_of_tooth_mobility",
        "title": "Initial vs Secondary Stage of Tooth Mobility",
        "table": [
            [
                "**Feature**",
                "**Initial (intrasocket)**",
                "**Secondary**"
            ],
            [
                "**Force**",
                "About 100 g",
                "500 g"
            ],
            [
                "**Tissue**",
                "Periodontal ligament",
                "Alveolar bone, elastic deformation"
            ],
            [
                "**Movement**",
                "0.05 to 0.10 mm",
                "8 to 200 micrometers by tooth type"
            ]
        ]
    },
    {
        "id": "comp_pocket_depth_vs_level_of_attachment",
        "title": "Pocket Depth vs Level of Attachment",
        "table": [
            [
                "**Feature**",
                "**Pocket depth**",
                "**Level of attachment**"
            ],
            [
                "**From base of pocket to**",
                "Gingival margin",
                "Fixed point, cementoenamel junction"
            ],
            [
                "**Changes when**",
                "Margin moves, even without treatment",
                "Attachment is gained or lost"
            ],
            [
                "**Shows destruction**",
                "May be unrelated",
                "Better indication"
            ]
        ]
    },
    {
        "id": "comp_biologic_depth_vs_probing_depth",
        "title": "Biologic Depth vs Probing Depth",
        "table": [
            [
                "**Feature**",
                "**Biologic (histologic)**",
                "**Probing (clinical)**"
            ],
            [
                "**Meaning**",
                "Margin to coronal end of junctional epithelium",
                "Distance the probe penetrates"
            ],
            [
                "**Measured in**",
                "Histologic sections",
                "The patient"
            ],
            [
                "**Affected by force and inflammation**",
                "No",
                "Yes"
            ]
        ]
    },
    {
        "id": "comp_active_vs_inactive_periodontal_lesion",
        "title": "Active vs Inactive Periodontal Lesion",
        "table": [
            [
                "**Feature**",
                "**Active**",
                "**Inactive**"
            ],
            [
                "**Bleeding on probing**",
                "Readily",
                "Little or none"
            ],
            [
                "**Gingival fluid**",
                "Large amounts, exudate",
                "Minimal"
            ],
            [
                "**Bacteria**",
                "Spirochetes, motile forms",
                "Coccoid cells"
            ]
        ]
    },
    {
        "id": "comp_periodontal_abscess_vs_gingival_abscess",
        "title": "Periodontal Abscess vs Gingival Abscess",
        "table": [
            [
                "**Feature**",
                "**Periodontal abscess**",
                "**Gingival abscess**"
            ],
            [
                "**Site**",
                "Supporting periodontal structures",
                "Marginal gingiva"
            ],
            [
                "**History**",
                "Chronic destructive periodontitis",
                "Previously disease-free area"
            ],
            [
                "**Cause**",
                "Pocket",
                "Foreign material forced into gingiva"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_chronic_periodontal_abscess",
        "title": "Acute vs Chronic Periodontal Abscess",
        "table": [
            [
                "**Feature**",
                "**Acute**",
                "**Chronic**"
            ],
            [
                "**Appearance**",
                "Ovoid, red, shiny swelling",
                "Sinus, beadlike granulation"
            ],
            [
                "**Symptoms**",
                "Throbbing pain, tenderness, mobility, lymphadenitis",
                "Usually none; dull pain, wish to grind"
            ],
            [
                "**Pus**",
                "Expressed from the margin",
                "Intermittent exudation"
            ]
        ]
    },
    {
        "id": "comp_long_cone_paralleling_vs_bisecting_angle_technique",
        "title": "Long-Cone Paralleling vs Bisecting-Angle Technique",
        "table": [
            [
                "**Feature**",
                "**Long-cone paralleling**",
                "**Bisecting angle**"
            ],
            [
                "**Bone level**",
                "Most realistic image",
                "Bone margin appears closer to the crown"
            ],
            [
                "**Facial against lingual margin**",
                "True relation",
                "Facial margin distorted more"
            ]
        ]
    },
    {
        "id": "comp_periapical_vs_bite_wing_film_for_bone_level",
        "title": "Periapical vs Bite-Wing Film for Bone Level",
        "table": [
            [
                "**Feature**",
                "**Periapical**",
                "**Bite-wing**"
            ],
            [
                "**Crest to junction distance**",
                "Often distorted",
                "Shown without distortion"
            ],
            [
                "**Difficulty**",
                "Shallow palate or floor of mouth",
                "Severe loss needs vertical films"
            ],
            [
                "**Shows**",
                "Whole root and apex",
                "Both arches, crest and calculus"
            ]
        ]
    },
    {
        "id": "comp_horizontal_vs_angular_bone_loss_on_radiographs",
        "title": "Horizontal vs Angular Bone Loss on Radiographs",
        "table": [
            [
                "**Feature**",
                "**Horizontal**",
                "**Angular (vertical)**"
            ],
            [
                "**Crest**",
                "Perpendicular to the long axis of teeth",
                "Angular or arcuate defect beside the root"
            ],
            [
                "**Hidden detail**",
                "Facial and lingual levels",
                "Depth and walls of the defect"
            ]
        ]
    },
    {
        "id": "comp_what_a_periapical_film_shows_vs_what_needs_probing_or_surgery",
        "title": "What a Periapical Film Shows vs What Needs Probing or Surgery",
        "table": [
            [
                "**Feature**",
                "**Seen on film**",
                "**Needs probing or surgery**"
            ],
            [
                "**Bone**",
                "Interdental height remaining",
                "Craters, facial and lingual loss, troughs"
            ],
            [
                "**Furcation**",
                "Large radiolucency",
                "Early or masked involvement"
            ],
            [
                "**Soft tissue**",
                "Nothing",
                "Pocket presence and depth"
            ]
        ]
    },
    {
        "id": "comp_injury_phase_vs_repair_phase_on_radiographs",
        "title": "Injury Phase vs Repair Phase on Radiographs",
        "table": [
            [
                "**Feature**",
                "**Injury**",
                "**Repair**"
            ],
            [
                "**Lamina dura**",
                "Lost at apex, furcation, margin",
                "Increased width"
            ],
            [
                "**Ligament space**",
                "Widened",
                "Widened"
            ],
            [
                "**Cancellous bone**",
                "Not described",
                "Sometimes condensed"
            ]
        ]
    },
    {
        "id": "comp_bone_loss_from_periodontitis_vs_from_traumatic_occlusion_alone",
        "title": "Bone Loss from Periodontitis vs from Traumatic Occlusion Alone",
        "table": [
            [
                "**Feature**",
                "**Periodontitis**",
                "**Traumatic occlusion alone**"
            ],
            [
                "**Bone loss**",
                "Yes",
                "Yes"
            ],
            [
                "**Attachment loss and pocket**",
                "Yes",
                "No"
            ],
            [
                "**How to separate**",
                "Measure attachment clinically",
                "Measure attachment clinically"
            ]
        ]
    },
    {
        "id": "comp_ccd_or_cmos_sensor_vs_phosphor_plate",
        "title": "CCD or CMOS Sensor vs Phosphor Plate",
        "table": [
            [
                "**Feature**",
                "**CCD or CMOS**",
                "**PSP plate**"
            ],
            [
                "**Connection**",
                "Wired",
                "Wireless plate, like film"
            ],
            [
                "**Speed**",
                "Virtually real time",
                "After laser scanning"
            ],
            [
                "**Principle**",
                "Detector sends image to the computer",
                "Stored energy released by light"
            ]
        ]
    },
    {
        "id": "comp_conventional_vs_pressure_sensitive_vs_computerized_probes",
        "title": "Conventional vs Pressure-Sensitive vs Computerized Probes",
        "table": [
            [
                "**Feature**",
                "**First generation**",
                "**Second generation**",
                "**Third generation**"
            ],
            [
                "**Force**",
                "Not standardized",
                "Controlled",
                "Constant"
            ],
            [
                "**Reading**",
                "By eye",
                "By eye",
                "Electronic, stored in computer"
            ],
            [
                "**Tactile sense**",
                "Good",
                "Reduced",
                "Reduced"
            ],
            [
                "**Example**",
                "UNC-15, WHO",
                "Yeaple, Hunton",
                "Florida, Foster-Miller"
            ]
        ]
    },
    {
        "id": "comp_bleeding_on_probing_vs_subgingival_temperature_as_signs",
        "title": "Bleeding on Probing vs Subgingival Temperature as Signs",
        "table": [
            [
                "**Feature**",
                "**Bleeding**",
                "**Temperature**"
            ],
            [
                "**Tool**",
                "Probe or wooden cleaner",
                "PerioTemp"
            ],
            [
                "**Main value**",
                "Absence means stability",
                "Early inflammatory change"
            ],
            [
                "**Confounder**",
                "Smoking, force over 0.25 N",
                "Smoking, depth, arch position"
            ]
        ]
    },
    {
        "id": "comp_digital_subtraction_vs_cadia",
        "title": "Digital Subtraction vs CADIA",
        "table": [
            [
                "**Feature**",
                "**Digital subtraction**",
                "**CADIA**"
            ],
            [
                "**Input**",
                "Two superimposed digital images",
                "Video camera reading of transmitted light"
            ],
            [
                "**Output**",
                "Light for gain, dark for loss",
                "Numerical density change"
            ],
            [
                "**Sensitivity**",
                "High",
                "Higher than digital subtraction"
            ],
            [
                "**Alignment**",
                "Must be almost identical",
                "Parallelization errors can be corrected"
            ]
        ]
    },
    {
        "id": "comp_conventional_film_vs_bone_scan",
        "title": "Conventional Film vs Bone Scan",
        "table": [
            [
                "**Feature**",
                "**Conventional film**",
                "**Nuclear medicine bone scan**"
            ],
            [
                "**Shows**",
                "Structure",
                "Metabolism"
            ],
            [
                "**Earliest detection**",
                "After over 30% bone mass loss",
                "Before structural change"
            ]
        ]
    },
    {
        "id": "comp_culture_vs_immunoassay_vs_bana",
        "title": "Culture vs Immunoassay vs BANA",
        "table": [
            [
                "**Feature**",
                "**Culture**",
                "**Immunoassay**",
                "**BANA**"
            ],
            [
                "**Needs live bacteria**",
                "Yes",
                "No",
                "Not stated"
            ],
            [
                "**Antibiotic sensitivity**",
                "Yes, only method",
                "No",
                "No"
            ],
            [
                "**Speed**",
                "Slow",
                "Minutes for latex",
                "Chairside kit"
            ],
            [
                "**Detects**",
                "Any cultivable species",
                "Species with an available antibody",
                "Trypsinlike enzyme group"
            ]
        ]
    },
    {
        "id": "comp_direct_vs_indirect_immunofluorescence",
        "title": "Direct vs Indirect Immunofluorescence",
        "table": [
            [
                "**Feature**",
                "**Direct**",
                "**Indirect**"
            ],
            [
                "**Steps**",
                "One",
                "Two"
            ],
            [
                "**Label on**",
                "Antibody to the bacterium",
                "Second antibody against the first"
            ]
        ]
    },
    {
        "id": "comp_phase_contrast_vs_dark_field_microscopy",
        "title": "Phase-Contrast vs Dark-Field Microscopy",
        "table": [
            [
                "**Feature**",
                "**Phase contrast**",
                "**Dark field**"
            ],
            [
                "**Bacterium**",
                "Dark",
                "Light"
            ],
            [
                "**Background**",
                "Light",
                "Dark"
            ]
        ]
    },
    {
        "id": "comp_dna_probe_vs_pcr",
        "title": "DNA Probe vs PCR",
        "table": [
            [
                "**Feature**",
                "**DNA probe**",
                "**PCR**"
            ],
            [
                "**Action**",
                "Binds the target sequence",
                "Copies the target sequence"
            ],
            [
                "**Detection limit**",
                "1,000 to 10,000 cells in the studies quoted",
                "25 to 100 cells"
            ],
            [
                "**Quantity**",
                "Counts in checkerboard",
                "Only with real-time PCR"
            ]
        ]
    },
    {
        "id": "comp_standard_vs_real_time_pcr",
        "title": "Standard vs Real-Time PCR",
        "table": [
            [
                "**Feature**",
                "**Standard**",
                "**Real-time**"
            ],
            [
                "**Result**",
                "Qualitative",
                "Quantitative"
            ],
            [
                "**Reading**",
                "Gel electrophoresis",
                "Fluorescent signal"
            ],
            [
                "**Cost**",
                "Lower",
                "Very expensive equipment"
            ]
        ]
    },
    {
        "id": "comp_periogard_vs_periocheck_vs_pst",
        "title": "Periogard vs Periocheck vs PST",
        "table": [
            [
                "**Feature**",
                "**Periogard**",
                "**Periocheck**",
                "**PST**"
            ],
            [
                "**Sample**",
                "GCF",
                "GCF",
                "Cheek cells"
            ],
            [
                "**Detects**",
                "AST",
                "Neutral proteases",
                "IL-1 gene polymorphism"
            ],
            [
                "**Tells about**",
                "Cell death",
                "Matrix breakdown",
                "Susceptibility"
            ]
        ]
    },
    {
        "id": "comp_intracellular_vs_extracellular_collagen_breakdown",
        "title": "Intracellular vs Extracellular Collagen Breakdown",
        "table": [
            [
                "**Feature**",
                "**Intracellular**",
                "**Extracellular**"
            ],
            [
                "**Occurs in**",
                "Normal turnover, high in gingiva and ligament",
                "Associated with metalloproteinase activity"
            ],
            [
                "**Enzymes**",
                "Lysosomal: elastase, cathepsins, beta-glucuronidase",
                "Matrix metalloproteinases"
            ]
        ]
    },
    {
        "id": "comp_risk_factor_vs_risk_indicator",
        "title": "Risk Factor vs Risk Indicator",
        "table": [
            [
                "**Feature**",
                "**Risk factor**",
                "**Risk indicator**"
            ],
            [
                "**Studies**",
                "Longitudinal",
                "Cross-sectional only"
            ],
            [
                "**Status**",
                "Established",
                "Probable or putative"
            ],
            [
                "**Examples**",
                "Smoking, diabetes",
                "HIV/AIDS, osteoporosis"
            ]
        ]
    },
    {
        "id": "comp_risk_determinant_vs_risk_marker",
        "title": "Risk Determinant vs Risk Marker",
        "table": [
            [
                "**Feature**",
                "**Risk determinant**",
                "**Risk marker**"
            ],
            [
                "**Meaning**",
                "Cannot be modified",
                "Predicts, does not cause"
            ],
            [
                "**Examples**",
                "Age, gender, genetics",
                "Previous disease, bleeding on probing"
            ]
        ]
    },
    {
        "id": "comp_hiv_vs_osteoporosis_as_risk_indicators",
        "title": "HIV vs Osteoporosis as Risk Indicators",
        "table": [
            [
                "**Feature**",
                "**HIV/AIDS**",
                "**Osteoporosis**"
            ],
            [
                "**Proposed mechanism**",
                "Immune dysfunction",
                "Reduced bone mass"
            ],
            [
                "**Human evidence**",
                "Conflicting",
                "Conflicting"
            ],
            [
                "**Role**",
                "Not conclusive",
                "Aggravates, does not initiate"
            ]
        ]
    },
    {
        "id": "comp_bleeding_alone_vs_bleeding_with_deepening_pocket",
        "title": "Bleeding Alone vs Bleeding with Deepening Pocket",
        "table": [
            [
                "**Feature**",
                "**Bleeding alone**",
                "**Bleeding with increasing depth**"
            ],
            [
                "**Tells**",
                "Inflammation",
                "Future attachment loss"
            ],
            [
                "**Predictor**",
                "No",
                "Excellent"
            ]
        ]
    },
    {
        "id": "comp_tangible_vs_intangible_benefit",
        "title": "Tangible vs Intangible Benefit",
        "table": [
            [
                "**Feature**",
                "**Tangible**",
                "**Intangible**"
            ],
            [
                "**Perceived by the patient**",
                "Yes",
                "No"
            ],
            [
                "**Measured by**",
                "How the patient feels, functions, survives",
                "Clinician or laboratory"
            ],
            [
                "**Periodontal example**",
                "Tooth retained, abscess pain gone",
                "Attachment gain, pocket reduction"
            ],
            [
                "**Levels**",
                "1 and 2",
                "3 and 4"
            ]
        ]
    },
    {
        "id": "comp_level_1_vs_level_4",
        "title": "Level 1 vs Level 4",
        "table": [
            [
                "**Feature**",
                "**Level 1**",
                "**Level 4**"
            ],
            [
                "**Benefit**",
                "Tangible, large",
                "Intangible, small"
            ],
            [
                "**Proof**",
                "Epidemiologic methods can be enough",
                "Large randomized trials"
            ],
            [
                "**Example**",
                "Vitamin C for scurvy",
                "Small pocket depth reduction"
            ]
        ]
    },
    {
        "id": "comp_overall_vs_individual_tooth_prognosis",
        "title": "Overall vs Individual Tooth Prognosis",
        "table": [
            [
                "**Feature**",
                "**Overall**",
                "**Individual tooth**"
            ],
            [
                "**Concerns**",
                "Whole dentition",
                "One tooth"
            ],
            [
                "**Order**",
                "First",
                "After the overall"
            ],
            [
                "**Patient age**",
                "Counts",
                "Does not (ECP key)"
            ],
            [
                "**Main question**",
                "Should treatment be undertaken?",
                "Should this tooth be kept?"
            ]
        ]
    },
    {
        "id": "comp_questionable_vs_hopeless_prognosis",
        "title": "Questionable vs Hopeless Prognosis",
        "table": [
            [
                "**Feature**",
                "**Questionable**",
                "**Hopeless**"
            ],
            [
                "**Bone loss**",
                "Advanced",
                "Advanced"
            ],
            [
                "**Areas**",
                "Inaccessible",
                "Nonmaintainable"
            ],
            [
                "**Systemic factors**",
                "Present",
                "Uncontrolled"
            ],
            [
                "**Extraction**",
                "May be delayed by a provisional prognosis",
                "Indicated"
            ]
        ]
    },
    {
        "id": "comp_cervical_enamel_projection_vs_enamel_pearl",
        "title": "Cervical Enamel Projection vs Enamel Pearl",
        "table": [
            [
                "**Feature**",
                "**Cervical enamel projection**",
                "**Enamel pearl**"
            ],
            [
                "**Shape**",
                "Flat extension",
                "Larger, round"
            ],
            [
                "**Frequency**",
                "28.6% mandibular, 17% maxillary molars",
                "1.1% to 5.7% of molars"
            ],
            [
                "**Favorite site**",
                "Buccal, maxillary second molar",
                "Maxillary third molar"
            ]
        ]
    },
    {
        "id": "comp_mobility_from_inflammation_or_trauma_vs_from_bone_loss",
        "title": "Mobility from Inflammation or Trauma vs from Bone Loss",
        "table": [
            [
                "**Feature**",
                "**Inflammation or trauma**",
                "**Bone loss**"
            ],
            [
                "**Correctable**",
                "May be",
                "Not likely"
            ],
            [
                "**Prognosis**",
                "Better",
                "Worse"
            ]
        ]
    },
    {
        "id": "comp_deep_pocket_little_loss_vs_shallow_pocket_severe_loss",
        "title": "Deep Pocket, Little Loss vs Shallow Pocket, Severe Loss",
        "table": [
            [
                "**Feature**",
                "**Deep pocket, little attachment loss**",
                "**Shallow pocket, severe attachment loss**"
            ],
            [
                "**Support left**",
                "More",
                "Less"
            ],
            [
                "**Prognosis**",
                "Better",
                "Worse"
            ]
        ]
    },
    {
        "id": "comp_localized_vs_generalized_aggressive_periodontitis_prognosis",
        "title": "Localized vs Generalized Aggressive Periodontitis: Prognosis",
        "table": [
            [
                "**Feature**",
                "**Localized**",
                "**Generalized**"
            ],
            [
                "**Age**",
                "Around puberty",
                "Usually under 30"
            ],
            [
                "**Antibody response**",
                "Strong",
                "Poor"
            ],
            [
                "**Prognosis**",
                "Excellent if early, good if advanced and treated",
                "Fair, poor or questionable"
            ]
        ]
    },
    {
        "id": "comp_nug_vs_nup_prognosis",
        "title": "NUG vs NUP: Prognosis",
        "table": [
            [
                "**Feature**",
                "**NUG**",
                "**NUP**"
            ],
            [
                "**Tissues**",
                "Gingiva",
                "Ligament and bone also"
            ],
            [
                "**Prognosis**",
                "Good; fair if repeated",
                "Depends on local, secondary and systemic control"
            ]
        ]
    },
    {
        "id": "comp_extract_vs_retain_temporarily",
        "title": "Extract vs Retain Temporarily",
        "table": [
            [
                "**Feature**",
                "**Extract**",
                "**Retain temporarily**"
            ],
            [
                "**Reasons**",
                "Painful mobility, acute abscesses, no use",
                "Posterior stops, anterior esthetics"
            ],
            [
                "**When removed**",
                "Early, or during nearby surgery",
                "After treatment or implant exposure"
            ],
            [
                "**Condition**",
                "Harms the plan",
                "Must not jeopardize adjacent teeth"
            ]
        ]
    },
    {
        "id": "comp_good_vs_poor_way_to_tell_the_patient",
        "title": "Good vs Poor Way to Tell the Patient",
        "table": [
            [
                "**Feature**",
                "**Say**",
                "**Avoid**"
            ],
            [
                "**Diagnosis**",
                "You have periodontitis",
                "You have trouble with your gums"
            ],
            [
                "**Opening**",
                "Teeth that can be kept",
                "Teeth to be extracted"
            ],
            [
                "**Plan**",
                "One unit",
                "Gums now, restorations later"
            ]
        ]
    },
    {
        "id": "comp_phase_i_vs_phase_ii_therapy",
        "title": "Phase I vs Phase II Therapy",
        "table": [
            [
                "**Feature**",
                "**Phase I**",
                "**Phase II**"
            ],
            [
                "**Other name**",
                "Nonsurgical, etiotropic",
                "Surgical"
            ],
            [
                "**Aim**",
                "Remove causes",
                "Repair and improve tissues, rebuild lost structures"
            ],
            [
                "**Includes**",
                "Scaling, root planing, plaque control",
                "Flaps, grafts, implants"
            ]
        ]
    },
    {
        "id": "comp_phase_iii_vs_phase_iv_therapy",
        "title": "Phase III vs Phase IV Therapy",
        "table": [
            [
                "**Feature**",
                "**Phase III**",
                "**Phase IV**"
            ],
            [
                "**Name**",
                "Restorative",
                "Maintenance"
            ],
            [
                "**Work**",
                "Final restorations, prostheses",
                "Periodic rechecking"
            ],
            [
                "**Starts**",
                "After surgery, during maintenance",
                "Immediately after Phase I"
            ]
        ]
    },
    {
        "id": "comp_local_vs_systemic_therapy",
        "title": "Local vs Systemic Therapy",
        "table": [
            [
                "**Feature**",
                "**Local**",
                "**Systemic**"
            ],
            [
                "**Role**",
                "Primary",
                "Adjunct"
            ],
            [
                "**Target**",
                "Plaque and what favors it",
                "Invading bacteria, complications, systemic disease"
            ],
            [
                "**Main indication**",
                "All cases",
                "Aggressive periodontitis"
            ]
        ]
    },
    {
        "id": "comp_nsaids_vs_alendronate_in_host_modulation",
        "title": "NSAIDs vs Alendronate in Host Modulation",
        "table": [
            [
                "**Feature**",
                "**NSAIDs**",
                "**Alendronate**"
            ],
            [
                "**Class**",
                "Propionic acid derivatives",
                "Bisphosphonate"
            ],
            [
                "**Action**",
                "Less prostaglandin",
                "Less bone resorption"
            ]
        ]
    },
    {
        "id": "comp_new_attachment_vs_reattachment",
        "title": "New Attachment vs Reattachment",
        "table": [
            [
                "**Feature**",
                "**New attachment**",
                "**Reattachment**"
            ],
            [
                "**Root surface**",
                "Denuded by disease",
                "Not exposed to the pocket"
            ],
            [
                "**Cause of separation**",
                "Periodontitis",
                "Surgery, trauma, fracture, periapical lesion"
            ],
            [
                "**Gain of lost support**",
                "Yes",
                "No"
            ]
        ]
    },
    {
        "id": "comp_regeneration_vs_repair",
        "title": "Regeneration vs Repair",
        "table": [
            [
                "**Feature**",
                "**Regeneration**",
                "**Repair**"
            ],
            [
                "**Result**",
                "Lost tissues restored",
                "Continuity restored without the lost tissue"
            ],
            [
                "**Attachment and bone gain**",
                "Yes, in the ECP sense",
                "No"
            ],
            [
                "**Also called**",
                "Reconstruction, for the therapeutic result in CCP",
                "Healing by scar"
            ]
        ]
    },
    {
        "id": "comp_epithelial_adaptation_vs_new_attachment",
        "title": "Epithelial Adaptation vs New Attachment",
        "table": [
            [
                "**Feature**",
                "**Epithelial adaptation**",
                "**New attachment**"
            ],
            [
                "**Contact**",
                "Close apposition only",
                "Fibers embedded in new cementum"
            ],
            [
                "**Gain of attachment**",
                "None",
                "Yes"
            ],
            [
                "**Depth accepted**",
                "4 or even 5 mm if inactive",
                "Shallow sulcus expected (Extra)"
            ]
        ]
    },
    {
        "id": "comp_estrogen_vs_progesterone_in_the_menstrual_cycle",
        "title": "Estrogen vs Progesterone in the Menstrual Cycle",
        "table": [
            [
                "**Feature**",
                "**Estrogen (estradiol)**",
                "**Progesterone**"
            ],
            [
                "**Source in the cycle**",
                "Follicle, then corpus luteum",
                "Corpus luteum"
            ],
            [
                "**Peak level**",
                "0.2 ng/ml",
                "10.0 ng/ml"
            ],
            [
                "**PMN chemotaxis**",
                "Reduced",
                "Enhanced"
            ],
            [
                "**Main tissue effect**",
                "Proliferation of stroma, vessels, glands",
                "Vascular permeability, altered collagen, folate breakdown"
            ]
        ]
    },
    {
        "id": "comp_follicular_vs_luteal_phase",
        "title": "Follicular vs Luteal Phase",
        "table": [
            [
                "**Feature**",
                "**Follicular**",
                "**Luteal**"
            ],
            [
                "**Order**",
                "First",
                "Second"
            ],
            [
                "**Dominant hormone**",
                "Estradiol, FSH elevated",
                "Progesterone with estradiol"
            ],
            [
                "**Oral effect**",
                "Indices rise at ovulation",
                "Aphthae, herpes labialis, candida, reflux"
            ]
        ]
    },
    {
        "id": "comp_pregnancy_gingivitis_vs_pregnancy_tumor",
        "title": "Pregnancy Gingivitis vs Pregnancy Tumor",
        "table": [
            [
                "**Feature**",
                "**Pregnancy gingivitis**",
                "**Pregnancy tumor**"
            ],
            [
                "**Frequency**",
                "30% to 100%",
                "0.2% to 9.6%"
            ],
            [
                "**Form**",
                "Diffuse marginal and papillary",
                "Single nodular mass, sessile or pedunculated"
            ],
            [
                "**Histology**",
                "As ordinary gingivitis",
                "As pyogenic granuloma"
            ],
            [
                "**Usual treatment**",
                "Plaque control, scaling",
                "Debride; excise if painful, bleeding or interfering"
            ]
        ]
    },
    {
        "id": "comp_estrogen_vs_progesterone_in_pregnancy",
        "title": "Estrogen vs Progesterone in Pregnancy",
        "table": [
            [
                "**Feature**",
                "**Estrogen**",
                "**Progesterone**"
            ],
            [
                "**Rise**",
                "Up to 30 times",
                "100 ng/ml, 10 times the luteal peak"
            ],
            [
                "**Epithelium**",
                "Less keratin, more glycogen",
                "Not listed"
            ],
            [
                "**Vessels**",
                "Proliferation",
                "Dilation, permeability, new capillaries"
            ],
            [
                "**Other**",
                "Gingival receptors",
                "Collagen altered, folate broken down, PAI-2 lowered"
            ]
        ]
    },
    {
        "id": "comp_second_trimester_vs_first_and_third_trimesters",
        "title": "Second Trimester vs First and Third Trimesters",
        "table": [
            [
                "**Feature**",
                "**Second trimester**",
                "**First and late third trimesters**"
            ],
            [
                "**Routine care**",
                "Safest period",
                "Avoid elective care"
            ],
            [
                "**Reason**",
                "Control active disease before late pregnancy",
                "Organogenesis; premature delivery hazard"
            ],
            [
                "**Position problem**",
                "Vena cava obstruction possible",
                "Vena cava obstruction possible (third)"
            ]
        ]
    },
    {
        "id": "comp_drugs_in_pregnancy_safer_vs_avoid",
        "title": "Drugs in Pregnancy: Safer vs Avoid",
        "table": [
            [
                "**Group**",
                "**Safer**",
                "**Avoid**"
            ],
            [
                "**Local anesthetic**",
                "Lidocaine, prilocaine, etidocaine",
                "Articaine blocks"
            ],
            [
                "**Analgesic**",
                "Acetaminophen",
                "Aspirin and ibuprofen in third trimester"
            ],
            [
                "**Antibiotic**",
                "Penicillins, cephalosporins, erythromycin (not estolate)",
                "Tetracycline, ciprofloxacin, metronidazole"
            ],
            [
                "**Sedative**",
                "None freely safe",
                "Benzodiazepines, barbiturates"
            ]
        ]
    },
    {
        "id": "comp_pregnancy_vs_oral_contraceptive_gingivitis",
        "title": "Pregnancy vs Oral Contraceptive Gingivitis",
        "table": [
            [
                "**Feature**",
                "**Pregnancy**",
                "**Oral contraceptive**"
            ],
            [
                "**Course**",
                "Acute",
                "May become chronic"
            ],
            [
                "**Exudate**",
                "Less",
                "More"
            ],
            [
                "**Flora**",
                "P. intermedia rises",
                "Bacteroides 16-fold"
            ],
            [
                "**Main step**",
                "Plaque control, wait for delivery to operate",
                "Hygiene, then surgery if initial therapy fails"
            ]
        ]
    },
    {
        "id": "comp_osteopenia_vs_osteoporosis",
        "title": "Osteopenia vs Osteoporosis",
        "table": [
            [
                "**Feature**",
                "**Osteopenia**",
                "**Osteoporosis**"
            ],
            [
                "**Meaning**",
                "Reduced bone mass from excess resorption",
                "Low bone mass and fragility"
            ],
            [
                "**Fracture risk**",
                "Not in the definition",
                "Increased"
            ],
            [
                "**Relation**",
                "Leads to osteoporosis",
                "The disease"
            ]
        ]
    },
    {
        "id": "comp_stable_vs_unstable_angina",
        "title": "Stable vs Unstable Angina",
        "table": [
            [
                "**Feature**",
                "**Stable**",
                "**Unstable**"
            ],
            [
                "**Pattern**",
                "Infrequent, with exertion or stress",
                "Irregular, no predisposing factor"
            ],
            [
                "**Control**",
                "Medication and rest",
                "Unreliable"
            ],
            [
                "**Periodontal care**",
                "Elective care with stress reduction",
                "Emergencies only"
            ]
        ]
    },
    {
        "id": "comp_selective_vs_nonselective_beta_blockers",
        "title": "Selective vs Nonselective Beta-Blockers",
        "table": [
            [
                "**Feature**",
                "**Selective**",
                "**Nonselective**"
            ],
            [
                "**Receptors**",
                "Beta-1",
                "Beta-1 and beta-2"
            ],
            [
                "**Examples**",
                "Atenolol, metoprolol",
                "Propranolol, nadolol"
            ],
            [
                "**Epinephrine risk**",
                "Not described as a hazard in the chapter",
                "Hypertension with reflex bradycardia"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_subacute_endocarditis",
        "title": "Acute vs Subacute Endocarditis",
        "table": [
            [
                "**Feature**",
                "**Acute**",
                "**Subacute**"
            ],
            [
                "**Organism**",
                "Virulent staphylococci, nonhemolytic streptococci",
                "Low-grade pathogens"
            ],
            [
                "**Heart tissue**",
                "Normal",
                "Already damaged"
            ],
            [
                "**Course**",
                "Rapid, generally fatal",
                "Slower; rheumatic carditis is the classic example"
            ]
        ]
    },
    {
        "id": "comp_endocarditis_vs_joint_prophylaxis",
        "title": "Endocarditis vs Joint Prophylaxis",
        "table": [
            [
                "**Feature**",
                "**Endocarditis**",
                "**Prosthetic joint**"
            ],
            [
                "**Routine**",
                "Yes, high and moderate risk",
                "No, only first 2 years or high risk"
            ],
            [
                "**Standard drug**",
                "Amoxicillin 2.0 g",
                "Cephalexin, cephradine or amoxicillin 2 g"
            ],
            [
                "**Injection time**",
                "Within 30 minutes before",
                "1 hour before"
            ],
            [
                "**Adviser**",
                "Physician, cardiologist",
                "Orthopedic surgeon"
            ]
        ]
    },
    {
        "id": "comp_fasting_glucose_vs_hba1c",
        "title": "Fasting Glucose vs HbA1c",
        "table": [
            [
                "**Feature**",
                "**Fasting glucose**",
                "**HbA1c**"
            ],
            [
                "**Shows**",
                "One moment",
                "Preceding 6 to 8 weeks"
            ],
            [
                "**Used for**",
                "Diagnosis",
                "Assessing control in a known diabetic"
            ],
            [
                "**Key value**",
                "126 mg/dl",
                "Under 7% good, over 10% poor"
            ]
        ]
    },
    {
        "id": "comp_hypoglycemia_vs_hyperglycemia_in_the_office",
        "title": "Hypoglycemia vs Hyperglycemia in the Office",
        "table": [
            [
                "**Feature**",
                "**Hypoglycemia**",
                "**Hyperglycemia**"
            ],
            [
                "**Frequency**",
                "Most common complication",
                "Rare emergency"
            ],
            [
                "**Onset**",
                "Rapid",
                "Days to weeks"
            ],
            [
                "**Treatment**",
                "Sugar, dextrose, glucagon",
                "Rule out ketoacidosis; medical care"
            ]
        ]
    },
    {
        "id": "comp_hemodialysis_vs_peritoneal_dialysis",
        "title": "Hemodialysis vs Peritoneal Dialysis",
        "table": [
            [
                "**Feature**",
                "**Hemodialysis**",
                "**Peritoneal (IPD, CAPD)**"
            ],
            [
                "**Heparin**",
                "Given systemically",
                "Not given"
            ],
            [
                "**Antibiotic prophylaxis**",
                "Yes, for fistula or shunt",
                "Generally not needed"
            ],
            [
                "**Timing**",
                "Day after dialysis",
                "No special precaution"
            ]
        ]
    },
    {
        "id": "comp_hyperthyroid_vs_hypothyroid_patient",
        "title": "Hyperthyroid vs Hypothyroid Patient",
        "table": [
            [
                "**Feature**",
                "**Hyperthyroid**",
                "**Hypothyroid**"
            ],
            [
                "**Main danger**",
                "Arrhythmia, ischemia",
                "Excessive sedation"
            ],
            [
                "**Drug caution**",
                "Epinephrine, vasopressors",
                "Sedatives, narcotics"
            ],
            [
                "**Defer treatment**",
                "In thyrotoxicosis",
                "Not stated"
            ]
        ]
    },
    {
        "id": "comp_chemotherapy_vs_radiation_therapy",
        "title": "Chemotherapy vs Radiation Therapy",
        "table": [
            [
                "**Feature**",
                "**Chemotherapy**",
                "**Head and neck radiation**"
            ],
            [
                "**Main effect**",
                "Marrow suppression",
                "Local vessels and salivary glands"
            ],
            [
                "**Time limit**",
                "Risk in each cycle, then recovery",
                "ORN risk is lifelong"
            ],
            [
                "**Best time to treat**",
                "Before, or the day before a cycle",
                "Before; extract 2 weeks earlier"
            ],
            [
                "**Mouth problem**",
                "Mucositis, infection, bleeding",
                "Xerostomia, caries, trismus, ORN"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_chronic_leukemia_care",
        "title": "Acute vs Chronic Leukemia Care",
        "table": [
            [
                "**Feature**",
                "**Acute phase**",
                "**Chronic or remission**"
            ],
            [
                "**Scope**",
                "Emergency care only",
                "Scaling and root planing"
            ],
            [
                "**Surgery**",
                "Only as needed to remove infection",
                "Avoid if possible"
            ],
            [
                "**Check**",
                "Daily blood values",
                "Platelets and bleeding time that day"
            ]
        ]
    },
    {
        "id": "comp_hemophilia_a_vs_von_willebrand_s_disease",
        "title": "Hemophilia A vs Von Willebrand's Disease",
        "table": [
            [
                "**Feature**",
                "**Hemophilia A**",
                "**Von Willebrand's disease**"
            ],
            [
                "**Defect**",
                "Factor VIII",
                "Von Willebrand factor, variable factor VIII"
            ],
            [
                "**Bleeding time**",
                "Normal",
                "Prolonged"
            ],
            [
                "**PTT**",
                "Prolonged",
                "Prolonged"
            ],
            [
                "**Drug for mild forms**",
                "DDAVP",
                "DDAVP"
            ]
        ]
    },
    {
        "id": "comp_pt_vs_ptt",
        "title": "PT vs PTT",
        "table": [
            [
                "**Feature**",
                "**PT**",
                "**PTT**"
            ],
            [
                "**Pathway**",
                "Extrinsic and common",
                "Intrinsic and common"
            ],
            [
                "**Normal**",
                "11 to 14 seconds, INR 1.0",
                "25 to 40 seconds"
            ],
            [
                "**Prolonged alone in**",
                "Factor VII deficiency",
                "Hemophilia, renal dialysis"
            ]
        ]
    },
    {
        "id": "comp_aspirin_vs_warfarin",
        "title": "Aspirin vs Warfarin",
        "table": [
            [
                "**Feature**",
                "**Aspirin**",
                "**Warfarin**"
            ],
            [
                "**Action**",
                "Irreversible platelet binding",
                "Vitamin K antagonist"
            ],
            [
                "**Test**",
                "Bleeding time",
                "PT, INR"
            ],
            [
                "**Before surgery**",
                "Stop only above 325 mg, 7 to 10 days",
                "Physician may stop 2 to 3 days; often continued"
            ]
        ]
    },
    {
        "id": "comp_hepatitis_b_vs_hepatitis_c",
        "title": "Hepatitis B vs Hepatitis C",
        "table": [
            [
                "**Feature**",
                "**Hepatitis B**",
                "**Hepatitis C**"
            ],
            [
                "**Incubation**",
                "50 to 160 days",
                "15 to 150 days"
            ],
            [
                "**Chronic in adults**",
                "5% to 10%",
                "About 85%"
            ],
            [
                "**Vaccine**",
                "Yes",
                "No"
            ],
            [
                "**After needle injury**",
                "Immune globulin and vaccine",
                "Generally no effective prophylaxis"
            ]
        ]
    },
    {
        "id": "comp_hepatitis_a_vs_hepatitis_b",
        "title": "Hepatitis A vs Hepatitis B",
        "table": [
            [
                "**Feature**",
                "**Hepatitis A**",
                "**Hepatitis B**"
            ],
            [
                "**Route**",
                "Fecal-oral",
                "Blood, permucosal, sexual"
            ],
            [
                "**Carrier state**",
                "None",
                "Yes"
            ],
            [
                "**After recovery**",
                "Routine care",
                "Test HBsAg and anti-HBs"
            ]
        ]
    },
    {
        "id": "comp_young_vs_aged_periodontium",
        "title": "Young vs Aged Periodontium",
        "table": [
            [
                "**Structure**",
                "**Young**",
                "**Aged**"
            ],
            [
                "**Epithelium**",
                "Normal thickness and keratin",
                "Thin, less keratinized"
            ],
            [
                "**Ligament**",
                "Dense collagen, vascular",
                "Fewer fibers, less elastic, less vascular"
            ],
            [
                "**Alveolar bone**",
                "Normal density",
                "Less dense, more resorption"
            ],
            [
                "**Cementum**",
                "Thinner",
                "Thicker"
            ],
            [
                "**Healing**",
                "Normal rate",
                "Slower and reduced"
            ]
        ]
    },
    {
        "id": "comp_intrinsic_vs_stochastic_change",
        "title": "Intrinsic vs Stochastic Change",
        "table": [
            [
                "**Feature**",
                "**Intrinsic**",
                "**Stochastic**"
            ],
            [
                "**Site of the fault**",
                "Progenitor cell number and renewal",
                "Random damage within cells"
            ],
            [
                "**Mechanism**",
                "Gerontogenes, Hayflick's limit, telomeres",
                "Glycosylation, cross-links, mutations, free radicals"
            ],
            [
                "**Result**",
                "Thin tissue, slow renewal",
                "Stiff tissue, altered protein, waste"
            ]
        ]
    },
    {
        "id": "comp_classic_vs_current_model_of_periodontal_disease",
        "title": "Classic vs Current Model of Periodontal Disease",
        "table": [
            [
                "**Feature**",
                "**Classic**",
                "**Current**"
            ],
            [
                "**Who is affected**",
                "Virtually all older adults",
                "A small, high-risk group"
            ],
            [
                "**Course**",
                "Slow, continuous",
                "Episodic, infrequent"
            ],
            [
                "**Gingivitis**",
                "Slowly becomes periodontitis",
                "Few sites progress"
            ],
            [
                "**Effect of age**",
                "Susceptibility rises",
                "Disease accumulates over time"
            ]
        ]
    },
    {
        "id": "comp_frail_vs_functionally_dependent",
        "title": "Frail vs Functionally Dependent",
        "table": [
            [
                "**Feature**",
                "**Frail**",
                "**Functionally dependent**"
            ],
            [
                "**Residence**",
                "Community, with help",
                "Institution, or at highest risk of it"
            ],
            [
                "**Independence**",
                "Some",
                "None"
            ],
            [
                "**Basic activities**",
                "Help with some",
                "Help with most or all"
            ]
        ]
    },
    {
        "id": "comp_pseudomembranous_vs_chronic_atrophic_candidiasis",
        "title": "Pseudomembranous vs Chronic Atrophic Candidiasis",
        "table": [
            [
                "**Feature**",
                "**Pseudomembranous**",
                "**Chronic atrophic**"
            ],
            [
                "**Color**",
                "White",
                "Red"
            ],
            [
                "**Wiping**",
                "Comes off, leaving erythema",
                "Nothing to wipe (red area)"
            ],
            [
                "**Usual setting**",
                "Diabetes, radiation, HIV",
                "Under a maxillary denture, poor hygiene"
            ],
            [
                "**Other form**",
                "Not listed",
                "Angular cheilitis"
            ]
        ]
    },
    {
        "id": "comp_sialometry_vs_tongue_blade_test",
        "title": "Sialometry vs Tongue Blade Test",
        "table": [
            [
                "**Feature**",
                "**Sialometry**",
                "**Tongue blade**"
            ],
            [
                "**Nature**",
                "Quantitative",
                "Less quantitative"
            ],
            [
                "**Time**",
                "5 to 15 minutes",
                "About 5 seconds"
            ],
            [
                "**Abnormal**",
                "0.0-0.2 ml/min unstimulated",
                "Only the tip is wet"
            ]
        ]
    },
    {
        "id": "comp_chlorhexidine_vs_listerine",
        "title": "Chlorhexidine vs Listerine",
        "table": [
            [
                "**Feature**",
                "**Chlorhexidine**",
                "**Listerine**"
            ],
            [
                "**Nature**",
                "Cationic bisbiguanide",
                "Methyl salicylate and essential oils"
            ],
            [
                "**Access**",
                "Prescription",
                "Over the counter"
            ],
            [
                "**Main drawback**",
                "Stain, taste, calculus",
                "21.6% to 26.9% alcohol"
            ],
            [
                "**Avoid or caution**",
                "Use longer than 6 months not well studied",
                "Disulfiram, dry mouth"
            ]
        ]
    },
    {
        "id": "comp_cage_vs_mast",
        "title": "CAGE vs MAST",
        "table": [
            [
                "**Feature**",
                "**CAGE**",
                "**MAST**"
            ],
            [
                "**Items**",
                "Four questions",
                "Self-administered questionnaire"
            ],
            [
                "**Cutoff**",
                "2 in the elderly",
                "5"
            ],
            [
                "**Sensitivity**",
                "About 50%",
                "50% to 70%"
            ],
            [
                "**Specificity**",
                "Over 90%",
                "Above 90%"
            ]
        ]
    },
    {
        "id": "comp_localized_vs_generalized_aggressive_periodontitis_outlook",
        "title": "Localized vs Generalized Aggressive Periodontitis: Outlook",
        "table": [
            [
                "**Feature**",
                "**Localized**",
                "**Generalized**"
            ],
            [
                "**Spontaneous arrest**",
                "May occur (burnout)",
                "Rare"
            ],
            [
                "**Number of teeth**",
                "Fewer",
                "More"
            ],
            [
                "**Prognosis**",
                "Better",
                "Poorer"
            ],
            [
                "**Surgical problem**",
                "Height discrepancy with healthy neighbor",
                "More teeth with advanced loss"
            ]
        ]
    },
    {
        "id": "comp_resective_vs_regenerative_surgery",
        "title": "Resective vs Regenerative Surgery",
        "table": [
            [
                "**Feature**",
                "**Resective**",
                "**Regenerative**"
            ],
            [
                "**Aim**",
                "Reduce or eliminate the pocket",
                "Rebuild lost support"
            ],
            [
                "**Best defect**",
                "Little height discrepancy",
                "Vertical, multiple walls"
            ],
            [
                "**Weakness**",
                "Raises mobility, recession",
                "Little evidence in aggressive disease"
            ],
            [
                "**Avoid**",
                "Severe horizontal loss, mobile teeth",
                "Horizontal loss, furcations"
            ]
        ]
    },
    {
        "id": "comp_quadrant_scaling_vs_full_mouth_disinfection",
        "title": "Quadrant Scaling vs Full-Mouth Disinfection",
        "table": [
            [
                "**Feature**",
                "**Quadrant scaling**",
                "**Full-mouth disinfection**"
            ],
            [
                "**Timing**",
                "One quadrant every 2 weeks",
                "Whole mouth in 24 hours"
            ],
            [
                "**Chlorhexidine**",
                "Not part of the control",
                "Tongue, rinse, pocket irrigation"
            ],
            [
                "**Reinfection from untreated sites**",
                "Possible",
                "Reduced (rationale)"
            ],
            [
                "**Result in deep pockets**",
                "Smaller reduction",
                "Greater reduction"
            ]
        ]
    },
    {
        "id": "comp_empiric_antibiotic_vs_microbial_testing",
        "title": "Empiric Antibiotic vs Microbial Testing",
        "table": [
            [
                "**Feature**",
                "**Empiric**",
                "**Testing**"
            ],
            [
                "**Basis**",
                "Known effective combination",
                "Culture and sensitivity"
            ],
            [
                "**Cost**",
                "Lower",
                "Higher"
            ],
            [
                "**Weakness**",
                "May miss resistance",
                "Laboratories disagree"
            ],
            [
                "**Best use**",
                "Usual practice",
                "Nonresponding or progressing case"
            ]
        ]
    },
    {
        "id": "comp_fixed_vs_removable_prosthesis_in_aggressive_periodontitis",
        "title": "Fixed vs Removable Prosthesis in Aggressive Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Extensive fixed prosthesis**",
                "**Removable partial denture**"
            ],
            [
                "**Advice**",
                "Avoid as a rule",
                "Preferred design"
            ],
            [
                "**If a tooth is lost later**",
                "Whole prosthesis may fail",
                "A tooth can be added"
            ]
        ]
    },
    {
        "id": "comp_transplantation_vs_implant",
        "title": "Transplantation vs Implant",
        "table": [
            [
                "**Feature**",
                "**Third molar transplant**",
                "**Dental implant**"
            ],
            [
                "**Success**",
                "Limited",
                "Successful and predictable"
            ],
            [
                "**Current place**",
                "Not needed",
                "Part of the overall plan"
            ]
        ]
    },
    {
        "id": "comp_refractory_periodontitis_vs_nup",
        "title": "Refractory Periodontitis vs NUP",
        "table": [
            [
                "**Feature**",
                "**Refractory**",
                "**NUP**"
            ],
            [
                "**Appearance**",
                "Like ordinary periodontitis",
                "Painful necrotic ulcers"
            ],
            [
                "**Diagnosis**",
                "By exclusion after good therapy",
                "At presentation, with medical work-up"
            ],
            [
                "**Host**",
                "Unknown altered response",
                "Usually compromised"
            ],
            [
                "**Key step**",
                "Retreat, then antibiotic by culture",
                "Debride, irrigate, treat systemic cause"
            ]
        ]
    },
    {
        "id": "comp_clindamycin_vs_amoxicillin_clavulanate",
        "title": "Clindamycin vs Amoxicillin-Clavulanate",
        "table": [
            [
                "**Feature**",
                "**Clindamycin**",
                "**Amoxicillin-clavulanate**"
            ],
            [
                "**Dose**",
                "150 mg four times daily, 7 days",
                "250/125 mg three times daily, 14 days"
            ],
            [
                "**Best flora**",
                "Susceptible gram-negative flora",
                "Gram-positive flora"
            ],
            [
                "**Weak against**",
                "A. actinomycetemcomitans, E. corrodens",
                "Not stated"
            ],
            [
                "**Warning**",
                "Pseudomembranous colitis",
                "Not stated here (extra: penicillin allergy)"
            ]
        ]
    },
    {
        "id": "comp_first_vs_third_visit_in_nug",
        "title": "First vs Third Visit in NUG",
        "table": [
            [
                "**Feature**",
                "**First visit**",
                "**Third visit**"
            ],
            [
                "**Aim**",
                "Reduce microbes, remove necrotic tissue",
                "Definitive plan and plaque control"
            ],
            [
                "**Instrumentation**",
                "Superficial calculus, ultrasonic",
                "Scaling and root planing"
            ],
            [
                "**Rinses**",
                "Peroxide every 2 hours, chlorhexidine",
                "Peroxide stopped, chlorhexidine 2 or 3 weeks"
            ],
            [
                "**Brushing**",
                "Surface debris only",
                "Full plaque control"
            ]
        ]
    },
    {
        "id": "comp_ambulatory_vs_nonambulatory_patient",
        "title": "Ambulatory vs Nonambulatory Patient",
        "table": [
            [
                "**Feature**",
                "**Ambulatory**",
                "**Nonambulatory**"
            ],
            [
                "**Systemic state**",
                "No serious complications",
                "Generalized complications"
            ],
            [
                "**Place**",
                "Clinic visits",
                "Bed rest, bedside visit if needed"
            ],
            [
                "**Antibiotic**",
                "Only if indicated",
                "Penicillin or metronidazole"
            ]
        ]
    },
    {
        "id": "comp_good_healing_vs_shelflike_margin",
        "title": "Good Healing vs Shelflike Margin",
        "table": [
            [
                "**Feature**",
                "**Good healing**",
                "**Shelflike margin**"
            ],
            [
                "**Interdental bone**",
                "Kept",
                "Lost"
            ],
            [
                "**Papilla**",
                "Refills",
                "Entirely lost"
            ],
            [
                "**Effect**",
                "Self-cleansing contour",
                "Plaque retention, poor esthetics"
            ],
            [
                "**Treatment**",
                "Plaque control",
                "Plastic procedure or reshaping"
            ]
        ]
    },
    {
        "id": "comp_local_therapy_vs_antibiotic_alone",
        "title": "Local Therapy vs Antibiotic Alone",
        "table": [
            [
                "**Feature**",
                "**Local therapy**",
                "**Antibiotic alone**"
            ],
            [
                "**Removes the cause**",
                "Yes",
                "No"
            ],
            [
                "**After stopping**",
                "Lasting if chronic disease is treated",
                "Pain may recur"
            ],
            [
                "**Role**",
                "Keystone",
                "Adjunct in systemic cases"
            ]
        ]
    },
    {
        "id": "comp_incorrect_vs_correct_flap_removal",
        "title": "Incorrect vs Correct Flap Removal",
        "table": [
            [
                "**Feature**",
                "**Incorrect**",
                "**Correct**"
            ],
            [
                "**Tissue removed**",
                "Occlusal tip only",
                "Occlusal flap and distal tissue"
            ],
            [
                "**Distal pocket**",
                "Remains deep",
                "Eliminated"
            ],
            [
                "**Outcome**",
                "Recurrence",
                "Cleansable site"
            ]
        ]
    },
    {
        "id": "comp_retain_vs_extract_the_third_molar",
        "title": "Retain vs Extract the Third Molar",
        "table": [
            [
                "**Feature**",
                "**Retain**",
                "**Extract**"
            ],
            [
                "**Eruption outlook**",
                "Good functional position likely",
                "Unlikely"
            ],
            [
                "**Procedure**",
                "Flap excision",
                "Early removal"
            ],
            [
                "**Main concern**",
                "Cleansable distal site",
                "Bone loss distal to second molar"
            ]
        ]
    },
    {
        "id": "comp_nug_vs_acute_herpetic_gingivostomatitis_treatment",
        "title": "NUG vs Acute Herpetic Gingivostomatitis: Treatment",
        "table": [
            [
                "**Feature**",
                "**NUG**",
                "**Herpetic gingivostomatitis**"
            ],
            [
                "**Cause**",
                "Bacterial, impaired host",
                "Herpes simplex virus"
            ],
            [
                "**Main treatment**",
                "Local debridement",
                "Acyclovir within 3 days, palliative care"
            ],
            [
                "**Antibiotic**",
                "If lymphadenopathy or systemic signs",
                "Only against opportunistic infection"
            ],
            [
                "**Periodontal therapy**",
                "Superficial cleaning at once",
                "Postponed until symptoms subside"
            ],
            [
                "**Contagious**",
                "Not in this chapter",
                "Yes, mainly with vesicles"
            ]
        ]
    },
    {
        "id": "comp_diagnosis_before_vs_after_3_days",
        "title": "Diagnosis before vs after 3 Days",
        "table": [
            [
                "**Feature**",
                "**Within 3 days**",
                "**After 3 days**"
            ],
            [
                "**Acyclovir**",
                "Prescribe",
                "Limited value if immunocompetent"
            ],
            [
                "**Palliative care**",
                "Yes",
                "Yes"
            ]
        ]
    },
    {
        "id": "comp_acute_vs_chronic_periodontal_abscess",
        "title": "Acute vs Chronic Periodontal Abscess",
        "table": [
            [
                "**Feature**",
                "**Acute**",
                "**Chronic**"
            ],
            [
                "**Pain**",
                "Mild to severe",
                "None or dull"
            ],
            [
                "**Swelling**",
                "Red, ovoid",
                "Localized inflammation"
            ],
            [
                "**Drainage**",
                "Pus on gentle pressure",
                "Intermittent, through a fistula"
            ],
            [
                "**Tooth elevation**",
                "Present",
                "Slight"
            ],
            [
                "**Systemic signs**",
                "Occasional fever, nodes",
                "Usually none"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_periodontal_abscess",
        "title": "Gingival vs Periodontal Abscess",
        "table": [
            [
                "**Feature**",
                "**Gingival**",
                "**Periodontal**"
            ],
            [
                "**Site**",
                "Marginal and interdental gingiva",
                "Deeper tissue beside a pocket"
            ],
            [
                "**Previous tissue**",
                "Often healthy",
                "Periodontitis"
            ],
            [
                "**Usual cause**",
                "Foreign body, trauma, plaque",
                "Residual calculus, closed pocket"
            ],
            [
                "**Bone loss**",
                "Not evident",
                "Present"
            ]
        ]
    },
    {
        "id": "comp_periodontal_vs_pulpal_abscess",
        "title": "Periodontal vs Pulpal Abscess",
        "table": [
            [
                "**Feature**",
                "**Periodontal**",
                "**Pulpal**"
            ],
            [
                "**Pulp**",
                "Vital",
                "Nonvital"
            ],
            [
                "**Pocket**",
                "Pre-existing, wide",
                "None or narrow defect"
            ],
            [
                "**Pain**",
                "Dull, localized",
                "Severe, hard to localize"
            ],
            [
                "**Radiolucency**",
                "Lateral root, furcation",
                "Periapical"
            ],
            [
                "**First treatment**",
                "Drain through the pocket",
                "Endodontic (extra)"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_pericoronal_abscess",
        "title": "Gingival vs Pericoronal Abscess",
        "table": [
            [
                "**Feature**",
                "**Gingival**",
                "**Pericoronal**"
            ],
            [
                "**Site**",
                "Margin or papilla",
                "Flap over an erupting tooth"
            ],
            [
                "**Cause**",
                "Impacted object",
                "Pericoronitis"
            ],
            [
                "**Effect on bite**",
                "Not listed",
                "May interfere with occlusion"
            ],
            [
                "**Radiograph**",
                "No bone loss",
                "Impacted tooth"
            ]
        ]
    },
    {
        "id": "comp_pocket_drainage_vs_external_incision",
        "title": "Pocket Drainage vs External Incision",
        "table": [
            [
                "**Feature**",
                "**Through the pocket**",
                "**External incision**"
            ],
            [
                "**When**",
                "First attempt",
                "Fluctuant swelling that does not drain through the pocket"
            ],
            [
                "**Instrument**",
                "Probe or curette",
                "No. 15 blade"
            ],
            [
                "**Anesthesia**",
                "Topical and local, around the lesion",
                "Topical and local, peripheral"
            ],
            [
                "**Next step**",
                "Scale if small and accessible",
                "Approximate edges with moist gauze"
            ]
        ]
    },
    {
        "id": "comp_amoxicillin_vs_clindamycin",
        "title": "Amoxicillin vs Clindamycin",
        "table": [
            [
                "**Feature**",
                "**Amoxicillin**",
                "**Clindamycin**"
            ],
            [
                "**Place**",
                "Drug of choice",
                "Penicillin allergy"
            ],
            [
                "**Loading dose**",
                "1.0 g",
                "600 mg"
            ],
            [
                "**Continuing dose**",
                "500 mg three times a day",
                "300 mg four times a day"
            ],
            [
                "**Duration**",
                "3 days, then re-evaluate",
                "3 days"
            ]
        ]
    },
    {
        "id": "comp_gingival_vs_pericoronal_abscess_treatment",
        "title": "Gingival vs Pericoronal Abscess: Treatment",
        "table": [
            [
                "**Feature**",
                "**Gingival**",
                "**Pericoronal**"
            ],
            [
                "**Drainage**",
                "Scaling, or No. 15 incision",
                "Lift operculum with probe or curette"
            ],
            [
                "**Irrigation**",
                "Warm water",
                "Sterile saline"
            ],
            [
                "**Key step**",
                "Remove the foreign material",
                "Remove debris under the flap"
            ],
            [
                "**Definitive care**",
                "Finish scaling; surgical access if needed",
                "Excise tissue or remove tooth"
            ]
        ]
    },
    {
        "id": "comp_scaling_vs_surgery_for_the_chronic_abscess",
        "title": "Scaling vs Surgery for the Chronic Abscess",
        "table": [
            [
                "**Feature**",
                "**Scaling and root planing**",
                "**Surgery**"
            ],
            [
                "**Defect**",
                "Reachable pocket",
                "Deep vertical or furcation defect"
            ],
            [
                "**Access**",
                "Closed",
                "Full-thickness flap"
            ],
            [
                "**Example**",
                "Usual first choice",
                "Canine with dehiscence and rough restoration"
            ]
        ]
    },
    {
        "id": "comp_control_of_active_disease_vs_preprosthetic_surgery",
        "title": "Control of Active Disease vs Preprosthetic Surgery",
        "table": [
            [
                "**Feature**",
                "**Control of active disease**",
                "**Preprosthetic surgery**"
            ],
            [
                "**Aim**",
                "Remove infection and inflammation",
                "Give tissue form suited to the prosthesis"
            ],
            [
                "**Order**",
                "First",
                "Second"
            ],
            [
                "**Includes**",
                "Emergency care to orthodontics, 7 steps",
                "Mucogingival, ridge preservation, crown lengthening, ridge reconstruction"
            ],
            [
                "**Decision point**",
                "Reevaluation at 4 weeks",
                "Healing, for example 2 months after soft tissue grafts"
            ]
        ]
    },
    {
        "id": "comp_restoring_before_vs_after_periodontal_therapy",
        "title": "Restoring before vs after Periodontal Therapy",
        "table": [
            [
                "**Feature**",
                "**Before therapy**",
                "**After therapy**"
            ],
            [
                "**Gingival margin**",
                "May shrink",
                "Stable"
            ],
            [
                "**Bleeding**",
                "Disturbs procedures",
                "Absent, more predictable result"
            ],
            [
                "**Tooth position**",
                "May shift as inflammation resolves",
                "Settled"
            ],
            [
                "**Tooth length**",
                "May be inadequate",
                "Can be corrected first"
            ]
        ]
    },
    {
        "id": "comp_gingivectomy_vs_flap_with_bone_recontouring_in_crown_lengthening",
        "title": "Gingivectomy vs Flap with Bone Recontouring in Crown Lengthening",
        "table": [
            [
                "**Feature**",
                "**Soft tissue only**",
                "**Flap and bone**"
            ],
            [
                "**Tissue above bone**",
                "More than 3 mm",
                "Less than 3 mm"
            ],
            [
                "**Attached gingiva**",
                "Adequate",
                "Inadequate"
            ],
            [
                "**Bone removed**",
                "No",
                "Yes"
            ],
            [
                "**Technique**",
                "Gingivectomy or flap",
                "Flap with osseous recontouring"
            ]
        ]
    },
    {
        "id": "comp_ridge_preservation_vs_ridge_reconstruction",
        "title": "Ridge Preservation vs Ridge Reconstruction",
        "table": [
            [
                "**Feature**",
                "**Preservation**",
                "**Reconstruction**"
            ],
            [
                "**Timing**",
                "At extraction",
                "After resorption has occurred"
            ],
            [
                "**Aim**",
                "Prevent collapse",
                "Rebuild lost dimension"
            ],
            [
                "**Methods**",
                "Socket graft, ovate pontic 2 mm into socket",
                "Soft tissue pouch graft, or bone graft with membrane"
            ],
            [
                "**Healing in the cases shown**",
                "8 weeks",
                "8 months for the bone graft"
            ]
        ]
    },
    {
        "id": "comp_supragingival_vs_subgingival_margin",
        "title": "Supragingival vs Subgingival Margin",
        "table": [
            [
                "**Feature**",
                "**Supragingival**",
                "**Subgingival**"
            ],
            [
                "**Periodontal impact**",
                "Least",
                "Greatest risk"
            ],
            [
                "**Finishing and cleaning**",
                "Accessible",
                "Difficult"
            ],
            [
                "**Impression**",
                "No tissue manipulation",
                "Needs retraction"
            ],
            [
                "**Main reason to choose**",
                "Health, whenever possible",
                "Retention, caries or fracture, masking"
            ]
        ]
    },
    {
        "id": "comp_slow_vs_rapid_orthodontic_extrusion",
        "title": "Slow vs Rapid Orthodontic Extrusion",
        "table": [
            [
                "**Feature**",
                "**Slow**",
                "**Rapid**"
            ],
            [
                "**Force and time**",
                "Low force, slow",
                "Over several weeks"
            ],
            [
                "**Bone and gingiva**",
                "Follow the tooth",
                "Held back by weekly fiberotomy"
            ],
            [
                "**After movement**",
                "Stabilize, then surgery",
                "Stabilize at least 12 weeks, surgery only for coronal creep"
            ]
        ]
    },
    {
        "id": "comp_rule_1_vs_rule_2_margin",
        "title": "Rule 1 vs Rule 2 Margin",
        "table": [
            [
                "**Feature**",
                "**Rule 1**",
                "**Rule 2**"
            ],
            [
                "**Sulcus**",
                "1.5 mm or less",
                "More than 1.5 mm"
            ],
            [
                "**Margin depth**",
                "0.5 mm",
                "Half the sulcus depth"
            ],
            [
                "**Deflection cords**",
                "One, small diameter if thin tissue",
                "Two, larger diameter"
            ],
            [
                "**Total cords**",
                "Two",
                "Three"
            ],
            [
                "**Electrosurgery**",
                "Optional",
                "Often required at 1.5 to 2.0 mm"
            ]
        ]
    },
    {
        "id": "comp_correct_vs_incorrect_electrosurgery_tip",
        "title": "Correct vs Incorrect Electrosurgery Tip",
        "table": [
            [
                "**Feature**",
                "**Correct**",
                "**Incorrect**"
            ],
            [
                "**Inclination**",
                "Parallel to the preparation",
                "Leaning away"
            ],
            [
                "**Rest**",
                "On the retraction cord",
                "Not controlled"
            ],
            [
                "**Tissue removed**",
                "Minimal",
                "Excess"
            ]
        ]
    },
    {
        "id": "comp_overcontoured_vs_undercontoured_crown",
        "title": "Overcontoured vs Undercontoured Crown",
        "table": [
            [
                "**Feature**",
                "**Overcontoured**",
                "**Undercontoured**"
            ],
            [
                "**Plaque**",
                "Retained",
                "Easily removed"
            ],
            [
                "**Gingiva**",
                "Inflamed",
                "No adverse effect"
            ],
            [
                "**Usual cause**",
                "Inadequate tooth reduction",
                "Flat design"
            ],
            [
                "**Acceptability**",
                "Avoid",
                "Acceptable where esthetics is not critical; ECP calls it ideal"
            ]
        ]
    },
    {
        "id": "comp_composite_resin_vs_glass_ionomer_near_the_gingiva",
        "title": "Composite Resin vs Glass Ionomer near the Gingiva",
        "table": [
            [
                "**Feature**",
                "**Composite resin**",
                "**Glass ionomer**"
            ],
            [
                "**Finish**",
                "Very smooth at first",
                "Not described"
            ],
            [
                "**In the mouth**",
                "Becomes rough",
                "Not described"
            ],
            [
                "**Fluoride**",
                "Not described",
                "Released, may reduce adherence"
            ],
            [
                "**Periodontal view**",
                "Less favorable",
                "More acceptable"
            ]
        ]
    },
    {
        "id": "comp_open_embrasure_from_bone_loss_vs_tooth_form",
        "title": "Open Embrasure from Bone Loss vs Tooth Form",
        "table": [
            [
                "**Feature**",
                "**Bone loss**",
                "**Tooth form**"
            ],
            [
                "**Papilla level**",
                "Apical to neighbors",
                "Level with neighbors"
            ],
            [
                "**Interproximal bone**",
                "Apical",
                "Level"
            ],
            [
                "**Problem**",
                "Periodontal",
                "Contact too coronal, tapered or diverging teeth"
            ],
            [
                "**Correction**",
                "Bone cannot be restored by shape alone (extra)",
                "Move the contact to the papilla"
            ]
        ]
    },
    {
        "id": "comp_wrong_vs_correct_closure_of_an_embrasure",
        "title": "Wrong vs Correct Closure of an Embrasure",
        "table": [
            [
                "**Feature**",
                "**Supragingival addition**",
                "**Subgingival emergence profile**"
            ],
            [
                "**Margin**",
                "Above the papilla",
                "1.0 to 1.5 mm below its tip"
            ],
            [
                "**Result**",
                "Overhang",
                "Convex, blended profile"
            ],
            [
                "**Cleaning**",
                "Floss cannot clean",
                "Easy"
            ]
        ]
    },
    {
        "id": "comp_ovate_vs_modified_ridge_lap_pontic",
        "title": "Ovate vs Modified Ridge-Lap Pontic",
        "table": [
            [
                "**Feature**",
                "**Ovate**",
                "**Modified ridge-lap**"
            ],
            [
                "**Undersurface**",
                "Convex",
                "Concave facially"
            ],
            [
                "**Site**",
                "Receptor site in the ridge",
                "Rests on the facial ridge"
            ],
            [
                "**Esthetics**",
                "Appears to emerge from tissue",
                "Acceptable"
            ],
            [
                "**Needs**",
                "Adequate ridge or augmentation",
                "Used if the ridge is inadequate"
            ]
        ]
    },
    {
        "id": "comp_sanitary_vs_full_ridge_lap_pontic",
        "title": "Sanitary vs Full Ridge-Lap Pontic",
        "table": [
            [
                "**Feature**",
                "**Sanitary**",
                "**Full ridge-lap**"
            ],
            [
                "**Ridge relation**",
                "3 mm away",
                "Straddles the ridge"
            ],
            [
                "**Cleaning**",
                "Easiest",
                "Uncleanable"
            ],
            [
                "**Esthetics**",
                "Poor",
                "Better, but outdated design"
            ],
            [
                "**Recommendation**",
                "Rarely used",
                "Never"
            ]
        ]
    },
    {
        "id": "comp_computer_imaging_vs_resin_guide",
        "title": "Computer Imaging vs Resin Guide",
        "table": [
            [
                "**Feature**",
                "**Computer imaging**",
                "**Resin veneer guide**"
            ],
            [
                "**Best for**",
                "One or two teeth",
                "Many anterior teeth, flap and bone surgery"
            ],
            [
                "**Lip movement**",
                "Not shown",
                "Seen at try-in (extra)"
            ],
            [
                "**Use in surgery**",
                "None",
                "Incision, bone level and suturing template"
            ]
        ]
    },
    {
        "id": "comp_overhanging_vs_corrected_contour_after_root_resection",
        "title": "Overhanging vs Corrected Contour after Root Resection",
        "table": [
            [
                "**Feature**",
                "**Uncorrected crown**",
                "**Corrected crown**"
            ],
            [
                "**Over the lost root**",
                "Overhang",
                "Straight line from margin"
            ],
            [
                "**Plaque and food**",
                "Trapped",
                "Removable"
            ],
            [
                "**Cleaning aid**",
                "None fits",
                "Interdental brush"
            ]
        ]
    },
    {
        "id": "comp_temporary_vs_provisional_vs_permanent_splint",
        "title": "Temporary vs Provisional vs Permanent Splint",
        "table": [
            [
                "**Feature**",
                "**Temporary**",
                "**Provisional**",
                "**Permanent**"
            ],
            [
                "**Duration**",
                "Less than 6 months",
                "Months or several years",
                "Indefinite"
            ],
            [
                "**Examples**",
                "Removable or fixed",
                "Acrylic splints, metal bands",
                "Removable or fixed, intra- or extracoronal"
            ]
        ]
    },
    {
        "id": "comp_intracoronal_vs_extracoronal_splint",
        "title": "Intracoronal vs Extracoronal Splint",
        "table": [
            [
                "**Feature**",
                "**Intracoronal**",
                "**Extracoronal**"
            ],
            [
                "**Position**",
                "Within the crown (extra)",
                "On its surface (extra)"
            ],
            [
                "**Examples**",
                "Composite with wire, inlays, nylon wire",
                "Tooth-bonded plastic, night guard, welded bands"
            ]
        ]
    },
    {
        "id": "comp_screw_shaped_vs_cylindrical_implant",
        "title": "Screw-Shaped vs Cylindrical Implant",
        "table": [
            [
                "**Feature**",
                "**Screw shaped**",
                "**Cylindrical**"
            ],
            [
                "**Retention**",
                "Threads",
                "Microscopic irregularities"
            ],
            [
                "**Extraction force**",
                "Dispersed in many directions",
                "Strong shear at the interface"
            ],
            [
                "**Long-term results**",
                "Very good, over 15 years",
                "Disappointing (hollow), unacceptable (full)"
            ],
            [
                "**Present use**",
                "Most common",
                "Limited"
            ]
        ]
    },
    {
        "id": "comp_endosseous_vs_subperiosteal_vs_transmandibular",
        "title": "Endosseous vs Subperiosteal vs Transmandibular",
        "table": [
            [
                "**Feature**",
                "**Endosseous**",
                "**Subperiosteal**",
                "**Transmandibular**"
            ],
            [
                "**Position**",
                "Within bone",
                "Frame on bone",
                "Through the mandible"
            ],
            [
                "**Access**",
                "Intraoral flap",
                "Impression of exposed bone, second surgery",
                "Submandibular skin incision"
            ],
            [
                "**Main use**",
                "Any missing teeth",
                "Overdenture",
                "Lower denture"
            ],
            [
                "**Present use**",
                "Standard",
                "Rare",
                "Rare"
            ]
        ]
    },
    {
        "id": "comp_turned_vs_roughened_implant_surface",
        "title": "Turned vs Roughened Implant Surface",
        "table": [
            [
                "**Feature**",
                "**Turned (machined)**",
                "**Roughened**"
            ],
            [
                "**Bone apposition**",
                "Slower",
                "Faster"
            ],
            [
                "**Fibronectin adsorption in vitro**",
                "Higher",
                "Lower"
            ],
            [
                "**Ion leakage**",
                "Less",
                "More"
            ],
            [
                "**Torque to remove**",
                "Lower",
                "Higher"
            ],
            [
                "**Best use**",
                "Good-quality bone, 99% at 15 years",
                "Poor bone, early or immediate loading"
            ]
        ]
    },
    {
        "id": "comp_additive_vs_subtractive_surface_treatment",
        "title": "Additive vs Subtractive Surface Treatment",
        "table": [
            [
                "**Feature**",
                "**Additive**",
                "**Subtractive**"
            ],
            [
                "**Examples**",
                "Hydroxyapatite, thicker oxide, fluoride",
                "Machining, acid etching, blasting"
            ],
            [
                "**Main effect**",
                "Changes chemistry and microstructure",
                "Changes micro-roughness"
            ],
            [
                "**Limitation**",
                "Poor long-term results of calcium phosphate coats",
                "Ideal roughness unknown"
            ]
        ]
    },
    {
        "id": "comp_woven_vs_lamellar_bone",
        "title": "Woven vs Lamellar Bone",
        "table": [
            [
                "**Feature**",
                "**Woven**",
                "**Lamellar**"
            ],
            [
                "**Speed**",
                "Up to 100 micrometers a day",
                "A few microns a day"
            ],
            [
                "**Fibrils**",
                "Random",
                "Parallel layers"
            ],
            [
                "**Mineral**",
                "Low",
                "Higher"
            ],
            [
                "**Load capacity**",
                "Poor",
                "Good"
            ]
        ]
    },
    {
        "id": "comp_periotest_vs_resonance_frequency_analysis",
        "title": "Periotest vs Resonance Frequency Analysis",
        "table": [
            [
                "**Feature**",
                "**Periotest**",
                "**Resonance frequency**"
            ],
            [
                "**Principle**",
                "Deceleration of a rod",
                "Resonance of a transducer"
            ],
            [
                "**Acceptable**",
                "Below +7",
                "Above 56"
            ],
            [
                "**Best reading**",
                "-8",
                "Higher is stiffer"
            ]
        ]
    },
    {
        "id": "comp_tooth_vs_implant_surrounding_tissues",
        "title": "Tooth vs Implant: Surrounding Tissues",
        "table": [
            [
                "**Feature**",
                "**Natural tooth**",
                "**Implant**"
            ],
            [
                "**Bone connection**",
                "Periodontal ligament",
                "Direct bone contact"
            ],
            [
                "**Collagen fibers**",
                "Inserted in cementum",
                "Parallel, never embedded"
            ],
            [
                "**Epithelial attachment**",
                "Hemidesmosomes",
                "Hemidesmosomes"
            ],
            [
                "**Blood supply**",
                "Includes the ligament",
                "Reduced"
            ],
            [
                "**Probe stops at**",
                "Healthy connective tissue attachment",
                "Nearly bone"
            ],
            [
                "**Reference point**",
                "Cementoenamel junction",
                "Fixed point on the implant"
            ],
            [
                "**Movement to adapt**",
                "Intrusion, migration",
                "None"
            ],
            [
                "**Proprioception**",
                "Good",
                "Reduced, some osseoperception"
            ]
        ]
    },
    {
        "id": "comp_periimplant_gingivitis_type_lesion_vs_periimplantitis",
        "title": "Periimplant Gingivitis-Type Lesion vs Periimplantitis",
        "table": [
            [
                "**Feature**",
                "**Contained lesion**",
                "**Periimplantitis**"
            ],
            [
                "**Course**",
                "Nonprogressing",
                "Can progress"
            ],
            [
                "**Bone loss**",
                "None",
                "Present"
            ],
            [
                "**Resembles**",
                "Gingivitis",
                "Periodontitis"
            ]
        ]
    },
    {
        "id": "comp_implant_supported_fixed_prosthesis_vs_implant_overdenture",
        "title": "Implant-Supported Fixed Prosthesis vs Implant Overdenture",
        "table": [
            [
                "**Feature**",
                "**Fixed prosthesis**",
                "**Overdenture**"
            ],
            [
                "**Implants**",
                "Five to six (or four to six)",
                "Two or more (two to four)"
            ],
            [
                "**Support**",
                "Entirely implants",
                "Assisted by implants"
            ],
            [
                "**Flange and lip support**",
                "None, little",
                "Yes, adjustable"
            ],
            [
                "**Phonetics**",
                "Air may escape",
                "No air spaces"
            ],
            [
                "**Stability**",
                "Highest",
                "Better than a conventional denture"
            ]
        ]
    },
    {
        "id": "comp_single_implant_crown_vs_tooth_supported_bridge",
        "title": "Single Implant Crown vs Tooth-Supported Bridge",
        "table": [
            [
                "**Feature**",
                "**Implant crown**",
                "**Conventional bridge**"
            ],
            [
                "**Adjacent teeth**",
                "Untouched",
                "Prepared"
            ],
            [
                "**Main risk**",
                "Screw loosening, fracture",
                "Loss of sound tooth structure"
            ],
            [
                "**Improved by**",
                "Wide diameter, internal connection",
                "Not discussed"
            ]
        ]
    },
    {
        "id": "comp_one_vs_two_implants_in_a_space",
        "title": "One vs Two Implants in a Space",
        "table": [
            [
                "**Feature**",
                "**One implant**",
                "**Two implants**"
            ],
            [
                "**Mesiodistal space**",
                "7 mm (standard)",
                "14 mm (standard)"
            ],
            [
                "**Narrow implants**",
                "6 mm",
                "12 mm"
            ],
            [
                "**Space of 7 to 14 mm**",
                "Correct choice, consider wide",
                "Not enough for standard implants"
            ]
        ]
    },
    {
        "id": "comp_clinician_s_vs_patient_s_view_of_success",
        "title": "Clinician's vs Patient's View of Success",
        "table": [
            [
                "**Feature**",
                "**Clinician**",
                "**Patient**"
            ],
            [
                "**Measures**",
                "Function, stability, no infection or bone loss",
                "Comfort, looks, eating, quality of life"
            ],
            [
                "**Compared with**",
                "Standard criteria",
                "Condition before treatment"
            ],
            [
                "**Lesson**",
                "Examine",
                "Ask about expectations first"
            ]
        ]
    },
    {
        "id": "comp_relative_vs_absolute_contraindication",
        "title": "Relative vs Absolute Contraindication",
        "table": [
            [
                "**Feature**",
                "**Relative**",
                "**Absolute**"
            ],
            [
                "**Examples**",
                "Poorly controlled diabetes, osteoporosis, smoking, bruxism, current infection",
                "Psychiatric syndromes, uncooperative patient, unrealistic expectations, substance abuse"
            ],
            [
                "**Problem**",
                "Healing or load",
                "Cooperation and compliance"
            ],
            [
                "**Action**",
                "Control, inform, modify plan",
                "Do not treat until resolved"
            ]
        ]
    },
    {
        "id": "comp_implant_failure_diabetic_vs_nondiabetic",
        "title": "Implant Failure: Diabetic vs Nondiabetic",
        "table": [
            [
                "**Feature**",
                "**Diabetic**",
                "**Nondiabetic**"
            ],
            [
                "**Early failure**",
                "2.2%",
                "3.2%"
            ],
            [
                "**Late failure**",
                "7.3%",
                "5.2%"
            ],
            [
                "**Study**",
                "Prospective",
                "Meta-analysis"
            ]
        ]
    },
    {
        "id": "comp_probing_around_teeth_vs_implants",
        "title": "Probing around Teeth vs Implants",
        "table": [
            [
                "**Feature**",
                "**Teeth**",
                "**Implants**"
            ],
            [
                "**Fibers**",
                "Inserted in cementum",
                "Parallel"
            ],
            [
                "**Healthy depth means**",
                "Sulcus",
                "Mucosal thickness, about 3 mm"
            ],
            [
                "**Bleeding**",
                "Its absence predicts stability",
                "More frequent, value not established"
            ],
            [
                "**Force**",
                "Less effect",
                "More dramatic effect"
            ]
        ]
    },
    {
        "id": "comp_mobility_test_vs_radiograph_in_implant_failure",
        "title": "Mobility Test vs Radiograph in Implant Failure",
        "table": [
            [
                "**Feature**",
                "**Mobility test**",
                "**Radiograph**"
            ],
            [
                "**Early bone loss**",
                "Missed (low sensitivity)",
                "Shows bone levels"
            ],
            [
                "**Positive finding**",
                "Highly specific for failure",
                "Radiolucency predicts failure well"
            ],
            [
                "**Weakness**",
                "Late sign",
                "Difficult to standardize"
            ]
        ]
    },
    {
        "id": "comp_periapical_vs_panoramic_radiograph_for_implants",
        "title": "Periapical vs Panoramic Radiograph for Implants",
        "table": [
            [
                "**Feature**",
                "**Periapical**",
                "**Panoramic**"
            ],
            [
                "**Detail**",
                "Highest of all",
                "Not detailed"
            ],
            [
                "**Area**",
                "Small",
                "Both arches"
            ],
            [
                "**Magnification**",
                "Unpredictable",
                "Average 25%, range 10% to 30%"
            ],
            [
                "**Buccolingual width**",
                "No",
                "No"
            ],
            [
                "**Best use**",
                "Subtle pathology, during surgery",
                "Screening"
            ]
        ]
    },
    {
        "id": "comp_occlusal_vs_lateral_cephalometric_radiograph",
        "title": "Occlusal vs Lateral Cephalometric Radiograph",
        "table": [
            [
                "**Feature**",
                "**Occlusal**",
                "**Lateral cephalometric**"
            ],
            [
                "**Shows**",
                "Buccolingual width of the mandible",
                "Height and width at the midline"
            ],
            [
                "**Magnification**",
                "Unpredictable",
                "Predictable"
            ],
            [
                "**Type**",
                "Intraoral",
                "Extraoral"
            ]
        ]
    },
    {
        "id": "comp_ct_vs_cbct",
        "title": "CT vs CBCT",
        "table": [
            [
                "**Feature**",
                "**CT**",
                "**CBCT**"
            ],
            [
                "**Beam**",
                "Thin fan",
                "Cone"
            ],
            [
                "**Acquisition**",
                "Several turns, overlapping slices",
                "One 360-degree turn, 360 images"
            ],
            [
                "**Dose in microsieverts**",
                "1202 to 3324",
                "19.9 to 42.1"
            ],
            [
                "**Contrast resolution**",
                "Greater",
                "Limited for soft tissue"
            ],
            [
                "**Bone shape**",
                "Clear",
                "Clear"
            ],
            [
                "**Cost to patient**",
                "Comparable",
                "Comparable"
            ]
        ]
    },
    {
        "id": "comp_conventional_tomography_vs_ct",
        "title": "Conventional Tomography vs CT",
        "table": [
            [
                "**Feature**",
                "**Conventional tomography**",
                "**CT**"
            ],
            [
                "**Area**",
                "One site at a time",
                "Whole arch"
            ],
            [
                "**Magnification**",
                "Uniform, needs overlay",
                "None on adjusted prints"
            ],
            [
                "**Artifact**",
                "Blurring, ghost shadows",
                "Ring artifacts from metal"
            ],
            [
                "**Dose**",
                "Limited",
                "High"
            ],
            [
                "**Best for**",
                "One or few sites",
                "Several sites"
            ]
        ]
    },
    {
        "id": "comp_tooth_shaped_vs_nonanatomic_markers",
        "title": "Tooth-Shaped vs Nonanatomic Markers",
        "table": [
            [
                "**Feature**",
                "**Tooth-shaped**",
                "**Nonanatomic (balls, tubes)**"
            ],
            [
                "**Shows**",
                "Whole planned tooth and emergence",
                "One point"
            ],
            [
                "**Bone height and width**",
                "Yes",
                "Yes"
            ],
            [
                "**Angulation planning**",
                "Yes",
                "No"
            ],
            [
                "**Best use**",
                "Esthetic cases",
                "Simple measurement"
            ]
        ]
    },
    {
        "id": "comp_good_vs_poor_bone_on_radiographs",
        "title": "Good vs Poor Bone on Radiographs",
        "table": [
            [
                "**Feature**",
                "**Good**",
                "**Poor**"
            ],
            [
                "**Cortex**",
                "Uniform, continuous",
                "Thin or discontinuous"
            ],
            [
                "**Trabeculae**",
                "Lacy, well defined",
                "Sparse, altered"
            ],
            [
                "**Marrow spaces**",
                "Normal",
                "Large"
            ],
            [
                "**Plan**",
                "Usual",
                "Longer healing before loading"
            ]
        ]
    },
    {
        "id": "comp_one_stage_vs_two_stage_implant_surgery",
        "title": "One-Stage vs Two-Stage Implant Surgery",
        "table": [
            [
                "**Feature**",
                "**One-stage**",
                "**Two-stage**"
            ],
            [
                "**Synonym**",
                "Nonsubmerged",
                "Submerged"
            ],
            [
                "**At first surgery**",
                "Implant or abutment emerges",
                "Cover screw under the flap"
            ],
            [
                "**Second surgery**",
                "Not needed",
                "Needed for exposure"
            ],
            [
                "**Head of implant**",
                "2 to 3 mm above bone crest",
                "Flush with the crest"
            ],
            [
                "**Best for**",
                "Simple cases, easier tissue management",
                "Grafting, poor bone"
            ],
            [
                "**Healing**",
                "2 to 4 months mandible, 4 to 6 maxilla",
                "The same"
            ]
        ]
    },
    {
        "id": "comp_threaded_vs_cylindrical_implant",
        "title": "Threaded vs Cylindrical Implant",
        "table": [
            [
                "**Feature**",
                "**Threaded**",
                "**Cylindrical**"
            ],
            [
                "**Site size**",
                "Slightly smaller than threads",
                "Nearly identical"
            ],
            [
                "**Insertion**",
                "Rotated",
                "Pushed or tapped"
            ],
            [
                "**Vertical stability**",
                "Threads in the walls",
                "Apical seating"
            ],
            [
                "**Initial stability**",
                "Usually superior",
                "Press-fit"
            ]
        ]
    },
    {
        "id": "comp_crestal_vs_remote_incision",
        "title": "Crestal vs Remote Incision",
        "table": [
            [
                "**Feature**",
                "**Crestal**",
                "**Remote**"
            ],
            [
                "**Position**",
                "On the crest, through keratinized mucosa",
                "Away from the implant site"
            ],
            [
                "**Bleeding, edema**",
                "Less",
                "More"
            ],
            [
                "**Healing**",
                "Faster",
                "Slower"
            ],
            [
                "**Use**",
                "Most cases",
                "Extensive augmentation"
            ],
            [
                "**Suturing**",
                "Simple",
                "Layered"
            ]
        ]
    },
    {
        "id": "comp_dense_vs_soft_bone_during_osteotomy",
        "title": "Dense vs Soft Bone during Osteotomy",
        "table": [
            [
                "**Feature**",
                "**Dense bone**",
                "**Soft bone**"
            ],
            [
                "**Site**",
                "Full size, small drill steps",
                "Underprepared"
            ],
            [
                "**Tap**",
                "Prudent",
                "Not recommended"
            ],
            [
                "**Risk**",
                "Heat, implant binding",
                "Poor initial stability"
            ],
            [
                "**Healing**",
                "Shorter",
                "Longer"
            ]
        ]
    },
    {
        "id": "comp_punch_vs_partial_thickness_flap_exposure",
        "title": "Punch vs Partial-Thickness Flap Exposure",
        "table": [
            [
                "**Feature**",
                "**Punch**",
                "**Partial-thickness flap**"
            ],
            [
                "**Keratinized tissue**",
                "Must be sufficient",
                "Used when inadequate"
            ],
            [
                "**Effect on it**",
                "Removes some",
                "Increases the width"
            ],
            [
                "**Sutures**",
                "Not described",
                "To the periosteum"
            ],
            [
                "**Difficulty**",
                "Simple",
                "More demanding"
            ]
        ]
    },
    {
        "id": "comp_flap_handling_two_stage_vs_one_stage",
        "title": "Flap Handling: Two-Stage vs One-Stage",
        "table": [
            [
                "**Feature**",
                "**Two-stage**",
                "**One-stage**"
            ],
            [
                "**Implant head**",
                "Flush with the crest",
                "2 to 3 mm above"
            ],
            [
                "**Soft tissue**",
                "Kept thick",
                "Thinned posteriorly"
            ],
            [
                "**Closure**",
                "Tension free over the implant",
                "Adapted around the implant"
            ],
            [
                "**Denture**",
                "Must not press on the site",
                "Soft liner mandatory"
            ]
        ]
    },
    {
        "id": "comp_hot_air_oven_vs_autoclave",
        "title": "Hot Air Oven vs Autoclave",
        "table": [
            [
                "**Feature**",
                "**Hot air oven**",
                "**Autoclave**"
            ],
            [
                "**Heat**",
                "Dry",
                "Moist, under pressure"
            ],
            [
                "**Conditions**",
                "160 C 2 hours; 170 C 1 hour",
                "121 C, 15 psi, 15 minutes"
            ],
            [
                "**Kills by**",
                "Protein denaturation, oxidation, electrolytes",
                "Denaturation and coagulation"
            ],
            [
                "**Rubber**",
                "No, except silicone",
                "Yes"
            ],
            [
                "**Glass, oils, powders**",
                "Yes",
                "Oils and powders go to the oven"
            ],
            [
                "**Test spore**",
                "Clostridium tetani, nontoxigenic",
                "Bacillus stearothermophilus"
            ]
        ]
    },
    {
        "id": "comp_sterilization_vs_disinfection",
        "title": "Sterilization vs Disinfection",
        "table": [
            [
                "**Feature**",
                "**Sterilization**",
                "**Disinfection**"
            ],
            [
                "**Vegetative forms**",
                "Killed",
                "Pathogens killed or reduced"
            ],
            [
                "**Spores**",
                "Killed",
                "Not necessarily killed"
            ],
            [
                "**Example**",
                "Autoclave",
                "60% to 70% alcohol"
            ],
            [
                "**Used for**",
                "Critical instruments",
                "Semicritical and noncritical items"
            ]
        ]
    },
    {
        "id": "comp_formaldehyde_vs_glutaraldehyde",
        "title": "Formaldehyde vs Glutaraldehyde",
        "table": [
            [
                "**Feature**",
                "**Formaldehyde**",
                "**Glutaraldehyde**"
            ],
            [
                "**Strength**",
                "10% formalin",
                "2% buffered"
            ],
            [
                "**Toxicity, irritation**",
                "More",
                "Less"
            ],
            [
                "**Uses**",
                "Toxoids, vaccines, histology, fumigation",
                "Endoscopes, plastic tubes, metal instruments"
            ],
            [
                "**Trade name**",
                "Not given",
                "CIDEX"
            ]
        ]
    },
    {
        "id": "comp_alcohol_vs_hypochlorite",
        "title": "Alcohol vs Hypochlorite",
        "table": [
            [
                "**Feature**",
                "**Alcohol**",
                "**Hypochlorite**"
            ],
            [
                "**Bacteria**",
                "Rapidly killed",
                "Killed"
            ],
            [
                "**Viruses**",
                "Not killed (ECP)",
                "Killed"
            ],
            [
                "**Spores**",
                "Not killed",
                "Killed"
            ],
            [
                "**Strength**",
                "60% to 70%",
                "Not given"
            ]
        ]
    },
    {
        "id": "comp_critical_vs_semicritical_vs_noncritical",
        "title": "Critical vs Semicritical vs Noncritical",
        "table": [
            [
                "**Feature**",
                "**Critical**",
                "**Semicritical**",
                "**Noncritical**"
            ],
            [
                "**Contact**",
                "Pierces tissue",
                "Enters the mouth",
                "Outside the mouth"
            ],
            [
                "**Process**",
                "Sterilization",
                "High level disinfection",
                "Surface disinfection"
            ],
            [
                "**Example**",
                "Elevator, bur",
                "Mouth mirror",
                "Chair controls"
            ]
        ]
    },
    {
        "id": "comp_yellow_vs_red_vs_blue_vs_black",
        "title": "Yellow vs Red vs Blue vs Black",
        "table": [
            [
                "**Feature**",
                "**Yellow**",
                "**Red**",
                "**Blue**",
                "**Black**"
            ],
            [
                "**Waste**",
                "Anatomical, animal",
                "Soiled",
                "Sharps",
                "Medicines, ash, chemicals"
            ],
            [
                "**Shared with**",
                "Category 3 (with red)",
                "Categories 3 and 7",
                "Category 7 (with red)",
                "None"
            ],
            [
                "**Treatment**",
                "Incineration, deep burial",
                "Incineration, autoclaving",
                "Disinfect and shred",
                "Landfill"
            ]
        ]
    },
    {
        "id": "comp_root_form_vs_blade_implant",
        "title": "Root Form vs Blade Implant",
        "table": [
            [
                "**Feature**",
                "**Root form**",
                "**Blade**"
            ],
            [
                "**Geometry**",
                "Rotation symmetry",
                "Extension implant"
            ],
            [
                "**Designs**",
                "Tapering, cylinder, pin, screw, basket, hollow cylinder",
                "Conventional, vented"
            ],
            [
                "**Direct bone contact**",
                "56% to 85% (screw type)",
                "46% to 82% (Linkow blade)"
            ]
        ]
    },
    {
        "id": "comp_endosteal_vs_subperiosteal_vs_transosteal_implant",
        "title": "Endosteal vs Subperiosteal vs Transosteal Implant",
        "table": [
            [
                "**Feature**",
                "**Endosteal**",
                "**Subperiosteal**",
                "**Transosteal**"
            ],
            [
                "**Position (extra: from the names)**",
                "Within bone",
                "On bone, under periosteum",
                "Through the bone"
            ],
            [
                "**Example in the text**",
                "Root form and blade",
                "Frame extended to the external oblique region",
                "None described"
            ]
        ]
    },
    {
        "id": "comp_fibro_osseous_integration_vs_osseointegration_vs_bioactive_integration",
        "title": "Fibro-osseous Integration vs Osseointegration vs Bioactive Integration",
        "table": [
            [
                "**Feature**",
                "**Fibro-osseous**",
                "**Osseointegration**",
                "**Bioactive**"
            ],
            [
                "**Between implant and bone**",
                "Dense collagenous tissue",
                "Nothing: direct contact",
                "Bond of bone collagen with hydroxyapatite"
            ],
            [
                "**Union**",
                "Weak",
                "Structural and functional",
                "Physicochemical"
            ],
            [
                "**Desirable**",
                "No",
                "Yes",
                "Not stated"
            ]
        ]
    },
    {
        "id": "comp_narrow_vs_wide_gap_healing_around_an_implant",
        "title": "Narrow vs Wide Gap Healing around an Implant",
        "table": [
            [
                "**Feature**",
                "**Narrow gap**",
                "**Wide gap**"
            ],
            [
                "**Fracture comparison**",
                "Primary healing",
                "Secondary healing"
            ],
            [
                "**Callus**",
                "None",
                "Fibrous and bony"
            ],
            [
                "**First bone**",
                "Lamellar",
                "Woven"
            ],
            [
                "**Rate**",
                "About 1 micrometer a day",
                "About 50 to 100 micrometers a day"
            ]
        ]
    },
    {
        "id": "comp_implant_contraindications_ecp_vs_ccp",
        "title": "Implant Contraindications: ECP vs CCP",
        "table": [
            [
                "**Condition**",
                "**ECP**",
                "**CCP**"
            ],
            [
                "**Uncontrolled diabetes**",
                "Absolute",
                "Relative"
            ],
            [
                "**Immunosuppressants**",
                "Absolute (long term)",
                "Relative"
            ],
            [
                "**Jaw radiation**",
                "Absolute if osteoradionecrosis is likely",
                "Relative or absolute"
            ],
            [
                "**Alcohol, drug addiction**",
                "Absolute",
                "Absolute"
            ],
            [
                "**Severe psychologic disorder**",
                "Absolute",
                "Absolute"
            ]
        ]
    },
    {
        "id": "comp_inadequate_torque_vs_over_torque",
        "title": "Inadequate Torque vs Over Torque",
        "table": [
            [
                "**Feature**",
                "**Inadequate torque**",
                "**Over torque**"
            ],
            [
                "**Result**",
                "Loose abutment",
                "Broken screw, microfracture of bone"
            ],
            [
                "**Stage**",
                "Stage 2",
                "Stage 2"
            ]
        ]
    },
    {
        "id": "comp_gtr_vs_gbr",
        "title": "GTR vs GBR",
        "table": [
            [
                "**Feature**",
                "**Guided tissue regeneration**",
                "**Guided bone regeneration**"
            ],
            [
                "**Site**",
                "Diseased root surface",
                "Bone defect, no tooth"
            ],
            [
                "**Target**",
                "Bone, cementum, ligament",
                "Bone only"
            ],
            [
                "**Difficulty**",
                "Harder",
                "Theoretically easier"
            ],
            [
                "**Principle**",
                "Specific tissue exclusion",
                "Specific tissue exclusion"
            ]
        ]
    },
    {
        "id": "comp_nonresorbable_vs_resorbable_barrier_membrane_in_gbr",
        "title": "Nonresorbable vs Resorbable Barrier Membrane in GBR",
        "table": [
            [
                "**Feature**",
                "**Nonresorbable**",
                "**Resorbable**"
            ],
            [
                "**Example**",
                "ePTFE, titanium-reinforced",
                "PLA/PGA, collagen"
            ],
            [
                "**Second surgery**",
                "Needed for removal",
                "Not needed"
            ],
            [
                "**Barrier time**",
                "As long as wanted",
                "May end before bone is complete"
            ],
            [
                "**Stiffness**",
                "Good, best with titanium",
                "Pliable, collapses"
            ],
            [
                "**If exposed**",
                "Must be removed",
                "Not discussed here"
            ]
        ]
    },
    {
        "id": "comp_osteoconduction_vs_osteoinduction_vs_osteogenesis",
        "title": "Osteoconduction vs Osteoinduction vs Osteogenesis",
        "table": [
            [
                "**Feature**",
                "**Osteoconduction**",
                "**Osteoinduction**",
                "**Osteogenesis**"
            ],
            [
                "**Mechanism**",
                "Scaffold",
                "Stimulates osteoprogenitors",
                "Living osteoblasts in the graft"
            ],
            [
                "**Mediator**",
                "None",
                "BMPs",
                "Transplanted cells"
            ],
            [
                "**Found in**",
                "All graft types",
                "Autograft, perhaps allograft",
                "Autograft only"
            ]
        ]
    },
    {
        "id": "comp_particulate_vs_monocortical_block_graft",
        "title": "Particulate vs Monocortical Block Graft",
        "table": [
            [
                "**Feature**",
                "**Particulate**",
                "**Block**"
            ],
            [
                "**Revascularization**",
                "Rapid",
                "Slow in large blocks"
            ],
            [
                "**Rigidity**",
                "Poor, displaced easily",
                "Good, screw fixed"
            ],
            [
                "**Fixation**",
                "Membrane with tacks or screws",
                "Two fixation screws"
            ],
            [
                "**Indication**",
                "Walled defects, dehiscence, fenestration",
                "Horizontal deficiency"
            ]
        ]
    },
    {
        "id": "comp_implant_fenestration_vs_dehiscence",
        "title": "Implant Fenestration vs Dehiscence",
        "table": [
            [
                "**Feature**",
                "**Fenestration**",
                "**Dehiscence**"
            ],
            [
                "**Coronal part of the implant**",
                "Covered by bone",
                "Exposed"
            ],
            [
                "**Bone elsewhere**",
                "Present",
                "Sufficient on remaining surfaces"
            ],
            [
                "**Treatment**",
                "Membrane, with or without graft",
                "Membrane, with or without graft"
            ],
            [
                "**Risk of membrane exposure**",
                "Least",
                "Not ranked"
            ]
        ]
    },
    {
        "id": "comp_immediate_vs_delayed_vs_staged_implant_placement",
        "title": "Immediate vs Delayed vs Staged Implant Placement",
        "table": [
            [
                "**Feature**",
                "**Immediate**",
                "**Delayed**",
                "**Staged**"
            ],
            [
                "**Time**",
                "At extraction",
                "About 2 months",
                "4 to 6 months or longer"
            ],
            [
                "**Soft tissue**",
                "Deficient",
                "Healed",
                "Healed"
            ],
            [
                "**Bone**",
                "Open socket",
                "Similar to extraction",
                "Healed"
            ],
            [
                "**Infection**",
                "Contraindication if acute or subacute",
                "Time to resolve",
                "Resolved"
            ],
            [
                "**Flap advancement**",
                "Needed (two-stage implant)",
                "Not needed",
                "Not needed"
            ],
            [
                "**Main merit**",
                "Shortest treatment",
                "Soft tissue closure",
                "Vascularized bone, ideal position"
            ],
            [
                "**Main drawback**",
                "Later mucogingival surgery",
                "Limited bone support",
                "Long time"
            ]
        ]
    },
    {
        "id": "comp_simultaneous_vs_staged_implant_with_sinus_graft",
        "title": "Simultaneous vs Staged Implant with Sinus Graft",
        "table": [
            [
                "**Feature**",
                "**Simultaneous**",
                "**Staged**"
            ],
            [
                "**Native bone**",
                "About 5 mm or more",
                "Too little for stability"
            ],
            [
                "**Surgeries**",
                "One",
                "Two"
            ],
            [
                "**Interval**",
                "None",
                "For example 6 months"
            ],
            [
                "**Key condition**",
                "Implant stable in native bone",
                "Graft healed"
            ]
        ]
    },
    {
        "id": "comp_panoramic_film_vs_ct_for_sinus_septa",
        "title": "Panoramic Film vs CT for Sinus Septa",
        "table": [
            [
                "**Feature**",
                "**Panoramic**",
                "**CT or CBCT**"
            ],
            [
                "**Reliability for septa**",
                "26.5% false diagnosis",
                "Preferred method"
            ],
            [
                "**Internal anatomy**",
                "Limited",
                "Much better"
            ],
            [
                "**Lateral wall vessels**",
                "Not shown as a use",
                "Can be identified"
            ]
        ]
    },
    {
        "id": "comp_osteotome_vs_lateral_window_sinus_elevation",
        "title": "Osteotome vs Lateral Window Sinus Elevation",
        "table": [
            [
                "**Feature**",
                "**Osteotome (crestal)**",
                "**Lateral window**"
            ],
            [
                "**Native height**",
                "More than 7, less than 10 mm",
                "Less, or more gain needed"
            ],
            [
                "**Gain**",
                "Average 3.8 mm; useful to about 4 mm",
                "Larger"
            ],
            [
                "**Access**",
                "Through the implant site",
                "Antrostomy in the lateral wall"
            ],
            [
                "**Membrane seen**",
                "No (extra: closed method)",
                "Yes, lifted by hand instruments"
            ],
            [
                "**Special contraindication**",
                "Sloped floor, septa",
                "None added"
            ],
            [
                "**Patient discomfort**",
                "Mallet tapping",
                "Not noted"
            ]
        ]
    },
    {
        "id": "comp_small_vs_extensive_membrane_perforation",
        "title": "Small vs Extensive Membrane Perforation",
        "table": [
            [
                "**Feature**",
                "**Small**",
                "**Extensive**"
            ],
            [
                "**Action**",
                "Resorbable membrane over the hole",
                "Abort and close"
            ],
            [
                "**Graft**",
                "Packed carefully",
                "Postponed"
            ]
        ]
    },
    {
        "id": "comp_vertical_gbr_vs_distraction_osteogenesis",
        "title": "Vertical GBR vs Distraction Osteogenesis",
        "table": [
            [
                "**Feature**",
                "**Vertical GBR**",
                "**Distraction osteogenesis**"
            ],
            [
                "**Method**",
                "Graft under titanium-reinforced membrane",
                "Stretching across a bone cut"
            ],
            [
                "**Donor site**",
                "Usually needed",
                "Not needed"
            ],
            [
                "**Crest**",
                "Regenerated bone",
                "Native bone"
            ],
            [
                "**Horizontal gain**",
                "Possible",
                "Limited, one direction"
            ]
        ]
    },
    {
        "id": "comp_bmp_vs_platelet_rich_plasma",
        "title": "BMP vs Platelet-Rich Plasma",
        "table": [
            [
                "**Feature**",
                "**rhBMP-2**",
                "**PRP**"
            ],
            [
                "**Action**",
                "Osteoinductive",
                "Supplies growth factors"
            ],
            [
                "**Used with**",
                "Carrier, membrane",
                "Autologous bone graft"
            ]
        ]
    },
    {
        "id": "comp_acrylic_stent_vs_computer_assisted_implant_surgery",
        "title": "Acrylic Stent vs Computer-Assisted Implant Surgery",
        "table": [
            [
                "**Feature**",
                "**Acrylic stent**",
                "**CAIS**"
            ],
            [
                "**Guide**",
                "Laboratory-made stent",
                "Live tracking and guidance"
            ],
            [
                "**Errors**",
                "Fabrication, movement, use",
                "Registration, data, components"
            ],
            [
                "**Preparation**",
                "Less",
                "Greatest"
            ],
            [
                "**Feedback**",
                "None",
                "Stops drill or gives a cue"
            ]
        ]
    },
    {
        "id": "comp_anatomic_vs_fiducial_marker",
        "title": "Anatomic vs Fiducial Marker",
        "table": [
            [
                "**Feature**",
                "**Anatomic**",
                "**Fiducial**"
            ],
            [
                "**Nature**",
                "Natural",
                "Artificial"
            ],
            [
                "**Examples**",
                "Teeth, bony landmarks",
                "Tacks, pins, screws, stent markers"
            ],
            [
                "**Need**",
                "Well defined and stable",
                "Well defined and stable"
            ]
        ]
    },
    {
        "id": "comp_mechanical_vs_magnetic_vs_optical_tracking",
        "title": "Mechanical vs Magnetic vs Optical Tracking",
        "table": [
            [
                "**Feature**",
                "**Mechanical**",
                "**Magnetic**",
                "**Optical**"
            ],
            [
                "**Parts**",
                "Six-axis arm",
                "Source and receiver",
                "Two or three cameras, markers"
            ],
            [
                "**Accuracy**",
                "High",
                "Lost near metal",
                "High"
            ],
            [
                "**Main limit**",
                "One instrument at a time",
                "Drill motors",
                "Line of sight"
            ],
            [
                "**Fit for CAIS**",
                "Less desirable",
                "Impractical",
                "Preferred"
            ]
        ]
    },
    {
        "id": "comp_side_viewer_vs_augmented_reality",
        "title": "Side Viewer vs Augmented Reality",
        "table": [
            [
                "**Feature**",
                "**Side viewer**",
                "**Augmented reality**"
            ],
            [
                "**Image**",
                "2D",
                "3D over the field"
            ],
            [
                "**Eyes on the field**",
                "No",
                "Yes"
            ],
            [
                "**Learning**",
                "Slower",
                "Faster, more natural"
            ],
            [
                "**Accuracy**",
                "Same",
                "Same"
            ],
            [
                "**Weak point**",
                "Looking away",
                "Calibration, headset stability"
            ]
        ]
    },
    {
        "id": "comp_axial_vs_nonaxial_implant_loading",
        "title": "Axial vs Nonaxial Implant Loading",
        "table": [
            [
                "**Feature**",
                "**Axial**",
                "**Nonaxial**"
            ],
            [
                "**Direction**",
                "Down the long axis",
                "At an angle, important from 20 degrees"
            ],
            [
                "**Stress**",
                "Better tolerated",
                "Concentrated at the neck"
            ],
            [
                "**Result**",
                "Bone maintained",
                "Resorption, higher failure"
            ]
        ]
    },
    {
        "id": "comp_mechanical_vs_biologic_overload_failure",
        "title": "Mechanical vs Biologic Overload Failure",
        "table": [
            [
                "**Feature**",
                "**Mechanical**",
                "**Biologic**"
            ],
            [
                "**What fails**",
                "Screw, component, implant",
                "Bone-implant contact"
            ],
            [
                "**Sign**",
                "Loosening, bending, fracture",
                "Progressive bone loss"
            ],
            [
                "**Worst outcome**",
                "Implant fracture",
                "Loss of osseointegration"
            ]
        ]
    },
    {
        "id": "comp_implant_assisted_overdenture_vs_implant_supported_fixed_prosthesis",
        "title": "Implant-Assisted Overdenture vs Implant-Supported Fixed Prosthesis",
        "table": [
            [
                "**Feature**",
                "**Assisted overdenture**",
                "**Supported fixed**"
            ],
            [
                "**Load carried by**",
                "Denture-bearing tissue",
                "Implants"
            ],
            [
                "**Mandible: implants**",
                "Two",
                "Four, five or six"
            ],
            [
                "**Maxilla: implants**",
                "Four if palateless",
                "Six or more"
            ],
            [
                "**Lip support**",
                "Good, from the flange",
                "Often lacking in the maxilla"
            ],
            [
                "**Hygiene, cost**",
                "Easier, lower",
                "Harder, higher"
            ],
            [
                "**Chewing**",
                "Good",
                "Only slightly better"
            ]
        ]
    },
    {
        "id": "comp_bar_and_clip_vs_individual_attachments",
        "title": "Bar and Clip vs Individual Attachments",
        "table": [
            [
                "**Feature**",
                "**Bar and clip**",
                "**Individual attachments**"
            ],
            [
                "**Connection**",
                "Two implants joined",
                "Each implant alone"
            ],
            [
                "**Example**",
                "Hader clip",
                "Ball attachment"
            ],
            [
                "**Parallel implants**",
                "Not stressed",
                "Essential"
            ],
            [
                "**Simplicity**",
                "More parts",
                "Simple"
            ]
        ]
    },
    {
        "id": "comp_rigid_vs_nonrigid_tooth_implant_connection",
        "title": "Rigid vs Nonrigid Tooth-Implant Connection",
        "table": [
            [
                "**Feature**",
                "**Rigid**",
                "**Nonrigid or semirigid**"
            ],
            [
                "**Method**",
                "Screw-retained attachment, cemented coping",
                "Semiprecision attachment"
            ],
            [
                "**Tooth intrusion**",
                "Prevented",
                "Increased"
            ],
            [
                "**Screw loosening**",
                "Much reduced",
                "More"
            ],
            [
                "**Advice**",
                "Only if connection is unavoidable",
                "Avoid"
            ]
        ]
    },
    {
        "id": "comp_implant_vs_three_unit_bridge_for_a_missing_first_molar",
        "title": "Implant vs Three-Unit Bridge for a Missing First Molar",
        "table": [
            [
                "**Feature**",
                "**Single implant**",
                "**Three-unit bridge**"
            ],
            [
                "**Best when neighbors are**",
                "Sound or lightly restored",
                "Heavily restored"
            ],
            [
                "**Tooth reduction**",
                "None",
                "Both abutments"
            ],
            [
                "**Key point**",
                "Wide diameter",
                "Suitable abutments"
            ]
        ]
    },
    {
        "id": "comp_implant_success_vs_implant_survival",
        "title": "Implant Success vs Implant Survival",
        "table": [
            [
                "**Feature**",
                "**Success**",
                "**Survival**"
            ],
            [
                "**Meaning**",
                "All four criteria met",
                "Implant still in place"
            ],
            [
                "**Signs or symptoms**",
                "None",
                "Ignored"
            ],
            [
                "**Sleeper implant**",
                "Not a success",
                "Counts as surviving"
            ],
            [
                "**Rate**",
                "About 61% by strict criteria",
                "Higher"
            ]
        ]
    },
    {
        "id": "comp_hypoesthesia_vs_hyperesthesia",
        "title": "Hypoesthesia vs Hyperesthesia",
        "table": [
            [
                "**Feature**",
                "**Hypoesthesia**",
                "**Hyperesthesia**"
            ],
            [
                "**Sensation**",
                "Impaired",
                "Minimal or no impairment"
            ],
            [
                "**Pain**",
                "Sometimes phantom pain",
                "Always the main feature"
            ],
            [
                "**Predicts recovery?**",
                "No",
                "No"
            ]
        ]
    },
    {
        "id": "comp_peri_implant_mucositis_vs_peri_implantitis",
        "title": "Peri-implant Mucositis vs Peri-implantitis",
        "table": [
            [
                "**Feature**",
                "**Mucositis**",
                "**Peri-implantitis**"
            ],
            [
                "**Tissue involved**",
                "Soft tissue only",
                "Soft tissue and bone"
            ],
            [
                "**Bone loss**",
                "None",
                "Progressive, trough-shaped"
            ],
            [
                "**Mobility**",
                "None",
                "Only in late stages"
            ],
            [
                "**Tooth counterpart (Extra)**",
                "Gingivitis",
                "Periodontitis"
            ]
        ]
    },
    {
        "id": "comp_soft_tissue_support_tooth_vs_implant",
        "title": "Soft Tissue Support: Tooth vs Implant",
        "table": [
            [
                "**Feature**",
                "**Tooth**",
                "**Implant**"
            ],
            [
                "**Supracrestal fibers**",
                "Insert into cementum",
                "None insert"
            ],
            [
                "**Support comes from**",
                "Fibers and bone",
                "Bone only"
            ],
            [
                "**Tissue height**",
                "Far above the crest",
                "About 3 to 4 mm at most"
            ],
            [
                "**After bone loss**",
                "May be held up",
                "Recession often follows"
            ]
        ]
    },
    {
        "id": "comp_early_vs_late_implant_failure",
        "title": "Early vs Late Implant Failure",
        "table": [
            [
                "**Feature**",
                "**Early**",
                "**Late**"
            ],
            [
                "**Time**",
                "Before restoration",
                "After restoration"
            ],
            [
                "**Osseointegration**",
                "Not achieved or weak",
                "Achieved, then lost"
            ],
            [
                "**Main causes**",
                "Site preparation, contamination, instability, premature load",
                "Overload, infection"
            ]
        ]
    },
    {
        "id": "comp_screw_loosening_vs_implant_fracture",
        "title": "Screw Loosening vs Implant Fracture",
        "table": [
            [
                "**Feature**",
                "**Screw loosening**",
                "**Implant fracture**"
            ],
            [
                "**Frequency**",
                "Common",
                "Uncommon"
            ],
            [
                "**Treatment**",
                "Retighten and correct load",
                "Remove the implant"
            ],
            [
                "**Result**",
                "Usually saved",
                "Implant lost, large defect"
            ]
        ]
    },
    {
        "id": "comp_recall_visit_ccp_vs_ecp",
        "title": "Recall Visit: CCP vs ECP",
        "table": [
            [
                "**Part**",
                "**CCP Reference**",
                "**ECP Reference**"
            ],
            [
                "**Examination**",
                "14 minutes",
                "7 minutes"
            ],
            [
                "**Treatment**",
                "36 minutes",
                "35 minutes"
            ],
            [
                "**Report and schedule**",
                "10 minutes",
                "No time given"
            ],
            [
                "**First recall**",
                "3-month interval",
                "2-4 weeks, then 3 months after 3 or 4 sessions"
            ]
        ]
    },
    {
        "id": "comp_incorrect_vs_correct_sequence_of_phases",
        "title": "Incorrect vs Correct Sequence of Phases",
        "table": [
            [
                "**Feature**",
                "**Incorrect**",
                "**Correct**"
            ],
            [
                "**Maintenance begins**",
                "After Phase III",
                "After Phase I re-evaluation"
            ],
            [
                "**Surgery and restorations**",
                "Before maintenance",
                "During maintenance"
            ],
            [
                "**Effect**",
                "Phase I result may be lost",
                "Phase I result is held"
            ]
        ]
    },
    {
        "id": "comp_merin_class_a_vs_b_vs_c",
        "title": "Merin Class A vs B vs C",
        "table": [
            [
                "**Feature**",
                "**A**",
                "**B**",
                "**C**"
            ],
            [
                "**Result of therapy**",
                "Excellent",
                "Generally good",
                "Generally poor"
            ],
            [
                "**Remaining pockets**",
                "None",
                "Some",
                "Many"
            ],
            [
                "**Teeth under 50% bone**",
                "None",
                "Some",
                "Many"
            ],
            [
                "**Recall**",
                "6 months to 1 year",
                "3-4 months",
                "1-3 months"
            ],
            [
                "**Maintained by**",
                "General dentist",
                "Alternate",
                "Specialist"
            ]
        ]
    },
    {
        "id": "comp_mobility_from_inflammation_vs_occlusal_trauma_at_recall",
        "title": "Mobility from Inflammation vs Occlusal Trauma at Recall",
        "table": [
            [
                "**Feature**",
                "**Inflammation**",
                "**Occlusal trauma**"
            ],
            [
                "**Pocket depth**",
                "May increase",
                "No change"
            ],
            [
                "**Radiograph**",
                "May show bone loss",
                "No change"
            ],
            [
                "**Look for**",
                "Plaque, calculus, poor margins",
                "Interference, bruxism, high filling"
            ]
        ]
    },
    {
        "id": "comp_maintenance_natural_tooth_vs_implant",
        "title": "Maintenance: Natural Tooth vs Implant",
        "table": [
            [
                "**Feature**",
                "**Tooth**",
                "**Implant**"
            ],
            [
                "**Calculus removal**",
                "Metal and ultrasonic tips allowed (Extra)",
                "Plastic or gold-plated only"
            ],
            [
                "**Fluoride**",
                "Allowed (Extra)",
                "Acidic type avoided"
            ],
            [
                "**Paste**",
                "Usual prophylaxis paste (Extra)",
                "Nonabrasive"
            ]
        ]
    },
    {
        "id": "comp_norwegian_vs_sri_lankan_study_groups",
        "title": "Norwegian vs Sri Lankan Study Groups",
        "table": [
            [
                "**Feature**",
                "**Norway**",
                "**Sri Lanka**"
            ],
            [
                "**Care**",
                "Maximum conventional care",
                "None"
            ],
            [
                "**Mean loss near 40**",
                "Just above 1.5 mm",
                "4.50 mm"
            ],
            [
                "**Interproximal loss per year**",
                "0.08 mm",
                "0.30 mm"
            ],
            [
                "**Shows**",
                "Effect of care",
                "Natural history"
            ]
        ]
    },
    {
        "id": "comp_rapid_vs_moderate_vs_no_progression",
        "title": "Rapid vs Moderate vs No Progression",
        "table": [
            [
                "**Feature**",
                "**Rapid**",
                "**Moderate**",
                "**None**"
            ],
            [
                "**Share**",
                "8%",
                "81%",
                "11%"
            ],
            [
                "**Loss at 35**",
                "9 mm",
                "4 mm",
                "Under 1 mm"
            ],
            [
                "**Loss at 45**",
                "13 mm",
                "7 mm",
                "Not given"
            ]
        ]
    },
    {
        "id": "comp_treated_vs_untreated_periodontitis",
        "title": "Treated vs Untreated Periodontitis",
        "table": [
            [
                "**Feature**",
                "**Treated and maintained**",
                "**Untreated**"
            ],
            [
                "**Teeth lost per 10 years**",
                "0.72 to 1.6",
                "5 to 16"
            ],
            [
                "**Sites progressing per year**",
                "0.1% to 0.8%",
                "1.9% to 3.2%"
            ],
            [
                "**Pockets**",
                "Stay shallow",
                "Deepen"
            ]
        ]
    },
    {
        "id": "comp_well_maintained_vs_downhill_vs_extreme_downhill",
        "title": "Well Maintained vs Downhill vs Extreme Downhill",
        "table": [
            [
                "**Feature**",
                "**Well maintained**",
                "**Downhill**",
                "**Extreme downhill**"
            ],
            [
                "**Share (Goldman)**",
                "62%",
                "28%",
                "10%"
            ],
            [
                "**Teeth per 10 years**",
                "0.45",
                "2.6",
                "6.4"
            ],
            [
                "**Teeth lost (Hirschfeld)**",
                "Fewer than 3",
                "4-9",
                "10-23"
            ]
        ]
    }
]

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_perio_col",
        "title": "Interdental Col",
        "clue": "Valley-like depression between the facial and lingual papillae beneath a broad posterior contact, covered by thin nonkeratinized epithelium.",
        "diagnosis": "Gingival col.",
        "viva_pearl": "Most frequent site of periodontal disease initiation; absent when there is a diastema (CCP p88; ECP p30)."
    },
    {
        "id": "spot_perio_je",
        "title": "Epithelium Lacking K4, K13, K6 and K16",
        "clue": "Nonkeratinized epithelium with wide intercellular spaces, heavy PMN traffic and the fastest turnover.",
        "diagnosis": "Junctional epithelium (expresses K5, K14, K19).",
        "viva_pearl": "Internal basal lamina has laminin and no type IV collagen (CCP p94)."
    },
    {
        "id": "spot_perio_ankylosis",
        "title": "Metallic Percussion Note",
        "clue": "Tooth with absent mobility, infraocclusion and an obliterated PDL space.",
        "diagnosis": "Ankylosis (fusion of cementum and alveolar bone).",
        "viva_pearl": "Signs are reliable when at least 20% of the root surface is involved; implants behave like ankylosed teeth (CCP p119)."
    },
    {
        "id": "spot_perio_cej",
        "title": "Cervical Sensitivity after Recession",
        "clue": "Enamel and cementum fail to meet at the CEJ and dentin is exposed.",
        "diagnosis": "CEJ gap configuration (5-10%).",
        "viva_pearl": "Overlap 60-65% is the most common; butt joint 30% (CCP p116; ECP p59)."
    },
    {
        "id": "spot_perio_fenestration",
        "title": "Window in the Facial Bone",
        "clue": "Isolated oval root exposure covered by periosteum and gingiva with intact crestal bone.",
        "diagnosis": "Fenestration (a V-shaped loss through the crest would be a dehiscence).",
        "viva_pearl": "About 20% of teeth, facial, anterior and often bilateral (CCP p124-p125)."
    },
    {
        "id": "spot_perio_periotron",
        "title": "Digital Reading from a Wet Paper Strip",
        "clue": "An electronic transducer gives a digital readout from the wetness of a blotter strip taken from the sulcus.",
        "diagnosis": "Periotron (Harco Electronics) measuring GCF volume.",
        "viva_pearl": "No significant difference from the ninhydrin method in vitro; readings 81-200 match gingival index 3 (CCP p385; ECP p191)."
    },
    {
        "id": "spot_perio_established_lesion",
        "title": "Bluish Hue on Reddened Gingiva",
        "clue": "Gingivitis of 2-3 weeks with engorged vessels, impaired venous return and plasma cells crowding the connective tissue.",
        "diagnosis": "Stage III, the established lesion of gingivitis.",
        "viva_pearl": "Localized anoxemia causes the bluish hue; B cells are mainly IgG1 and IgG3 (CCP p399)."
    },
    {
        "id": "spot_perio_burtonian_line",
        "title": "Bluish Red Line Along the Gingival Margin",
        "clue": "Deep blue linear pigmentation following the margin of inflamed gingiva in a worker exposed to a heavy metal.",
        "diagnosis": "Lead line (Burtonian line).",
        "viva_pearl": "Perivascular precipitation of metallic sulfides only where inflammation increases vessel permeability; treat the inflammation (CCP p406; ECP p207)."
    },
    {
        "id": "spot_perio_stillman_cleft",
        "title": "Apostrophe-Shaped Indentation of the Margin",
        "clue": "Narrow triangular recession on the facial surface that broadens apically toward the mucogingival junction.",
        "diagnosis": "Stillman's cleft.",
        "viva_pearl": "Simple or compound; once blamed on occlusal trauma, now considered inflammatory (CCP p410; ECP p209)."
    },
    {
        "id": "spot_perio_phenytoin_overgrowth",
        "title": "Mulberry-Shaped Pale Pink Gingiva in an Epileptic",
        "clue": "Firm, minutely lobulated, non-bleeding enlargement projecting from beneath the margin with a linear groove, absent in edentulous spaces.",
        "diagnosis": "Phenytoin-induced gingival enlargement.",
        "viva_pearl": "About 50% of patients (3-84.5%); recurs after surgery while the drug continues (CCP p416-p417)."
    },
    {
        "id": "spot_perio_pregnancy_tumor",
        "title": "Mushroomlike Magenta Interdental Mass in the Fifth Month of Pregnancy",
        "clue": "Flattened spherical mass with deep-red pinpoint markings, painless, sessile or pedunculated.",
        "diagnosis": "Pregnancy tumor (angiogranuloma).",
        "viva_pearl": "Not a neoplasm; 1.8-5%; excise postpartum if possible (CCP p420-p421; ECP p220)."
    },
    {
        "id": "spot_perio_leukemic_enlargement",
        "title": "Bluish Red Friable Gingiva with Spontaneous Bleeding",
        "clue": "Generalized enlargement that bleeds on slight irritation with necrotic ulceration at the tooth junction in a febrile patient.",
        "diagnosis": "Leukemic gingival enlargement (acute leukemia).",
        "viva_pearl": "Dense immature leukocyte infiltrate; extract hopeless teeth 10 days before chemotherapy (CCP p423; ECP p224)."
    },
    {
        "id": "spot_perio_nug",
        "title": "Punched-Out Papillae with Gray Slough and Fetid Breath",
        "clue": "Student during examinations, smoker, with gnawing pain, metallic taste and spontaneous gingival bleeding.",
        "diagnosis": "Necrotizing ulcerative gingivitis (NUG).",
        "viva_pearl": "Horning and Cohen stage 1 in 93%; no subgingival scaling at the first visit (CCP p432; ECP p233)."
    },
    {
        "id": "spot_perio_primary_herpes",
        "title": "Febrile Child with Diffuse Red Gingiva and Gray Vesicles",
        "clue": "Four-year-old refusing food, vesicles on gingiva, tongue and lips rupturing into haloed ulcers.",
        "diagnosis": "Primary herpetic gingivostomatitis (HSV-1).",
        "viva_pearl": "Course 7-10 days without scarring; contagious; Tzanck smear (CCP p438-p440)."
    },
    {
        "id": "spot_perio_pericoronitis",
        "title": "Swollen Flap over a Lower Third Molar with Trismus",
        "clue": "Red, suppurating, tender operculum, pain to the ear, cheek swelling at the angle and fever.",
        "diagnosis": "Acute pericoronitis.",
        "viva_pearl": "Flush, reflect and clean; hourly warm salt rinses; decide retention at the next visit (CCP p441; ECP p237)."
    },
    {
        "id": "spot_perio_eruption_cyst",
        "title": "Bluish Swelling over an Erupting First Molar",
        "clue": "Six-year-old with a soft, bluish, sometimes blood-filled gingival swelling where a permanent tooth is about to erupt.",
        "diagnosis": "Eruption cyst.",
        "viva_pearl": "Common over lower incisors and first molars; most resolve; marsupialize if painful or interfering with occlusion (CCP p445)."
    },
    {
        "id": "spot_perio_papillon_lefevre",
        "title": "Hyperkeratotic Palms and Loose Primary Teeth at Age Four",
        "clue": "Child with palmoplantar hyperkeratosis and severe periodontal destruction, losing primary teeth early.",
        "diagnosis": "Papillon-Lefevre syndrome.",
        "viva_pearl": "Autosomal recessive; primary teeth lost by 5-6 years and permanent teeth within a few years (ECP p246)."
    },
    {
        "id": "spot_perio_desquamative_gingivitis",
        "title": "Fiery Red Peeling Attached Gingiva in a 45-Year-Old Woman",
        "clue": "Band-like desquamation of buccal anterior attached gingiva, soreness with spicy food, positive Nikolsky's sign.",
        "diagnosis": "Chronic desquamative gingivitis (likely mucous membrane pemphigoid or pemphigus; LP if white striae).",
        "viva_pearl": "A clinical term, not a diagnosis: perilesional biopsy for H&E and DIF (CCP p452)."
    },
    {
        "id": "spot_perio_symblepharon",
        "title": "Eyelid Adherent to the Eyeball with Desquamative Gingivitis",
        "clue": "Older woman with gingival erosions, thick-roofed oral bullae and conjunctival scarring.",
        "diagnosis": "Mucous membrane (cicatricial) pemphigoid.",
        "viva_pearl": "Refer to an ophthalmologist; systemic steroids when eyes are involved (CCP p460-p461)."
    },
    {
        "id": "spot_perio_pocket_bone_probe",
        "title": "Hard Resistance on Lateral Probing in a Deep Interproximal Site",
        "clue": "Probe passes beyond the CEJ and meets hard tissue when pressed laterally; radiograph shows an angular defect.",
        "diagnosis": "Intrabony (infrabony) pocket.",
        "viva_pearl": "Base apical to the crest; vertical loss; oblique transseptal fibers; only infrabony pockets respond to regenerative procedures (CCP p486-p488; ECP p262)."
    },
    {
        "id": "spot_perio_fibrotic_wall_ulcer",
        "title": "Pink Firm Pocket Wall That Bleeds on Probing",
        "clue": "Outer gingiva looks healthy and fibrotic, but probing is painful and bleeds.",
        "diagnosis": "Fibrotic pocket wall with ulcerated, inflamed inner lining.",
        "viva_pearl": "Fibrous tissue walls off the inner inflammation; severe degeneration lies next to the tooth (CCP p481)."
    },
    {
        "id": "spot_perio_root_caries_pocket",
        "title": "Toothache with No Coronal Decay in a Periodontitis Patient",
        "clue": "Exposed root has a yellowish leathery area on probing; patient reports sensitivity to sweets.",
        "diagnosis": "Active root caries of exposed cementum.",
        "viva_pearl": "Actinomyces viscosus dominant; remove necrotic cementum by scaling and root planing until firm surface (CCP p484)."
    },
    {
        "id": "spot_perio_lateral_abscess",
        "title": "Tender Swelling Along a Root After Incomplete Calculus Removal",
        "clue": "Pocket orifice has shrunk shut after scaling; localized pus and a sinus through bone.",
        "diagnosis": "Periodontal (lateral or parietal) abscess.",
        "viva_pearl": "Incomplete calculus removal seals the orifice; drains through a fistula to become chronic (CCP p488-p489)."
    },
    {
        "id": "spot_perio_silk_ligature",
        "title": "Confined Gingivitis Turned Destructive by a Ligature",
        "clue": "Silk ligature tied round the neck of the tooth: ulcerated sulcular epithelium, PMNs replace plasma cells, osteoclasts at the crest.",
        "diagnosis": "Experimental progression of gingivitis to periodontitis (Heijl et al.).",
        "viva_pearl": "Recurring acute episodes may explain progressive bone loss (CCP p493)."
    },
    {
        "id": "spot_perio_hemiseptum",
        "title": "One-Wall Vertical Defect Seen at Flap Surgery",
        "clue": "Trough beside the root with a single remaining osseous wall.",
        "diagnosis": "Hemiseptum (one-wall defect).",
        "viva_pearl": "Surgical exposure is the only sure way to see defect form; walls predict repair (CCP p500; ECP p276-p277)."
    },
    {
        "id": "spot_perio_crater",
        "title": "Concavity in the Interdental Crest Between Lower Molars",
        "clue": "Facial and lingual walls of equal height enclose a bowl-shaped defect.",
        "diagnosis": "Osseous crater.",
        "viva_pearl": "35.2% of all defects, 62% of mandibular, twice as common posteriorly (CCP p502)."
    },
    {
        "id": "spot_perio_furcation_iii",
        "title": "Probe Passes Through Between the Roots of a Lower Molar",
        "clue": "Probe moves from buccal to lingual through the furcation, gingiva not receded.",
        "diagnosis": "Grade III furcation involvement (grade IV if the furcation is exposed by recession).",
        "viva_pearl": "No unique pathology: a phase of rootward pocket extension (CCP p503)."
    },
    {
        "id": "spot_perio_high_filling_tfo",
        "title": "Sore Tooth Two Days After a New Filling",
        "clue": "Tenderness on percussion and slightly increased mobility; healthy gingiva and normal bone height; filling high on biting.",
        "diagnosis": "Acute primary trauma from occlusion.",
        "viva_pearl": "Heals if the force is dissipated or the restoration corrected; no attachment loss or pocket (CCP p508)."
    },
    {
        "id": "spot_perio_widened_pdl",
        "title": "Widened PDL Space with Thickened Lamina Dura on a Mobile Tooth",
        "clue": "Radiograph shows widened PDL space, thick lamina dura laterally and at the apex and bifurcation; vertical rather than horizontal septal loss.",
        "diagnosis": "Radiographic signs of trauma from occlusion.",
        "viva_pearl": "May be a favorable strengthening response; also radiolucency, condensation and root resorption (CCP p514; ECP p137)."
    },
    {
        "id": "spot_perio_buttressing_lipping",
        "title": "Shelflike Thickening of the Alveolar Margin",
        "clue": "Facial and lingual margin thickened in a ledge after chronic occlusal overload.",
        "diagnosis": "Peripheral buttressing bone formation (lipping).",
        "viva_pearl": "Reparative response; central buttressing is endosteal and shrinks marrow spaces (CCP p511)."
    },
    {
        "id": "spot_perio_zone_codestruction",
        "title": "Angular Defect with Infrabony Pocket at a Traumatized Tooth",
        "clue": "Inflammation passes from the gingiva directly into the PDL below the transseptal fibers.",
        "diagnosis": "Zone of co-destruction (Glickman); Waerhaug disputed the role of trauma.",
        "viva_pearl": "Zone of irritation: gingiva only; co-destruction: PDL, cementum, bone (ECP p139-p140)."
    },
    {
        "id": "spot_perio_lost_first_molar",
        "title": "Flared, Extruded Upper Incisors with Spaces After an Unreplaced Lower First Molar",
        "clue": "Tilted second and third molars, distal premolars, lingual lower incisors, deep overbite, diastemata.",
        "diagnosis": "Pathologic migration after failure to replace the first molar.",
        "viva_pearl": "Contact disturbance leads to food impaction, pockets, bone loss and mobility (CCP p516-p517)."
    },
    {
        "id": "spot_perio_tmj_click",
        "title": "Click on Opening and Closing of the Jaw",
        "clue": "Joint sound on opening, and again on closing; no locking.",
        "diagnosis": "Reciprocal click: anterior disc displacement that reduces on opening.",
        "viva_pearl": "Disc displaces most often anteromedially; closed lock is displacement without reduction (CCP p524)."
    },
    {
        "id": "spot_perio_taut_band",
        "title": "Taut Tender Band in the Masseter Referring Pain to a Tooth",
        "clue": "Palpation reveals a taut band; pain is reproduced at a tooth with no dental cause.",
        "diagnosis": "Regional myofascial pain (trigger point myalgia).",
        "viva_pearl": "Diagnostic local anesthetic injection identifies trigger point pain and referral (CCP p526, p528)."
    },
    {
        "id": "spot_perio_open_lock",
        "title": "Patient Cannot Close After a Wide Yawn",
        "clue": "Condyles lie beyond the eminentia; discs trapped posteriorly.",
        "diagnosis": "Hypermobility with the mandible locked open.",
        "viva_pearl": "Subluxation often self-reduces; the combined steepness of disc and eminentia prevents reduction here (CCP p525)."
    },
    {
        "id": "spot_perio_smoker_generalized",
        "title": "Generalized Horizontal Bone Loss with Little Inflammation in a Heavy Smoker",
        "clue": "Minimal plaque and gingival inflammation, negligible bleeding on probing, spacing of incisors, molars already lost with furcation involvement.",
        "diagnosis": "Generalized chronic periodontitis modified by smoking.",
        "viva_pearl": "Smokers show more loss, more furcation involvement, deeper pockets and less bleeding on probing (CCP p536, p538)."
    },
    {
        "id": "spot_perio_localized_angular",
        "title": "Vertical Angular Defect Distal to the Maxillary First Molar",
        "clue": "Good plaque control elsewhere; angular bone loss distal to one molar with a distobuccal furcation defect at surgery.",
        "diagnosis": "Localized chronic periodontitis with vertical bone loss.",
        "viva_pearl": "Localized means under 30% of sites; vertical loss goes with angular defects and intrabony pockets (CCP p536)."
    },
    {
        "id": "spot_nup_craters",
        "title": "Necrotic Papillae with Interdental Craters",
        "clue": "Punched-out painful papillae with recession and deep craters, but shallow probing.",
        "diagnosis": "Necrotizing ulcerative periodontitis.",
        "viva_pearl": "Ascertain HIV status in every patient with NUP (CCP p543)."
    },
    {
        "id": "spot_papillon_lefevre",
        "title": "Child with Hyperkeratotic Palms and Early Tooth Loss",
        "clue": "Hyperkeratosis of palms, soles, knees and elbows; primary teeth lost by 5 or 6 years.",
        "diagnosis": "Papillon-Lefevre syndrome.",
        "viva_pearl": "Autosomal recessive; triad with calcification of dura (ECP p295)."
    },
    {
        "id": "spot_lap_arc",
        "title": "Arc-Shaped Bone Loss at the First Molar",
        "clue": "Teenager with vertical loss from the distal of the second premolar to the mesial of the second molar, on both sides.",
        "diagnosis": "Localized aggressive periodontitis.",
        "viva_pearl": "Bilateral symmetry gives the mirror-image pattern (ECP p286)."
    },
    {
        "id": "spot_gap_fiery",
        "title": "Fiery Red Proliferating Gingiva in a Young Adult",
        "clue": "Ulcerated, spontaneously bleeding tissue with suppuration and generalized bone loss under age 30.",
        "diagnosis": "Generalized aggressive periodontitis in the destructive stage.",
        "viva_pearl": "In quiescence the tissue is pink although deep pockets remain (CCP p549)."
    },
    {
        "id": "spot_lge",
        "title": "Red Marginal Line in a Clean Mouth",
        "clue": "Linear erythema with punctate spread and easy bleeding, little plaque, no ulceration or attachment loss.",
        "diagnosis": "Linear gingival erythema.",
        "viva_pearl": "If it persists after therapy, suspect Candida (CCP p568)."
    },
    {
        "id": "spot_ohl",
        "title": "Corrugated White Tongue Borders",
        "clue": "Bilateral vertical white striations on the lateral tongue that do not rub off.",
        "diagnosis": "Oral hairy leukoplakia.",
        "viva_pearl": "Biopsy suggestive of it should dictate HIV testing (CCP p560)."
    },
    {
        "id": "spot_ks_palate",
        "title": "Purple Macules on the Palate",
        "clue": "Painless brown, blue or purple macules or nodules on palate and gingiva.",
        "diagnosis": "Kaposi's sarcoma.",
        "viva_pearl": "Exclude bacillary angiomatosis by biopsy (CCP p563-p564)."
    },
    {
        "id": "spot_evidence_pyramid",
        "title": "Evidence Pyramid",
        "clue": "Triangle with in vitro research at the base and systematic reviews at the top.",
        "diagnosis": "Levels of clinical evidence.",
        "viva_pearl": "Ranked by ability to control bias and demonstrate cause and effect (CCP p56)."
    },
    {
        "id": "spot_two_by_two",
        "title": "Two-by-Two Table",
        "clue": "Cells a, b, c and d with rows for exposure and columns for failure and success.",
        "diagnosis": "Table for calculating the odds ratio (ad/bc).",
        "viva_pearl": "An odds ratio of 1 means no association (CCP p68)."
    },
    {
        "id": "spot_confounding_triangle",
        "title": "Triangle with a Third Variable above Exposure and Endpoint",
        "clue": "The third variable is associated with the exposure and causally linked to the endpoint.",
        "diagnosis": "Confounding.",
        "viva_pearl": "Smoking is the classic example (CCP p69)."
    },
    {
        "id": "spot_isolated_pocket_fracture",
        "title": "Isolated Deep Pocket on One Tooth",
        "clue": "Mobile lower second bicuspid with a 5 to 6 mm pocket and vertical defect; all other sites 3 mm or less.",
        "diagnosis": "Root fracture (working diagnosis), not periodontal disease.",
        "viva_pearl": "Weigh evidence and experience against patient preference before extraction (CCP p81)."
    },
    {
        "id": "spot_worn_incisors_no_recession",
        "title": "Worn Lower Incisors without Recession",
        "clue": "72-year-old, marked incisal wear, gingival margin migrated coronally with the teeth, no periodontitis.",
        "diagnosis": "Overeruption with coronal migration of the gingiva; increased attached gingiva.",
        "viva_pearl": "Recession is not inevitable with age (CCP p135)."
    },
    {
        "id": "spot_palatogingival_groove",
        "title": "Groove on the Palatal of a Maxillary Incisor",
        "clue": "Developmental groove running from the cingulum onto the root with a localized pocket.",
        "diagnosis": "Palatogingival groove: a tooth anatomic factor.",
        "viva_pearl": "Seen in 8.5% of individuals (CCP p148)."
    },
    {
        "id": "spot_deep_pocket_apex",
        "title": "Localized Deep Pocket to the Apex",
        "clue": "Single deep pocket extending to the apex of a tooth with a periapical lesion.",
        "diagnosis": "Endodontic-periodontal lesion.",
        "viva_pearl": "Control the endodontic infection first (CCP p147)."
    },
    {
        "id": "spot_ramfjord_teeth",
        "title": "Chart with Teeth 16, 21, 24, 36, 41, 44 Marked",
        "clue": "Six teeth marked on a charting form.",
        "diagnosis": "Ramfjord teeth, used in the periodontal disease index.",
        "viva_pearl": "A missing tooth is not substituted (CCP p161)."
    },
    {
        "id": "spot_nidr_probe",
        "title": "Color-Coded Probe Graduated at 2 mm Intervals",
        "clue": "Markings at 2, 4, 6, 8, 10 and 12 mm.",
        "diagnosis": "NIDR probe.",
        "viva_pearl": "Inserted 2 mm and swept for the gingival bleeding assessment (CCP p156)."
    },
    {
        "id": "spot_overhanging_amalgam_bleeding",
        "title": "Overhanging Amalgam With Profuse Bleeding",
        "clue": "Rough, overcontoured proximal amalgam on a maxillary first molar; gentle probing gives extreme bleeding.",
        "diagnosis": "Plaque-retentive overhang with severe local inflammation.",
        "viva_pearl": "Correct it in step 3 of Phase I therapy; maximal healing is impossible while it remains (CCP p765-p766)."
    },
    {
        "id": "spot_five_mm_standard",
        "title": "Probe Reading 5 mm From the CEJ at Reevaluation",
        "clue": "Attachment loss of 5 mm, four weeks after scaling and root planing.",
        "diagnosis": "Candidate for referral by the 5-mm standard.",
        "viva_pearl": "Root about 13 mm, crest 2 mm below the pocket base, so about half the support remains (CCP p766)."
    },
    {
        "id": "spot_disclosed_two_tone_plaque",
        "title": "Teeth Stained Deep Violet and Pale Violet",
        "clue": "Two-tone disclosing dye on the cervical and proximal surfaces.",
        "diagnosis": "Deep violet is old plaque, pale violet is new plaque.",
        "viva_pearl": "Erythrosine FDC No. 3 is the common single dye (ECP p372-p373)."
    },
    {
        "id": "spot_cervical_abrasion_brushing",
        "title": "Wedge-Shaped Cervical Defects With Recession",
        "clue": "Defects on maxillary teeth, worse on the left side.",
        "diagnosis": "Toothbrush abrasion from vigorous horizontal brushing with an abrasive dentifrice.",
        "viva_pearl": "Cementum wears 35 times and dentin 25 times faster than enamel (CCP p771-p772)."
    },
    {
        "id": "spot_interdental_brush",
        "title": "Small Conical Brush on a Handle",
        "clue": "Bristles slightly wider than an open embrasure with exposed concave roots.",
        "diagnosis": "Interdental brush for a type 2 embrasure.",
        "viva_pearl": "More effective than floss on concave roots (CCP p777-p778)."
    },
    {
        "id": "spot_chlorhexidine_stain",
        "title": "Brown Stain on Teeth and Tongue",
        "clue": "Patient using a prescription mouth rinse twice daily.",
        "diagnosis": "Chlorhexidine staining.",
        "viva_pearl": "Reversible; altered taste is the other common effect (CCP p781)."
    },
    {
        "id": "spot_nabers_probe",
        "title": "Curved Blunt Instrument With Color Bands",
        "clue": "Curved, calibrated working end with bands at 3, 6, 9 and 12 mm.",
        "diagnosis": "Nabers probe, for furcation areas.",
        "viva_pearl": "Named in the ECP MCQ key for measuring furcations (CCP p790; ECP p361)."
    },
    {
        "id": "spot_gracey_wrong_edge",
        "title": "Flat Shiny Face of the Blade Visible",
        "clue": "Gracey curette adapted to a molar; the face of the blade can be seen.",
        "diagnosis": "The wrong cutting edge has been selected.",
        "viva_pearl": "With the correct outer edge only the back of the blade is visible (CCP p812)."
    },
    {
        "id": "spot_hoe_scaler",
        "title": "Blade Bent at 99 Degrees Touching the Root at Two Points",
        "clue": "Bowed blade with a 45-degree bevel.",
        "diagnosis": "Hoe scaler.",
        "viva_pearl": "Pull stroke; two-point contact prevents nicking (CCP p798-p799; ECP p345)."
    },
    {
        "id": "spot_dull_curette",
        "title": "Bright Line Along the Edge of a Curette",
        "clue": "Blade held under a light.",
        "diagnosis": "Dull instrument with a rounded cutting edge.",
        "viva_pearl": "A sharp edge has no surface to reflect light (CCP p827)."
    },
    {
        "id": "spot_broken_tip_magnet",
        "title": "Broken Tip Held by a Magnetized Instrument",
        "clue": "Metal fragment lifted from a deep pocket.",
        "diagnosis": "Schwartz Periotriever.",
        "viva_pearl": "Long blade for pockets, contra-angled tip for furcations (CCP p797-p798)."
    },
    {
        "id": "spot_paper_point_sampling",
        "title": "Paper Point in a Deep Pocket",
        "clue": "Endodontic paper point placed subgingivally before any instrumentation.",
        "diagnosis": "Microbial plaque sampling.",
        "viva_pearl": "Deepest pockets, supragingival plaque removed first, reduced transfer fluid (CCP p841)."
    },
    {
        "id": "spot_tetracycline_fiber",
        "title": "Fiber Packed Around a Tooth",
        "clue": "A 0.5-mm cord layered into the pocket.",
        "diagnosis": "Tetracycline-containing fiber (Actisite).",
        "viva_pearl": "Over 1300 micrograms/ml for 10 days, then removed (CCP p848)."
    },
    {
        "id": "spot_periochip",
        "title": "Small Rectangular Chip Held in Forceps",
        "clue": "Thin rectangular chip, 4.0 x 5.0 x 0.35 mm, for a 5 to 8 mm pocket.",
        "diagnosis": "Chlorhexidine chip (PerioChip).",
        "viva_pearl": "2.5 mg chlorhexidine gluconate; biodegrades in 7 to 10 days (CCP p849)."
    },
    {
        "id": "spot_arestin_syringe",
        "title": "Dry Powder Expressed From a Subgingival Tip",
        "clue": "Microspheres delivered into a pocket after root planing.",
        "diagnosis": "Minocycline microspheres (Arestin).",
        "viva_pearl": "2% minocycline, bioresorbable (CCP p848)."
    },
    {
        "id": "spot_sdd_smoker_case",
        "title": "Firm Pink Gingiva Three Months After Root Planing",
        "clue": "A smoker with 5 to 8 mm pockets now shows shrinkage and better tissue quality.",
        "diagnosis": "Response to root planing with subantimicrobial-dose doxycycline.",
        "viva_pearl": "Improved although smoking continued (CCP p864)."
    },
    {
        "id": "spot_nsaid_rebound",
        "title": "Bone Loss Accelerates After a Tablet Is Stopped",
        "clue": "Patient on a long-term daily antiinflammatory drug stops it; bone loss resumes or speeds up.",
        "diagnosis": "Rebound effect of NSAIDs.",
        "viva_pearl": "One reason NSAIDs are not indicated as host modulators (CCP p854-p855)."
    },
    {
        "id": "spot_bisphosphonate_necrosis",
        "title": "Exposed Necrotic Bone at an Extraction Site",
        "clue": "Patient treated for bone disease has a nonhealing socket.",
        "diagnosis": "Avascular necrosis of the jaw after bisphosphonate therapy.",
        "viva_pearl": "Long-term use is questioned for this reason (CCP p855-p856)."
    },
    {
        "id": "spot_metal_stack_insert",
        "title": "Insert With a Stack of Metal Strips",
        "clue": "The stack is seated into a water-cooled handpiece.",
        "diagnosis": "Magnetostrictive ultrasonic insert.",
        "viva_pearl": "Elliptic motion, four active surfaces; avoid with pacemakers (CCP p870, p873)."
    },
    {
        "id": "spot_paired_contra_angle_tips",
        "title": "Paired Slender Curved Ultrasonic Tips",
        "clue": "Right and left thin inserts beside a straight one.",
        "diagnosis": "Site-specific microultrasonic inserts.",
        "viva_pearl": "Low power; may be used even for exploration (CCP p871-p872)."
    },
    {
        "id": "spot_three_knob_unit",
        "title": "Ultrasonic Unit With Three Knobs",
        "clue": "Knobs labeled water, tuning and power.",
        "diagnosis": "Manual-tuned ultrasonic unit.",
        "viva_pearl": "The tuning knob lets the clinician set the frequency (CCP p869)."
    },
    {
        "id": "spot_side_port_cannula",
        "title": "Blunt Cannula With an Opening on Its Side",
        "clue": "Placed 1 to 3 mm into a pocket on a syringe.",
        "diagnosis": "Side-port cannula for professional irrigation.",
        "viva_pearl": "Lowest ejection-site pressure, same penetration as an end port (CCP p876)."
    },
    {
        "id": "spot_subgingival_rubber_tip",
        "title": "Soft Tapered Tip on a Pulsating Irrigator",
        "clue": "Placed slightly below the margin around an implant.",
        "diagnosis": "Site-specific subgingival irrigation tip.",
        "viva_pearl": "Reaches up to 90% of a 6-mm pocket (CCP p879, p882)."
    },
    {
        "id": "spot_jet_tip_impact_zone",
        "title": "Water Jet Striking the Tooth at the Margin",
        "clue": "Spray at the contact point with fluid entering the sulcus.",
        "diagnosis": "Impact and flushing zones of a standard jet tip.",
        "viva_pearl": "1200 pulsations per minute; about 50% penetration (CCP p878-p879)."
    },
    {
        "id": "spot_mylar_strip_contact",
        "title": "Thin Strip Held Between Closed Teeth",
        "clue": "Clinician tugs a clear strip while the patient closes and holds.",
        "diagnosis": "Mylar strip test for occlusal contact.",
        "viva_pearl": "Shows firm contact even when mobile teeth do not mark (CCP p888)."
    },
    {
        "id": "spot_maxillary_stabilization_appliance",
        "title": "Clear Hard Acrylic Covering the Maxillary Teeth and Palate",
        "clue": "Even marks on all posterior teeth, flat anterior guidance.",
        "diagnosis": "Maxillary interocclusal stabilization appliance.",
        "viva_pearl": "Reversible; palatal contact helps mobile teeth tighten (CCP p891-p892)."
    },
    {
        "id": "spot_wear_facets",
        "title": "Flat Shiny Facets on Several Teeth",
        "clue": "Accelerated wear with muscle tenderness.",
        "diagnosis": "Attrition from bruxism.",
        "viva_pearl": "Managed with a stabilization appliance, not by grinding (CCP p887-p888, p893)."
    },
    {
        "id": "spot_tipped_molar_hemiseptal",
        "title": "Molar Tipped Mesially Into an Edentulous Space",
        "clue": "Angular bone loss on the mesial side of the molar.",
        "diagnosis": "Hemiseptal osseous defect.",
        "viva_pearl": "Upright and erupt the tooth; avoid prior bone surgery (CCP p898-p899)."
    },
    {
        "id": "spot_open_gingival_embrasure",
        "title": "Dark Triangle Between the Central Incisors",
        "clue": "Papilla does not fill the space after alignment.",
        "diagnosis": "Open gingival embrasure.",
        "viva_pearl": "Radiograph first: divergent roots or triangular crowns (CCP p908-p910; ECP p506)."
    },
    {
        "id": "spot_hemisected_molar_coil_spring",
        "title": "Two Separated Root Fragments With a Coil Spring",
        "clue": "Mandibular molar with a former class III furcation.",
        "diagnosis": "Orthodontic separation of hemisected roots.",
        "viva_pearl": "About 7 or 8 mm can be opened (CCP p902)."
    },
    {
        "id": "spot_gutta_percha_tracing",
        "title": "Radiograph With a Gutta-Percha Point in a Sinus Tract",
        "clue": "The point passes through the furcation to the apex of the mesial root.",
        "diagnosis": "Endodontic origin of a furcation defect.",
        "viva_pearl": "Test vitality; root canal treatment resolves the tract (CCP p914, p916)."
    },
    {
        "id": "spot_halo_radiolucency",
        "title": "Thin Halo-Like Radiolucency Around a Post-Restored Root",
        "clue": "Pain on chewing and an isolated deep defect.",
        "diagnosis": "Vertical root fracture.",
        "viva_pearl": "Generally hopeless for that root (CCP p918-p919)."
    },
    {
        "id": "spot_combined_lesion_molar",
        "title": "Angular Defect Reaching the Apex of a Nonvital Molar",
        "clue": "Wide-based pocket meets an apical radiolucency.",
        "diagnosis": "True combined endo-perio lesion.",
        "viva_pearl": "Endodontics first, then treat the residual pocket (CCP p917)."
    },
    {
        "id": "spot_root_exposed_after_surgery",
        "title": "Root Exposed After Pocket Surgery",
        "clue": "Healthy 2 mm sulcus on a root surface below the cementoenamel junction.",
        "diagnosis": "Healthy sulcus without gain of attachment.",
        "viva_pearl": "The recession was caused by the disease and only uncovered by surgery (CCP p923)."
    },
    {
        "id": "spot_vicious_cycle_pocket",
        "title": "Circle of Plaque, Inflammation and Deepening",
        "clue": "Three linked stages feeding each other.",
        "diagnosis": "Vicious cycle of the periodontal pocket.",
        "viva_pearl": "Broken by reducing depth so the patient can clean (CCP p922-p923)."
    },
    {
        "id": "spot_coe_pak_tubes",
        "title": "Two Tubes of Paste, Mixed and Dropped in Water",
        "clue": "Equal lengths, one pink; rolled into two strips.",
        "diagnosis": "Coe-Pak noneugenol periodontal dressing.",
        "viva_pearl": "Loses tack in 2 to 3 minutes; worn for 1 week (CCP p931, p933)."
    },
    {
        "id": "spot_red_beads_under_pack",
        "title": "Red Beadlike Tissue at Pack Removal",
        "clue": "Small red protuberances on a gingivectomy wound at 1 week.",
        "diagnosis": "Granulation tissue over residual calculus.",
        "viva_pearl": "Remove the calculus as well, or it recurs (CCP p934)."
    },
    {
        "id": "spot_kirkland_knife",
        "title": "Kidney-Shaped Double-Ended Knife",
        "clue": "The whole periphery is sharp.",
        "diagnosis": "Kirkland gingivectomy knife.",
        "viva_pearl": "Interdental tissue is freed with the Orban knife (CCP p938)."
    },
    {
        "id": "spot_ochsenbein_chisel",
        "title": "Paired Chisels with a Notch on the Shank",
        "clue": "Semicircular indentation, cutting edges in opposite directions.",
        "diagnosis": "Ochsenbein chisels.",
        "viva_pearl": "Used with a push motion around the tooth (CCP p939)."
    },
    {
        "id": "spot_mental_foramen",
        "title": "Opening Below the Premolar Apices",
        "clue": "Buccal foramen facing upward and distally.",
        "diagnosis": "Mental foramen.",
        "viva_pearl": "Injury to its nerve causes slow-recovering lip paresthesia (CCP p942-p943)."
    },
    {
        "id": "spot_palatal_torus",
        "title": "Bony Swelling in the Midline of the Palate",
        "clue": "Hard, symptomless, midline.",
        "diagnosis": "Palatal torus.",
        "viva_pearl": "A normal variation; remove only if it hinders plaque control (CCP p945-p946)."
    },
    {
        "id": "spot_ludwigs_angina",
        "title": "Hard, Raised Floor of the Mouth with Neck Swelling",
        "clue": "Difficulty swallowing and breathing.",
        "diagnosis": "Ludwig's angina.",
        "viva_pearl": "Asphyxiation may follow edema of the neck and glottis (CCP p948)."
    },
    {
        "id": "spot_pocket_marker_points",
        "title": "Row of Pinpoint Bleeding on the Attached Gingiva",
        "clue": "Facial marks parallel to the margin, before a Kirkland incision.",
        "diagnosis": "Pocket marking for gingivectomy.",
        "viva_pearl": "Incise apical to the marks, at 45 degrees (CCP p953)."
    },
    {
        "id": "spot_fibrous_plateau",
        "title": "Broad Flat Shelf of Gingiva After Surgery",
        "clue": "Thick ledge at the tooth, collecting food.",
        "diagnosis": "Unbeveled gingivectomy incision.",
        "viva_pearl": "Delays physiologic contour and lets pockets recur (CCP p953)."
    },
    {
        "id": "spot_enap_incision",
        "title": "Inner Wall of the Pocket Cut with a Knife",
        "clue": "Internal bevel from the free margin to below the pocket.",
        "diagnosis": "Excisional new attachment procedure.",
        "viva_pearl": "U.S. Naval Dental Corps; keeps attached root fibers (CCP p951)."
    },
    {
        "id": "spot_drug_enlargement_transplant",
        "title": "Firm Overgrowth in a Kidney Transplant Patient",
        "clue": "Taking cyclosporine and nifedipine, more than six teeth involved.",
        "diagnosis": "Combined drug-associated gingival enlargement.",
        "viva_pearl": "Flap is preferred over a large area (CCP p960, p963)."
    },
    {
        "id": "spot_beadlike_masses",
        "title": "Red Beadlike Masses on a Healing Gingival Wound",
        "clue": "Granulomatous tissue some days after surgery.",
        "diagnosis": "Calculus fragment left on the root.",
        "viva_pearl": "Remove the tissue, then scale and plane (CCP p964)."
    },
    {
        "id": "spot_envelope_flap",
        "title": "Flap Raised with No Vertical Incisions",
        "clue": "Only horizontal incisions along the margin.",
        "diagnosis": "Envelope flap.",
        "viva_pearl": "Enough when access is good and no displacement is planned (CCP p970; ECP p404)."
    },
    {
        "id": "spot_vertical_incision_papilla",
        "title": "Releasing Cut Through the Middle of a Papilla",
        "clue": "Vertical incision splits the papilla.",
        "diagnosis": "Incorrect vertical incision.",
        "viva_pearl": "Place it at the line angle of the tooth (CCP p970; ECP p404)."
    },
    {
        "id": "spot_blanched_suture",
        "title": "White Tissue Around a Tight Suture",
        "clue": "Blanching beside the knot just after suturing.",
        "diagnosis": "Excessive suture tension.",
        "viva_pearl": "Leads to necrosis and loss of the suture (ECP p379)."
    },
    {
        "id": "spot_figure_eight_suture",
        "title": "Thread Visible Between Two Flap Edges",
        "clue": "Interdental suture with thread lying between buccal and lingual flaps.",
        "diagnosis": "Figure-eight suture.",
        "viva_pearl": "Used when flaps are not in close apposition (CCP p972)."
    },
    {
        "id": "spot_modified_widman_1974",
        "title": "Flap Returned to Its Original Position with Interrupted Sutures",
        "clue": "Incision within 1 mm of the margin, no vertical cuts, interproximal bone covered.",
        "diagnosis": "Modified Widman flap.",
        "viva_pearl": "Ramfjord and Nissle, 1974 (CCP p978; ECP p405)."
    },
    {
        "id": "spot_semilunar_papilla",
        "title": "Semilunar Cut on the Palatal Side of a Papilla",
        "clue": "Papilla reflected whole with the facial flap.",
        "diagnosis": "Papilla preservation flap.",
        "viva_pearl": "At least 5 mm from the papilla crest (CCP p985; ECP p405)."
    },
    {
        "id": "spot_distal_wedge",
        "title": "Two Parallel Incisions Behind the Last Molar",
        "clue": "Incisions joined by a short transversal cut over the tuberosity.",
        "diagnosis": "Distal molar surgery.",
        "viva_pearl": "The deeper the pocket, the wider apart they are (CCP p986; ECP p414)."
    },
    {
        "id": "spot_widows_peak",
        "title": "Bony Spikes at the Line Angles After Crater Reduction",
        "clue": "Interdental bone lies apical to facial bone, with sharp peaks beside the roots.",
        "diagnosis": "Widow's peaks in a reversed (negative) architecture.",
        "viva_pearl": "Remove them by gradualizing marginal bone, or the pocket can recur (CCP p993, p1000)."
    },
    {
        "id": "spot_osseous_chisels_files",
        "title": "Schluger and Sugarman Files Beside Ochsenbein Chisels",
        "clue": "Hand instruments laid out for work on interproximal and marginal bone.",
        "diagnosis": "Hand instruments for ostectomy.",
        "viva_pearl": "More precise and safer than rotary instruments for supporting bone (CCP p996; ECP p420)."
    },
    {
        "id": "spot_eptfe_membrane",
        "title": "White Sheet Tied Around a Molar Under the Flap",
        "clue": "Held by a sling suture, extending past the bony defect.",
        "diagnosis": "ePTFE barrier membrane for guided tissue regeneration.",
        "viva_pearl": "Nonresorbable; remove with a gentle tug at 5 weeks (CCP p1013; ECP p425)."
    },
    {
        "id": "spot_osseous_coagulum_dish",
        "title": "Bone Dust Mixed with Blood in a Dappen Dish",
        "clue": "Collected with a #6 or #8 carbide bur from an exostosis.",
        "diagnosis": "Osseous coagulum (autograft).",
        "viva_pearl": "Described by Robinson; aspiration cannot be used while collecting (CCP p1016-p1017; ECP p428)."
    },
    {
        "id": "spot_emdogain_syringe",
        "title": "Viscous Gel Placed on a Root by Syringe",
        "clue": "Applied after EDTA conditioning and a saline rinse.",
        "diagnosis": "Enamel matrix derivative (Emdogain).",
        "viva_pearl": "90% amelogenin; induces acellular cementum (CCP p1014-p1015; ECP p426)."
    },
    {
        "id": "spot_nabers_probe",
        "title": "Curved Probe with Graduations Entering Between Roots",
        "clue": "Passed from the palatal side for the mesial furcation of an upper molar.",
        "diagnosis": "Nabers furcation probe.",
        "viva_pearl": "The distal maxillary furcation can be probed from the buccal or palatal side (ECP p469)."
    },
    {
        "id": "spot_furcation_radiolucency",
        "title": "Radiolucent Area in the Crotch of a Lower Molar",
        "clue": "Opening not visible in the mouth because gingiva covers it.",
        "diagnosis": "Grade III furcation involvement (Glickman).",
        "viva_pearl": "Radiographs of grades III and IV look essentially the same; visibility separates them (CCP p1033; ECP p467)."
    },
    {
        "id": "spot_bicuspidized_molar",
        "title": "Lower Molar Restored as Two Premolar-Shaped Crowns",
        "clue": "One root under each crown with an embrasure between them.",
        "diagnosis": "Bicuspidization (root separation).",
        "viva_pearl": "All roots are kept; in ECP hemisection removes one (CCP p1036; ECP p470)."
    },
    {
        "id": "spot_miller_recession",
        "title": "Root Exposed Beyond the Mucogingival Junction with Full Papillae",
        "clue": "No loss of interdental bone or soft tissue.",
        "diagnosis": "Miller class II recession.",
        "viva_pearl": "Prognosis for coverage is good to excellent (CCP p1055; ECP p442)."
    },
    {
        "id": "spot_free_gingival_graft",
        "title": "Pale Patch of Firm Tissue Apical to Lower Incisors",
        "clue": "A matching rectangular wound on the palate.",
        "diagnosis": "Free gingival autograft.",
        "viva_pearl": "Ideal thickness is 1.0 to 1.5 mm; expect 50% shrinkage on periosteum (CCP p1049, p1051)."
    },
    {
        "id": "spot_semilunar_flap",
        "title": "Curved Incision Above a Receded Upper Canine Margin",
        "clue": "Ends 2 to 3 mm short of the papilla tips; no sutures.",
        "diagnosis": "Semilunar coronally displaced flap (Tarnow).",
        "viva_pearl": "Its blood supply comes only from the papillae (CCP p1059; ECP p450)."
    },
    {
        "id": "spot_frenectomy_hemostat",
        "title": "Hemostat Clamped on the Upper Labial Frenum",
        "clue": "Incisions follow its upper and under surfaces.",
        "diagnosis": "Frenectomy.",
        "viva_pearl": "The triangular piece comes out with the hemostat and exposes fibers on bone (CCP p1065; ECP p458)."
    },
    {
        "id": "spot_prism_loupes",
        "title": "Short-Barreled Loupes on an Eyeglass Frame",
        "clue": "Rooftop prisms fold the light path.",
        "diagnosis": "Prism telescopic loupes.",
        "viva_pearl": "Above 4x a headband is more comfortable than an eyeglass frame (CCP p1071)."
    },
    {
        "id": "spot_prf_clot",
        "title": "Yellow Clot Between Plasma and Red Cells in a Tube",
        "clue": "Blood was spun once, with no anticoagulant.",
        "diagnosis": "Platelet-rich fibrin.",
        "viva_pearl": "3,000 rpm for 10 minutes; squeeze the clot for a membrane (ECP p538)."
    },
    {
        "id": "spot_pdt_dye",
        "title": "Blue Dye in a Pocket Lit by a Thin Red Fiber",
        "clue": "Used after scaling; no heat is felt.",
        "diagnosis": "Antimicrobial photodynamic therapy.",
        "viva_pearl": "The dye stays 2 minutes and the fiber goes 1 mm short of the pocket (ECP p537)."
    },
    {
        "id": "spot_corncob_plaque",
        "title": "Filament Covered With Round Cells",
        "clue": "Scanning view of old supragingival plaque near the margin.",
        "diagnosis": "Corncob formation.",
        "viva_pearl": "Cocci held by coaggregation on a central filament (CCP p183, p185)."
    },
    {
        "id": "spot_star_colony",
        "title": "Translucent Colony With a Star Inside",
        "clue": "Grown with vancomycin and bacitracin in 5-10% carbon dioxide.",
        "diagnosis": "Aggregatibacter actinomycetemcomitans.",
        "viva_pearl": "Primary agent of most localized aggressive periodontitis (CCP p198, p201)."
    },
    {
        "id": "spot_black_colony",
        "title": "Black Colonies on Blood Agar",
        "clue": "Strongly proteolytic anaerobe.",
        "diagnosis": "Porphyromonas gingivalis.",
        "viva_pearl": "The pigment comes from hemin; Prevotella is also dark (CCP p201-p202)."
    },
    {
        "id": "spot_plaque_strip",
        "title": "Plastic Strip, Half Rough and Half Smooth, on an Incisor",
        "clue": "The rough half carries thicker plaque after 3 days.",
        "diagnosis": "Effect of surface roughness on plaque.",
        "viva_pearl": "Threshold average roughness is about 0.2 micrometers (CCP p185-p186)."
    },
    {
        "id": "spot_interproximal_spur",
        "title": "Bite-Wing With Pointed Radiopaque Projections",
        "clue": "Spurs project into the interdental space.",
        "diagnosis": "Calcified interproximal calculus.",
        "viva_pearl": "It does not mark the base of the pocket (CCP p212)."
    },
    {
        "id": "spot_elastic_diastema",
        "title": "Deep Pockets on Two Central Incisors After a Diastema Was Closed",
        "clue": "Inflamed gingiva; an elastic is found under the flap.",
        "diagnosis": "Apically migrated elastic ligature.",
        "viva_pearl": "Severe attachment loss with possible tooth loss (CCP p221-p222)."
    },
    {
        "id": "spot_cobblestone_palate",
        "title": "Wrinkled Palate With Red Gland Openings",
        "clue": "The patient smokes.",
        "diagnosis": "Smoker's palate (nicotinic stomatitis).",
        "viva_pearl": "Prominent mucous glands with inflamed orifices (ECP p116)."
    },
    {
        "id": "spot_black_line_stain",
        "title": "Thin Black Line Along the Gingival Margin in a Child",
        "clue": "Oral hygiene is excellent; the line recurs.",
        "diagnosis": "Black stain.",
        "viva_pearl": "Chromogenic Actinomyces and P. melaninogenica (ECP p118)."
    },
    {
        "id": "spot_palmoplantar_keratosis",
        "title": "Thick Scaly Palms and Soles With Loose Primary Teeth",
        "clue": "A child with bone loss soon after eruption.",
        "diagnosis": "Papillon-Lefevre syndrome.",
        "viva_pearl": "Cathepsin C mutation, autosomal recessive (CCP p237-p238)."
    },
    {
        "id": "spot_lad_child",
        "title": "Young Child With Severe Periodontitis and Ear Infections",
        "clue": "CD18 is absent on leukocytes.",
        "diagnosis": "Leukocyte adhesion deficiency type I.",
        "viva_pearl": "Leukocytes cannot adhere to the vessel wall (CCP p237-p239)."
    },
    {
        "id": "spot_ideogram",
        "title": "Banded Chromosome Diagram With p and q Arms",
        "clue": "The label reads 11q23.",
        "diagnosis": "Ideogram showing a gene locus.",
        "viva_pearl": "Long arm of chromosome 11, second region, third band (CCP p234)."
    },
    {
        "id": "spot_neutrophil_smear",
        "title": "Cell With a Multilobed Nucleus and Fine Granules",
        "clue": "The most common leukocyte in the blood and in crevicular fluid.",
        "diagnosis": "Neutrophil.",
        "viva_pearl": "First cellular defense in the crevice (ECP p124, p129, p134)."
    },
    {
        "id": "spot_monocyte_smear",
        "title": "Large Cell With a Horseshoe Nucleus and Pale Blue Cytoplasm",
        "clue": "12 to 20 micrometers across.",
        "diagnosis": "Monocyte.",
        "viva_pearl": "Becomes the macrophage in tissue (ECP p127, p129)."
    },
    {
        "id": "spot_angioedema_lip",
        "title": "Swollen Lips and Eyelids",
        "clue": "C1 inactivator is deficient.",
        "diagnosis": "Angioedema.",
        "viva_pearl": "Spontaneous activation of the classical pathway (CCP p255)."
    },
    {
        "id": "spot_y_antibody",
        "title": "Y-Shaped Molecule With Two Arms",
        "clue": "The arms bind antigen and the tail binds complement.",
        "diagnosis": "Immunoglobulin.",
        "viva_pearl": "Arms Fab, tail Fc (ECP p131)."
    },
    {
        "id": "spot_cyclic_neutropenia_child",
        "title": "Severe Gingival Inflammation and Recession in a Child of 7",
        "clue": "Blood neutrophils fall below 1500/mm3 in cycles.",
        "diagnosis": "Cyclic neutropenia.",
        "viva_pearl": "Reduced number of circulating neutrophils (CCP p277)."
    },
    {
        "id": "spot_megabodies_neutrophil",
        "title": "Neutrophil With Giant Fused Granules",
        "clue": "The patient has oral ulceration and aggressive periodontitis.",
        "diagnosis": "Chediak-Higashi syndrome.",
        "viva_pearl": "Mutation of the LYST gene (CCP p276)."
    },
    {
        "id": "spot_punched_out_papillae",
        "title": "Punched-Out Interdental Papillae",
        "clue": "Pain and bleeding in a stressed patient.",
        "diagnosis": "Necrotizing ulcerative gingivitis.",
        "viva_pearl": "Spirochetes infiltrate in advance of the necrosis (CCP p285)."
    },
    {
        "id": "spot_lap_molar_incisor",
        "title": "Bone Loss at First Molars and Incisors in an Adolescent",
        "clue": "The patient is healthy and a sibling is affected.",
        "diagnosis": "Localized aggressive periodontitis.",
        "viva_pearl": "A. actinomycetemcomitans in up to 97% of patients (CCP p283)."
    },
    {
        "id": "spot_smoker_gingiva",
        "title": "Pale, Fibrotic, Nonbleeding Gingiva With 7 mm Pockets",
        "clue": "Brown stains on the lingual surfaces.",
        "diagnosis": "Periodontitis in a heavy smoker.",
        "viva_pearl": "Smoking masks inflammation (CCP p294)."
    },
    {
        "id": "spot_quid_recession",
        "title": "Recession at One Mandibular Vestibule Site With a White Patch",
        "clue": "The patient holds snuff there.",
        "diagnosis": "Smokeless tobacco lesion.",
        "viva_pearl": "Localized attachment loss; leukoplakia risk (CCP p292)."
    },
    {
        "id": "spot_exposed_membrane",
        "title": "Barrier Membrane Visible Through the Flap",
        "clue": "The patient did not stop smoking.",
        "diagnosis": "Membrane exposure after GTR.",
        "viva_pearl": "10 of 10 smokers against 15 of 28 nonsmokers (CCP p296)."
    },
    {
        "id": "spot_tlr_schematic",
        "title": "Membrane Receptor With Leucine-Rich Outer Domain",
        "clue": "The inner tail resembles the IL-1 receptor.",
        "diagnosis": "Toll-like receptor.",
        "viva_pearl": "The tail is the TIR domain (CCP p300)."
    },
    {
        "id": "spot_rat_microct",
        "title": "MicroCT of a Rat Maxilla With Horizontal, Vertical and Furcation Bone Loss",
        "clue": "LPS was injected three times a week for 8 weeks.",
        "diagnosis": "P. gingivalis LPS-mediated experimental bone destruction.",
        "viva_pearl": "LPS alone can cause the lesion (CCP p305)."
    },
    {
        "id": "spot_ruffled_osteoclast",
        "title": "Multinucleated Cell in a Bone Pit",
        "clue": "It carries RANK.",
        "diagnosis": "Active osteoclast.",
        "viva_pearl": "Needs RANKL and M-CSF; blocked by OPG (CCP p308)."
    },
    {
        "id": "spot_periodontal_seesaw",
        "title": "Beam on a Pivot Labelled Disease and Health",
        "clue": "IL-1ra and TIMPs lie on one side.",
        "diagnosis": "The periodontal balance.",
        "viva_pearl": "Protective mediators tip toward health (CCP p318)."
    },
    {
        "id": "spot_ictp_report",
        "title": "Crevicular Fluid Report Naming ICTP",
        "clue": "The level is unchanged after root planing.",
        "diagnosis": "Marker of type I collagen breakdown.",
        "viva_pearl": "Mechanical therapy alone may not lower it (CCP p320)."
    },
    {
        "id": "spot_multiple_abscess_diabetic",
        "title": "Several Periodontal Abscesses in One Mouth",
        "clue": "The patient drinks and urinates often.",
        "diagnosis": "Uncontrolled diabetes mellitus.",
        "viva_pearl": "Frequent abscesses are an important feature (CCP p326)."
    },
    {
        "id": "spot_pregnancy_tumor",
        "title": "Raspberry-Like Mass Between Two Teeth in a Pregnant Woman",
        "clue": "It bleeds easily and is painless.",
        "diagnosis": "Pregnancy tumor.",
        "viva_pearl": "Tumorlike inflammatory mass, not a neoplasm (CCP p329)."
    },
    {
        "id": "spot_leukemic_papillae",
        "title": "Bluish Red Tense Papillae Covering Part of the Crowns",
        "clue": "There are flat papules on the cheek.",
        "diagnosis": "Acute leukemia with gingival infiltration and leukemia cutis.",
        "viva_pearl": "Commonest in monocytic leukemia (CCP p332-p334)."
    },
    {
        "id": "spot_smooth_tongue",
        "title": "Smooth, Red, Shiny Tongue With Pale Gingiva",
        "clue": "Vitamin B12 is not absorbed.",
        "diagnosis": "Pernicious anemia.",
        "viva_pearl": "Tongue changes in 75% (CCP p336)."
    },
    {
        "id": "spot_plf_teenager",
        "title": "Boy of 15 With Only Third Molars and Scaly Palms",
        "clue": "Extraction sites healed normally.",
        "diagnosis": "Papillon-Lefevre syndrome.",
        "viva_pearl": "Autosomal recessive (CCP p338)."
    },
    {
        "id": "spot_no_lamina_dura",
        "title": "Ground-Glass Bone Without Lamina Dura",
        "clue": "Woman of 35 with kidney disease.",
        "diagnosis": "Secondary hyperparathyroidism.",
        "viva_pearl": "Look for brown tumors (CCP p330)."
    },
    {
        "id": "spot_burton_line",
        "title": "Steel Gray Line at the Gingival Margin",
        "clue": "The patient notes a sweetish taste.",
        "diagnosis": "Burtonian line of lead.",
        "viva_pearl": "Needs marginal inflammation (CCP p346)."
    },
    {
        "id": "spot_foam_cell",
        "title": "Swollen Lipid-Filled Cell Under an Arterial Intima",
        "clue": "It came from the blood as a monocyte.",
        "diagnosis": "Foam cell of an atheroma.",
        "viva_pearl": "Formed by uptake of oxidized LDL (CCP p358)."
    },
    {
        "id": "spot_platelet_clump",
        "title": "Platelets Clumped Around Streptococci",
        "clue": "The strain comes from supragingival plaque.",
        "diagnosis": "PAAP-positive Streptococcus sanguis.",
        "viva_pearl": "P. gingivalis strains do the same (CCP p357)."
    },
    {
        "id": "spot_palm_pocket",
        "title": "An Adult Palm Beside a Periodontal Chart",
        "clue": "The patient has generalized moderate periodontitis.",
        "diagnosis": "Total surface of pocket epithelium facing bacteria.",
        "viva_pearl": "Larger in advanced disease (CCP p355)."
    },
    {
        "id": "spot_amniotic_fuso",
        "title": "Amniotic Culture Growing Fusobacterium nucleatum",
        "clue": "The woman is in preterm labor without genital infection.",
        "diagnosis": "Probable blood-borne spread from the mouth.",
        "viva_pearl": "Strains match subgingival plaque (CCP p362-p363)."
    },
    {
        "id": "spot_ventilator_plaque",
        "title": "Ventilated Patient With Heavy Plaque",
        "clue": "A lung infection starts after some days.",
        "diagnosis": "Hospital-acquired pneumonia from aspirated respiratory pathogens.",
        "viva_pearl": "Brushing and rinses lower the risk (CCP p366)."
    },
    {
        "id": "spot_coated_tongue",
        "title": "Thick White-Brown Coating on the Back of the Tongue",
        "clue": "The patient complains of a smell of rotten eggs.",
        "diagnosis": "Tongue coating producing volatile sulfur compounds.",
        "viva_pearl": "Clean gently, as far back as possible (CCP p372, p378)."
    },
    {
        "id": "spot_halimeter",
        "title": "Box With a Digital Reading and a Drinking Straw",
        "clue": "The number is in parts per billion.",
        "diagnosis": "Halimeter, a portable sulfide monitor.",
        "viva_pearl": "100 ppb or lower means no malodor (CCP p375)."
    },
    {
        "id": "spot_bana_card",
        "title": "Saliva on a Test Compound That Changes Color",
        "clue": "It looks for an enzyme, not a gas.",
        "diagnosis": "Positive BANA test.",
        "viva_pearl": "P. gingivalis, T. denticola, B. forsythus (ECP p158-p159)."
    },
    {
        "id": "spot_wrist_lick",
        "title": "Patient Licks the Wrist and Waits",
        "clue": "It is then smelled when dry.",
        "diagnosis": "Self-test of saliva odor.",
        "viva_pearl": "Better than cupped hands (CCP p374)."
    },
    {
        "id": "spot_sulfur_probe",
        "title": "Periodontal Probe Wired to a Control Unit",
        "clue": "The tip responds to sulfides in the pocket.",
        "diagnosis": "Diamond probe (Perio 2000).",
        "viva_pearl": "Can be placed on the tongue too (ECP p159)."
    },
    {
        "id": "spot_psr_probe_ball_tip",
        "title": "Probe With a Small Ball Tip and One Colored Band",
        "clue": "The band runs from 3.5 to 5.5 mm.",
        "diagnosis": "Periodontal Screening and Recording probe.",
        "viva_pearl": "Ball tip 0.5 mm; six sextants (CCP p598)."
    },
    {
        "id": "spot_reversed_occlusal_plane",
        "title": "Lower Occlusal Surfaces Sloping Toward the Cheek",
        "clue": "The third molars look normal.",
        "diagnosis": "Reversed occlusal plane from advanced attrition.",
        "viva_pearl": "Maxillary surfaces slope lingually (CCP p585)."
    },
    {
        "id": "spot_silver_points_pockets",
        "title": "Metal Points Standing in Pockets on a Radiograph",
        "clue": "They mark the base of each pocket.",
        "diagnosis": "Calibrated silver points.",
        "viva_pearl": "Useful for single pockets and research (CCP p591)."
    },
    {
        "id": "spot_two_handle_mobility",
        "title": "Tooth Held Between a Metal Handle and a Finger",
        "clue": "The operator pushes in all directions.",
        "diagnosis": "Clinical test of tooth mobility.",
        "viva_pearl": "Grade III adds vertical displacement (CCP p586)."
    },
    {
        "id": "spot_beadlike_sinus_mass",
        "title": "Small Pink Bead on the Gingiva Beside a Root",
        "clue": "A probe enters it at a pinpoint opening.",
        "diagnosis": "Sinus orifice of a chronic periodontal abscess.",
        "viva_pearl": "Usually no symptoms (CCP p595)."
    },
    {
        "id": "spot_wedge_radiolucency_crest",
        "title": "Small Dark Wedge at the Interdental Crest",
        "clue": "Its point is directed toward the root.",
        "diagnosis": "Second radiographic stage of periodontitis.",
        "viva_pearl": "Lateral septal resorption with a wide ligament space (CCP p607-p608)."
    },
    {
        "id": "spot_horizontal_line_root",
        "title": "White Line Running Across Two Lower Incisor Roots",
        "clue": "Above the line the roots look denuded.",
        "diagnosis": "Loss of the facial or lingual plate.",
        "viva_pearl": "Marks the edge of remaining bone (CCP p614)."
    },
    {
        "id": "spot_uniform_pdl_widening",
        "title": "Even Dark Band Around Every Root",
        "clue": "The patient's skin is stiff.",
        "diagnosis": "Scleroderma.",
        "viva_pearl": "Osteosarcoma can also begin this way (CCP p615)."
    },
    {
        "id": "spot_ground_glass_bone",
        "title": "Ground-Glass Bone With No Lamina Dura",
        "clue": "The trabeculae have lost their normal pattern.",
        "diagnosis": "Fibrous dysplasia.",
        "viva_pearl": "Paget's disease shows a hazy fine meshwork (CCP p614)."
    },
    {
        "id": "spot_vertical_bitewing",
        "title": "Bite-Wing Film Turned on Its End",
        "clue": "Regular films missed the bone level.",
        "diagnosis": "Vertical bite-wing radiograph.",
        "viva_pearl": "For severe bone loss (CCP p602)."
    },
    {
        "id": "spot_florida_probe_sleeve",
        "title": "Thin Probe Tip Sliding Through a Metal Sleeve",
        "clue": "A foot switch sends each reading to a computer.",
        "diagnosis": "Florida Probe, a third-generation probe.",
        "viva_pearl": "Tip 0.4 mm, constant spring force (CCP p623)."
    },
    {
        "id": "spot_red_diode_probe",
        "title": "Probe With a Red Light at Hot Pockets",
        "clue": "It compares pocket and subgingival temperature.",
        "diagnosis": "PerioTemp probe.",
        "viva_pearl": "Sensitivity 0.1 C (CCP p621)."
    },
    {
        "id": "spot_bana_orange_red",
        "title": "Card Strip Turning Orange Red",
        "clue": "Fast garnet was the last reagent.",
        "diagnosis": "Positive BANA hydrolysis.",
        "viva_pearl": "Trypsinlike enzyme of three or four species (CCP p631)."
    },
    {
        "id": "spot_checkerboard_membrane",
        "title": "Membrane With a Grid of Dark Signals",
        "clue": "Forty species are read in one run.",
        "diagnosis": "Checkerboard DNA-DNA hybridization.",
        "viva_pearl": "Limit 10,000 cells of each (CCP p633)."
    },
    {
        "id": "spot_periotron_jaws",
        "title": "Paper Strip Between Two Metal Jaws",
        "clue": "A number appears on the screen.",
        "diagnosis": "Periotron reading of crevicular fluid.",
        "viva_pearl": "It measures capacitance (CCP p636)."
    },
    {
        "id": "spot_risk_former_smoker",
        "title": "Patient Who Stopped Smoking Before Therapy",
        "clue": "The response now matches that of a nonsmoker.",
        "diagnosis": "Modified risk factor.",
        "viva_pearl": "Smoking cessation is a treatment step (CCP p643, p646)."
    },
    {
        "id": "spot_risk_family_tooth_loss",
        "title": "Young Patient Whose Parent Lost Teeth Early",
        "clue": "Family history is the clue.",
        "diagnosis": "Genetic predisposition to aggressive periodontitis.",
        "viva_pearl": "A determinant cannot be modified (CCP p642, p645-p646)."
    },
    {
        "id": "spot_risk_bleeding_deepening",
        "title": "Site That Bleeds and Deepens at Each Visit",
        "clue": "Two signs together.",
        "diagnosis": "High risk of future attachment loss.",
        "viva_pearl": "Bleeding alone does not predict it (CCP p645)."
    },
    {
        "id": "spot_two_by_two_benefit_grid",
        "title": "Two by Two Grid of Benefit and Size",
        "clue": "Large and small across, tangible and intangible down.",
        "diagnosis": "Four levels of clinical significance.",
        "viva_pearl": "Level 1 is tangible and large (CCP p650)."
    },
    {
        "id": "spot_palatogingival_groove_prognosis",
        "title": "Groove on the Palatal Side of an Upper Lateral Incisor",
        "clue": "A narrow deep pocket follows it.",
        "diagnosis": "Palatogingival groove.",
        "viva_pearl": "Seen in 5.6% of maxillary laterals; worsens prognosis (CCP p660-p661)."
    },
    {
        "id": "spot_enamel_pearl_furcation",
        "title": "Round Enamel Bead in the Furcation",
        "clue": "Mostly on upper third molars.",
        "diagnosis": "Enamel pearl.",
        "viva_pearl": "Prevents attachment (CCP p659)."
    },
    {
        "id": "spot_short_tapered_roots",
        "title": "Large Crown on a Short Tapered Root",
        "clue": "The bone may still be moderate.",
        "diagnosis": "Poor crown-to-root ratio.",
        "viva_pearl": "Prognosis is poor (CCP p659-p660)."
    },
    {
        "id": "spot_two_way_arrows_maintenance",
        "title": "Flowchart with Two-Way Arrows at the Center",
        "clue": "Surgical and restorative phases both return to it.",
        "diagnosis": "Maintenance phase, Phase IV.",
        "viva_pearl": "It starts right after Phase I (CCP p667-p668)."
    },
    {
        "id": "spot_long_junctional_epithelium_healing",
        "title": "Long Thin Epithelium Lining the Treated Root",
        "clue": "No fibers insert into the cementum beneath it.",
        "diagnosis": "Healing by long junctional epithelium.",
        "viva_pearl": "Epithelium reached the root first (CCP p674)."
    },
    {
        "id": "spot_parallel_fibers_root",
        "title": "Collagen Fibers Running Parallel to the Root",
        "clue": "They touch but do not enter cementum.",
        "diagnosis": "Gingival connective tissue populated the area first.",
        "viva_pearl": "No attachment to cementum (CCP p674)."
    },
    {
        "id": "spot_pregnancy_tumor_ch43",
        "title": "Purplish-Red Nodule on an Interdental Papilla in the Third Month",
        "clue": "Bleeds easily in an area with calculus; no bone loss.",
        "diagnosis": "Pyogenic granuloma of pregnancy.",
        "viva_pearl": "Excise before delivery only if painful, interfering or persistently bleeding (CCP p679, p682)."
    },
    {
        "id": "spot_lingual_erosion_bulimia",
        "title": "Smooth Lingual Erosion of Upper Incisors with Parotid Swelling",
        "clue": "A teenager with normal plaque scores.",
        "diagnosis": "Perimylolysis from chronic regurgitation.",
        "viva_pearl": "Suspect bulimia (CCP p677)."
    },
    {
        "id": "spot_nitroglycerin_tray",
        "title": "Small Bottle of Sublingual Tablets on the Dental Tray",
        "clue": "The patient has chest pain on stress.",
        "diagnosis": "Nitroglycerin for angina pectoris.",
        "viva_pearl": "0.3 to 0.6 mg; three tablets, then hospital (CCP p693-p694)."
    },
    {
        "id": "spot_glucometer_ch44",
        "title": "Finger-Stick Meter Reading 55",
        "clue": "The patient is sweating, shaky and confused.",
        "diagnosis": "Hypoglycemia.",
        "viva_pearl": "15 g oral sugar, or 50% dextrose IV, or 1 mg glucagon (CCP p698-p699)."
    },
    {
        "id": "spot_radiation_caries",
        "title": "Radiograph with Caries at the Necks, Incisal Edges and Cusp Tips",
        "clue": "Head and neck radiation within the past year.",
        "diagnosis": "Radiation caries.",
        "viva_pearl": "Daily topical fluoride and 3-month recall (CCP p703-p704)."
    },
    {
        "id": "spot_av_shunt",
        "title": "Forearm with a Bulging Arteriovenous Fistula",
        "clue": "The patient attends three times a week.",
        "diagnosis": "Hemodialysis patient.",
        "viva_pearl": "Treat the day after dialysis; no cuff on that arm (CCP p701-p702)."
    },
    {
        "id": "spot_root_caries_collar",
        "title": "Collar of Caries around the Cementoenamel Junction",
        "clue": "An older adult with recession, dry mouth and several medicines.",
        "diagnosis": "Active four-surface root caries (apple coring).",
        "viva_pearl": "Dentinal sclerosis makes it spread rather than cavitate (CCP p722)."
    },
    {
        "id": "spot_tongue_blade_dry",
        "title": "Tongue Blade Wet Only at the Tip",
        "clue": "Held in the sublingual area for about 5 seconds.",
        "diagnosis": "Xerostomia.",
        "viva_pearl": "Confirm by sialometry; normal whole saliva is 0.5 to 1.2 ml/min (CCP p726-p727)."
    },
    {
        "id": "spot_vertical_defect_lateral_incisor",
        "title": "Circumferential Bone Loss round One Lower Lateral Incisor",
        "clue": "A healthy 19-year-old with loss confined to one incisor.",
        "diagnosis": "Localized aggressive periodontitis.",
        "viva_pearl": "Splint, open debridement and tetracycline-mixed allograft gave about 80% bone fill (CCP p735-p736)."
    },
    {
        "id": "spot_persistent_pocket_refractory",
        "title": "Attachment Loss Continuing after Good Therapy",
        "clue": "Good hygiene, no residual calculus, vital pulps.",
        "diagnosis": "Periodontitis refractory to treatment.",
        "viva_pearl": "Culture, change the antibiotic, consult the physician (CCP p741-p742)."
    },
    {
        "id": "spot_nug_third_visit",
        "title": "Shiny Red Margins without Pseudomembrane after NUG Treatment",
        "clue": "Pain has gone; a few days after swabbing.",
        "diagnosis": "Healing NUG, stage of re-epithelialization.",
        "viva_pearl": "Start plaque control and treat the chronic disease now (CCP p747-p748)."
    },
    {
        "id": "spot_partial_operculectomy",
        "title": "Recurrent Pericoronitis after Trimming the Flap Tip",
        "clue": "Deep pocket distal to a lower third molar.",
        "diagnosis": "Incomplete flap excision.",
        "viva_pearl": "Remove occlusal flap and distal tissue together (CCP p751)."
    },
    {
        "id": "spot_postprophylaxis_abscess",
        "title": "Swelling after Scaling of a Deep Pocket",
        "clue": "The margin looks tight and healthy; pus on pressure.",
        "diagnosis": "Postprophylaxis periodontal abscess.",
        "viva_pearl": "Residual calculus under a partly healed pocket (CCP p755)."
    },
    {
        "id": "spot_fistula_root_fracture",
        "title": "Fistula on the Attached Gingiva of a Single Tooth",
        "clue": "A narrow deep defect in one place.",
        "diagnosis": "Root fracture or failed endodontics.",
        "viva_pearl": "Trace with a probe; raise a flap to confirm (CCP p756-p757)."
    },
    {
        "id": "spot_biologic_width_crown_inflammation",
        "title": "Red Gingiva around a Well-Polished Crown",
        "clue": "Margin lies deep, close to the bone crest.",
        "diagnosis": "Infringement of the biologic width.",
        "viva_pearl": "Keep 3 mm from gingival margin to crest (CCP p1085)."
    },
    {
        "id": "spot_short_crown_adequate_gingiva",
        "title": "Short Clinical Crown, Wide Attached Gingiva, 5 mm of Tissue above Bone",
        "clue": "No bone needs to be removed.",
        "diagnosis": "Crown lengthening by gingivectomy.",
        "viva_pearl": "More than 3 mm of tissue with adequate attached gingiva (CCP p1085)."
    },
    {
        "id": "spot_open_gingival_embrasure",
        "title": "Black Triangle between Upper Central Incisors, Papillae Level",
        "clue": "Parallel roots, tapered crowns.",
        "diagnosis": "Open embrasure caused by tooth form.",
        "viva_pearl": "Move the contact to the papilla, margins 1.0 to 1.5 mm subgingival (CCP p1100)."
    },
    {
        "id": "spot_ovate_pontic_site",
        "title": "Pontic That Seems to Emerge from the Gingiva",
        "clue": "Convex undersurface in a prepared site.",
        "diagnosis": "Ovate pontic.",
        "viva_pearl": "Keep 2 mm of tissue between pontic and bone (CCP p1102)."
    },
    {
        "id": "spot_wire_composite_splint",
        "title": "Lower Incisors Joined by Wire and Resin",
        "clue": "Mobile teeth after periodontal therapy.",
        "diagnosis": "Intracoronal or bonded wire and resin splint.",
        "viva_pearl": "Occlusal therapy and inflammation control come first (CCP p1105; ECP p483)."
    },
    {
        "id": "spot_blade_implant_radiolucency",
        "title": "Flat Metal Plate in Bone with a Surrounding Radiolucency",
        "clue": "Post through the mucosa, mobile.",
        "diagnosis": "Blade implant with fibrous encapsulation.",
        "viva_pearl": "High-speed drilling, scar, marsupialization (CCP p1113-p1114)."
    },
    {
        "id": "spot_periotest_implant",
        "title": "Electronic Handpiece Tapping an Abutment",
        "clue": "Gives a number on an arbitrary scale.",
        "diagnosis": "Periotest.",
        "viva_pearl": "Below +7 is acceptable, -8 is most rigid (CCP p1120)."
    },
    {
        "id": "spot_implant_overdenture_bar",
        "title": "Metal Bar Joining Implants under a Denture",
        "clue": "Clips inside the denture base.",
        "diagnosis": "Implant-retained overdenture with bar attachment.",
        "viva_pearl": "Flange restores lip support (CCP p1129)."
    },
    {
        "id": "spot_converging_roots_implant",
        "title": "Wide Crown Gap, Roots Close Together on Film",
        "clue": "Premolar missing.",
        "diagnosis": "Inadequate root space for an implant.",
        "viva_pearl": "Consider orthodontic movement (CCP p1134)."
    },
    {
        "id": "spot_double_mandibular_canal",
        "title": "Two Dark Lines in the Mandible on CBCT",
        "clue": "Missing lower first molar.",
        "diagnosis": "Accessory (double) mandibular canal.",
        "viva_pearl": "Locate both before drilling (CCP p1154, p1156)."
    },
    {
        "id": "spot_sinus_lining_thickening_cbct",
        "title": "Thickened Lining on the Sinus Floor on CBCT",
        "clue": "Implant planned in the posterior maxilla.",
        "diagnosis": "Chronic maxillary sinusitis.",
        "viva_pearl": "Treat before implants or sinus augmentation (CCP p1154-p1155)."
    },
    {
        "id": "spot_implant_cover_screw_submerged",
        "title": "Flat Screw in the Implant Head under a Flap",
        "clue": "First-stage surgery just finished.",
        "diagnosis": "Cover screw of a two-stage implant.",
        "viva_pearl": "Flush with the ridge to avoid exposure (CCP p1166)."
    },
    {
        "id": "spot_implant_healing_abutment",
        "title": "Metal Cylinder Projecting through the Gingiva",
        "clue": "Crown not yet made.",
        "diagnosis": "Healing abutment.",
        "viva_pearl": "One-stage surgery or after second-stage exposure (CCP p1163, p1171)."
    },
    {
        "id": "spot_autoclave_unit",
        "title": "Metal Cylinder with Pressure Gauge and Screw-Clamped Lid",
        "clue": "Used for gowns and culture media.",
        "diagnosis": "Autoclave.",
        "viva_pearl": "121 C, 15 psi, 15 minutes (ECP p525)."
    },
    {
        "id": "spot_browne_tube_green",
        "title": "Small Sealed Tube Turned from Red to Green",
        "clue": "Taken out with the instrument load.",
        "diagnosis": "Browne's tube, a chemical indicator.",
        "viva_pearl": "Shows 121 C was held for 15 minutes (ECP p526)."
    },
    {
        "id": "spot_implant_blade_vented",
        "title": "Flat Metal Plate with Openings, Post on Top",
        "clue": "Placed inside the jaw bone.",
        "diagnosis": "Vented blade implant.",
        "viva_pearl": "An extension implant, not root form (ECP p489)."
    },
    {
        "id": "spot_opg_metal_spheres",
        "title": "Panoramic Film with Small Round Metal Balls over the Ridge",
        "clue": "Taken before implant planning.",
        "diagnosis": "Template with metal spheres.",
        "viva_pearl": "Used to eliminate the distortion problem (ECP p490)."
    },
    {
        "id": "spot_gbr_eptfe_exposed",
        "title": "White Sheet Showing through a Healing Ridge",
        "clue": "Ridge was grafted some weeks ago.",
        "diagnosis": "Exposed ePTFE membrane.",
        "viva_pearl": "It will not heal over; it must be removed (CCP p1174)."
    },
    {
        "id": "spot_gbr_block_two_screws",
        "title": "Bone Block on the Buccal Ridge with Two Screw Heads",
        "clue": "Seen on reflecting the flap.",
        "diagnosis": "Monocortical block graft.",
        "viva_pearl": "Remove screws after about 6 months (CCP p1178)."
    },
    {
        "id": "spot_sinus_osteotome_concave",
        "title": "Row of Blunt Cylindrical Hand Instruments, Some Bent",
        "clue": "Tapped with a mallet at the maxillary crest.",
        "diagnosis": "Osteotomes, straight and offset.",
        "viva_pearl": "Fracture the sinus floor inward (CCP p1191, p1194)."
    },
    {
        "id": "spot_sinus_septum_ct",
        "title": "Bony Partition Rising from the Sinus Floor on CT",
        "clue": "Implant planned at the first molar.",
        "diagnosis": "Maxillary sinus septum.",
        "viva_pearl": "Raises the risk of membrane perforation (CCP p1189, p1196)."
    },
    {
        "id": "spot_cais_fiducial_stent",
        "title": "Occlusal Stent with Small Radiopaque Balls",
        "clue": "Worn during the CT scan and again at surgery.",
        "diagnosis": "Fiducial marker stent.",
        "viva_pearl": "Links the image data to the patient (CCP p1202)."
    },
    {
        "id": "spot_cais_infrared_handpiece",
        "title": "Implant Handpiece Carrying a Cluster of Small Lights",
        "clue": "Two cameras face the chair.",
        "diagnosis": "Optical tracking with infrared markers.",
        "viva_pearl": "Blocked line of sight stops tracking (CCP p1204)."
    },
    {
        "id": "spot_implant_bar_clip",
        "title": "Metal Bar Joining Two Lower Front Implants",
        "clue": "Denture has a plastic clip in the lingual flange.",
        "diagnosis": "Bar and clip for an implant-assisted overdenture.",
        "viva_pearl": "The denture rotates on the bar; tissue bears the load (CCP p1214)."
    },
    {
        "id": "spot_implant_neck_saucer_cantilever",
        "title": "Crater of Bone Loss at the Implant next to a Hanging Pontic",
        "clue": "Posterior bridge on short implants.",
        "diagnosis": "Implant overload from a cantilever.",
        "viva_pearl": "Posterior cantilevers are contraindicated (CCP p1210, p1212)."
    },
    {
        "id": "spot_implant_trough_defect",
        "title": "Saucer-shaped Bone Loss All Around an Implant",
        "clue": "Radiograph; pus on probing, implant still firm.",
        "diagnosis": "Peri-implantitis.",
        "viva_pearl": "Trough defect; the apex stays fixed until late (CCP p1228, ECP p494)."
    },
    {
        "id": "spot_implant_cement_abscess",
        "title": "Red Swelling beside a New Cemented Implant Crown",
        "clue": "Crown margin lies very deep.",
        "diagnosis": "Abscess from trapped excess cement.",
        "viva_pearl": "Remove the cement and it resolves quickly (CCP p1226)."
    },
    {
        "id": "spot_implant_plastic_curette",
        "title": "Plastic-Tipped Scaler",
        "clue": "Blunt colored tip, used on titanium.",
        "diagnosis": "Plastic curette for implant maintenance.",
        "viva_pearl": "Metal and ultrasonic tips alter the implant surface (CCP p1242)."
    },
    {
        "id": "spot_recall_bone_loss_missed_visits",
        "title": "Two Radiographs: Stable at 3 Years, Bone Loss at 7 Years",
        "clue": "Patient stopped attending after year five.",
        "diagnosis": "Recurrent periodontitis from failure of maintenance.",
        "viva_pearl": "Without recall, distal molar lesions progress (CCP p1238)."
    },
    {
        "id": "spot_results_graph_rapid_moderate",
        "title": "Graph with a Steep Line to 13 mm and a Lower Line to 7 mm",
        "clue": "Attachment loss at 35 and 45 years, untreated men.",
        "diagnosis": "Natural history of periodontitis: rapid and moderate progression.",
        "viva_pearl": "Loe et al., Sri Lanka; 11% did not progress (CCP p1247-p1248)."
    }
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Definitions",
        "weight": "2 Marks",
        "criteria": "The textbook definition word for word, with its author."
    },
    {
        "section": "2. Classifications",
        "weight": "3 Marks",
        "criteria": "Each classification with its author and every class described."
    },
    {
        "section": "3. Anatomy, Histology or Pathogenesis",
        "weight": "4 Marks",
        "criteria": "Structure, cells, fibers, mediators or sequence of events, whichever the topic asks for."
    },
    {
        "section": "4. Clinical Features, Technique & Management",
        "weight": "2 Marks",
        "criteria": "What is seen or measured, then treatment steps in order with instruments or drugs."
    },
    {
        "section": "5. Comparisons & Numbers",
        "weight": "2 Marks",
        "criteria": "Differences in a table, and exact widths, depths, doses or times."
    },
    {
        "section": "6. Labelled Diagram",
        "weight": "2 Marks",
        "criteria": "A neat, labelled drawing of the structure, defect or technique."
    }
]
