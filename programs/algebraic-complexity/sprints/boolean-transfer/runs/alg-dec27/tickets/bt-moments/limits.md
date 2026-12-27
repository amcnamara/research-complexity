# A support lower bound without symmetry and a limit on adaptation

**GRID · formal · candidate.** Keep the [binary moment problem (1)](interpolation.md#moment-problem). Even with arbitrary correlated settings, at linear excess and slowly growing $k$ the cost cannot fall to a fixed polynomial in $Q$. We prove a lower bound by repeatedly taking unions in selected coordinates. Separately, choosing evaluation points adaptively gives no saving in worst-case cost for the corresponding scalar recovery problem.

## A finite estimate

Let $`Q\ge2`$. Take positive integers $u,l$ with $`u\le m`$, $`2^l\mid u`$, and $`lu\le h`$. Then every rule satisfies

```math
 \log_Q T\ge
 \frac{2u}{l}\left(1-\frac{k}{2^l}-l\log_Q 3\right).
 \qquad (28)
```

The bound is useful with $`2^l\gt k`$. It allows arbitrary values on intermediate support tuples, with no invariance under label permutations.

**A rank fact.** A matrix of side $N$ over a field with nonzero diagonal and rank at most $T$ has at least $`N^2/T`$ nonzero entries. Order the indices uniformly at random. Select index $i$ if $i$ comes first among the nonzero column indices of row $i$. The selected principal submatrix in this order is upper triangular with nonzero diagonal. Hence for row counts $`d_i`$ the expected number $`\sum_i 1/d_i`$ is at most $T$. Cauchy–Schwarz proves the assertion. Compare [Golovnev, Regev and Weinstein, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol081-approx-random2017/LIPIcs.APPROX-RANDOM.2017.46/LIPIcs.APPROX-RANDOM.2017.46.pdf#page=8), which gives the same order by extracting sparse columns. We use randomness only for this finite counting argument.

**State of the induction.** At step $j$, $`0\le j\le l`$, keep $`u/2^j`$ active seams and a family of $`N_j`$ distinct tuples $A$ on them. Every active support is nonempty of size at most $`2^j`$. Each tuple has a fixed witness $`W_A`$ extending it to all $m$ seams with nonempty supports, excess at most $ju$ and moment one. The inactive coordinates may depend on $A$. Start with all singleton tuples on $u$ seams and a common singleton on each remaining seam. This gives $`N_0=Q^u`$ by normalization.

**Joining two supports.** For $`j\lt l`$ form the matrix

```math
 M_{A,B}=\mu(W_A\cup B)
 \qquad (29)
```

with union in each active seam and no change elsewhere. Its diagonal is one. The added support has at most $`(u/2^j)2^j=u`$ entries, so the new excess never exceeds $`(j+1)u\le h`$. Each joint setting contributes one outer product, by evaluating the witness monomial and the active monomial separately. Boolean idempotence makes their product the evaluation on the union. Thus the rank is at most $T$, and there are at least $`N_j^2/T`$ ordered pairs giving moment one.

Each active union $`A\cup B`$ has at most $2u$ entries in total. A labelled entry belongs to just the first support, just the second, or both. Hence at most $`3^{2u}`$ ordered pairs give that union, regardless of the inactive witnesses. There are at least $`N_j^2/(T\,3^{2u})`$ distinct active unions with full witnesses of moment one.

**Retaining half.** Divide the active seams into two equally sized groups. The product of the two projection sizes is at least the number of unions, so choose a larger projection. For each tuple in it, keep one full witness $`W_A\cup B`$ unchanged, including the now inactive seams. In particular we never delete bits from a nonzero moment in the hope it stays nonzero. Active support sizes have at most doubled and

```math
 N_{j+1}\ \ge\ \frac{N_j}{3^u\sqrt{T}} .
 \qquad (30)
```

Finally every witness has excess at most $h$ and moment one, so each support has size at most $k$. There are at most $`Q^k`$ possible nonempty subsets of size at most $k$, by sorting the labels and repeating the last to length $k$. Therefore

```math
 Q^u (3^u\sqrt{T})^{-l}\le N_l\le Q^{ku/2^l}.
 \qquad (31)
```

This proves (28).

## Consequence at the requested scale

For example let $`h=\lfloor Cm\rfloor`$ with fixed $`C\gt1`$, let $`k\to\infty`$ with $`k(\log k)^2=o(m)`$, and use the original large alphabet. Choose

```math
 l=\left\lceil\log_2(k\log_2 k)\right\rceil,\qquad
 u=2^l\left\lfloor\frac{h}{l\,2^l}\right\rfloor .
```

Then $`l\sim\log_2 k`$, $`k/2^l=o(1)`$, $`l\log_Q 3=o(1)`$, and $`u\sim h/l`$, so $`1\le u\le m`$ eventually. With $`T_*`$ the minimum support, (28) and [the branching construction](branching.md#exponent) yield

```math
 (2-o(1))\,\frac{h}{(\log_2 k)^2}
 \ \le\ \log_Q T_*
 \ \le\ (2+o(1))\,\frac{h\log\log k}{\log k}.
 \qquad (32)
```

The lower estimate here needs the displayed slow-growth conditions, including $`\log k=o(\log Q)`$ if the alphabet hypothesis is weakened. The upper estimate resolves the fixed-exponent dichotomy for all $`k\to\infty`$ in the original range. The two rates in (32) are different. No optimal rate is asserted.

## Adaptation when paying for actual evaluations

Define a binary vector space $V$ of squarefree polynomials on the seams. Include the monomials in (1) with all singleton supports, and those within the budget having at least one support above $k$. Include no other basis monomials. Define $`\ell:V\to\mathbb F_2`$ to sum just the singleton-tuple coefficients. This is the scalar task whose linear evaluation rules are **exactly** the rules of (1), because the omitted intermediate moments are free. No promise of a particular implementation is used.

Consider an algorithm observing individual Boolean evaluations of an unknown $`f\in V`$. It can combine observations without charge and choose each setting arbitrarily from the transcript. Count distinct settings. Every deterministic exact algorithm must use at least $`T_*`$ on **every** input. Indeed fix a reached leaf, list its distinct settings and let $A$ be the corresponding linear evaluation map. All inputs differing from this input by a member of $`\ker A`$ follow the identical transcript. Hence $`\ell`$ vanishes on that kernel. It factors through the image of $A$, and extending this linear functional to all reply vectors expresses $`\ell`$ by a subset of the settings. This proves the lower bound, met by a fixed rule.

Even with randomness and worst-case error $`\epsilon\lt1/2`$, the worst-case cost is at least $`T_*`$, and the maximum over inputs of expected cost is at least $`(1-2\epsilon)T_*`$. To see this, draw the input uniformly from $V$ and fix the coins. At any reached leaf with fewer settings, the target is balanced on the affine fiber by pairing inputs using a kernel vector with target one. The probability of a short leaf is thus at most $`2\epsilon`$ after averaging over coins, giving both claims. This is a limit for the stated linear space with point-evaluation access. It need not hold if an oracle supplies a whole cap functional at unit cost, the input is promised to be in a smaller nonlinear family, or one uses a supplied circuit directly. The [threshold degree statement](interpolation.md#a-limit-on-threshold-expansions) handles a different cost on the excess profiles.
