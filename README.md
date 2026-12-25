<p align="center"><img src="favicon.svg" width="88" alt="Periodontology Pro icon"></p>

# Periodontology Pro

**Year IV** in the [BDS Clinical Vault](https://krrish41.github.io/bds-vault/): Gingiva and periodontium in health, plaque and calculus, pocket and bone loss patterns, indices, scaling and root planing, flap surgery, and regeneration.

**[Open the website](https://krrish41.github.io/periodontology/)**, **[download the notes as a PDF](https://krrish41.github.io/periodontology/Periodontology_Master_Notes.pdf)** or [read them as Markdown](Periodontology_Master_Notes.md).

If these notes help you, please [star the BDS Clinical Vault repository](https://github.com/Krrish41/bds-vault). It helps students find it.

## What is inside

- **308 topics**, each written as a 15-mark university answer.
- Simple words, types, labelled diagrams, viva questions and flashcards, wherever the topic has them.
- A cheat sheet with the definitions, classifications and numbers that examiners ask for.
- **Voice Walk** reads the notes aloud. **Exam** gives you 25 minutes and marks part by part. **Spotters** hides the labels of a drawing.
- **Search and filters** on every page: by word, by section, or only what is new or was missed. British and American spelling both work.
- Your progress and your own notes are saved in your browser only. There is no account.
- Works on a phone, tablet or laptop, in dark or light mode. Every drawing has a version for both.

## Topics by section

| Section | Topics |
| :--- | ---: |
| Normal Periodontium | 9 |
| Classification and Epidemiology | 18 |
| Etiology of Periodontal Diseases | 37 |
| Periodontal Medicine | 16 |
| Gingival Diseases | 17 |
| Periodontal Diseases | 35 |
| Diagnosis and Treatment Planning | 23 |
| Special Patients and Emergencies | 27 |
| Nonsurgical Therapy | 33 |
| Surgical Therapy | 47 |
| Periodontal-Restorative | 9 |
| Implants | 31 |
| Supportive Periodontal Therapy | 5 |
| Cheat sheet | 1 |

## How a 15-mark answer is marked here

| Part | Marks | What to write |
| :--- | ---: | :--- |
| Definitions | 2 | The textbook definition word for word, with its author. |
| Classifications | 3 | Each classification with its author and every class described. |
| Anatomy, Histology or Pathogenesis | 4 | Structure, cells, fibers, mediators or sequence of events, whichever the topic asks for. |
| Clinical Features, Technique & Management | 2 | What is seen or measured, then treatment steps in order with instruments or drugs. |
| Comparisons & Numbers | 2 | Differences in a table, and exact widths, depths, doses or times. |
| Labelled Diagram | 2 | A neat, labelled drawing of the structure, defect or technique. |

## Books behind the notes

The code after a fact names the book and the page, so you can open it and check. Where two books differ, the notes give the answer to write first and still cite both.

| Code | Book | Authors | Page numbers |
| :--- | :--- | :--- | :--- |
| `CCP` | Carranza's Clinical Periodontology, 10th edition | Newman, Takei, Klokkevold, Carranza | Printed page = page shown minus 40. |
| `ECP` | Essentials of Clinical Periodontology and Periodontics, 5th edition | Shantipriya Reddy | Printed page = page shown minus 26. |

These are study notes, not clinical guidance. Check every drug dose in a current formulary before using it on a patient.

## The whole vault

| Year | Subject | Topics | Website | Notes (PDF) | Repository |
| :--- | :--- | ---: | :--- | :--- | :--- |
| III | **General Surgery Pro** | 24 | [Open](https://krrish41.github.io/general-surgery/) | [Download](https://krrish41.github.io/general-surgery/General_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/general-surgery) |
| III | **General Medicine Pro** | 21 | [Open](https://krrish41.github.io/General-Medicine/) | [Download](https://krrish41.github.io/General-Medicine/General_Medicine_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/General-Medicine) |
| III | **Oral Pathology Pro** | 21 | [Open](https://krrish41.github.io/Oral-Pathology/) | [Download](https://krrish41.github.io/Oral-Pathology/Oral_Pathology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/Oral-Pathology) |
| IV | **Prosthodontics Pro** | 266 | [Open](https://krrish41.github.io/prosthodontics/) | [Download](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/prosthodontics) |
| IV | **Oral and Maxillofacial Surgery Pro** | 480 | [Open](https://krrish41.github.io/oral-surgery/) | [Download](https://krrish41.github.io/oral-surgery/Oral_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-surgery) |
| IV | **Periodontology Pro (this one)** | 308 | [Open](https://krrish41.github.io/periodontology/) | [Download](https://krrish41.github.io/periodontology/Periodontology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/periodontology) |
| IV | **Orthodontics Pro** | 115 | [Open](https://krrish41.github.io/orthodontics/) | [Download](https://krrish41.github.io/orthodontics/Orthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/orthodontics) |
| IV | **Oral Medicine and Radiology Pro** | 971 | [Open](https://krrish41.github.io/oral-medicine-radiology/) | [Download](https://krrish41.github.io/oral-medicine-radiology/Oral_Medicine_and_Radiology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-medicine-radiology) |
| IV | **Pedodontics Pro** | 450 | [Open](https://krrish41.github.io/pedodontics/) | [Download](https://krrish41.github.io/pedodontics/Pedodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/pedodontics) |

## For developers

The site is one static page built by a Python script. Nothing in `index.html` is edited by hand.

```text
content/                 the notes, as Python modules (edit these)
build_master_suite.py    builds the website, the Markdown and the PDF
portal-core/             shared design and engine, copied from the bds-vault repository
index.html, data/        the website; each topic loads when it is opened
topics.json              the topic list, also used by the hub
```

```bash
python build_master_suite.py                     # website, Markdown and PDF (needs Chrome or Edge)
VAULT_SKIP_PDF=1 python build_master_suite.py    # quick build without the PDF
python -m http.server                            # then open http://localhost:8000
```

Every push to `main` publishes the site through GitHub Pages.
