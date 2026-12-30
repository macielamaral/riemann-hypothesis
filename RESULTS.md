# Five mathematical snapshots

[Chronology](TIMELINE.md) · [Reproduce the checks](REPRODUCE.md)

These arguments restate selected results from the public papers. Dates in the chronology refer to the historical records. The explanations here were written for this retrospective.

## 1 · Counting pieces of a Fibonacci window

**Rigorous.** In [Fibonacci Cut-and-Project Interval Partitions](https://doi.org/10.5281/zenodo.24457170), Theorem 8.3, the number of positive-length cells is at most $1+4F_k\sigma$ for $0 \lt \sigma \lt 1$ and all sufficiently large $k$. Here $F_k$ is the Fibonacci radius.

Write $\tau=(1+\sqrt5)/2$ and $d=m+n\tau$ with $m,n$ integral. Let $d^{\ast}$ replace $\tau$ by its conjugate. Consider displacements $|d|\le F_k$, $|d^{\ast}| \lt 1$. As $u$ runs through $[0,\sigma)$ the observed patch consists of the displacements with $u+d^{\ast}\in[0,\sigma)$. Where can the patch change?

Every nonzero $d$ has integer norm $m^2+mn-n^2\ne0$. Thus each positive internal displacement is at least $1/F_k$. Applying the same argument to a difference of distinct displacements gives spacing at least $1/(2F_k)$, because the physical difference has magnitude at most $2F_k$. There are therefore at most $2F_k\sigma$ positive internal values $\alpha \lt \sigma$. Each contributes at most two interior cuts, $\alpha$ and $\sigma-\alpha$. Coincident cuts only lower the count. Add one to the number of cuts to bound the number of cells.

## 2 · The zeta Gibbs limit

**Rigorous.** Choose a positive integer $n$ with probability $n^{-\beta}/\zeta(\beta)$ for $\beta \gt 1$. Put $\varepsilon=\beta-1$. For fixed $\lambda\ge0$,

```math
\mathbb E[e^{-\lambda\varepsilon\log n}]
=\frac{\zeta(1+\varepsilon(1+\lambda))}{\zeta(1+\varepsilon)}
\longrightarrow \frac{1}{1+\lambda}.
```

The simple pole of $\zeta$ at 1 gives the limit as $\varepsilon\downarrow0$. By the continuity theorem for Laplace transforms, $\varepsilon\log n$ converges in law to an exponential variable of mean one. This is [Theorem 2.3](https://doi.org/10.5281/zenodo.24457284). The argument concerns the pole at 1 and imposes no conclusion about the nontrivial zeros.

## 3 · The Fibonacci matrix at each prime

**Rigorous.** The substitutions $L\mapsto LS$ and $L\mapsto SL$ with $S\mapsto L$ have the same letter counts. The letter-count matrix is

```math
M=\begin{pmatrix}1 & 1 \\ 1 & 0\end{pmatrix}.
```

Over the field with $p$ elements, an invariant line has a representative $(t,1)$ since the horizontal line is not invariant. The equation is $t^2-t-1=0$. For odd $p\ne5$ it has two or zero solutions according as 5 is or is not a square modulo $p$. Quadratic reciprocity identifies the sign with $\chi_5(p)$, the quadratic character modulo five. There is one repeated root at 5 and no root at 2. Thus the number of distinct invariant lines is $1+\chi_5(p)$ for every prime.

## 4 · A sharp theorem about finite samples

**Rigorous.** For a real weight $h$ on residues modulo $m$ with sum zero, form

```math
F_h(X) = \sum_{1 \le n \lt X} (X-n)\frac{\Lambda(n)}{n}\,h(n \bmod m).
```

Here $\Lambda(p^a)=\log p$ for $a\ge1$, and $\Lambda$ vanishes elsewhere. For integers $m,B\ge1$, samples 1 through $B+1$ determine precisely the coordinates hit by prime powers up to $B$, together with anything implied by the sum-zero constraint. Indeed the second difference at $2\le n\le B$ is $\Lambda(n)h(n\bmod m)/n$. Conversely only hit coordinates enter the samples. If there are $r$ distinct hit residues, the rank is $\min(r,m-1)$, including the cases $m=1$ and $B=1$.

For $m=10$ the first eight new residues occur at $2,3,4,5,7,8,9,11$. Samples through 16 cannot see $h=\delta_6-\delta_0$. The prime power $16=2^4$ reveals residue 6 at sample 17 with value $\log(2)/16$. Only residue zero is then missing and its value is forced.

[Field Note 004, Theorem 2](https://doi.org/10.65323/gf-lab.2026.004) · [Formal statement and checks](https://github.com/macielamaral/fibonacci-rh-formalizations/tree/19716d8ac4ec7ce576efa597662dca7d47c92914/prime-power-sampling)

## The joint prime-counting criterion

**Rigorous criterion, as stated in the joint preprint.** In [Field Note 005, principal theorem and Corollary 10.2](https://www.gaugefreedom.com/wp-content/uploads/2026/11/Fibonacci-annulus-Gauge-Freedom-Field-Notes-005.pdf) Amaral and Rios use distinct primes and the following tent, with $[t]_+=\max(t,0)$.

```math
w(u)=[4/u-1]_+-3[2/u-1]_++2[1/u-1]_+,\qquad
P_m=\sum_{p\ {\rm prime}}\left(1+\frac{\chi_5(p)}{7}\right)\log(p)\,w(p/m).
```

The tent vanishes outside $[1,4]$. The matrix supplies the signs. The coefficient $1/7$ comes from the arithmetic normalization in Field Note 004. At 5 the weight multiplier is 1.

The paired critical-line assertion for $\zeta(s)$ and $L(s,\chi_5)$ is equivalent, by the preprint's square-sampling theorem, to the existence of one constant $C$ such that for arbitrarily large integers $L\ge2$, **every** dyadic $D=1,2,4,\ldots$ satisfies

```math
\sum_{\substack{L^2\le n\le L^3 \\ D\le n^2 \lt 2D}}
[2n^2\log 2-P_{n^2}]_+\le CD.
```

The same window has to work for every block. **Open in this approach.** We can recover a weight from samples and identify the sign at an individual prime. We still need an independent arithmetic argument controlling how often the weighted count falls short and by how much.

## 5 · An integer test for two critical lines

**Rigorous equivalence in [Field Note 008, Theorem 2](https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer.pdf#page=2).** There are two uses of squares. The start $k$ must be a perfect square. The run it selects consists of the $k$ squares from $k^2$ through $(2k-1)^2$.

[Section 2](https://www.gaugefreedom.com/wp-content/uploads/2026/12/conductor-five-integer.pdf#page=3) constructs a positive integer $J_k$ from gcds of products after deletions and an lcm correction. Each layer $p^a$ receives weight $7+\chi_5(p)^a$. In particular, the weight at every power of 5 is seven. Put

```math
M_k=\sum_{n=k}^{2k-1}n^2=\frac{k(2k-1)(7k-1)}{6}.
```

The critical-line assertions for $\zeta(s)$ and $L(s,\chi_5)$ hold together if and only if, for arbitrarily large integers $L$, the following implication holds for **every perfect square** $k$.

```math
L^2\le k\le L^3/2
\quad\Longrightarrow\quad
J_k\le 2^{14kM_k+24k^3}.
```

The same window condition with 23 replacing 24 is false. The rounding term $49/3$ in the normalized excess is unconditional. The estimate controlling the oscillation around it in §6 assumes both critical lines. **Open in this approach.** Establish the upper bound directly by arithmetic.

**Numerical example.** For $L=6$ the five square starts are $36,49,64,81,100$. The corresponding values of $(\log_2 J_k-14kM_k)/k^3$ round to $23.268,23.249,23.257,23.391,23.338$. This verifies one finite window. [Reproduce the calculation](REPRODUCE.md#field-note-008).
