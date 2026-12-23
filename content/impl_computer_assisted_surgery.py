# -*- coding: utf-8 -*-
"""
Periodontology Pro: Part 8, Oral Implantology
Chapter 79 Recent Advances in Implant Surgical Technology (CCP Reference, PDF pages 1201-1206)
ECP Reference has no matching chapter.

Essay topics:

1. Computer-Assisted Implant Surgery: Uses, Steps and Registration
2. Navigation, Tracking Systems, Viewers, Advantages and Limits
"""

_NO_PAPERS = """No past question papers are staged in `materials/Periodontology/question_papers/`. All questions below are predicted."""

CHAPTERS = [
    {
        "id": "impl_ch79_cais_steps",
        "title": "Computer-Assisted Implant Surgery (CAIS): Uses, Sequence of Steps & Registration",
        "badge": "10-Mark Essay Model",
        "category": "Implants",
        "reading_time": "9 min read",
        "key_points": [
            "Acrylic stents can be inaccurate or move, giving imprecise implant position (CCP p1201).",
            "Three advances: simulation software, computer-generated guides, and CAIS (CCP p1201).",
            "CAIS coordinates the patient, the image data and the instruments (CCP p1202).",
            "Six steps: acquisition, identification, registration, navigation, accuracy, feedback (CCP p1202).",
            "Markers are anatomic (teeth, bone) or fiducial (pins, screws, stent markers) (CCP p1202).",
            "Registration matches the image geometry with the patient anatomy (CCP p1203).",
            "Three nonaligned points give an unambiguous match (CCP p1203).",
            "Five methods: point, line or curve, surface, volume, projective (CCP p1203)."
        ],
        "clinical_pearl": "Three markers in a wide triangle locate the jaw well; three in a straight row do not. The same rule applies to a stool: spread the legs (CCP p1203).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss computer-assisted implant surgery. (Predicted)

### Short Essay (5 marks)

1. Steps in computer-assisted implant surgery. (Predicted)
2. Registration in navigation surgery. (Predicted)

### Brief Answers (2-3 marks)

1. Fiducial markers. (Predicted)
2. Touch pointer and ultrasound probe. (Predicted)"""
            },
            {
                "title": "2. Why New Technology",
                "content": """- Conventional surgery: full-thickness flap, serial drills with irrigation, position planned from images, models and a **diagnostic wax-up**, avoiding the **inferior alveolar nerve, sinus and teeth** `[CCP p1201]`.
- The link between plan and patient is usually an **acrylic stent**. Errors in making it, its movement, and varied use lead to **imprecise position** `[CCP p1201]`.

**Three recent advances** `[CCP p1201]`

1. **Imaging software** that simulates the implant in a virtual 3D patient made from CT data.
2. **Computer-generated surgical guides** with drill holes from the virtual plan.
3. **Computer-assisted implant surgery (CAIS):** simultaneous **tracking and guidance** of instruments. The most sophisticated and perhaps most promising; can cut time and invasiveness, but needs the most preparation.

- It grew out of **neurosurgery** `[CCP p1202]`."""
            },
            {
                "title": "3. Requirements",
                "content": """- "precise and continuous coordination of the patient, the image data, and the surgical instrumentation" `[CCP p1202]`.
- So it needs (1) **alignment** of patient with images (identification and registration) and (2) a **tracking** system for handpiece and drills `[CCP p1202]`."""
            },
            {
                "title": "4. Sequence of Six Steps",
                "content": """`[CCP p1202]`

1. **Data acquisition:** CT with **fiducial** markers (stent markers, pins, screws) or **anatomic** ones (teeth, bony landmarks). A marker stent must be worn during the scan.
2. **Identification:** markers are touched in the mouth with a tracked **probe**.
3. **Registration:** software finds the best **match** between image and patient. If not validated, add points; the fault may be poor initialization or CT data.
4. **Navigation:** the operator sees the instrument move and is guided to the **target point** in 3D.
5. **Accuracy:** checked during surgery by touching selected teeth with the drill, viewing markers, or refitting the stent.
6. **Feedback:** deviation **stops the drill** (stop-and-go) or gives an **audible or visual cue**."""
            },
            {
                "title": "5. Preoperative Data",
                "content": """`[CCP p1202]`

- **CT and CBCT** are used. Weigh **radiation**, accuracy limits and **scatter from metal** restorations.
- Spiral CT and CBCT can bring the dose down to about that of a **conventional panoramic** film with adequate quality.
- In ordinary planning, markers show the **planned crown**; in CAIS they must also tie the image to the **patient's jaw**.

| Capture device | Merit | Fault |
|---|---|---|
| **Touch pointer** | Fairly accurate | Points not touching the real surface give a **false map** |
| **Ultrasound probe** | Continuous bone data **through mucosa** | Lower accuracy; echo varies with tissue |"""
            },
            {
                "title": "6. Registration",
                "content": """- "Matching between the geometry of the image data with the patient anatomy is called registration." `[CCP p1203]`
- **Five methods:** point-based, line-based or curve-based, surface-based, volume-based, projective `[CCP p1203]`.

| Point | Point-based | Line- or curve-based |
|---|---|---|
| **Data** | A few well-defined, **stable** points, natural or fiducial | Lines or curves measured on CT and with the tracker |
| **Computer work** | Transformation that **minimizes the mean distance** between matched points | Same algorithms adapted to **sets of points** (dense or sparse) |
| **Rule** | **Three nonaligned** points; an **equilateral** tripod is best | Dense segmented surface needed |
| **Errors** | Predictable from distribution of points | Possible errors **rise dramatically** |
| **Source** | `[CCP p1203]` | `[CCP p1203]` |

- **Hough transformation:** compares distances to find matching **triangles** in both sets, then uses the best-fit algorithm `[CCP p1203]`."""
            },
            {
                "title": "7. Viva Pearls & Rapid Review",
                "content": """- Order to recite: acquire, identify, register, navigate, check, feed back `[CCP p1202]`."""
            },
            {
                "title": "8. Must-Draw Diagram: Flow of CAIS",
                "content": """Draw a six-box flowchart from CT with markers to feedback, with a small triangle of three markers on a jaw beside registration."""
            }
        ],
        "comparisons": [
            {
                "title": "Acrylic Stent vs Computer-Assisted Implant Surgery",
                "headers": ["Feature", "Acrylic stent", "CAIS"],
                "rows": [
                    ["**Guide**", "Laboratory-made stent", "Live tracking and guidance"],
                    ["**Errors**", "Fabrication, movement, use", "Registration, data, components"],
                    ["**Preparation**", "Less", "Greatest"],
                    ["**Feedback**", "None", "Stops drill or gives a cue"],
                    ["**Source**", "CCP p1201", "CCP p1201-p1202, p1205"]
                ]
            },
            {
                "title": "Anatomic vs Fiducial Marker",
                "headers": ["Feature", "Anatomic", "Fiducial"],
                "rows": [
                    ["**Nature**", "Natural", "Artificial"],
                    ["**Examples**", "Teeth, bony landmarks", "Tacks, pins, screws, stent markers"],
                    ["**Need**", "Well defined and stable", "Well defined and stable"],
                    ["**Source**", "CCP p1202-p1203", "CCP p1202-p1203"]
                ]
            }
        ],
        "must_draw": "Six-step flowchart of CAIS with three nonaligned markers on a jaw at the registration step.",
        "viva_questions": [
            "What does CAIS stand for? (Answer: Computer-assisted implant surgery [CCP p1201].)",
            "Name three recent advances in implant surgical technology. (Answer: Imaging software, computer-generated guides, CAIS [CCP p1201].)",
            "Why can an acrylic stent mislead? (Answer: Fabrication errors, movement and varied use [CCP p1201].)",
            "What three things must CAIS coordinate? (Answer: The patient, the image data and the surgical instruments [CCP p1202].)",
            "From which specialty did navigation surgery come? (Answer: Neurosurgery [CCP p1202].)",
            "List the six steps. (Answer: Data acquisition, identification, registration, navigation, accuracy, feedback [CCP p1202].)",
            "What is a fiducial marker? (Answer: An artificial marker such as a pin, screw or stent marker [CCP p1202].)",
            "Give two anatomic markers. (Answer: Teeth and bony landmarks [CCP p1202].)",
            "Define registration. (Answer: Matching the geometry of the image data with the patient anatomy [CCP p1203].)",
            "How many registration methods are listed? (Answer: 5 methods: point, line or curve, surface, volume and projective [CCP p1203].)",
            "How many points are needed? (Answer: Three nonaligned points [CCP p1203].)",
            "Which arrangement is most accurate? (Answer: An equilateral tripod [CCP p1203].)",
            "What does the Hough transformation compare? (Answer: Distances between points, to find matching triangles [CCP p1203].)",
            "What is the main fault of the touch pointer? (Answer: Points not in contact with the surface give a false map [CCP p1202].)",
            "What is the merit of the ultrasound probe? (Answer: It captures continuous bone data through the mucosa [CCP p1202].)",
            "How can the system restrict deviation? (Answer: It stops the drill or gives an audible or visual cue [CCP p1202].)"
        ]
    },
    {
        "id": "impl_ch79_navigation_tracking",
        "title": "Implant Navigation: Tracking Systems, Viewers, Advantages & Limitations of CAIS",
        "badge": "10-Mark Essay Model",
        "category": "Implants",
        "reading_time": "8 min read",
        "key_points": [
            "Computer-aided surgery needs accuracy of about 1 mm in one cubic meter (CCP p1203).",
            "Real-time navigation is based on global positioning system technology (CCP p1203).",
            "Mechanical trackers: accurate, but poor with several instruments (CCP p1203).",
            "Magnetic trackers: disturbed by metal such as drill motors (CCP p1203).",
            "Optical trackers with 2 or 3 cameras are dependable and accurate (CCP p1203).",
            "Infrared markers fail when reflections or people block the line of sight (CCP p1204).",
            "Augmented reality shows 3D data over the field, but is not more accurate than a side viewer (CCP p1205).",
            "Three markers must stay visible (CCP p1205).",
            "Complex cases are the most likely to benefit (CCP p1205)."
        ],
        "clinical_pearl": "The usual seating of surgeon and assistant can block an optical tracker: whoever crosses the line between camera and marker interrupts it (CCP p1204).",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _NO_PAPERS + """

### Long Essay (10-15 marks)

1. Discuss tracking systems, advantages and limitations of computer-assisted implant surgery. (Predicted)

### Short Essay (5 marks)

1. Optical tracking. (Predicted)
2. Advantages and disadvantages of CAIS. (Predicted)

### Brief Answers (2-3 marks)

1. Augmented reality in implant surgery. (Predicted)
2. Why magnetic trackers are impractical. (Predicted)"""
            },
            {
                "title": "2. Tracking Systems",
                "content": """- Few products meet the needs of computer-aided surgery: accuracy of about **1 mm in one cubic meter**, reliability, usability. "Real-time" navigation is based on **GPS** technology `[CCP p1203]`.

| System | How | Strength | Weakness |
|---|---|---|---|
| **Mechanical** | **Six-axis** coding robot with a passive arm | Very reliable, highly accurate | Limited with more than one instrument or marker |
| **Magnetic** | Magnetic source and field receiver | None stated | Any **metal mass** (a drill motor, on or off) disturbs it: **impractical** |
| **Optical** | **Two or three cameras** locate markers by stereovision | Dependable and accurate | Needs a clear **line of sight** |

Source: `[CCP p1203]`. Electromagnetic and ultrasound tracking have little use in dentistry `[CCP p1204]`."""
            },
            {
                "title": "3. Optical Tracking in Detail",
                "content": """| Type | Works by | Notes |
|---|---|---|
| **Passive** | Absorbs and processes **ambient light** | `[CCP p1203]` |
| **Active** | Interprets **reflected light** | `[CCP p1203]` |
| **Infrared diodes (IRED)** | Active markers | Superb accuracy; sensitive to **reflections** and to blocked view; less to room light `[CCP p1204]` |
| **Natural-light cameras** | Stereovision | **Cheaper**; sensitive to light, background and marker shape `[CCP p1204]` |

- **Set-up:** stereo cameras, and markers on the contra-angle probe, the ultrasound probe if used, and the patient jig `[CCP p1204, Figure 79-1]`.
- Use a **headset light** with natural-light cameras. With **loose teeth** or unstable markers, use **cortical bone screws** `[CCP p1204]`."""
            },
            {
                "title": "4. Viewers",
                "content": """| Viewer | View | Remarks (CCP p1205) |
|---|---|---|
| **Side viewer or external monitor** | 2D | Surgeon must **look away** from the field |
| **See-through viewer** | Transparent data in the field of view | Field watched all the time |
| **Augmented reality** | **3D**, superimposed, projected to **both eyes** by a head-mounted system | Learned faster; **no gain in accuracy** over 2D; very sensitive to **calibration** and headset stability |

- Both show the virtual implant (axis and target) and the real site together."""
            },
            {
                "title": "5. Advantages and Limitations",
                "content": """`[CCP p1205]`

| Advantages | Limitations |
|---|---|
| 1. Better **accuracy and safety** | 1. **Cost** |
| 2. Surgeon's judgment is kept | 2. Longer **set-up** |
| 3. Can **stop the drill** near vital structures | 3. **Training** is mandatory |
| 4. Simulation before surgery | 4. Accuracy depends on every component |
| 5. Position planned before surgery | 5. Bad data (CT scan, moved markers) hampers registration |
| 6. **Real-time** information | 6. **Three markers** must be visible |
| 7. Helps the inexperienced to improve | |
| 8. Harder cases with more confidence | |
| 9. Less surgical time with a guide | |
| 10. **Minimal or no flap** in some cases | |

- **Verdict:** expensive, not readily available; **complex cases** benefit most. The Science Transfer box says it needs more development before widespread use, and that **robot-assisted** placement is possible in future `[CCP p1203, p1205]`.
- **Practical tip:** without a computer, a second person watching from the **mesiodistal** direction helps the surgeon, who watches **buccolingually** `[CCP p1203]`.
- **Extra:** the chapter describes the technology as it stood when the book was printed (2006 edition)."""
            },
            {
                "title": "6. Viva Pearls & Rapid Review",
                "content": """- Metal spoils magnetic tracking; people spoil optical tracking `[CCP p1203-p1204]`."""
            },
            {
                "title": "7. Must-Draw Diagram: Navigation Set-Up",
                "content": """Draw two cameras above, lines of sight to markers on the handpiece and on the patient jig, a computer screen with the implant axis, and the head-mounted viewer on the surgeon."""
            }
        ],
        "comparisons": [
            {
                "title": "Mechanical vs Magnetic vs Optical Tracking",
                "headers": ["Feature", "Mechanical", "Magnetic", "Optical"],
                "rows": [
                    ["**Parts**", "Six-axis arm", "Source and receiver", "Two or three cameras, markers"],
                    ["**Accuracy**", "High", "Lost near metal", "High"],
                    ["**Main limit**", "One instrument at a time", "Drill motors", "Line of sight"],
                    ["**Fit for CAIS**", "Less desirable", "Impractical", "Preferred"],
                    ["**Source**", "CCP p1203", "CCP p1203", "CCP p1203-p1204"]
                ]
            },
            {
                "title": "Side Viewer vs Augmented Reality",
                "headers": ["Feature", "Side viewer", "Augmented reality"],
                "rows": [
                    ["**Image**", "2D", "3D over the field"],
                    ["**Eyes on the field**", "No", "Yes"],
                    ["**Learning**", "Slower", "Faster, more natural"],
                    ["**Accuracy**", "Same", "Same"],
                    ["**Weak point**", "Looking away", "Calibration, headset stability"],
                    ["**Source**", "CCP p1205", "CCP p1205"]
                ]
            }
        ],
        "must_draw": "Two cameras, marked handpiece and patient jig in clear line of sight, computer screen, and a head-mounted viewer.",
        "viva_questions": [
            "What accuracy does computer-aided surgery require? (Answer: About 1 mm in one cubic meter [CCP p1203].)",
            "On which technology is real-time navigation based? (Answer: Global positioning system [CCP p1203].)",
            "Name three tracking systems. (Answer: Mechanical, magnetic and optical [CCP p1203].)",
            "Why is mechanical tracking less desirable? (Answer: It is limited when several instruments or markers are used [CCP p1203].)",
            "Why are magnetic trackers impractical? (Answer: Drill motors and other metal disturb the magnetic field [CCP p1203].)",
            "How does optical tracking find a marker? (Answer: By stereovision from two or three cameras [CCP p1203].)",
            "What is the weakness of infrared markers? (Answer: Reflections and a blocked line of sight [CCP p1204].)",
            "Name one advantage of natural-light cameras. (Answer: They are less expensive [CCP p1204].)",
            "What is used if teeth are loose? (Answer: Cortical bone screws as markers [CCP p1204].)",
            "What does augmented reality give the surgeon? (Answer: A 3D view of target data over the surgical site [CCP p1205].)",
            "Is augmented reality more accurate than a 2D viewer? (Answer: No advantage in accuracy appears [CCP p1205].)",
            "Give three advantages of CAIS. (Answer: Better accuracy and safety, real-time information, minimal flap in some cases [CCP p1205].)",
            "Give three limitations of CAIS. (Answer: Cost, longer set-up and mandatory training [CCP p1205].)",
            "How many markers must be visible? (Answer: Three [CCP p1205].)",
            "Which cases benefit most? (Answer: Complex or difficult ones [CCP p1205].)"
        ]
    }
]
