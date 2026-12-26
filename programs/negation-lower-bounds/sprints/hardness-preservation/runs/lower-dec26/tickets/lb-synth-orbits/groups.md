# How often can a planted clique supply the yes orbit?

**An upper bound for GLOBAL.** In the [native game](cover.md#model-and-conclusion) at price $N^4$ and gap strictly below one, at most

```math
O\!\left(\sqrt{v/\log v}\right)
\qquad (9)
```

yes positions can have a clique for their entire $`(k-1)`$-core, for all sufficiently large $v$. This includes every planted clique of size $`t\ge k`$ with the remaining vertices isolated. All the no graphs and all remaining positions may be arbitrary single orbits. The upper bound is unconditional. The [Andrades sequence](#the-growing-clique-sequence) already gives $`\Omega_{A,B}(\sqrt v/\log v)`$ such pairs at any prescribed polynomial price $N^A$ and gap $N^{-B}$. Thus the gap for this form of reuse is at most a factor of order $`\sqrt{\log v}`$.

## A positive test against small growth

Write $C$ for the set of survivors of [core pruning](ends.md#the-initial-position) and $`j=|C|`$. Every clique of size at least $k$ survives. The indicators of membership in $C$ and the count thresholds on $j$ are cheap positive functions. Hence $j$ never decreases along any of the links, because it is constant on each orbit.

Consider a yes containing a $t$-clique and a no with core size $j$. We need only consider $`j\ge t\ge k`$. Put

```math
d=j-k+1,\quad r=\lceil d/2\rceil,\quad
b=\left\lfloor\frac{\log_2 v}{8}\right\rfloor,\quad
g=\left\lceil\sqrt{r/b}\right\rceil .
```

There is a matching of at least $r$ missing edges inside the no core. Indeed the unmatched vertices of any maximal such matching form a clique and have size at most $k-1$. I claim the directed comparison forces

```math
j-t \gt \frac{r}{8g}\ \ge\ \frac{1}{32}\min\{d,\sqrt{bd}\}.
\qquad (10)
```

To prove it, design a test for the dual inputs. It can see a bit for each **inactive** vertex outside the core and for each **missing** edge. It counts disjoint objects, each either a certified inactive singleton or a certified missing pair. Write $D$ for a count it achieves. Every $t$-clique with $`t\ge k`$ leaves at least one vertex of each object outside it, so $`D\le v-t`$ on all such yes graphs. The test will reject these graphs by checking $`D\gt v-t`$. Dualize this test by interchanging AND with OR and the two constants. Wiring in core membership and graph edges now gives the opposite output on the original **positive** bits. No complement gates are used.

Choose a group in $[g]$ and a colour in $[8b]$ independently and uniformly at each vertex. Within each group select disjoint missing pairs whose endpoint colours are **all distinct in that group**. Also count every inactive vertex left unused. Different groups have separate colour sets. Take the largest count for this colouring. It is important to remove both endpoints from the singleton count even if they are inactive.

Here is the full positive calculation on dual inputs. For each group use the subsets of its $8b$ colours. The empty state has value zero. For a nonempty subset fix its least colour $a$. Take the maximum of the following.

* Remove $a$, adding all inactive vertices in that colour to the smaller value.
* For any other colour $c$ in the subset remove $a,c$. Add the best value for one missing pair between the two colours plus all inactive vertices of those colours **except** the endpoints. Precompute this by taking the maximum over endpoint choices gated by the corresponding missing edge. A zero default with no pair is harmless since leaving the two colours unpaired does at least as well.

This computes precisely the stated maximum by the choice of partner of $a$. Sum the full states over groups. Use unary thresholds from zero through $v$ for every value. A maximum uses OR and an addition takes $O(v^2)$ binary gates via threshold splits. The endpoint choices take $O(v^4)$ gates in total by recounting each time. The subset states take $`O(g2^{8b} b v^2)=O(v^4\log v)`$. The earlier [positive matching table](https://github.com/amcnamara/research-complexity/blob/b368e0c9477535043dd36b7af22c98afecfd171f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-defects/extension.md) uses [colour coding](https://math.haifa.ac.il/raphy/papers/color.pdf) with other labels of a chosen colour committed to outside use. Here their contribution is a variable count of inactive vertices.

## A fixed family of trials

Fix any no graph of the indicated core size and choose $r$ disjoint missing pairs inside its core. Keep a designated pair if it is internal to one group, its colours differ and neither colour occurs on any other one of these pairs internal to **that group**. All kept pairs are usable together. If $H$ is their number then $`D\ge v-j+H`$, since they consume no inactive vertices.

A particular pair is internal with probability $1/g$. Conditional on its group and internal placement, the colour coincidence probability is $1/(8b)$. Each other pair lands entirely in the same group with probability $1/g^2$, then has at most four colour comparisons to fail. Thus

```math
\mathbb E H \ \ge\ \frac rg\left(1-\frac{1}{8b}-\frac{4(r-1)}{8bg^2}\right)
\ \ge\ \frac{3r}{8g}.
```

Here $`r\le bg^2`$. Since $`0\le H\le r`$, the event $`H\gt r/(8g)`$ has probability at least $1/(4g)$. With $`4g(N+1)`$ independent trials the chance to miss this event for any one of the at most $2^N$ no graphs of that core size is at most $`2^N e^{-(N+1)}\lt1`$. Fix trials that cover them all. Take the OR of the dual tests and dualize as above. Even recomputing everything the price is $`O(v^7\log v)\lt N^4`$ eventually.

If $`j-t\le r/(8g)`$, this single positive test accepts every graph containing a $t$-clique and rejects **all** no graphs of core size $j$. That is a drop of one. This proves (10), using $`g\le2\max\{1,\sqrt{r/b}\}`$ and $`r\ge d/2`$ for the last estimate.

For a yes whose entire core is a clique, $t$ equals its initial core count. At each such forward link (10) therefore gives a rise in a common nondecreasing integer statistic. Group these links by their ending surplus $`d\in[D,2D)`$ for dyadic $D$. At most one starts below that interval. The rest have total rise at most $D$ and each spends at least $`\min\{D,\sqrt{bD}\}/32`$. Summing $`O(1+\sqrt{D/b})`$ over those intervals proves (9). More generally one can subtract the initial difference between the core size and the clique size from the forced rise in (10). For many disjoint completed blocks this difference can be large.

## The growing clique sequence

[Andrades v1, Lemmas 3.1 and 4.1](https://arxiv.org/html/2611.41792v1#S3) compares a planted clique and a later Turán graph. [Corollary 5.2](https://arxiv.org/html/2611.41792v1#S5) gives a lower bound $`2^{c a/\sqrt r}`$ on exact positive separation of all copies of $K_{L-a}$ and all balanced complete $`(k-1)`$-partite graphs on $L$ vertices for

```math
k\le L\le 2(k-1),\qquad r=L-k+1,\qquad 1\le a\lt r.
```

This uses [Rao, Theorem 1](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf#page=1) with matching sizes $r$ versus below $`\min\{r-1,a+1\}`$. The $r$ here is the number of missing pairs in the Turán graph. It can exceed the number needed in (10).

Take $`L_0=k+\lfloor k/3\rfloor`$ and increment by $`a=\lceil C_{A,B}\sqrt v\log_2 N\rceil`$ through $2(k-1)$. On $v$ vertices use the planted $L_i$-clique followed by the Turán graph on $L_{i+1}$, with all unused vertices isolated. Use the full uniform vertex orbit at every position. The no at $L_{i+1}$ embeds in the next yes on exactly those vertices. Applying the same random permutation couples the middle law to that yes with drop zero for every positive test. This works at either parity of $v$.

For clarity, [Claim 6.2](https://arxiv.org/html/2611.41792v1#S6) uses reciprocal list length. To obtain the requested $`\delta=N^{-B}`$, suppose a forward test of price $N^A$ had gap at least $`\delta`$. Condition both samples on a common uniform support of size $L_{i+1}$ within which the clique is chosen uniformly. Some fixed support retains at least that gap. Use $`m=\lceil 8(N+1)/\delta^2\rceil`$ independently permuted tests on this support and a threshold halfway between their means. For any one input of the promise, Hoeffding bounds failure by $`\exp(-m\delta^2/2)`$. Union over at most $2^N$ inputs and fix successful permutations. This costs at most $`mN^A+2m^2`$ binary gates using prefix counting. The lower bound exceeds this polynomial for large enough $C_{A,B}$. Thus the whole sequence gives the stated order in pairs. A single sequence working eventually for every fixed $A,B$ follows with any slowly diverging multiplier of the increment, losing that multiplier in length.

## Checks

[Groups.lean](Groups.lean) proves the disjoint-object budget, the cleared colour loss bound and the finite averaging step from the hit sum. The circuit realization, random partition probabilities, simultaneous choice, and asymptotic arguments are by hand. All three declarations passed at trust zero with `propext`, `Classical.choice` and `Quot.sound` in [the pinned setup](cover.md#checks).

[groups.py](groups.py) compares the recurrence with direct packing counts for three colourings, all five-vertex edge masks and even arbitrary inactivity bits. Of 98,304 cases, 70,634 would overcount if the endpoints were allowed to count again as singletons. It also exhausts 64, 65,536 and 16,777,216 assignments to one, two and three disjoint pairs at eight colours, and checks 131,072 parameter choices in (10).

```sh
python3 -B groups.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Groups.lean")
```
