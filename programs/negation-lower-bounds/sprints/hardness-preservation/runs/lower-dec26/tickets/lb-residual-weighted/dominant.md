# A growing threshold next to a dominant wire

Take a distinguished input $p$ and a disjoint set $A$ of size $r$. The proposed signal from [the previous return](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/result.md#remaining-decision) is

```math
f(E)=[p\in E]\lor [|A\cap E|\ge b]
=[b[p\in E]+|A\cap E|\ge b],\qquad 1\le b\le r. \qquad (19)
```

This costs at most $`O(rb)`$ positive binary gates by keeping unary counts up to $b$ and taking one OR. Use the order $p$, then $A$, then the remaining positions. For growing $b$, eventually $`r+1\ge T`$ for any fixed cutoff $T$. Then (19) is protected at $T$ in [the comparison](comparison.md#which-positions-can-be-deleted) exactly when

```math
b\gt\alpha(r+1). \qquad (20)
```

The second protection condition always holds. In (20) a passing set without $p$ violates sparsity at length $`r+1`$. Otherwise the last $b$ positions of $A$ in this order form a passing set without $p$. Their maximum fraction of any prefix occurs at length $`r+1`$, so this set is sparse from $T$.

Thus a growing threshold can protect the first position even though every input of $A$ is essential. In that regime, on a sparse witness the slot cannot fall on deleting any other point. On the other side of (20), when deleting $p$ the local test and the long-prefix estimate ensure the background supplies the threshold by length $`r+1`$. The general proof also handles slots such as

```math
[p\in E]\land [|E\setminus\{p\}|\ge1].
```

This too is a single weighted threshold, with weight $m$ on $p$, unit weights elsewhere and quota $`m+1`$. For $`\beta T\ge2`$ it is protected, yet deletion of a second point from a passing pair can turn it off on an empty background. This is why the [deficit estimate](prefixes.md#a-background-deficit-with-two-prescribed-hits) accompanies the sparse witness estimate.

## The single-observer test with a background

Use [the necessary condition (2)](https://github.com/amcnamara/research-complexity/blob/09f0974dc32805148f897fe8172288dd7338ff2d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/one-observer.md#a-finite-extraction). In the successful sample of [(14)–(18)](comparison.md#choose-private-points-with-one-map) set $`C=X'\setminus\bigcup_i K'_i`$ with the union over all original rows. This includes $`R'`$. Keep the successful rows and leave all other private sets empty.

For every retained $i$ and every observer $j$, the word

```math
C\cup(K'_i\setminus\{x_{ij}\}) \qquad (21)
```

loses and dominates the right side of (17), since $`W'_i\subseteq C\cup K'_i`$. Thus if $`F_j`$ accepts $`W'_i`$ it accepts (21). No observer can accept the specified sparse witnesses and be exact on the entire subcube of **any nonempty collection** of the retained rows. In particular one can take $`a=t`$ and apply the finite extraction with one required row instead of using the coloring argument. This test works for arbitrary increasing readouts and consequently for actual seed answers. The common color proof additionally identifies a single loser of the form $`N_f`$.

## Why the background matters for arbitrary increasing readouts

The original unpadded sampling test in [the supervisor's application](https://github.com/amcnamara/research-complexity/blob/09f0974dc32805148f897fe8172288dd7338ff2d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/one-observer.md#consequence-on-the-fixed-seed) is different. There is an increasing readout of $`m-s`$ slots of type (19) that passes that test with probability bounded below for **any fixed** row count $L$. Fix $`Z=\{0,\ldots,s-1\}`$. For each $`p\notin Z`$ use (19) with $`A=Z`$ and $`b=\lceil\sqrt{s}\rceil`$. Feed the slots to their corresponding positions of $h$ and fill $Z$ with **zeros**. The threshold computation can be shared.

If the original image union $U$ avoids $Z$, this observer is exactly $h$ everywhere below $U$. It therefore passes the test on all the extracted rows, whenever the [unpadded minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) succeeds. In fact

```math
\Pr[U\cap Z=\varnothing]=\exp(-Lks/m)+o(1). \qquad (22)
```

For every fixed order $j$ the sum of probabilities of $j$ simultaneous hits among the $`Lk`$ evaluation arguments is $`\binom{Lk}j(s/m)^j`$ for all sufficiently large lengths, by independence up to $c$ within each polynomial. Consecutive even and odd inclusion-exclusion truncations bracket the avoidance probability. Their terms differ from the corresponding exponential series terms by $`o(1)`$ at each fixed order and $`Lks/m=O_L(1)`$, so taking the truncation order to infinity proves (22). The minimization failure has probability $`o(1)`$.

On the product background at fixed positive density, the shared threshold passes with probability $`1-o(1)`$. The observer then accepts even the pins alone, since the complement of $Z$ contains a translated identity image. This illustrates how (21) becomes available. The zero fill would give base score zero if used literally as a seed word. Filling $Z$ with **ones** for a high leaf changes the readout. Equation (22) alone does not justify exactness in that case.

## An actual high leaf on five rows

[The finite test](audit.py) uses the five quadratic images and twelve background points of [the previous control](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/audit.py) at $`m=65537,k=6,c=3`$. Enumerating all $`27^3`$ initial triples and continuing by constant second differences shows that these five disjoint triples are precisely the qualifying supports within their union with the background. Use the five triples as private rows. Take three fixed ones from the twelve background positions and copy every other position, modifying just one copy in each triple as in (19). Use the twelve background points as $A$ with quotas $`4,6,8,10,12`$ in row order. Two observers use respectively the first and second points of each triple for $p$. All outputs on these probes stay in the verified 27-point set.

* With empty pins both actual seed answers accept the five sparse witnesses and agree with $h$ on the full $`2^{15}`$ subcube. In this finite example the three fixed ones create no new term.
* Pinning the twelve background points keeps the seed unchanged on that cube. Now exactly one point per row is supplied by the threshold. Each observer still accepts the sparse witnesses but errs on $`7^5-6^5=9031`$ losses, including each of its one-hole tests (21). Both err on $`7^5-2\cdot6^5+5^5=4380`$. Indeed each losing row has seven possibilities, six still losing after filling one specified point and five still losing under either of two distinct fillings.
* For every assignment of observers to rows, all five comparisons to its common loser hold on the **entire designated word**. The two observers need different holes on the individual rows. The other observer rejects each loss (21) here.

This is an exact example for these finite parameters. It gives no asymptotic probability for actual high leaves on unpadded samples. The obstruction uses the freedom to choose the background and the comparisons together.
