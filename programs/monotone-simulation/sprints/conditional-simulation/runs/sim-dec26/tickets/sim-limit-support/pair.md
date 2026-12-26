# One common law and two variable graphs

**Candidate implication, independent of (2).** Use [the model of (1)](support.md) at `516210bb0f9177159c3cbe3dc752eea2ae42f197`. If $`H_1\ge b^{-B}`$ for one fixed $`B\gt0`$ at all sufficiently large tested lengths, graph isomorphism on **two variable graphs** has polynomial ordinary circuit size. The same follows from any such lower bound on $`H_m`$ or $`U_m`$, since repeated copies are permitted for $`U_m`$. This conclusion needs only an inverse polynomial, even well below the margin needed for growing bands.

## A simultaneous vector of approximate scores

Put $`h=b^{-B}`$. For each pair of opposite HC labels on $`b`$ vertices, at least $`h/2`$ of the column mass has positive difference at least $`h/2`$. This follows by bounding the score by one on that event and by $`h/2`$ elsewhere. A list of $`O(b^2/h)`$ independent columns therefore hits every pair with probability at least $`3/4`$ for large enough constant by a union bound over at most $`2^{2\binom b2}`$ pairs.

Use the same list for all inputs. In each column estimate its responses to error $`h/16`$ by $`O((b^2+\log(1/h))/h^2)`$ independent conditional samples, reusing each sample for every input. Here is how to implement the sampling statement without any bound on particular conditional means of **cost**.

* Hardwire one sample from the draw, exterior settings and relabelling conditional on the chosen column. The data permutation is fresh and uniform. For **each possible source weight** hardwire one independent order conditional on safety at the corresponding largest prefix. This conditioning depends only on the weight, since the entire core is completed in testing safety. Safety has positive probability at all weights for large orders.
* Count the actual source weight in ordinary binary-gate size polynomial in $`b`$. Select the pins prescribed at that weight and the tested column by ordinary equality gates. All data bits, permutations and exterior placements are then supplied with polynomial overhead. Apply the sampled circuit. Its output has the correct mean on each fixed source graph. This reasoning only needs independence across samples for that fixed graph.
* Conditional on the column list, Hoeffding and a union bound over the list and all inputs give simultaneous accuracy with probability at least $`3/4`$. Unconditionally, expected total size is polynomial by the original mean bound, since a random column followed by its conditional draw restores the original marginal law. Also $`V`$ is polynomial in $`b`$ at fixed $`\alpha`$. The probability of exceeding eight times the total expectation is at most $`1/8`$. Thus one full list is good for all three requirements.

The stored sample counts now give an ordinary circuit vector $`v(X)`$ of rational means with common polynomial denominator. For isomorphic $`X,Y`$ the true column scores agree by the hidden data permutation and symmetric filling law. The sampled vectors need only approximate this equality. Thus

```math
\begin{aligned}
X\simeq Y&\ \Longrightarrow\ \|v(X)-v(Y)\|_\infty\le h/8,\\[0pt]
\mathrm{HC}_b(X)\ne\mathrm{HC}_b(Y)&\ \Longrightarrow\ \|v(X)-v(Y)\|_\infty\ge3h/8 .
\end{aligned} \qquad (11)
```

No claim is made for arbitrary nonisomorphic pairs of the same answer.

## The input pair

For two $`n`$-vertex graphs $`A,B`$, $`n\ge3`$, use the [association graph, Pelillo, Theorem 2.1](https://proceedings.neurips.cc/paper/1998/file/0f3d014eead934bbdbacb62a01dc4831-Paper.pdf#page=2). Its vertices are pairs $`(i,j)\in[n]^2`$. Distinct pairs are adjacent precisely when both coordinates differ and $`A_{ii'}=B_{jj'}`$. An $`n`$-clique is the graph of an isomorphism since both projections are injective and adjacency and nonadjacency agree. Conversely every isomorphism gives such a clique.

Join $`u=n^2-2n`$ universal vertices. The resulting order $`b=2n^2-2n`$ has threshold $`n+u`$. Write $`X(A,B)`$ for this graph. Compare $`v(X(A,A))`$ with $`v(X(A,B))`$. In the isomorphic case an isomorphism on second coordinates identifies the two graphs. Otherwise their HC values are opposite. A threshold at $`h/4`$ on their maximum absolute score difference decides the question by (11). All wiring, equality tests and comparisons use ordinary polynomial size. Real thresholds on counts are rounded to fixed integer thresholds. The tested order schedule reaches every large $`b`$ because $`\lfloor\delta V^\alpha\rfloor`$ grows by steps of at most one. Both input graphs vary and the hardwired list depends only on the order.

## Comparison with single-orbit separators

[GLOBAL, (15)–(18)](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md) gives a second route to the last step. At equal edge counts use its two graphs $`D(A,A,0)`$ and $`D(A,B,0)`$. A target permutation induces an isomorphism of the encodings when $`A\simeq B`$. Otherwise the first is yes and the second no since equal counts turn containment into equality. Unequal counts can be rejected directly. That construction preserves single positive occurrences of target bits on one star. The association graph above saves vertices by allowing ordinary comparisons of input bits.

[The parallel result](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/result.md) permits a different positive separator for each specified pair of full vertex orbits. Its equal-count conclusion reaches recognition with one fixed template per circuit. The $`H_1`$ premise here supplies **one law for every pair** and common advice for each length, so (11) can be applied with both graphs variable. We do not infer this law from arbitrary pair separators. Nor does (11) give one acceptance threshold for all HC inputs. For a fixed opposite pair, choose a column hitting those two orbits. The simultaneous error bound on its estimates allows one threshold separating all their relabellings. At equal counts a complement of each bit is available positively by counting the other ones up to the known weight, so the two-rail implementation of that pair test is positive on the layer. This does not address positive separators at logarithmic weight surplus.

[pair.py](pair.py) checks all 4,164 pairs at orders two through four, including the induced second-coordinate permutations on 186,072 wires. I replayed GLOBAL's [star.py](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.py), including 4,164 prefix identities. The conditional sampling and asymptotic reduction are hand proofs. The conclusion concerns ordinary nonuniform size only.
