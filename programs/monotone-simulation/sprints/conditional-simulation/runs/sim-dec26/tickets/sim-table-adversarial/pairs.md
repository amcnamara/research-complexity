# A sharp limit for sparse predictions after erasing blocks

This tests the two [sufficient local behaviors](blocks.md#a-sufficient-local-behavior) and the conflict-union method (19). It allows arbitrary computation on all stable bits, even information chosen in hindsight from polynomial lists. It leaves [the more general product mechanism](product.md) and unrestricted terminals open.

## Test and adverse law

In the old graph use one anchor and $`l=k-1`$ independent two-vertex parts, where $`k=\lceil v/2\rceil`$. Isolate any leftover vertex. Join every two different parts completely. In each part put just one of its two links to the anchor high, independently and fairly. All $`2^l`$ words have weight $`a=4\binom l2+l`$ and exactly one $k$-clique. It uses the anchor and precisely the indicated vertices. They all lift under (1) with the original fixed filling.

For a given partition of the old edge positions, a sparse prediction for erased blocks $E$ is a pair $`R\subseteq E,\ C\subseteq R`$ satisfying

```math
\mathrm{HC}\big((x\setminus E)\cup (x\cap R)\big)=1,
\qquad |(x\cap R)\mathbin{\triangle} C|\le e .
\qquad (28)
```

Both local behaviors satisfy this test on words certified by their sparsity hypotheses. For the first use $C=R$, for the second use $R=E$. The list can depend arbitrarily on the entire word outside $E$. The index may depend on everything. A word is covered by this method if **some** fixed partition in its menu permits (28) at **every** erasure of at most $g$ blocks. Count also any message depending on the erased bits by the number of alternatives it adds. Permit polynomially many partitions and polynomially many predictions per outside and erasure. This includes the individual choices of hash labels in (15) and any additional polynomial menu of exceptions.

Use $B$ as in (14) and allow fewer blocks by empty padding. Put $`j=\min(g,B)`$ and define

```math
\tau=l\,\frac{j(j-1)}{B(B-1)}\quad(B\ge2),\qquad \tau=l\quad(B=1).
\qquad (29)
```

For large orders $`g\ge2`$ and $`\tau=v^{1-o(1)}`$. Covering even an inverse-polynomial fraction requires $`e\ge (1-o(1))\tau`$. Conversely $`(1+o(1))\tau`$ errors per erasure suffice for (28) on the whole family. The upper statement concerns the radius of the prediction. At this large radius the sparse compilation price is no longer guaranteed polynomial.

## Hidden independent choices

Call a part hidden if both of its anchor links are erased. For a uniform $j$-block set, the chance of hiding a split pair is $`j(j-1)/(B(B-1))`$. The chance for a pair together is $`j/B`$, at least as large. Thus some erasure hides $`t\ge\tau`$ parts. Conditional on the other orientations, those choices remain independent and fair and the prediction list is fixed.

Each retained clique must use the actual high link of every hidden pair. For one prediction charge its Hamming error only on those links and their mates within $R$. For $`\lambda\ge0`$ the expected exponential of minus $`\lambda`$ times this error, multiplied by the indicator of retaining the high link, is at most

```math
(1+\exp(-2\lambda))/2=\exp(-\lambda)\cosh(\lambda).
\qquad (30)
```

Retaining neither link gives zero. Retaining one gives at most half. With both retained, a one-link prediction gives exactly (30) and a zero- or two-link prediction gives $`\exp(-\lambda)`$. The product over hidden parts is valid for this fixed prediction. Using $`\cosh(\lambda)\le\exp(\lambda^2/2)`$ by its power series, and choosing $`\lambda=(t-e)_+/t`$, yields

```math
\Pr[(28)]\le\exp\left(-\frac{(t-e)_+^2}{2t}\right).
\qquad (31)
```

The other links can only impose extra requirements. Union over the lists and partitions proves necessity. For instance a fixed fractional deficit gives exponentially small probability in $`\tau`$, even after polynomial advice. A menu with exponentially many implicit choices must be analyzed with that choice count or by another argument.

In particular (19) cannot hold on an inverse-polynomial subfamily with allowed witnesses, even using polynomially many fixed witness families. Otherwise the good partitions and relevance sets of (20) give (28) there with a logarithmic error budget.

For sufficiency when $`B\ge2`$, distribute the $l$ pairs as evenly as possible across all unordered pairs of distinct blocks. An erasure hides at most $`\binom j2\lceil l/\binom B2\rceil=(1+o(1))\tau`$ parts. Use $R=E$, predict every split pair exactly by its revealed mate, and predict both hidden links absent for one error per hidden part. All nonchoice edges are fixed. The same prediction works with $B=1$. Thus the obstruction is to small error even with precise information on everything else.

## Genuine opposite rows and the physical proof price

The critical erasure can also be chosen so that, except on a superpolynomially small fraction of words, there is a **false** old word of weight $`a+g`$ with exactly these blocks increased and the same entire stable part. Starting with the preceding erasure, prune any block incident to fewer than $`\lceil\sqrt{\tau}\rceil`$ currently hidden anchor links. Recompute hidden parts after each removal. At most $`g\lceil\sqrt{\tau}\rceil=o(\tau)`$ parts are lost. Each remaining block has at least $`\lceil\sqrt{\tau}\rceil`$ hidden links. Pairs wholly in that block contribute one zero each and split pairs give independent fair indicators. Thus at least $`g+2`$ such zeros occur per remaining block except with probability $`g\exp(-\Omega(\sqrt{\tau}))`$ by the binomial lower tail. This pruning is independent of the orientations. Apply (31) on the pruned erasure **before** conditioning on this extra event.

Delete one hidden high to leave its part without an anchor link. Assign positive increments summing to $g$ among the remaining erased blocks. Add that many old zeros in each, plus one more in the block of deletion, using hidden links and avoiding the missing part. This gives the promised false word. It also has a feasible subset at the original block counts, so the low label can pass the feasibility guard. The original physical projection can reach $q$ exactly by encoding these group thresholds with the same dummies and reserve.

For an entry of success mass $`\rho`$ at the original cheap budget, (3) gives a projected positive copy with mass at least $`(1-o(1))\rho`$. Hence if every such projected copy must certify each of its successes by a menu satisfying (28) with $`e=O(\log r)`$, inverse-polynomial success is impossible. The menu can depend on the fixed draw. A similar conclusion applies to any implementation whose final old answer from (26) must satisfy that extra restriction. General decisions have no such obligation. Indeed the AND of the two-link ORs together with the fixed cross-edge requirements is already a polynomial positive answer on this subfamily, sound by containment. It lifts at zero price, including through the full positive count decoder.

[Finite erasure and prediction checks](pairs.py)
