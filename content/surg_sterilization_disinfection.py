# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 5, Treatment of Periodontal Diseases
Chapter 53 Sterilization and Disinfection (ECP Reference, PDF pages 522-530)
Flowchart 53.1 and Tables 53.1 and 53.2 were read from the page images (PDF pages 523, 528, 529).

Essay topics:

1. Terminology and Physical Methods of Sterilization
2. Chemical Methods and Disinfectants
3. CDC Classification of Dental Instruments and Biomedical Waste
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. Questions marked with an ECP page are printed in that book; the rest are predicted."""

CHAPTERS = [
    {
        "id": "surg_ecp53_physical_sterilization",
        "title": "Sterilization: Terminology & Physical Methods (Dry Heat, Moist Heat, Filtration, Radiation)",
        "badge": "10-Mark Essay Model",
        "category": "Surgical Therapy",
        "reading_time": "10 min read",
        "key_points": [
            "Sterilization frees an article of all living microorganisms, vegetative and spore (ECP p522).",
            "Heat is the most reliable and commonly used method (ECP p523).",
            "Hot air oven: 160 C for 2 hours or 170 C for 1 hour (ECP p524).",
            "Autoclave: 121 C, 15 psi, 15 minutes (ECP p525).",
            "Tyndallization: steam at 100 C for 20 minutes on three successive days (ECP p525).",
            "Test spores: Bacillus stearothermophilus in the autoclave, nontoxigenic Clostridium tetani in the oven (ECP p524, p526).",
            "Filtration suits sera, sugars and antibiotic solutions (ECP p526).",
            "Gamma radiation is cold sterilization for disposables (ECP p526)."
        ],
        "clinical_pearl": "Start timing only when the chamber reaches the set temperature. A hot air oven is not sterilizing while it is still warming up (ECP p524).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Define sterilization. Describe the physical methods of sterilization. (Predicted)

### Short Essay (5 marks)

1. Write in brief about moist heat sterilization. [ECP p529]
2. Enumerate methods of sterilization and disinfection. [ECP p529]
3. Autoclave. (Predicted)

### Brief Answers (2-3 marks)

1. Tyndallization. (Predicted)
2. Hot air oven. (Predicted)
3. Sterilization control. (Predicted)"""
            },
            {
                "title": "2. Terminology",
                "content": """| Term | Meaning (ECP p522) |
|---|---|
| **Sterilization** | Article, surface or medium freed of **all living microorganisms**, vegetative or spore |
| **Disinfection** | Destruction of all pathogens able to produce infection, **not necessarily spores**; number reduced to a harmless level |
| **Antisepsis** | Prevention of infection, usually by **inhibiting growth** of bacteria in wounds or tissues |
| **Antiseptic** | Chemical disinfectant **safe on skin or mucous membrane** |
| **Bactericidal agent (germicide)** | Kills bacteria |
| **Bacteriostatic agent** | Only prevents multiplication; bacteria may stay alive |"""
            },
            {
                "title": "3. Classification of Methods (Flowchart 53.1)",
                "content": """`[ECP p522-p523]`

1. **Physical:** sunlight; drying; **dry heat** (red heat, flaming, incineration, hot air oven); **moist heat** (below, at and above 100 C); **filtration**; **radiation**; ultrasonic and sonic vibrations.
2. **Chemical, liquids:** alcohols, aldehydes, phenols, halogens, metallic salts, surface active agents, dyes.
3. **Chemical, gases:** ethylene oxide, formaldehyde, beta-propiolactone; the flowchart adds **plasma**.

- **Sunlight** acts through **ultraviolet rays**: natural for water in tanks, rivers and lakes."""
            },
            {
                "title": "4. Dry Heat",
                "content": """**Principle:** denaturation of bacterial proteins, oxidative damage, and toxic effect of raised electrolytes `[ECP p523]`.

| Method | How | For (ECP p523-p524) |
|---|---|---|
| **Red heat** | Held in a Bunsen flame till red hot | Inoculating wires, loops, forceps tips, needles |
| **Flaming** | Passed through the flame, not red hot | Glass slides, scalpels, mouths of culture tubes |
| **Incineration** | Burned to ashes | Soiled dressings, carcasses, bedding, pathological material |
| **Hot air oven** | Electric, with fan and thermostat | Glassware, scalpels, scissors, forceps; liquid paraffin, fats, sulfonamides, powders |

**Hot air oven** `[ECP p524]`: the **most widely used** dry heat method.

- **160 C (320 F) for 2 hours, or 170 C (340 F) for 1 hour**, timed from reaching that temperature.
- **Precautions:** no overloading; free air circulation; **perfectly dry** materials; cotton plugs in tubes; Petri dishes and pipettes wrapped in paper; **no rubber** (except silicone) or inflammable material; **cool 2 hours** before opening, or glass may crack.
- **Control:** spores of nontoxigenic *Clostridium tetani* (printed "tetany"); thermocouples; **Browne's tube** with green spot (green after 1 hour at 160 C)."""
            },
            {
                "title": "5. Moist Heat",
                "content": """**Principle:** denaturation and **coagulation** of proteins `[ECP p524]`.

| Range | Method | Conditions (ECP p525) |
|---|---|---|
| **Below 100 C** | **Pasteurization** of milk | Holder 63 C, 30 minutes; flash 72 C, 20 seconds; ultra 82 C, 3 seconds; then cool quickly to 13 C or lower |
| | **Inspissation** (Lowenstein-Jensen, Loeffler serum) | 80 to 85 C, half an hour daily, 3 days |
| | **Vaccine bath** | 60 C, 1 hour |
| **At 100 C** | **Boiling** | 10 to 30 minutes; many **spores survive**; not for surgical instruments |
| | **Tyndallization** | Steam 100 C, 20 minutes, **3 successive days** |
| | **Steam sterilizer** (Koch, Arnold) | 100 C, 90 minutes, atmospheric pressure |
| **Above 100 C** | **Autoclave** | **121 C, 15 psi, 15 minutes** |

- **Tyndallization works** because surviving spores germinate between heatings and are killed next time. For egg, serum or sugar media."""
            },
            {
                "title": "6. Autoclave",
                "content": """`[ECP p525-p526]`

- **Principle:** water boils when its vapor pressure equals that around it; raised pressure raises the boiling point.
- **Parts:** gunmetal or stainless steel cylinder in an iron case, lid with screw clamps and asbestos washer, **discharge tap, pressure gauge, safety valve**.
- **Procedure:** water in the cylinder, material on the tray, lid closed with the **discharge tap open**, heat on, safety valve set; excess steam escapes at the desired pressure.
- **Uses:** culture media, **rubber**, gowns, dressings, gloves; things that cannot stand oven heat.
- **Precautions:** let **air escape**; allow steam to circulate.
- **Control:** thermocouple; spores of ***Bacillus stearothermophilus***; **Browne's tube** red to green at 121 C for 15 minutes; autoclave tape."""
            },
            {
                "title": "7. Filtration and Radiation",
                "content": """**Filtration** `[ECP p526]`

- **Filters:** earthenware candles, asbestos disc (**Seitz**), sintered glass, membrane.
- **Uses:** sera, sugars, antibiotic solutions; separating toxins and bacteriophages; bacteria-free filtrates for virus isolation; hydatid fluid; testing and purifying water.

**Radiation** `[ECP p526]`

- **Ionizing** (gamma, x-rays, cosmic): very high penetration, lethal to all cells. **Gamma** for plastic syringes, swabs, culture plates, cannulas, catheters: **cold sterilization**.
- **Nonionizing** (infrared, ultraviolet): UV at **280 nm** is bactericidal, but **spores are highly resistant**."""
            },
            {
                "title": "8. Viva Pearls & Rapid Review",
                "content": """- ECP answer key: sharp instruments should not be sterilized by **boiling**; heat-labile solutions go through **membrane filtration**; gamma rays are cold sterilization `[ECP p530]`.
- The autoclave destroys **heat-labile materials**: its limitation in the key `[ECP p530]`.
- **Ultrasonic cleaning** is for delicate instruments or those with moving parts `[ECP p530]`."""
            },
            {
                "title": "9. Must-Draw Diagram: Autoclave",
                "content": """Draw a vertical cylinder in a case, with water and heater below, a perforated tray holding packs, and a lid carrying discharge tap, pressure gauge and safety valve. Write 121 C, 15 psi, 15 minutes."""
            }
        ],
        "comparisons": [
            {
                "title": "Hot Air Oven vs Autoclave",
                "headers": ["Feature", "Hot air oven", "Autoclave"],
                "rows": [
                    ["**Heat**", "Dry", "Moist, under pressure"],
                    ["**Conditions**", "160 C 2 hours; 170 C 1 hour", "121 C, 15 psi, 15 minutes"],
                    ["**Kills by**", "Protein denaturation, oxidation, electrolytes", "Denaturation and coagulation"],
                    ["**Rubber**", "No, except silicone", "Yes"],
                    ["**Glass, oils, powders**", "Yes", "Oils and powders go to the oven"],
                    ["**Test spore**", "Clostridium tetani, nontoxigenic", "Bacillus stearothermophilus"],
                    ["**Source**", "ECP p523-p524", "ECP p524-p526"]
                ]
            },
            {
                "title": "Sterilization vs Disinfection",
                "headers": ["Feature", "Sterilization", "Disinfection"],
                "rows": [
                    ["**Vegetative forms**", "Killed", "Pathogens killed or reduced"],
                    ["**Spores**", "Killed", "Not necessarily killed"],
                    ["**Example**", "Autoclave", "60% to 70% alcohol"],
                    ["**Used for**", "Critical instruments", "Semicritical and noncritical items"],
                    ["**Source**", "ECP p522, p528", "ECP p522, p528"]
                ]
            }
        ],
        "must_draw": "Autoclave in section: heater, water, tray with packs, lid with discharge tap, pressure gauge and safety valve.",
        "viva_questions": [
            "Define sterilization. (Answer: Freeing an article of all living microorganisms, vegetative or spore [ECP p522].)",
            "What is an antiseptic? (Answer: A disinfectant safe on skin or mucous membrane that prevents infection [ECP p522].)",
            "Bactericidal or bacteriostatic: which only stops multiplication? (Answer: Bacteriostatic [ECP p522].)",
            "What is the most reliable method of sterilization? (Answer: Heat [ECP p523].)",
            "How does dry heat kill? (Answer: Protein denaturation, oxidative damage and electrolyte toxicity [ECP p523].)",
            "Hot air oven time at 160 C? (Answer: 2 hours [ECP p524].)",
            "Hot air oven time at 170 C? (Answer: 1 hour [ECP p524].)",
            "Why cool the oven for 2 hours? (Answer: Sudden cooling may crack the glassware [ECP p524].)",
            "State the autoclave conditions. (Answer: 121 C, 15 psi, 15 minutes [ECP p525].)",
            "What is tyndallization? (Answer: Steam at 100 C for 20 minutes on three successive days [ECP p525].)",
            "Why is boiling not used for surgical instruments? (Answer: Many spores survive it [ECP p525].)",
            "Which spores test an autoclave? (Answer: Bacillus stearothermophilus [ECP p526].)",
            "How are antibiotic solutions sterilized? (Answer: By filtration [ECP p526].)",
            "What is cold sterilization? (Answer: Sterilization by gamma radiation [ECP p526].)"
        ]
    },
    {
        "id": "surg_ecp53_chemical_disinfectants",
        "title": "Chemical Sterilization & Disinfectants: Alcohols, Aldehydes, Phenols, Halogens & Gases",
        "badge": "10-Mark Essay Model",
        "category": "Surgical Therapy",
        "reading_time": "9 min read",
        "key_points": [
            "No disinfectant yet meets every ideal requirement (ECP p526).",
            "Alcohols work at 60% to 70% and do not kill spores (ECP p526).",
            "Formalin 10%: toxoids, vaccines, tissue preservation (ECP p527).",
            "Glutaraldehyde 2% buffered (CIDEX): endoscopes, tubes, metal instruments (ECP p527).",
            "Hypochlorites kill bacteria, fungi, viruses and spores (ECP p527).",
            "Iodophor example: Betadine, containing povidone iodine (ECP p527).",
            "Ethylene oxide boils at 10.7 C and kills all types, including spores (ECP p527).",
            "Biofilm, organic matter and short exposure reduce the effect (ECP p528)."
        ],
        "clinical_pearl": "Alcohol wipes disinfect; they never sterilize. Alcohol has no sporicidal action whatever its brand or contact time (ECP p526).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Classify and describe the chemical agents used for sterilization and disinfection. (Predicted)

### Short Essay (5 marks)

1. Mention the chemicals used for sterilization. [ECP p529]
2. Write short note on sterilization and disinfection. [ECP p529]

### Brief Answers (2-3 marks)

1. Glutaraldehyde. (Predicted)
2. Iodophors. (Predicted)
3. Ethylene oxide. (Predicted)
4. Ideal requirements of a disinfectant. (Predicted)"""
            },
            {
                "title": "2. Requirements of an Ideal Antiseptic or Disinfectant",
                "content": """`[ECP p526]`

1. **Wide spectrum:** bacteria, viruses, protozoa and fungi.
2. Acts in the presence of **organic matter**.
3. High **penetration**, quick action.
4. Stable and effective in **acid and alkaline** conditions.
5. Does **not corrode** metals.
6. Not irritant, **not toxic**; safe and easy to use.
7. Easily available and cheap.

- One that has all these **is yet to be found**."""
            },
            {
                "title": "3. Liquid Agents",
                "content": """| Agent | Strength and action | Uses (ECP p526-p527) |
|---|---|---|
| **Ethyl, isopropyl alcohol** | **60% to 70%** in water; rapid; **no** sporicidal or virucidal action | Disinfection |
| **Formaldehyde** | **10%** aqueous formalin | Toxoid from toxin, bacterial vaccines, tissue for histology |
| **Glutaraldehyde (CIDEX)** | **2%** buffered; less toxic and irritant than formaldehyde | Cystoscopes, endoscopes, bronchoscopes; plastic endotracheal tubes, masks, anesthetic tubing, metal instruments |
| **Phenol** | **1%** is bactericidal | Parent of the next three |
| **Cresols** | Phenol derivative | Infected glassware, floors, excreta |
| **Chlorhexidine** | With cetrimide as **Savlon** | Wounds, preoperative skin |
| **Chloroxylenol** | Phenol derivative | Active ingredient of **Dettol** |
| **Chlorine compounds** | Bleaching powder, sodium hypochlorite, chloramine; hypochlorites are bactericidal, fungicidal, virucidal, **sporicidal** | Disinfection |
| **Iodine, iodophors** | Bactericidal, moderate against spores; iodophors claimed more active than alcoholic iodine | **Betadine** (povidone iodine): soaps, mouth rinses, skin before injections |

- **Metallic salts:** copper, silver, mercury `[ECP p527]`.
- **Hexachlorophene** is another phenol derivative used as antiseptic `[ECP p527]`."""
            },
            {
                "title": "4. Surface Active Agents and Dyes",
                "content": """`[ECP p527]`

- **Surfactants** lower surface tension: **anionic** (soaps: strong detergent, weak antimicrobial), **cationic**, **nonionic**, **amphoteric** ("tego" compounds: detergent and antimicrobial).
- **Aniline dyes:** crystal violet, brilliant green, malachite green. **Acridine dyes:** acriflavine, proflavin, aminacrine. Both **bacteriostatic in high dilution**, low bactericidal action; skin and wound antiseptics."""
            },
            {
                "title": "5. Gases",
                "content": """| Gas | Facts (ECP p527-p528) |
|---|---|
| **Formaldehyde** | Made by adding **potassium permanganate to formalin**; fumigates operation theatres and wards |
| **Ethylene oxide** | Boiling point **10.7 C**; kills **all** microorganisms with viruses and spores; for plastic, rubber, respirators, heart-lung machines, sutures, dental equipment, clothing |
| **Beta-propiolactone** | Condensation product of ketone and formaldehyde; boiling point **163 C**; rapid; used at **0.2%**; better fumigant than formaldehyde |

- Drawback of gas sterilization in the ECP key: ethylene oxide is **hazardous to humans and the environment** `[ECP p530]`."""
            },
            {
                "title": "6. Disinfection: Materials and Factors",
                "content": """**Materials** `[ECP p528]`: alcohol 60% to 70%, chlorine compounds, formaldehyde 10%, glutaraldehyde 2%, hydrogen peroxide, iodophors, phenolics 1%, quaternary ammonium compounds.

**Factors affecting efficacy** `[ECP p528]`

1. Number and location of microorganisms.
2. Their innate resistance.
3. Concentration and potency.
4. Physical and chemical factors.
5. Organic and inorganic matter.
6. Duration of exposure.
7. Biofilms."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- ECP key: alcohol is the one listed agent that is **not sporicidal**; **bleach** is the usual laboratory protection against HIV; **evaporation** alters a disinfectant solution `[ECP p529-p530]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Agents and Spores",
                "content": """Draw three bars: kills spores (ethylene oxide, hypochlorites), partial (iodine), does not kill spores (alcohol), with the strength of each beside it."""
            }
        ],
        "comparisons": [
            {
                "title": "Formaldehyde vs Glutaraldehyde",
                "headers": ["Feature", "Formaldehyde", "Glutaraldehyde"],
                "rows": [
                    ["**Strength**", "10% formalin", "2% buffered"],
                    ["**Toxicity, irritation**", "More", "Less"],
                    ["**Uses**", "Toxoids, vaccines, histology, fumigation", "Endoscopes, plastic tubes, metal instruments"],
                    ["**Trade name**", "Not given", "CIDEX"],
                    ["**Source**", "ECP p527", "ECP p527"]
                ]
            },
            {
                "title": "Alcohol vs Hypochlorite",
                "headers": ["Feature", "Alcohol", "Hypochlorite"],
                "rows": [
                    ["**Bacteria**", "Rapidly killed", "Killed"],
                    ["**Viruses**", "Not killed (ECP)", "Killed"],
                    ["**Spores**", "Not killed", "Killed"],
                    ["**Strength**", "60% to 70%", "Not given"],
                    ["**Source**", "ECP p526", "ECP p527"]
                ]
            }
        ],
        "must_draw": "Bars grouping chemical agents by action on spores: yes, moderate, no, with concentrations.",
        "viva_questions": [
            "At what strength is alcohol used? (Answer: 60% to 70% in water [ECP p526].)",
            "Does alcohol kill spores? (Answer: No [ECP p526].)",
            "What strength of glutaraldehyde is used? (Answer: 2% buffered solution [ECP p527].)",
            "What is the trade name of glutaraldehyde? (Answer: CIDEX [ECP p527].)",
            "Give two uses of formalin. (Answer: Preparing toxoids and preserving tissue [ECP p527].)",
            "What is Savlon? (Answer: Chlorhexidine and cetrimide [ECP p527].)",
            "What is the active ingredient of Dettol? (Answer: Chloroxylenol [ECP p527].)",
            "What are iodophors? (Answer: Compounds of iodine with surface active agents [ECP p527].)",
            "Give an example of an iodophor. (Answer: Betadine, with povidone iodine [ECP p527].)",
            "Which halogen compound kills spores? (Answer: Hypochlorite [ECP p527].)",
            "How is formaldehyde gas generated? (Answer: By adding potassium permanganate to formalin [ECP p527].)",
            "What is the boiling point of ethylene oxide? (Answer: 10.7 C [ECP p527].)",
            "What is ethylene oxide used for? (Answer: Plastic, rubber, respirators, sutures, dental equipment [ECP p527].)",
            "Name three factors that affect disinfectants. (Answer: Concentration, duration of exposure and organic matter [ECP p528].)"
        ]
    },
    {
        "id": "surg_ecp53_instruments_waste",
        "title": "Dental Instrument Classification (CDC) & Biomedical Waste Management",
        "badge": "10-Mark Essay Model",
        "category": "Surgical Therapy",
        "reading_time": "8 min read",
        "key_points": [
            "CDC: critical, semicritical, noncritical, by the risk of transmitting infection (ECP p528).",
            "Critical items pierce tissue: sterilize (ECP p528).",
            "Semicritical items cross the vermilion border: high level disinfection (ECP p528).",
            "Noncritical items do not cross it: surface disinfection (ECP p528).",
            "Waste table: ten categories, each with color and disposal (ECP p529).",
            "Yellow: human anatomical and animal waste, incineration or deep burial (ECP p529).",
            "Blue: sharps, disinfect and shred (ECP p529).",
            "Black: discarded medicines, ash, chemical waste (ECP p529)."
        ],
        "clinical_pearl": "Ask one question of any item: does it pierce tissue, only enter the mouth, or do neither? The answer gives the class and the process together (ECP p528).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Describe the sterilization of dental instruments and disposal of biomedical waste. (Predicted)

### Short Essay (5 marks)

1. Sterilization of dental instruments. [ECP p529]
2. Write a note on Biomedical waste management. [ECP p529]

### Brief Answers (2-3 marks)

1. Critical instruments. (Predicted)
2. Color coding of biomedical waste. (Predicted)"""
            },
            {
                "title": "2. CDC Classification (Table 53.1)",
                "content": """| Level | Criterion | Items | Process (ECP p528) |
|---|---|---|---|
| **Critical** | Used in surgery and **pierce tissues** | Burs, extraction forceps, elevators, needles, files | **Sterilization:** autoclave, chemiclave, dry heat, immersion in full strength glutaraldehyde |
| **Semicritical** | Do not necessarily penetrate, but **cross the vermilion border** into the mouth | Mouth mirrors, handpiece, impression trays | **High level disinfection** |
| **Noncritical** | Do **not** cross the vermilion border or penetrate tissue | Chair light handles, instrument trays, chair controls, air/water syringes, hoses, dental chairs | **Surface disinfection:** phenolics, iodophors, quaternary ammonium compounds |

- **CDC** is the Centers for Disease Control and Prevention.
- **Extra:** many current guides heat sterilize handpieces and any semicritical item that stands heat."""
            },
            {
                "title": "3. Biomedical Waste (Table 53.2)",
                "content": """| No. | Waste | Color | Treatment and disposal (ECP p529) |
|---|---|---|---|
| **1** | Human anatomical: tissues, organs, body parts | Yellow | Incineration or deep burial |
| **2** | Animal: tissues, carcasses, fluid, blood, experimental animals | Yellow | Incineration or deep burial |
| **3** | Microbiology and biotechnology | Yellow and red | Local autoclaving, microwaving or incineration |
| **4** | **Sharps:** needles, syringes, scalpels, blades, glass | **Blue** | Chemical treatment, autoclaving or microwaving, then mutilation or shredding |
| **5** | Discarded medicines, cytotoxic drugs | Black | Incineration or destruction; secured landfill |
| **6** | **Soiled:** cotton, dressings, plaster casts, linen, bedding with blood or body fluid | **Red** | Incineration, autoclaving or microwaving |
| **7** | Solid: tubing, catheters, intravenous sets | Red and blue | Chemical treatment, autoclaving or microwaving, then mutilation or shredding |
| **8** | Liquid: laboratory, washing, cleaning, disinfection | None given | Chemical disinfection, discharge into drains |
| **9** | Incineration ash | Black | Municipal landfill |
| **10** | Chemical: from biologicals, disinfection, insecticides | Black | Chemical treatment: liquids to drains, solids to secured landfill |

- **Extra:** India's Bio-Medical Waste Management Rules, 2016 replaced this ten-category scheme with four color groups (yellow, red, white, blue). Quote the table when citing this book, and check the current rules for practice."""
            },
            {
                "title": "4. Dental Clinic Examples",
                "content": """- **Extracted tooth, excised gingiva:** category 1, human anatomical. **Scaler tip, needle, blade, suture needle:** category 4. **Blood-stained cotton and gauze:** category 6. **Suction tubing:** category 7. (Applied from the table, extra.)"""
            },
            {
                "title": "5. Viva Pearls & Rapid Review",
                "content": """- The answer key asks for **sterilization** of every instrument that penetrates skin or touches normally sterile tissue `[ECP p530]`."""
            },
            {
                "title": "6. Must-Draw Diagram: Three Levels and Four Bins",
                "content": """Draw a mouth outline with three arrows: piercing gingiva (critical), entering the mouth (semicritical), outside (noncritical). Below, draw yellow, red, blue and black bins with their waste."""
            }
        ],
        "comparisons": [
            {
                "title": "Critical vs Semicritical vs Noncritical",
                "headers": ["Feature", "Critical", "Semicritical", "Noncritical"],
                "rows": [
                    ["**Contact**", "Pierces tissue", "Enters the mouth", "Outside the mouth"],
                    ["**Process**", "Sterilization", "High level disinfection", "Surface disinfection"],
                    ["**Example**", "Elevator, bur", "Mouth mirror", "Chair controls"],
                    ["**Source**", "ECP p528", "ECP p528", "ECP p528"]
                ]
            },
            {
                "title": "Yellow vs Red vs Blue vs Black",
                "headers": ["Feature", "Yellow", "Red", "Blue", "Black"],
                "rows": [
                    ["**Waste**", "Anatomical, animal", "Soiled", "Sharps", "Medicines, ash, chemicals"],
                    ["**Shared with**", "Category 3 (with red)", "Categories 3 and 7", "Category 7 (with red)", "None"],
                    ["**Treatment**", "Incineration, deep burial", "Incineration, autoclaving", "Disinfect and shred", "Landfill"],
                    ["**Source**", "ECP p529", "ECP p529", "ECP p529", "ECP p529"]
                ]
            }
        ],
        "must_draw": "Mouth outline with critical, semicritical and noncritical contact, above four color-coded bins.",
        "viva_questions": [
            "What does the CDC classification depend on? (Answer: The risk of transmitting infection [ECP p528].)",
            "What is a critical item? (Answer: One used in surgery that pierces tissue [ECP p528].)",
            "Give three critical instruments. (Answer: Extraction forceps, elevators, burs [ECP p528].)",
            "How are critical items processed? (Answer: By sterilization [ECP p528].)",
            "How is a mouth mirror classified? (Answer: Semicritical [ECP p528].)",
            "What do semicritical items need? (Answer: High level disinfection [ECP p528].)",
            "Classify the air/water syringe in this table. (Answer: Noncritical [ECP p528].)",
            "Name surface disinfectants for noncritical items. (Answer: Phenolics, iodophors, quaternary ammonium compounds [ECP p528].)",
            "How many waste categories does the table give? (Answer: Ten [ECP p529].)",
            "Which color is for sharps here? (Answer: Blue [ECP p529].)",
            "Which color is for human anatomical waste? (Answer: Yellow [ECP p529].)",
            "How is anatomical waste disposed of? (Answer: Incineration or deep burial [ECP p529].)",
            "Where does blood-stained cotton go? (Answer: Red, soiled waste [ECP p529].)",
            "Where does incineration ash go? (Answer: Black, municipal landfill [ECP p529].)"
        ]
    }
]
