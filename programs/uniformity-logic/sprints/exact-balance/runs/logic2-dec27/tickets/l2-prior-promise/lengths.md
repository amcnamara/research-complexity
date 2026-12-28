# Which density codes fit the charged lengths?

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Finite packing in Lean](Packing.lean) · [Checks](copies.py)

A [density guarantee](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers) allows $`o(x)`$ wrong promised replies below unary query length $x$, **for each fixed description**. At source length $r$ the available time is $`2^{O(r+1)}`$. A call with a guarantee of $`2^{C(L+1)}`$ fits by that guarantee alone when $`L=O(r+1)`$ with a common constant. A longer call could happen to run fast. Its stated bound would no longer pay for it.

## What repetition costs

* [Jockusch and Schupp, pp. 5 and 9, Theorem 2.19](https://arxiv.org/pdf/1010.5212v1#page=9), put copies of bit $r$ on the positive integers with exact power of two divisor $`2^r`$. Their density is $`2^{-r-1}`$. For **fixed** $r$, prefix averages can eventually identify its value despite density-zero errors. The first copy alone costs length $`2^r`$. And prefix convergence for each fixed $r$ gives no common onset as $r$ grows.
* [Hirschfeldt, Jockusch, Kuyper and Schupp, pp. 4–5 and Proposition 2.3](https://arxiv.org/pdf/1505.01707v1#page=5), use intervals $`[m!,(m+1)!)`$. They recover all sufficiently late interval labels by majority. Their uniform version first repeats information via pairing, then uses these intervals. Even without pairing, direct indexing by $r$ would start at $r!$. Reordering the indices cannot fit $N$ distinct labels into the $`O(\log N)`$ such intervals starting below a fixed multiple of $N$.
* Giving labels merely a **positive** share, with no lower bound uniform in the label, does not repair this. The following test goes beyond the [finite menu of direct copies](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/obstruction.md#direct-copies-and-bursts). It handles an unbounded menu under an explicit cost for determining what a reply copies.

## One missed promised length per block for direct copies

Fix the [dense deterministic source](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/tables.md#a-dense-control) with $`p(N+m)=m/N`$ for $`N=2^k`$ and $`0\le m\lt N`$. A copy is a distinct pair of a target table description and a nonnegative unary length $L$. Number **all** descriptions by positive length-lexicographic index $i$, including invalid codes. Suppose a public map $`g(i,L)`$ specifies the single source length copied by each pair, or a dummy value. Assume the map is polynomial-time in $`i+L+1`$ with one polynomial. For a direct vote on a promised source length, each used copy has that same required bit. The caller can choose any subset of copies and can repeat reads. The charge allows $`L\le B(r+1)`$ for a fixed positive integer $B$.

**Claim.** From any procedure satisfying the uniform density premise, one can make another satisfying it that returns zero at **every** allowed direct copy of some high promised length in each sufficiently large dyadic block. For each fixed description the number of additional edits below $x$ is at most $`O_B(\log^2(x+2))+O_{B,i}(1)`$. This attacks direct majorities or other votes returning zero on an all-zero collection. It says nothing against a caller using the source itself, different addresses as side information, joint encodings or a general computation.

**Selection.** Take $`k\ge16`$ and $`T=2^{\lfloor k/2\rfloor}`$. Select in the last quarter $`[7N/4,2N)`$ of the block. All its fractions are at least $`3/4`$. Remove the targets of all $`i\le k`$ and $`0\le L\lt T`$. This removes at most $`kT\le N/8`$ lengths. The inequality follows at 16 and 17 and persists in steps of two. The remaining $`N/8`$ or more lengths share at most $`k(2BN+1)`$ slots with $`i\le k`$ and $`T\le L\le2BN`$. Choose a survivor $`r_k`$ of smallest load, breaking ties by smaller length. Its load is at most $`8k(2B+1)`$.

**Edits.** Return zero on the union of these two sets of pairs, leaving all other calls unchanged.

1. For every index $i$ overwrite the finite prefix $`L\le B2^i`$.
2. For every block as above overwrite the counted slots addressing $`r_k`$.

If $`i\gt k`$, the entire budget $`B(r_k+1)\le2BN\le B2^i`$ lies in the first prefix. If $`i\le k`$, no slot below $T$ addresses $`r_k`$ and the second edit covers every other permitted copy. Each fixed index suffers a finite initial change, however large. In the second edit only blocks with $`N\le2L^2`$ contribute at a length $L$. Summing the load bounds over $`k\le 1+2\log_2 x`$ proves the claim about counts. The union with the original error set still has upper density zero. A bound on the union of errors over **varying descriptions** would give a different problem.

**Implementation.** Test the first condition with a saturating index counter. At $L=0$ return zero. For $`L\ge1`$ an index reaching $`1+\lfloor\log_2 L\rfloor`$ already suffices. A bounded scan of the code computes the exact index below that cap or detects saturation, since the binary numeral of the index is a leading one followed by the description bits. Do not form a huge power. If the test fails, recompute the selected positions for all $`k\ge16`$ with $`2^k\le2L^2`$. All addressing arguments used have $`i\le k`$ and second argument at most $`4BL^2`$. These computations, comparisons, and even direct tabulation cost polynomial time in $`L+1`$ with $B$ fixed. Calling the old procedure when needed therefore preserves a common exponential bound. No source truth is computed by the edits.

The two quantifiers matter. It would be incorrect to argue that **every** description in a growing menu has already reached its reliable tail. It would also be incorrect to infer unconditional difficulty for this source. It has an exact cheap bit procedure by comparing $`2m`$ with $N$ in binary.

## Linear expansion when the message is supplied

Joint coding can meet the numerical length requirement. [Spielman, IEEE Transactions on Information Theory 42 (1996), Theorem 19, pp. 1729–1730](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=7) gives a polynomial-time constructible binary family of rate $`1/4`$ correcting a fixed positive error fraction. The threshold in that theorem permits any fixed $`\gamma\lt\epsilon_{4/5}^2/2160`$ with $`1-H(\epsilon_{4/5})=4/5`$ on the lower branch of binary entropy. Take such a positive value. [Lemma 2 and the construction](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=2) use geometrically doubling block lengths. The [sequential time model on p. 1723](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=1) permits pointer machines or unit-cost RAM. This is enough for polynomial-time outer decoding by ordinary simulation. It gives no single-tape or joint-transition linear time bound here.

Fix one source and one completion of its promised answers on each block of $N$ lengths. For large $N$, choose the first available message length at least $N$, hence less than $2N$, and pad with zeros. The encoded word has $`4N\le n_N\lt8N`$ bits. Suppose a **single fixed** target CLOCK description for that source has a forced promised reply equal to encoded bit $t$ at each length

```math
 L=8N+t,\qquad 0\le t\lt n_N.
```

These intervals are disjoint and $`L\lt16N`$. Under the density hypothesis there are $`o(N)`$ wrong replies in each interval, eventually fewer than $`\gamma n_N`$. The whole decoded block is then correct including all promised source lengths. Construction of the code and decoding are polynomial in $N$ and all bit calls together take $`2^{O(r+1)}`$ for $`N\le r\lt2N`$. Even a **separate** target description per source suffices for a separate eventual procedure under one common exponent. The finite correction and selection in [DECIDE](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/selection.md#the-two-directions) would then apply given such descriptions for every source.

The extra premise is substantive. Spielman's encoder takes the message bits as input. At CLOCK the target receives a word of length $L$ and has to produce a low or high fraction for the encoded bit through an existential test at its deadline. The simultaneous message, including a consistent choice on all unpromised positions, is absent. Even knowing that a code has linear-size circuits does not supply that test.

The [monotone observation in SYNTH](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/obstruction.md#direct-copies-and-bursts) restricts one way of trying to realize the encoder. On a chain changing $N$ arbitrary message bits from zero to one in turn, each coordinate monotone or antitone on that chain can change at most once. If all $`n_N`$ coordinates behaved that way, some adjacent messages would have distance at most $`n_N/N`$. This contradicts correction of a fixed positive fraction for large $N$. This is an obstruction for that dependence on arbitrary message bits. It neither rules out table-specific constructions nor characterizes which fractions the tables can implement.

## Verification

[DirectSlots.thin](Packing.lean) proves the finite avoidance and load bound given the slot budgets. Use $`m=N/8`$ survivors and cap $`8k(2B+1)`$, with a dummy address outside the band. Lean 4.19.0 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The resource and density arguments are hand proofs.

[copies.py](copies.py) checks 1,491 dyadic budget inequalities and two layouts at $B=1$. The sample maps include an identity, a quadratic address, repeated values and permutations on blocks. At $`k=16,17`$, respectively, 16,374 and 32,754 candidate lengths survive the short slots. The chosen lengths 114,689 and 229,377 each have five slots in the larger counting range. The test also verifies coverage on every actually affordable slot through index $`k+3`$. Neither these checks nor the proof constructs a CLOCK encoder.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise
python3 -B "$D/copies.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Packing.lean"
)
```
