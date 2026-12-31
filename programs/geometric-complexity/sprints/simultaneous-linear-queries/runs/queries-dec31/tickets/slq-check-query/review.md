# Checking a shared list for all outputs

| Statement | Verdict at the cubic cap |
|---|---|
| $`T(u)=O(u^2\log\log u/\log u)`$ for all sufficiently large integers | **Confirmed.** The rectangular construction pays for every label at every slot. A uniform estimate across all rounding jumps is given below. |
| For every $`\varepsilon\gt0`$ and integer $U$, some $`u\ge\max(2,U)`$ has $`T(u)\lt\varepsilon u^2`$ | **Confirmed separately.** A seven-product family suffices even without the rectangular argument. This refutes the quadratic lower bound in the [brief](../../../../SPRINT.md). |

I checked [slq-construct](https://github.com/amcnamara/research-complexity/tree/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct) at `3c37c6027079c26f98b873eb820c34210e9ec46d`. All eight SHA-256 digests, including the result, matched `git show`. Before this review I had checked the two transfers and seen the program records, sprint, controls, initial digit suggestion, query literature and RECURSE's earlier weighted prices and sign tables. I had seen no proof or implementation of these upper bounds. I froze a coefficient test, adversarial digits, ragged blocks, storage counts and parameter jumps before reading the new evidence.

The question charges distinct scalar readings of a real matrix $W$ from one dictionary chosen for the length. The single selected set depends only on the query $`a\in\{0,\ldots,u^4-1\}^u`$ and the dictionary. Real coefficients, selection work and precision are free. For each input row $i$, the independently checkable target on input column $j$ and output $e$ is

```math
 \sum_{\ell\in S_a} v_\ell(a)_e (D_\ell)_{ij}
 = a_i \mathbf 1_{j=e}. \qquad (1)
```

Summing against every $`W_{ij}`$ recovers exactly $`W^\top a`$. The off-diagonal zeroes are as important as the requested diagonal entries.

## Rectangular construction

Follow [the pinned equations (5)–(6)](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md#L16-L128) with base-two logarithms and

```math
 \begin{aligned}
 L&=\lfloor\log_2 u\rfloor,& t&=\lceil 4\log_2 u\rceil,&
 d&=\lceil\log_2(2t)\rceil,\\[0pt]
 m&=10d,& M&=12d,& R&=2^{m-1},\qquad J=\binom{M}{2d}2^m.
 \end{aligned}
```

### What survives the restriction

Expanding the five local products gives the six allowed trace monomials with coefficient one. To check all the unwanted terms I compared the two index counts directly. Let $x$ be the indicator of row one in the second factor minus that of column one in the first. Let $y$ be the indicator of row two in the third factor minus that of column two in the second.

| Extra monomials in the parent's entry notation | $x$ | $y$ |
|---|---:|---:|
| $`bfj,egl`$ | 1 | 0 |
| $`-dgk,egk`$ | 1 | $-1$ |
| $`-cil,eil`$ | 0 | 1 |

For every retained triple of word entries both totals vanish. Indeed the first two compared counts each equal $`2d`$ and the last two each equal $d$. First exclude any monomial with $`x=1`$, then exclude the remaining extra terms with $`y=1`$. This argument concerns individual coefficients. They factor across the $M$ coordinates by distributing the independent product choices, even for arrays with no tensor factorization. The fifth local product uses only column one of the first input, so more than $`2d`$ such choices give a zero first leg. The surviving sum is exactly the restricted trace.

Each retained intermediate word $j$ has $`2^m=2R`$ allowed row words $`I_j`$ and $`\binom{2d}{d}\ge2^d\ge2t`$ allowed digit words $`K_j`$. For the binomial estimate, take one element from each of $d$ fixed pairs. All $J$ supports must work at once. Draw one binary vector $`p_\alpha`$ of length $R$ for each row word and one binary vector $`q_\beta`$ of length $t$ for each digit word, independently. On a fixed support of size $s$ a given nonzero mod-two functional kills all vectors with probability $`2^{-s}`$. A union bound over functionals and supports gives failure probability at most $`J(2^{-R}+2^{-t})`$. This is less than one for the lengths checked below. Overlap between supports is harmless. Odd minors remain invertible over the reals. Fix a successful assignment and ordered bases once. A finite lexicographic search would suffice.

### Testing the decoder on one matrix entry

Write $`c_\lambda(\beta,\alpha)`$ for a surviving third leg's signed coefficient on a word pair. For one binary digit at place $k$ (starting at zero) of row $h$, its contribution to the address is

```math
 Z_{\lambda h k}=\sum_{\beta,\alpha} c_\lambda(\beta,\alpha)
       q_\beta(k)p_\alpha(h),\qquad
 \sum_{h,k}|Z_{\lambda h k}|\le tR\,2^M=:H.
```

Indeed every local third leg has at most two unit entries in absolute value. The entries of $Z$ are integers. In particular no inverse, output coefficient or power of two for a digit place enters this address.

Let $`F_\lambda(i,j)`$ be the first leg on an input unit at row $i$ and column $j$, after expressing that row unit in the $p$ basis for $j$. Let $`G_\lambda(e)`$ be the second leg on output unit $e$, after expressing $`(2^k)_{0\le k\lt t}`$ in the $q$ basis for $e$. All other intermediate words in those respective inputs have zero coefficients. The trace makes the product zero when $`j\ne e`$. When $`j=e`$, the two reconstructions give the $h$ entry of row unit $i$ and the $k$ entry of the place-value vector. Thus

```math
 \sum_\lambda G_\lambda(e) F_\lambda(i,j) Z_{\lambda h k}
   =2^k\mathbf1_{h=i}\mathbf1_{j=e}. \qquad (2)
```

This checks the directions of both inverse maps. Their entries can be large or fractional.

Set $`B=2H+1`$ and take $g$ maximal with $`B^g\le u`$. Partition into tiles with $`gR`$ rows and $J$ columns. Split each tile into $g$ slices of $R$ rows. Extend by zero at the ends. For each tile and surviving path $`\lambda`$, store **every** label $`y\in\{-H,\ldots,H\}^g`$ as a separate scalar reading. Its coefficient on slice $r$ at position $`(i,j)`$ is $`y_r F_\lambda(i,j)`$, zero outside the tile.

For the query, let $`X_{rhk}`$ be the corresponding bit of the padded row weight. The largest weight fits because $`u^4\le 2^t`$. Pick one label per slot by $`y_r=\sum_{h,k}Z_{\lambda h k}X_{rhk}`$. The mass bound includes every possible carry pattern. Decode with $`G_\lambda(e)`$ for outputs in that column tile and zero elsewhere. For a fixed input unit only its own tile and slice contribute. By (2) the sum becomes (1), including in the final partial tile. There is one scalar per selected slot, even when many outputs use it. Neither the weight digits nor the decoder require another observation of $W$.

### Counting all alternatives and all sizes

Count by the number $v$ of occurrences of product five. Let $`A_v=\binom{M}{v}4^{M-v}`$. For $`v\lt2d`$,

```math
 \frac{A_v}{A_{v+1}}=\frac{4(v+1)}{M-v}\le\frac45,\qquad
 N=\sum_{v=0}^{2d} A_v\le5A_{2d}=10RJ.
```

This counts even surviving terms that become zero after encoding. Put $`P=\lceil u/(gR)\rceil`$ and $`Q=\lceil u/J\rceil`$ when $`g\gt0`$. The selected list has $`s=PQN`$ distinct indexed slots. There are $`sB^g`$ labels in storage, including duplicates of the same measurement.

Here is a sufficient uniform cutoff. For $`d\ge20`$ (in particular $`u\gt2^{65536}`$),

```math
 1840d\lt 2^{d-4}\le L\le t\le2^{d-1}.
```

The first inequality holds at 20 and persists by doubling. The second follows from $`2^{d-2}\lt t=\lceil4\log_2 u\rceil`$, since $`2^{d-2}`$ is integral. Now $`R\ge t`$ and $`2J\le2^{22d+1}\lt2^L`$, proving the claimed simultaneous span estimate. Also $`B=t2^{22d}+1\le2^{23d}`$. Maximality gives $`L\lt23d(g+1)`$, whence $`g\ge1`$ and $`L\le46dg`$. Since $`g\le L`$, both $`gR`$ and $J$ are at most $u$. Therefore $`PgR\le2u`$ and $`QJ\le2u`$, giving

```math
 gs\le40u^2,\qquad Ls\le1840d\,u^2,\qquad s\lt u^2,\qquad sB^g\le u^3.
```

This proves the all-size rate because $`d=O(\log\log u)`$ and $`L=\Theta(\log u)`$. It needs no divisibility or monotonicity across changes in the parameters. At smaller sizes one can always store and charge all $`u^2`$ entries.

## Separate refutation by the square construction

The all-size proof already implies the second statement. I also checked the [other construction](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md#L35-L110) on a family where the tile counts are exact. Reuse letters locally. For $`m\ge4`$ set $`t=2^m`$, $`g=t/16`$, $`u=t^{4g}`$. Then $`u^4=t^t`$. For each bundle position take $t$ rows of base-$t$ digits and multiply that square digit matrix by the matrix with entries $`t^k z_j`$. Its product entries are the desired $`a_i z_j`$.

Under the seven-product recursion a left leaf is a signed sum of at most $t$ digits, with magnitude below $`t^2`$. The right leaf depends only on the test vector and is common to all $g$ bundle positions. Thus one label of $g$ left values scales the leaf's output matrix on all those positions. Pair it with $W$ once. The seven-product identity gives the same coefficient test (1) by taking basis vectors for $z$. Even if the recursion is implemented by arbitrary injection into the padded rows, only rows in the image enter (1).

There are $`u/(tg)`$ row tiles and $`u/t`$ column tiles. The storage multiplier $`(2t^2+1)^g\le t^{4g}=u`$, and

```math
 \frac{s}{u^2}=\frac{7^m}{t^2g}=16(7/8)^m.
```

For any $`\varepsilon\gt0`$ and integer $U$, take $m$ large enough that $`u\ge\max(2,U)`$ and the ratio is strictly below $`\min(1,\varepsilon)`$. The dictionary then fits the cubic cap. This proves the quantified refutation with no rectangular multiplication assumption.

## What was verified

* **Pinned code.** I replayed both Python files from the pinned bytes, including the tensor sweeps, dense changes of basis, toy tiles, and integer boundary counts. Both passed. I also replayed both Lean files. `SharedDigits.below` gives the second statement directly for natural thresholds (replace a negative integer threshold by zero). Its selected pairs have distinct first coordinates. `FixedCounts.fixed`, `mass` and `pruned` check the raw restricted coefficients, third-leg mass and omissions. All seven pinned axiom reports passed.
* **Independent Lean.** [Bundle.lean](Bundle.lean) takes (2) and the integer mass bound as the two fields `Tile.unit` and `Tile.mass`. It proves address bounds, binary expansion, the padded common selection and decoding for every real input and output, including the storage cardinality. [Costs.lean](Costs.lean) counts the surviving sum from its binomial expression and proves the integer estimates above, including strict saving and the cap. It takes the displayed parameter ranges, the two inequalities defining maximality of $g$ and the upper ceiling inequalities as premises. Across the pinned and independent code the axiom reports use only `propext`, `Classical.choice` and `Quot.sound`, or a subset.
* **Hand proofs.** The word indexing and support sizes, simultaneous choice of binary bases, interpretation of the restrictions as the encoded tile (2) with its mass bound, identification of the count, and passage from the parameters to the asymptotic statement are mathematical arguments above. The Lean files do not compose into an end-to-end formalization of the all-size rate.
* **Adverse test.** [adverse.py](adverse.py) uses seven tensor positions, one non-one intermediate symbol and three twos in each digit word. I forced four intermediate words, two rows per slice and two slices. Ten shared digit words choose triples among the five positions away from the two possible non-one locations. On places $`0,1,2,4`$ their basis is the complement of the identity, with determinant $`-3`$. The place values sum to 23 there, so the inverse genuinely requires thirds. The test clears the decoder denominator only. All 640 local coefficients match. Omitting the path $`(5,1,4,4,4,1,1)`$ leaves an unwanted $`20/3`$ in the checked coefficient. With prime $`u=5`$ the full alphabet needs ten digits. Sixteen queries including maxima, mixed digits and single bits in the final row pass all 2,000 input/output checks. Both tile boundaries have a singleton remainder. This forced algebra test exceeds the cap at that tiny size. Separate exact schedule checks cover $`2\le u\le128`$ and the two neighbors and center of five powers of two through $`2^{131072}`$, without materializing those tables.

Replay from the repository root with the adjacent Mathlib build.

```sh
set -eo pipefail
r=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31
d="$r/tickets/slq-check-query"
f="$r/tickets/slq-construct"
h=3c37c6027079c26f98b873eb820c34210e9ec46d
for name in check rectangular; do git show "$h:$f/$name.py" | python3 -B -; done
python3 -B "$d/adverse.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Tables FixedCounts; do
    git -C .. show "$h:$f/$name.lean" | "$HOME/.elan/bin/lean" --stdin -j2 --trust=0 -DwarningAsError=true
  done
  for name in Bundle Costs; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean"
  done
)
```

## Scope and prior work

[RECURSE after (19)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md#L30) tabulates sign blocks per output. The full alphabet here precludes that direct table even for one coordinate per output. CONSTRUCT and [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) applied [Strassen's identity](https://doi.org/10.1007/BF02165411) to digit blocks. The [supervisor's extension](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md#a-sharper-bound-by-holding-two-counts-fixed) holds two counts fixed.

The closest published method starts with the Schönhage partial product in [Coppersmith, proof version 1, pp. 467–469](https://theory.stanford.edu/~virgi/cs367/papers/copper-rect1.pdf). [Keewoo Lee, v2, 12 December 2026, Lemmas 5.1–5.2 and section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) already gives the restriction at one, surviving-term count and binary extraction. Take Lee's $`I=R,K=t,w=d`$ before symmetrization. The actual third leg in that calculation permits bounded integer table labels. A rank bound by itself gives no such address bound. The review derives the necessary facts directly and uses no unverified exponent as a premise.

[Albrecht, Bard and Hart, v1, Algorithm 4 and section 4](https://arxiv.org/pdf/0811.1714v1#page=9) combine fast multiplication and tables over the binary field. [Williams, Theorem 1.2](https://people.csail.mit.edu/rrw/mat-vec3.pdf#page=8) concerns preprocessing over a finite semiring. The data here are arbitrary reals and the cost is distinct scalar linear readings, with unrestricted decoding work. Neither comparison certifies priority. I searched the programs, historical and semantic indexes and sampled academic references and citations by preprint and DOI. Coverage included S2AG CS of 10 November 2026, arXiv updates through 29 December and July Crossref links. The local history index warned of staleness. Lee's preprint lacked a resolved S2AG record and several older citation lists were incomplete. Priority for this query application remains open.

The three sprint controls remain consistent. Coordinates cost $u$ per single output and tabulating all outputs for $`u^2`$ selected queries uses the full $`u^3`$ cells. Neither covers the full grid with a small common list. Already $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt u^{4u}`$ eventually, so independent counting per list cannot rule it out. Finally put $`h=\lfloor u/2\rfloor`$. The fraction of grid vectors covered by any span of $h$ dictionary columns at any one output is at most $`u(u^3)^h(u^4)^{h-u}\lt1`$, by projecting each span to pivot coordinates. A query outside all of them requires at least $`u(h+1)`$ column incidences. Since the verified list is subquadratic, a bound by a constant number of incidences per reading cannot hold generally. The tile width $J$ permits growing reuse.

The [reviewed transfer](../slq-check/review.md) uses the relaxed dictionary cost on its lower-bound side. The present construction limits that side to $`O(n^3\log\log n/\log^2 n)`$. It supplies no upper bound on physical maxima or lift inequalities and no class conclusion. The next distinct test is whether arbitrary dense dictionaries force $`\Omega(u^2/\log u)`$ readings.
