# How to check this record

[Timeline](TIMELINE.md) · [Mathematics](RESULTS.md) · [Manifest](PROVENANCE.csv)

## Offline checks

From this directory, with Python 3.10 or later, run

```bash
python3 check.py
```

**Numerical, exact finite checks.** This tests the manifest format and enumerates the invariant lines at the 26 primes through 101, including 2 and 5. It applies the proved rank formula at cutoffs 15 and 16, then evaluates the witness at all 17 starts using rational coefficients of the prime logarithms. Expect ranks 8 and 9 and a first signal of $\log(2)/16$. This tests finite instances. It cannot authenticate historical dates, verify a file you do not have, or bound an infinite family of prime sums.

## Check the editions

Run these commands from the directory containing `check.py`. The downloads go into a fresh temporary directory.

```bash
set -eu
tmp=$(mktemp -d)
curl -fLSs https://www.gaugefreedom.com/wp-content/uploads/2026/11/prime-power-ramps.pdf -o "$tmp/004.pdf"
curl -fLSs https://www.gaugefreedom.com/wp-content/uploads/2026/11/Fibonacci-annulus-Gauge-Freedom-Field-Notes-005.pdf -o "$tmp/005.pdf"
python3 check.py --compare 004 "$tmp/004.pdf" --compare 005 "$tmp/005.pdf"
```

Each comparison reads the bytes without rewriting them. A mismatch means the copy differs and needs inspection. The field-note downloads matched rows `004` and `005` during preparation. The Zenodo rows `A-copy` and `Gibbs-copy` identify archived copies. Public DOI metadata was checked separately. No byte match to those two deposited PDFs is asserted.

## Check the formal proof

The Lean development stays in its [own public repository](https://github.com/macielamaral/fibonacci-rh-formalizations). From this directory, with Git, Elan, access to the pinned dependencies and a working Linux Bubblewrap sandbox, run

```bash
set -eu
tmp=$(mktemp -d)
pin=19716d8ac4ec7ce576efa597662dca7d47c92914
git clone https://github.com/macielamaral/fibonacci-rh-formalizations.git "$tmp/proofs"
git -C "$tmp/proofs" checkout --detach "$pin"
test "$(git -C "$tmp/proofs" rev-parse HEAD)" = "$pin"
python3 check.py --compare formal "$tmp/proofs/prime-power-sampling/Solution.lean"
(
    cd "$tmp/proofs/prime-power-sampling"
    lake exe cache get
    lake build
    lake comparator
)
```

The reference is [Field Note 004, Theorem 2](https://doi.org/10.65323/gf-lab.2026.004). Check `finite_sample_rank` and `level_ten`. The challenge contains placeholders by design. The solution supplies the proofs. The kernel statement in Lean covers arbitrary weights and permits $B=0$. Restrict to sum-zero weights and $B\ge1$ for the printed statement. The [project documentation](https://github.com/macielamaral/fibonacci-rh-formalizations/tree/19716d8ac4ec7ce576efa597662dca7d47c92914/prime-power-sampling) describes the assumptions and the scope of verification.

## How to read the provenance manifest

Each row identifies a selected source document. The first column is the timeline key. The original Git commit, author date and commit date refer to the source collection. Those fields are blank for the standalone publisher download, private correspondence and its separately listed image attachment. Dates include their original offsets. SHA-256 covers the exact document bytes, without normalizing whitespace or line endings. A related DOI locates a later or associated publication and implies no equality of versions.

| Collection | What a reader can check |
|---|---|
| archive | The author holds the originals. Holders of a particular copy can compare it with its fingerprint using `python3 check.py --compare RECORD FILE`. The private history is not part of this repository. |
| essay | The public [essay](https://marcelomacielamaral.com/2026/11/23/riemann-hypothesis-fibonacci-prime-power-ramps/index.html) is rendered from a source document. The fingerprint covers the archived source, not the HTML. |
| correspondence | The five `mail-YYYY-MM-DD` records cover exported messages exactly as saved, in Pacific date order. Line-ending changes or forwarding can change a message digest. |
| attachment | The April messages share a PNG. The three later messages each contain the same two PDFs, recorded once under `draft-A` and `draft-B`. Compare decoded attachment bytes. See the [timeline](TIMELINE.md) for the mapping. |
| publisher | The exact downloaded Field Note 004 PDF. The `rank` row refers to a different research edition. |
| lean | The public, pinned `Solution.lean` file. |

A matching digest establishes file identity. A new digest cannot certify when someone first possessed those bytes. The original Git IDs identify historical snapshots and are not commits in this companion. [GitHub distinguishes author and commit dates](https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference). For independent date evidence, use the DOI records, public editions or a separately retained contemporary copy. No historical date has been assigned to a new public commit.
