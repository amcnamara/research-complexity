# An exponential cost for Boolean completion

**Answer for the signed mass model.** The ratio between Boolean and interval completion can grow exponentially in the number of independent printed bits. The proof works even if every mixed answer depends on every bit. It uses a different alternating sum for each completion. One linear functional that works uniformly against all Boolean choices could only recover the interval optimum.

Use the [previous comparison, equations (1)–(4)](https://github.com/amcnamara/research-complexity/blob/c1b1dcee1b9f29b9e7d34e4de234cc9865d12077/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/completion.md). On a selected set $X$ of distinct strings, use a single representation

```math
 F=c+\sum_C a_C\mathbf1_C,\qquad M=\sum_C |a_C|.
```

Every signed real coefficient is allowed. The offset is free. The columns are all conjunctions of literals of the printed bits, including arbitrary widths, both polarities and terms crossing all blocks. No other coordinates, randomness or preprocessing are supplied. Coefficient precision, width and storage are uncharged. The requirements are pointwise and exact. On the two promise sides $F$ is zero and one respectively. Let $H$ minimize $M$ when every other value on $X$ is in $`[0,1]`$, and $B$ minimize it when every such value is in $`\{0,1\}`$. These minima exist by finiteness, point indicators and finite LP duality for each fixed output pattern or interval constraint.

## The family

Take $`q=2^k`$ for $`k\ge1`$ and an integer $`r\ge1`$. There are $`n=2q-1`$ blocks of $r$ disjoint pairs of bits each. All $`d=2rn`$ bits vary independently. A block passes when its two bits differ in **every** pair. Let $s$ be the number of passing blocks. Require blue at $`s=0`$, red at $`s=q`$, and allow free outputs elsewhere. Both sides occur. Take $X$ to be this whole cube, possibly embedded by additional constant printed coordinates. Then

```math
 1\le H\le 4\cdot2^r+4\cdot4^r,
 \qquad B\ge\frac{2^{rq}}{\binom{2q-1}{q}}.
 \qquad (1)
```

In fact the lower bound holds for any **integer** values outside the promise.

**Interval upper bound.** The polynomial $`F=1-(1-s/q)^2`$ takes values in the interval since $`0\le s\le2q-1`$. It has the two required values. A passing indicator is a disjoint sum of $`2^r`$ point tests on its own block. Concatenating the lists for all blocks represents $s$ at cost at most $`n2^r`$. Multiplying two lists produces conjunctions or zero. Expanding $`2s/q-s^2/q^2`$ therefore costs at most $`2n2^r/q+(n2^r/q)^2`$. Opposite promised points differ by one, which also gives $`H\ge1`$.

## A parity count on every restriction

Pin one member of each pair, leaving the other member free. For now any choice of members and pinned values will do. Each block has exactly one passing assignment on its remaining $r$ bits and $`2^r-1`$ failing assignments.

Choose $q$ active blocks, and fix each other block to **any one of its failing assignments**. This gives a face with $`rq`$ free bits. For the parity count, include every such choice of active blocks and outside assignments. Each row with $`s\le q`$ passes occurs in

```math
 \binom{2q-1-s}{q-s}
 \qquad (2)
```

faces, since the active set must include all passing blocks. Every other row occurs zero times. For $`0\lt s\lt q`$ the number in (2) is even. Indeed let $`t=q-s`$. The coefficient of $`x^t`$ in $`(1+x)^{q-1+t}`$ modulo two is zero, since the polynomial is $`(1+x^q)(1+x)^{t-1}`$ and $`1\le t\lt q`$. The same formula at $`t=q`$ gives odd $`\binom{2q-1}{q}`$.

Now fix **any** integer completion. Sum its values over the faces, counting multiplicities. The blue rows contribute zero. All mixed contributions are even, including those with zero multiplicity. The red rows each contribute once and their number is

```math
 \binom{2q-1}{q}(2^r-1)^{q-1},
```

which is odd. Thus some face has odd sum. Its alternating sum $`D(F)`$, with signs given by parity of the free bits, is still odd. In particular $`|D(F)|\ge1`$. This argument is applied to **values only**, before using the real representation. No coefficients are reduced modulo two.

## Pricing a cube against the chosen face

Choose all pins independently, with the member and its bit both uniform. For each restriction choose a witnessing face as above. It may depend arbitrarily on the restriction and the completion. The alternating sum kills the offset and takes values in $`\{0,1,-1\}`$ on every column. A column must be consistent with all fixed values and specify **every** free position of this face to contribute.

For a fixed conjunction and a proposed active set, consider one active pair. If the conjunction mentions neither member, it cannot contribute. If it mentions exactly one, that member must be left free, with probability $`1/2`$. If it mentions both, it must match the pinned value, also with probability $`1/2`$. These necessary events are independent across the $`rq`$ pairs for this proposed set. Ignore every outside constraint. A union bound over the active sets gives

```math
 \mathbb E |D(\mathbf1_C)|\le \binom{2q-1}{q}2^{-rq}.
```

There is **no factor for the outside assignments** because the necessary events ignore them all. The price is valid even for a face chosen after the pins. Hence

```math
 1\le\mathbb E |D(F)|\le
 \sum_C |a_C|\,\mathbb E |D(\mathbf1_C)|
 \le M\binom{2q-1}{q}2^{-rq}.
```

This proves (1). Equivalently, orient each witness so its objective is positive and average. After dividing by the column price the resulting functional is feasible for that completion. It need not be supported on promised rows. The order of quantifiers is essential.

## Growth and adverse tests

Using $`\binom{2q-1}{q}\lt4^q`$ gives

```math
 B/H\gt2^{(r-2)q-2r-3}.
 \qquad (3)
```

Already $`r=3`$ gives bounded $H$ and exponential growth in $q$. Taking $`q=4^r`$ gives $`H=O(q)`$ and $`B/H=2^{\Omega(qr)}`$. The elementary upper bound $`B/H\le 2^d`$ follows from singleton columns. Any uniform rounding factor must allow exponential loss in $d$. There is no product assumption on an optimizer. For the non-power $`q=3`$, rows with two passing blocks have multiplicity three, so the cancellation step would fail.

## Verification and prior comparisons

[FaceMass.lean](FaceMass.lean) verifies the binomial congruences and odd red count. The theorem `nonzeroFace` then gives a nonzero signed sum from the face multiplicities modulo two and the number of red rows, for arbitrary integer values on mixed rows. The theorem `price` gives the real mass inequality from the nonzero integer tests, their pairings and a common bound on the sum of absolute responses for each column. Use $`L=2^{rq}`$ and $`T=\binom{2q-1}{q}`$ there. All four printed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. [PairBudget.lean](PairBudget.lean) checks the counting estimate even for a choice of active set that depends on the pins. The translation to faces, incidence hypotheses, connection from column responses to eligible pins, real pairing and upper bound remain hand arguments. See [the full replay](graphs.md#replay-and-verification-boundary) for the combined checks.

[The exact replay](faces.py) checks all incidences for $`q=2,4`$ and $`r=1,2`$, including 16,384 rows and 945 faces in the largest restricted cube. It checks all completions at $`q=2,r=1`$ after pinning and prices all 729 raw masks across all 64 pinnings at that size. Larger tests check the integer multiplicities instead of enumerating fillings. For $`q=64,r=3`$, (3) gives a ratio exceeding $`2^{55}`$. Run from the repository root with the pinned Lean 4.19.0 and the built sibling Mathlib checkout.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap
python3 -B "$ticket/faces.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/FaceMass.lean"
)
```

* [Srinivasan, TheoretiCS 2023, Theorem 2.8](https://theoretics.episciences.org/10185/pdf#page=10) records Lucas's theorem. The parity calculation here is a special case. The intermediate layer lemma in that paper has different hypotheses. The coefficient argument above is self-contained.
* [Chattopadhyay, Dahiya and Lovett, v1, 18 July 2025, Theorem 1.5](https://arxiv.org/pdf/2507.13963v1#page=3) compare exact and approximate weight for a fixed total Boolean target. Compare also the [STOC 2026 follow-up](https://doi.org/10.1145/3798129.3800895) on restriction trees. [Liu, v1, 6 August 2026, Lemma 3.1 and Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=7) prices monomials under random restrictions and lifts dual witnesses. Here the interval function may be far from every total Boolean target. Paired pins preserve odd fibre sizes, and the selected face uses the integrality of each completion.

These are attribution comparisons. No external separation is an input. Searches included published program sources, historical and paper semantic searches, academic titles and sampled references and citations under preprint and publication identifiers. Coverage includes S2AG computer science of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026 and arXiv changes through 25 December 2026. The historical index flagged staleness. Full text of the restriction-tree follow-up was unavailable from the ECCC mirror. Priority and independent review remain open.
