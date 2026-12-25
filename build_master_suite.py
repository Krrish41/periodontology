# -*- coding: utf-8 -*-
"""Builds the Periodontology portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from content.simple_words import ANALOGIES
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    norm_normal_periodontium norm_aging_periodontium class_evidence_based_decision_making class_assessing_evidence
    class_implementing_evidence_based_decisions class_classification_periodontal_diseases class_epidemiology_periodontal_diseases
    etio_microbiology_plaque etio_calculus_predisposing_factors etio_genetic_factors etio_immunity_inflammation etio_host_microbe_interaction
    etio_smoking etio_molecular_biology etio_host_modulation_basis sys_systemic_disorders_stress sys_periodontal_medicine sys_oral_malodor
    ging_defense_mechanisms ging_gingival_inflammation ging_clinical_features_gingivitis ging_gingival_enlargement ging_acute_gingival_infections
    ging_gingival_diseases_childhood ging_desquamative_gingivitis perio_periodontal_pocket perio_bone_loss_patterns perio_trauma_from_occlusion
    perio_masticatory_system_disorders perio_chronic_periodontitis perio_necrotizing_ulcerative_periodontitis perio_aggressive_periodontitis
    perio_hiv_periodontal_problems dx_clinical_diagnosis dx_radiographic_aids dx_advanced_diagnostic_techniques dx_risk_assessment
    dx_levels_clinical_significance dx_determination_of_prognosis dx_treatment_plan dx_rationale_periodontal_treatment emerg_female_patient
    emerg_medically_compromised emerg_older_adults emerg_aggressive_atypical_treatment emerg_acute_gingival_disease emerg_periodontal_abscess
    nonsurg_phase_i_therapy nonsurg_plaque_control nonsurg_scaling_root_planing nonsurg_chemotherapeutic_agents nonsurg_host_modulation
    nonsurg_sonic_ultrasonic nonsurg_irrigation nonsurg_occlusal_therapy nonsurg_orthodontic_adjunct nonsurg_perio_endo surg_phase_ii_therapy
    surg_general_principles surg_surgical_anatomy surg_gingival_techniques surg_gingival_enlargement_treatment surg_periodontal_flap
    surg_flap_technique surg_resective_osseous surg_reconstructive_surgery surg_furcation surg_periodontal_plastic surg_recent_advances
    surg_sterilization_disinfection resto_preparation_periodontium resto_restorative_interrelationships impl_biological_aspects
    impl_clinical_evaluation impl_diagnostic_imaging impl_standard_surgery impl_localized_bone_augmentation impl_advanced_surgery
    impl_computer_assisted_surgery impl_biomechanics_prosthetics impl_complications_failures impl_dental_implants_overview maint_supportive_therapy
    maint_results_of_treatment cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
   
}

if __name__ == "__main__":
    Portal("perio", BASE).build(
        load_topics(TOPIC_FILES), "Periodontology", EXAM_RUBRIC_CRITERIA,
        analogies={key: {"analogy": words} for key, words in ANALOGIES.items()}, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
