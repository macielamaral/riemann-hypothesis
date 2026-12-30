# Research chronology · 2026

[Overview](README.md) · [Evidence and verification](REPRODUCE.md)

Local work follows Los Angeles time. Papers use their issued dates. The short IDs identify selected surviving records. For each result the chronology gives the earliest supporting version I located, with later drafts and archived copies identified separately. These records do not establish priority over other researchers. Full source IDs, original timestamps and SHA-256 document digests appear in [PROVENANCE.csv](PROVENANCE.csv).

## 1 · Original Fibonacci research

Marcelo Maciel Amaral directed the research with AI assistance. Early work explored several possible routes. The conductor-five criterion took shape later.

Private correspondence is retained in the author's evidence archive and is not reproduced here. Manuscript development dates are distinguished from public release dates.

| Date | Milestone and status | Record |
|---|---|---|
| April 7 | I told colleagues I was setting up a local AI-assisted effort to investigate RH. A statement of intent. | Dated sent correspondence; private archive |
| April 9 | I opened the research repository. That evening it held a finite model-set implementation and exact Fibonacci word and pair counts. | `434d9fc` launch · `bccbb37` model, substitution |
| April 15–17 | A working note identified a limitation of a proposed lattice construction. On April 17 I reported obstacles and promising partial results, with RH still open. | `9108376` scope · April 17 is correspondence |
| April 22 | A uniform shell bound on fixed compact interior windows. Rigorous statement in [Fibonacci partitions](https://doi.org/10.5281/zenodo.24457170), Theorem 5.11. | `f241986` windows |
| April 28 | A bound of $1+4F_k\sigma$ on the number of interval atoms. See [the proof](RESULTS.md) and Theorem 8.3 of the same preprint. | `aaf3228` atoms |
| May 20–31 | Early versions of two manuscripts on Fibonacci partitions and Fisher–Rao geometry, later referred to as A and B. | `a5a9d76` B-first · `8075ade` A-first · `263fec3` draft-A, draft-B |
| June 2 and 17 | I circulated two manuscripts privately. Both PDF attachments in each message match the May 31 drafts byte for byte. | Dated sent correspondence with manuscript attachments; private archive |
| June 24 | A third manuscript and revised copies of A and B were archived. I circulated all three that day. | `a955edf` C-first · `ed3bf01` revision-A, revision-B, revision-C |
| June 24–27 | A research note and a separate derivation examined a limitation of fixed finite-rank frequency models. Historical milestone only. | `3b3c09b` frequency-note · `b8b58c1` frequency-check |
| July 2–3 | Exponential scaling of the zeta Gibbs law and its correction term. The first result was recorded at 23:42 Pacific, already July 3 UTC. See [Gibbs scaling](https://doi.org/10.5281/zenodo.24457284), Theorems 2.3 and 4.1. | `bbc5bc9` scaling · `bf1fb94` correction |
| September 1 | I recirculated the same two May 31 PDFs and described the missing link to RH. | Dated sent correspondence with manuscript attachments; private archive |
| September 14 and October 7 | Local degree-two and degree-five Tate calculations. These records concern local geometry. They establish no global prime estimate. | `eb8a915` degree-two · `b75b1c0` degree-five |

<details>

<summary>SHA-256 fingerprints of the correspondence and attachments</summary>

The five message digests below cover the original exported email files, including headers and attachments. Each attachment digest covers the decoded file bytes. The PDF digests match the May 31 versions in the [manifest](PROVENANCE.csv). Matching hashes identify copies. The dates rely on the retained correspondence.

| Date (2026, Pacific) | Message SHA-256 | Attachments |
|---|---|---|
| April 7 | `15a48c9eccc97fd2a472384debcd2bcd13a7be482f77a89d83afff193b227e81` | April-PNG |
| April 9 | `3aff7ed3247ac356d7e57efda58c5b8dc2cfaa85e39cd0fb920fb444f33cb9ed` | April-PNG |
| June 2 | `e5f6f54dabe40eb0dc8eed1c509b02d6e5442ab23dad54d2c21466a2703000a2` | draft-A, draft-B |
| June 17 | `2b9a9c9ee222e15cbf9cebbf035d8902387fcb9b39477d1334cc3c33edfb4ff0` | draft-A, draft-B |
| September 1 | `0bde411ae46965bc5c8525eb4ea63126322de1a5bee6909b675baa662a9634ff` | draft-A, draft-B |

| Attachment | SHA-256 |
|---|---|
| draft-A | `b9fb4d42a2ab6145fca3b9a9745088469b39b8e512ff35fe2828f587aa11e172` |
| draft-B | `38e97c42062d4b0bbe1edb0727838959b02279c2f521b59fdcc8e5c700962899` |
| April-PNG | `eb50994dbc13a3549d0172c0fc34ecb366d554530d112786de6ff15c73a5b45c` |

</details>

## 2 · Checking other work

This activity is reported separately from the author's mathematical results.

| Date | Scope and status | Record |
|---|---|---|
| October 7 | A limited check of external Lean results for a region to the right of $7/8$. The source theorems belong to the external authors. | `b75b1c0` external-check |
| November 20 Pacific / November 21 UTC | Review of the [Alpöge announcement](https://math.mit.edu/~drew/grh/) began. The initial logical deduction assumed a nonvanishing input. The dated internal review also records the finite sampling calculation. | December 21 archive `16a0c83` audit, review |

The main research history goes from October 7 to December 21 without an intervening commit. November review dates come from dated reports. The following publications have independent public records.

## 3 · Published results and the conductor-five criterion

| Date | Result and verification status | Evidence |
|---|---|---|
| November 23 | The two Zenodo preprints appeared under the name Marcelo Amaral. [Paper A, Fibonacci partitions](https://doi.org/10.5281/zenodo.24457170) and [Paper 06, zeta Gibbs scaling](https://doi.org/10.5281/zenodo.24457284) have distinct DOIs. | Local PDF copies archived December 21, `16a0c83` A-copy, Gibbs-copy |
| November 23 | [Field Note 004](https://doi.org/10.65323/gf-lab.2026.004), by Marcelo Maciel Amaral, gives the finite rank theorem and sharp level-ten example. Its analytic discussion identifies dependencies on external work. | [Dated essay](https://marcelomacielamaral.com/2026/11/23/riemann-hypothesis-fibonacci-prime-power-ramps/index.html) `6034849` · publisher PDF 004 · research edition `16a0c83` rank |
| November 29 | [Field Note 005](https://doi.org/10.65323/gf-lab.2026.005), by Marcelo Maciel Amaral and Michael Rios, gives the paired square-sampling criterion. The [PDF](https://www.gaugefreedom.com/wp-content/uploads/2026/11/Fibonacci-annulus-Gauge-Freedom-Field-Notes-005.pdf#page=1) and [Crossref](https://api.crossref.org/works/10.65323%2Fgf-lab.2026.005) give November 29 as the issue date. The [online post](https://www.gaugefreedom.com/from-fibonacci-lines-to-a-conductor-five-prime-annulus/) appeared at 07:10 UTC on November 30, still November 29 in Los Angeles. The [publications page](https://marcelomacielamaral.com/publications/index.html) lists November 30. | December 21 archive `770f983` joint-draft · `16a0c83` published PDF 005 |
| December 28 Pacific / December 29 UTC | [Public Lean formalization](https://github.com/macielamaral/fibonacci-rh-formalizations/commit/19716d8ac4ec7ce576efa597662dca7d47c92914) of the finite sampling theorem and sharp example. The prime-window estimate remains open in this approach. | `19716d8` formal |
| December 29 | Marcelo Maciel Amaral published [An integer criterion for the critical lines at conductor five](https://www.gaugefreedom.com/an-integer-criterion-for-the-critical-lines-at-conductor-five/) as Gauge Freedom Field Notes 008 (Paper III). Theorem 2 gives the sharp 24 versus 23 test on common windows. A direct arithmetic proof of the bound remains open. Research preprint, not peer reviewed. | [DOI](https://doi.org/10.65323/gf-lab.2026.008) · [PDF](https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer.pdf) `008` · [source and checks](https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer-supplement.zip) `008-supplement` |

## Contributions and boundaries

- **Original program and solo papers.** Marcelo Maciel Amaral chose the questions, directed the work and retained responsibility for the publications. Michael Rios and Raymond Aschheim contributed discussions acknowledged in the papers. GPT and Claude assisted with the partition proofs. AI tools assisted drafting and reviewing the Gibbs paper.
- **Field Note 004.** Amaral directed the research and methodology. GPT and Codex systems carried out most formal analysis, software, validation and initial drafting. Gemini and Claude contributed specific mathematical reviews. See p. 20 for the full account.
- **Field Note 005.** Amaral supplied the line counts and normalization and proposed square sampling with the one-sided detector. Rios contributed the marked isogeny, energy formulation, physical model and common-window corollary, among other results. Both authors approved the paper. Its closing pages credit AI assistance with derivations, drafting and checks.
- **Field Note 008.** Amaral directed the research and coordinated the checks and writing. The annulus and one-sided detector build on earlier work with Rios. GPT and Codex assisted with factorial comparisons, the integer threshold and drafting. Claude provided additional checks. See the [contribution statement](https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer.pdf#page=14).
- **Formal proof and this retrospective.** Amaral is the author and responsible maintainer of the Lean project. OpenAI Codex implemented and tested the formalization and prepared this retrospective and its finite checks. The paper's author credits apply to the paper itself. The historical review does not certify every earlier draft or claim novelty for a standard observation.
