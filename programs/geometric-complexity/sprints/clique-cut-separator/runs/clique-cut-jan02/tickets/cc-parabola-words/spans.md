# A span of dense backgrounds at the same time

Start from any whole [real triple witness](mass.md) of sizes $`a,b`$. The following extends [the one-anchor result](bits.md#all-mixtures-of-an-arbitrary-fixed-anchor-with-sparse-laws) to a sum of backgrounds with unknown coefficients, without paying $b$ once per background. Use the same [star-compulsory zeros](anchor.md#result-on-the-same-full-table). In particular every decomposition can differ by entry and the endpoints are unrestricted.

## Statement

Fix any family of genuine backgrounds $Z$. Suppose their word losses have a common list of $f$ fixed nonnegative word functions vanishing at the star, with nonnegative coefficients per background. Choose either of these observations $L$ on the backgrounds.

| Observation | Dimension $r$ of their linear span after observation | Maximum number $t$ of changed coordinates |
| --- | --- | --- |
| Label incidences | At most $m$ | $s$ |
| Pair readings | At most $`\binom m2`$ | $`\binom s2`$ |

One may also observe only the pairs inside a fixed subset $F$, with incidences computed from these pairs if using the first option. In that case add at most $`g=(m-|F|)\binom{m-1}2`$ fixed functions to pay triples meeting the omitted set. Otherwise take $`g=0`$.

Simultaneously target all
```math
                  Y=\sum_Z\beta_Z Z+V,\qquad \beta_Z\ge0
```
with any finite sum, where $V$ is any law of any mass on at most $s$ labels, $`3\le s\le m`$. Define $`E_0`$ as follows, according to the observation.
```math
 \begin{aligned}
    \text{Incidences}\qquad &E_0=2sr\binom{m-1}2 ,\\[0pt]
    \text{Pairs}\qquad &E_0=\min\left\{\binom{2tr}2,tr(m-2)\right\}.
 \end{aligned}
```
Then **one refit of the whole table** has no positive payment with compulsory zeros at all endpoints of a mixture giving any target on any entry varying across words at any vertex. Take
```math
 \begin{aligned}
 p&=\lceil\log_2 m\rceil,\qquad d=18s,\qquad l=\lceil4(s+5)\log_2 m\rceil,\\[0pt]
 a'&\le a+2ldp,\\[0pt]
 b'&\le 2b+f+g+E_0+l\left(2dp+2p\binom m2+\binom d3\right).
 \end{aligned}                                                       \qquad (1)
```
For instance any $r$ fixed dense laws work with $`f=r`$ and observation rank at most $r$. At fixed $s$ the pair option allows **all positive sums** of up to $`m^{2-\epsilon}`$ prescribed laws with overhead below $`m^3/\log^c m`$ for every fixed $c$, at any fixed $`0\lt\epsilon\lt2`$. The laws themselves can have different supports on all labels. For the [doubled comparisons](doubled.md#a-fixed-part-in-every-comparison) one can keep the same reserved labels and use any prescribed family of chains and test banks. Take one fixed word function per fixed part in (1) there and reuse the list of triples touching the reserved labels for all remainders and all moving atoms touching them. The observation rank on free pairs is at most the number of distinct fixed parts. Thus this applies to positive sums mixing different chains and colorings even as the number of chains grows.

## Disjoint sets of measuring coordinates

Restrict the coordinate evaluations to the span of the observed backgrounds. Take a maximal independent list of these functionals, remove its indices, and repeat $`2t`$ times, allowing empty lists when the remaining functionals are zero. Write $`T_j`$ for the disjoint lists and $E$ for their union. Thus $`|E|\le2tr`$. Every coordinate $k$ outside $E$ is spanned **separately** by each list, since it was available at every selection. Choose a fixed linear expression $`R_{jk}`$ in the coordinates of $`T_j`$ agreeing with that coordinate on the span. These identities hold even if the observations are dependent or the rank drops as indices are removed.

For a target, at most $t$ lists meet the coordinate support of $`L(V)`$ by disjointness. For any of the other lists the linear reading
```math
       D_{jk}(Y)=L(Y)_k-R_{jk}(L(Y)|_{T_j})=L(V)_k,\qquad k\notin E   \qquad (2)
```
is exact. Put $`D_{jk}=0`$ on $E$. The hidden sum and the measuring list used for a particular triple need only be chosen for the payment. All expressions for the body are fixed in advance. No sign assumption on these differences is made at other genuine prices.

For incidences use (2) directly as the vector of label readings. Pay all moving triples meeting a label of $E$ by their fixed word functions. For the pair version use the **unhalved sum** of (2) over the pairs incident to each label. Pay moving triples containing at least two pairs of $E$ by their fixed word functions. Any two such pairs determine the triple, and each pair of $E$ is in at most $`m-2`$ triples. Counting each exceptional triple at least twice gives the second bound defining $`E_0`$. All remaining triples inside $F$ have at least two retained edges, hence at least one at each label. On a clean list the unhalved sum therefore dominates the total mass of the remaining moving triples incident to that label. This works with arbitrary relative weights. In both options these clean readings are nonnegative and supported on the moving labels. Contributions of already paid moving atoms can only help the inequality.

## Finishing the simultaneous payment

Independently for each of the $l$ positions choose a uniform measuring list and a uniform assignment of labels to $d$ classes. For a fixed set of at most $s$ moving labels and a triple inside it, the list misses **all** potentially changed coordinates with probability at least $`1/2`$. Require avoidance of all observed labels or pairs on this set, regardless of the actual positive masses. Isolation of the three labels from the rest of this set holds simultaneously with probability at least $`1-3s/d\ge1/2`$, independently. As in [the bit construction](bits.md#a-sufficient-condition-on-the-target-family), a union bound over at most $`m^{s+3}`$ choices after extending to size $s$ gives a fixed successful list of positions.

Assign each remaining triple to one successful position. On its three classes the signed bit sums see exactly the appropriate signs and magnitudes dominating the assigned incidences. This is precisely condition (1) of the bit construction. Use its full list with the fixed functions just specified. This proves (1) here, including all losses, every strict deficit and all ties on the entire domain. The proof is nonuniform. All inequalities of the segments and all products are included, with real expressions chosen once and no assertion about generation or precision.

[Spans.lean](Spans.lean) checks the bound on contaminated disjoint sets, (2) for a single coordinate, the unhalved edge estimate and the padding identity used [in the direct table](bridge.md). [spans.py](spans.py) checks both observations including loss of rank during selection, contamination, exceptional triples and a sum of dense backgrounds in exact arithmetic. The dimension argument and simultaneous construction are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/spans.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Spans.lean")
```
