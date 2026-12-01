<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# The Geometric Phase Lab TA

*Updated 30 November 2026*

| File | Holds |
|---|---|
| `knowledge.json` | the knowledge pack, built by `tools/build_ta.py` from the Lab's own files: the seventeen sections (ledes and Wolfram cells), the language and its glossary, the paper written in the language, the paper's notebook section by section with its summary, the tutorial on the language (`src/tutorial/tutorial_cells.json`, the source of `Geometric-Phase-Language-Tutorial.nb`), and `results.md`; it carries `rules.md` and `tool.json` |
| `rules.md` | the TA's house rules, sent with every question |
| `tool.json` | the one tool, `run_wolfram`, which runs code in GeometricPhaseLabKernel's `gp` mode (the language loaded) |
| `results.md` | the Lab's results and references, written for the pack |
| `exam.json` | the examination: 15 questions (explain, fact, compute, honesty, trap, language), each with its patterns and Noor's reference answer |
| `notebook_ccn2.nb` | the examination runner, for the owner: puts every question to the TA through the kernel and sets Noor's answer beside the TA's |
| `runner_cells.json` | the runner's cells, from which `notebook_ccn2.nb` is built |

## On the Lab's page

**Ask the TA**, the orange button on every section, opens the panel: it knows the section being read and offers a starter question for it; it shows the code the TA ran and its result under each answer. On GitHub Pages it goes through GeometricPhaseLabKernel (`chat`, and `gp` for each `run_wolfram`), with the CCN Key typed under Connect; inside claude.ai it asks Claude through the page's own capability, with the pack embedded, and runs code through the reader's connector. The TA's text is shown as text, never as markup.

## Running the examination (the owner)

`mode = ccn2`, the usual state. The notebook only reads; it writes nothing to the CCN Cloud, and one file of results beside itself on the drive.

1. Evaluation › Quit Kernel. Evaluate cells 1 to 3 (cell 1 must begin `https://www.wolframcloud.com/obj/ccn2/`; cell 3 must show three `True`).
2. In cell 4, type the CCN Key in place of `<the CCN Key>` and evaluate it.
3. Close the notebook without saving.

`res["Compare"]` sets each question, Noor's answer and the TA's answer side by side; `res["Summary"]` counts the passes by kind. The patterns are a check, not a judge: read the answers.

## Tested (30 November 2026)
With the kernel and the chat service replaced by stand-ins: a tool call is run in `gp` mode and its result returned to the TA; answers are checked against their patterns; the results file is written; a key with spaces and every kind of quote mark is sent clean; a placeholder key is refused before any call. The symbols the TA writes in Unicode (ⅆ, ∧, ⨯, ∘, 𝒜, 𝒟) reach the kernel as Wolfram's own characters. The notebook was saved by the front end and read back: four Input cells, each `SyntaxQ` true, comments balanced.

© Computational Classnotes · CC BY-NC-SA 4.0
