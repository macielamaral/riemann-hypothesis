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

## Field Note 008

The [published article](https://www.gaugefreedom.com/an-integer-criterion-for-the-critical-lines-at-conductor-five/) links to the 14-page preprint and its source supplement. From this repository, use a fresh directory and check both downloads before unpacking. The two scripts require Python 3.10 or newer and python-flint 0.9.0.

```bash
set -eu
tmp=$(mktemp -d)
curl -fLSs https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer.pdf -o "$tmp/008.pdf"
curl -fLSs https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer-supplement.zip -o "$tmp/008.zip"
python3 check.py --compare 008 "$tmp/008.pdf" --compare 008-supplement "$tmp/008.zip"
unzip -q "$tmp/008.zip" -d "$tmp/edition"
(
    cd "$tmp/edition"
    sha256sum -c SHA256SUMS
    python3 -m venv .venv
    .venv/bin/python -m pip install -r verification/requirements.txt
    cd verification
    ../.venv/bin/python check_runs.py
    for bits in 128 192; do
        ../.venv/bin/python verify_threshold.py --bits "$bits" --brackets "check$bits.csv"
        cmp threshold_brackets.csv "check$bits.csv"
    done
)
```

**Exact finite and numerical checks.** The deletion gcds agree for $k=1$ through $5$. The [five starts at $L=6$](RESULTS.md#5--an-integer-test-for-two-critical-lines) all fall between 23 and 24 after normalization. The verifier reproduces 58 zeta brackets and 98 conductor-five brackets at both precisions. The bound on the remaining zero contributions assumes both critical-line assertions. These computations leave the arithmetic window estimate open.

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

Each row identifies a selected source document. The first column is the timeline key. The original Git commit, author date and commit date refer to the source collection. Those fields are blank for the standalone publisher downloads, private correspondence and its separately listed image attachment. Dates include their original offsets. SHA-256 covers the exact document bytes, without normalizing whitespace or line endings. A related DOI locates a later or associated publication and implies no equality of versions.

| Collection | What a reader can check |
|---|---|
| archive | The author holds the originals. Holders of a particular copy can compare it with its fingerprint using `python3 check.py --compare RECORD FILE`. The private history is not part of this repository. |
| essay | The public [essay](https://marcelomacielamaral.com/2026/11/23/riemann-hypothesis-fibonacci-prime-power-ramps/index.html) is rendered from a source document. The fingerprint covers the archived source, not the HTML. |
| correspondence | The five `mail-YYYY-MM-DD` records cover exported messages exactly as saved, in Pacific date order. Line-ending changes or forwarding can change a message digest. |
| attachment | The April messages share a PNG. The three later messages each contain the same two PDFs, recorded once under `draft-A` and `draft-B`. Compare decoded attachment bytes. See the [timeline](TIMELINE.md) for the mapping. |
| publisher | The downloaded Field Note 004 and 008 PDFs and the 008 supplement ZIP. The `rank` row refers to a different research edition. |
| lean | The public, pinned `Solution.lean` file. |

A matching digest establishes file identity. A new digest cannot certify when someone first possessed those bytes. The original Git IDs identify historical snapshots and are not commits in this companion. [GitHub distinguishes author and commit dates](https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference). For independent date evidence, use the DOI records, public editions or a separately retained contemporary copy. No historical date has been assigned to a new public commit.
