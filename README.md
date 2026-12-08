# AI ML Pocket Reference

A phone-first study app for AI and ML: look up any concept or command in seconds, see it used in a real situation, and practise until you can recall it without notes.

It is one self-contained HTML file (`docs/index.html`). It needs no server, no install and no account, and it works offline once opened.

## What's inside

| Section | Contents |
|---|---|
| **Learn** | 202 concept cards across 9 subjects: machine learning, statistics, deep learning, computer vision, NLP, Gen AI and LLMs, MLOps and data, Git, and commands and code |
| **Projects** | 3 end-to-end production projects (fraud detection, visual defect inspection, a RAG support assistant), stage by stage, with the code and the concepts each stage uses |
| **Practice** | Interview questions, plus 72 scenario-based coding drills in two modes |
| **Progress sky** | The header is a live anime night sky over a city: each subject is a constellation and each card a star that lights up when you learn it, with lines forming between lit stars. Tap a constellation to study that subject |
| **Ranks** | Earn XP as you study and climb nine anime-style ranks, from F (Data Wanderer) to SSS (The Singularity) |

Every concept card has:
- **What it is**, in plain words
- **Picture it**: a diagram drawn for that concept (a loss curve, a decision boundary, a confusion matrix, a git branch graph, a join diagram, a pipeline and so on)
- **A real-life example** drawn as a decision map: a person weighs two or three options and picks the one that fits, with the reason
- **How it works**, **where it's used**, and a code or command example you can copy
- **A memory hook**, an **interview question** with a model answer, and a **common pitfall**

The practice drills cover Git, SQL, pandas and NumPy, scikit-learn, TensorFlow and Keras, Docker/Linux/MLOps, and LLM apps.
- **Fill the gap:** a scenario and code with one line missing. You write it.
- **Spot the mistake:** a scenario and code with one wrong line. You find it and say why.

You earn 10 XP for each card you mark as learned and 15 XP for each drill you solve. Tap your rank badge in the header to see the full ladder; reaching a new rank shows a rank-up screen. The XP values and rank titles live in `content/ranks.py`.

When the app runs inside Claude, typed answers are graded by Claude. In a plain browser, you compare your answer with the model answer and mark it yourself. Saved cards, learned cards, solved drills and your rank are stored in your browser.

## Run it

Open `docs/index.html` in any browser. That's all.

## Build it

The content lives in Python files and is compiled into the single HTML page:

```bash
python build.py
```

`build.py` validates everything before it writes `docs/index.html`, and stops with a list of problems if any check fails:
- every card has a real-life example with exactly one best option
- every card has a picture, and every picture type and kind exists
- every project stage links to concept cards that exist
- every drill has a blank to fill or a valid wrong line
- rank thresholds go up, and the top rank can actually be reached
- no em dashes, and no personal project names (this is a general reference)

It needs only Python 3.8 or later, with no third-party packages.

## Project structure

```
app/template.html     the page: layout, styles and app logic
app/visuals.js        the diagram library that draws every picture
content/
  common.py           E(), the helper that defines one concept card
  cards_*.py          concept cards, one file per subject
  examples_*.py       the real-life example for every card, keyed by card title
  visuals.py          the picture for every card, keyed by card title
  projects.py         the three end-to-end projects
  drills.py           fill-the-gap and spot-the-mistake drills
  ranks.py            XP rules and the rank ladder
build.py              validates the content and writes docs/index.html
docs/index.html       the built app (generated: edit content/, then rebuild)
```

## Adding a concept card

1. Add an `E(...)` entry to the right `content/cards_*.py` file. The fields are documented in `content/common.py`.
2. Add its real-life example, under the same title, to the matching `content/examples_*.py` file.
3. Add its picture, under the same title, to `content/visuals.py`.
4. If the subject's groups in `build.py` count cards, increase the count of the group it belongs to.
5. Run `python build.py`. If it reports a problem, fix it and run it again.

## Credits

Built by Swapnil Yadav, with [Claude](https://claude.ai) (Anthropic) as coding collaborator. The ideas, features and direction are Swapnil's. Claude wrote much of the code and content to his specification.
