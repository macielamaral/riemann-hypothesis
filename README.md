# Fibonacci geometry and the Riemann hypothesis

**Marcelo Maciel Amaral · A research chronology, April–December 2026**

In April I began an AI-assisted investigation of the Riemann hypothesis on my own computers. I wanted to know how much information about the primes a simple aperiodic pattern could carry. One answer turned out to be exact. Count the invariant lines of the Fibonacci matrix modulo a prime and subtract one. At 7, 11 and 5 the answers are −1, +1 and 0. This rule recovers the quadratic character of conductor five at every prime.

Can we control how these contributions add up across long windows? **That is the open problem in this program.** The target is the critical line for the Riemann zeta function and the quadratic Dirichlet function of conductor five. No proof of RH or general GRH is claimed here.

[Chronology](TIMELINE.md) · [Mathematical snapshots and proofs](RESULTS.md) · [Reproduce the checks](REPRODUCE.md) · [Source fingerprints](PROVENANCE.csv)

## Three ways into the mathematics

**A sharp theorem you can check.** Take ten real weights that sum to zero and sample a weighted sum over prime powers at consecutive integers starting at 1. The first sixteen readings can miss a nonzero signal. The first seventeen recover every weight. The [published proof](https://www.gaugefreedom.com/wp-content/uploads/2026/11/prime-power-ramps.pdf#page=13) gives the rank at arbitrary modulus and cutoff. The [Lean project](https://github.com/macielamaral/fibonacci-rh-formalizations/tree/19716d8ac4ec7ce576efa597662dca7d47c92914/prime-power-sampling) verifies this finite theorem and its sharp example.

**A criterion with Michael Rios.** At each square scale we measure how far a weighted count of distinct primes falls below its reference value. Our [joint preprint](https://doi.org/10.65323/gf-lab.2026.005) gives a necessary and sufficient bound on the sum of those shortfalls. The same windows must work for every block. We still need an independent arithmetic proof of that bound.

**How much can one integer tell us?** In [Paper III · Field Note 008](https://www.gaugefreedom.com/an-integer-criterion-for-the-critical-lines-at-conductor-five/), a run of squares is encoded in a single integer. The coefficient 24 in its size bound gives an exact test for the two critical lines. Lowering it to 23 makes the test fail. [Read the criterion](RESULTS.md#5--an-integer-test-for-two-critical-lines) or [reproduce a five-start example](REPRODUCE.md#field-note-008).

## Public papers

| Issue date | Author credit | Research preprint |
|---|---|---|
| 23 November 2026 | Marcelo Amaral | [Fibonacci Cut-and-Project Interval Partitions: Geometry, Entropy, and Shell Estimates](https://doi.org/10.5281/zenodo.24457170) |
| 23 November 2026 | Marcelo Amaral | [Critical Scaling and the Levy Correction Field of the Zeta Gibbs Sector](https://doi.org/10.5281/zenodo.24457284) |
| 23 November 2026 | Marcelo Maciel Amaral | [Prime-power ramps on adelic windows and the degree-five Tate correspondence](https://doi.org/10.65323/gf-lab.2026.004) |
| 29 November 2026 | Marcelo Maciel Amaral and Michael Rios | [From Fibonacci lines to a conductor-five prime annulus](https://doi.org/10.65323/gf-lab.2026.005) |
| 29 December 2026 | Marcelo Maciel Amaral | [An integer criterion for the critical lines at conductor five](https://doi.org/10.65323/gf-lab.2026.008) |

The [Field Note 005 PDF](https://www.gaugefreedom.com/wp-content/uploads/2026/11/Fibonacci-annulus-Gauge-Freedom-Field-Notes-005.pdf#page=1) and [Crossref](https://api.crossref.org/works/10.65323%2Fgf-lab.2026.005) give November 29 as its issue date. My [publications page](https://marcelomacielamaral.com/publications/index.html) lists November 30, the date of the online post in UTC.

My [November 23 essay](https://marcelomacielamaral.com/2026/11/23/riemann-hypothesis-fibonacci-prime-power-ramps/index.html) explains the connection between the first three papers. The [timeline](TIMELINE.md) distinguishes the original research, the external proof audit and the later joint work. It records human and AI contributions.

This retrospective presents selected results and dates. Private research dates are author-reported. Publication dates come from the editions and public records. This companion has its own release history.
