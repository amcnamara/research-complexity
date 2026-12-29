# Affine indicator mass of the forced bit

**MASS · candidate for [mass](../../../../../../OBLIGATIONS.md).** The entire unary promise already separates polynomial-time computation from polynomial affine mass. Locality two suffices for exponential mass even at fixed positive error. The distinction is about the representation of the answer itself. No signed clause identity is required.

## Statement

Use the [forced bit](../../../../../../CONTROL.md) on $m$-bit vertices with fixed locality cap $K$, counting all $N$ bits of the [binary fixed-width descriptions](upper.md). Every bit of both maps is available. Write $`C_{K,m}(\eta)`$ for the minimum real absolute coefficient sum of one deterministic sum of affine-subspace indicators, subject to pointwise absolute error at most $`\eta`$ on both promised sides. Each indicator may use its own system over $`\mathbb F_2`$ of any rank on the printed bits. There are no auxiliary variables, support limits or precision restrictions. Mixed values are unrestricted. The table holds separately for a paid constant and for a free real offset.

| Fixed locality | Exact | Fixed $`0\lt\eta\lt1/2`$ |
|---|---|---|
| $K=1$ | $`2^{\Theta(N)}`$ | $`2^{\Theta_\eta(\sqrt{N\log N})}`$ |
| Every $`K\ge2`$ | $`2^{\Theta_K(N)}`$ | $`2^{\Theta_{K,\eta}(N)}`$ |

The upper bounds can use a Boolean completion at zero error and a function into $[0,1]$ at positive error. A Boolean-valued approximant at error below one half is exact on the promise. At error one half the free and paid optima are zero and one half, respectively, as soon as a red input exists. A constant suffices, and evaluation on red gives the paid lower bound.

For more precision put $`a_{K,m}(\eta)=\log_2 C_{K,m}(\eta)/N`$. For every fixed $`K\ge2`$ we obtain

```math
\begin{aligned}
\frac{K-1}{2(K+1)}&\le\liminf_m a_{K,m}(0)
\le\limsup_m a_{K,m}(0)\le\frac12,\\[0pt]
\frac{K-1}{4K}&\le\liminf_m a_{K,m}(\eta)
\le\limsup_m a_{K,m}(\eta)\le\frac14
\qquad(0\lt\eta\lt1/2).
\end{aligned}
```

Thus the sharp **suprema across fixed localities** of the lower and upper limiting rates coincide, at $1/2$ exactly and $1/4$ for fixed positive error. Each limit uses a fixed $K$ before the supremum is taken. At a single specified $K$ the constants need not be sharp. Already at $K=2$ the respective lower rates are $1/6$ and $1/8$. For each fixed $`K\ge4`$ the gap between exact and approximate log prices on the **same full promise** is at least $`((K-3)/(4(K+1))-o(1))N`$.

## Proof map and adverse tests

* [The locality-two face](face.md) replaces the initialized array in the [earlier wiring parity](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md). That parity becomes one affine indicator. The replacement gives parity of $r$ pair products, with $`2r=\Theta(N)`$. Two signed tests and averaging under affine symmetries give the exact optima on this face at **every** error, covering all ranks including hyperplanes and monochromatic flats. At zero error and $`t=2^r\ge4`$ the paid and free minima are $`(t-1)(t+6)/(2(t+2))`$ and $`(t+1)/2`$. A circuit needs only $r$ ANDs and $`r-1`$ XORs.
* [Upper bounds](upper.md) use a single Boolean completion defined by the first nonmutual edge on the successor orbit. Fixing the successor map leaves only polynomially many possible first failure times across all predecessor records. Approximate the corresponding conjunctions together. At positive error every surviving frequency touches few predecessor records, uniformly in the successor. Parseval gives the upper exponent $1/4$. The argument prices existence, with no efficiency guarantee for generating coefficients.
* [Packed lower bounds](lower.md) use both maps for exact error. A change to either list of names can suppress a second edge. The resulting conjunction is expensive exactly but has a subexponential approximation on this face. A different path with a parallel layer of independent reads and a tree of XORs yields the positive-error rate. Every assignment on either face has one other endpoint and a linear-size ordinary circuit for its colour.
* [Unary maps](unary.md) use the [cyclic product and three-step formula](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md). For positive error a random injection leaves unused rows with independent names. Averaging characters and truncating by number of active rows would turn a small-mass approximation into a low-degree polynomial approximating $`(1-p)^n`$. For exact error a signed correction supported at the first dead name removes repeated frequencies within blocks. Two independent permutations control all other phases, including those on the opposite map. The correction has no small-variation guarantee for positive error.

## Consequence and next decision

The same observations and pointwise guarantee permit much cheaper ordinary computation. In the unary case, even correctness on **all** promised descriptions cannot justify expanding polynomial-time separators into polynomial absolute mass. For higher locality the easy circuits above apply on the displayed families. A transfer would still need to show why correctness on additional descriptions forces a representation of mass $`(N+T(N))^{O(1)}`$ from time $T(N)$, or some other bound strictly below the proved lower rate, with arbitrary sharing and mixed answers. No such implication is established. There is no unrestricted circuit or time lower bound.

A distinct successor test is to allow each term an arbitrary system of quadratic equations on the printed bits, still without auxiliary variables. Both packed examples collapse on their faces, one to simultaneous zero equations and the other to one quadratic equation. Can a different promised family force superpolynomial mass in this model at fixed positive error? First test systems of many equations together, since testing one equation alone gives no control on intersections without a composition argument.

## Priority and coverage

The prior parity construction was already familiar from the preceding assignment. Before comparisons the prediction was that changing its fixed array to pair-product parity would obstruct every rank by Fourier absolute sum. The full-promise exponents and the unary tests were subsequent developments. These are candidate deductions awaiting independent review.

* [Cheung, Hatami, Zhao and Zilberstein, v1 Remark 4](https://arxiv.org/pdf/2409.10634v1#page=3) already give exponential Fourier algebra norm for the quadratic. The approximation obstruction there is elementary by sign correlation. The two exact affine prices and the promise embeddings require further arguments. [Braulov, Filmus and Smal, v1 pp. 3–5](https://arxiv.org/pdf/2612.37676v1#page=3) consider affine Hitting in refutations. The present terms can overlap and need no failed clause.
* [Nisan and Szegedy, 1994, Example 3.11](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=11) use the Chebyshev construction for OR. [Sherstov, Theorem 8.1](https://web.cs.ucla.edu/~sherstov/pdf/pattern-matrix.pdf#page=24) controls approximate trace norm of pattern matrices from approximate degree. Here characters can involve the entire wiring on both sides. The unary sampling estimate uses free choices of unused names and the cost is absolute coefficient sum.
* [Eberhard, Manners and Mrazović, v1 Theorem 4.1](https://arxiv.org/pdf/1510.05987v1#page=10) bound Fourier coefficients of the set of bijections using frequency multiplicities. Our exact calculation needs cancellation for two linked permutations with phases from all links, after ensuring the signed test has only promised support. [Liao, Sotiraki and Zampetakis, v1 Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) address exact endpoint search and fixed-locality completeness. The common-bit promise and these prices require separate reasoning.

I searched the shared program and historical indexes for affine tests, Fourier norms, orbit failures and permutation controls, and paper metadata and semantic indexes for spectral norm, approximate degree, approximate trace norm and permutation sums. The historical index warned of staleness. I sampled offline references and citations under preprint and publication identifiers including arXiv 2409.10634, 1304.0371, 0906.4291, 1510.05987, 2612.13413, 2612.37676 and DOIs 10.19086/da.122971, 10.1007/s00037-015-0110-y, 10.1007/bf01263419, 10.1137/080733644 and 10.4171/jems/841. The S2AG computer science snapshot of 10 November 2026 covers citing years from 2020, Crossref to arXiv is from July 2026, and local arXiv metadata runs through 25 December 2026. Some queries had partial results. The December preprints and the bijections paper lacked resolved S2AG entries in these searches. I checked the cited primary versions. Other editions, related results outside this coverage and priority remain open.

## Replay

From the repository root, using the pinned sibling math checkout for Lean,

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms
for f in flats controls unary
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/{face,upper,lower,unary,result}.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Bounds Flags Suffix
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```

[flats.py](flats.py) enumerates 11, 307 and 26,387 affine spaces at dimensions two, four and six. [controls.py](controls.py) checks all 65,536 two-bit map pairs, the 256 address choices on a 14-bit parallel path, four reduced flag graphs, flag groups through size eight and a small product norm. [unary.py](unary.py) checks 12 two-row inversions, 576 red cycles, blue corrections with one, two or four tails, four double permutation expansions and 49,152 conditional character means. The two-row test deliberately uses a larger interpolation block at size four than required by the asymptotic proof.

Lean 4.19.0 prints only `propext`, `Classical.choice` and `Quot.sound` or subsets. [Bounds.lean](Bounds.lean) checks the three tests given size and signed count inequalities, and accumulation of step errors. [Flags.lean](Flags.lean) checks the abstract mutual tails, source and red transition given blank readouts and a group detector. [Suffix.lean](Suffix.lean) checks inversion at the correct word and at the first differing live row under shift and averaging hypotheses. The instantiations, remaining graph arguments, printed lengths, Fourier calculations, concentration, approximation and asymptotic bounds are hand proofs. The finite checks and formal lemmas give partial coverage only.
