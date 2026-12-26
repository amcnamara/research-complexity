# The six-label optimum with signed or integral coefficients

**Attribution.** [Potechin and Zhang, May 2022, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) report the real minimum 52. [Zhang, June 2022, §5.1, p. 15](https://knowledge.uchicago.edu/records/k1sd6-3ej49/files/MS.pdf?download=1#page=15) gives an explicit dual vector. I use that vector below. The additional candidate results here are a **partition into 52 unit columns** and **minimum degree eight among all real lists attaining 52**. This distinguishes the earlier value from integrality, support and degree.

Use one bit per unordered pair. Write $`u\to v`$ for a win by $u$. A column prescribes some edges, including a full outward star or a directed triangle. It has degree the number of prescribed edges. An identity has value one on every tournament and costs the sum of absolute coefficients. Remove inconsistent terms, ignore repeated edges, and merge equal columns.

## A partition

Split the labels into a four-set $B$ and two singletons. Within $B$ compare two disjoint pairs, compare their winners, then compare the stronger winner with the loser from the other pair. If the stronger winner loses this last comparison there is a directed triangle, and nobody wins $B$. These are eight disjoint columns of width four. Otherwise exactly one label $k$ wins $B$. Use just its three edges as the guard for this case, forgetting the comparisons not incident with $k$.

With that guard, consider $k$ and the two singletons.

* A cycle gives two columns per $k$, each of width six.
* A win by $k$ gives its bare star, four columns of width five in total.
* A win by a singleton $x$ fixes five edges so far. In a fixed order test $x$ against the other three members of $B$ until the first loss. A loss to $u$ forces $`x\to k\to u\to x`$. No loss gives a full star at $x$. The four widths are six, seven, eight and eight for each of the eight pairs $`(x,k)`$.

Thus the counts by degree four through eight are $`8,4,16,8,16`$. Every tournament reaches exactly one term. The unit partition proves the upper bound over the integers, using refinements of the singleton stars. A search over orbits of tight columns using a numerical linear program and rational reconstruction helped identify this case. Neither feasibility tolerances nor an optimizer enter the certificate. [The general construction](blocks.md) uses the same split at six when the sizes are specified by hand.

## Exact lower bound and equality test

[The replay](six.py) encodes the seven cases from Zhang in their printed order. Number the fifteen pairs lexicographically from bit zero. Set a bit precisely for a forward edge. The least masks of the seven permutation orbits are $`0,23,25,12,314,140,154`$. Their sizes are $`720,240,720,720,144,144,720`$, and the **per tournament** weights multiplied by 24 are $`1,4,-1,-1,1,1,1`$. All other tournaments have weight zero. These disjoint orbits give total weight $`1248/24=52`$.

By relabeling, it suffices to fix a single star and a single directed triangle in turn. For every remaining bit enumerate forward, backward and free, adding the two child weights for free. This exhausts $`3^{10}+3^{12}=590490`$ refinements counted with their designated source. Every response is strictly greater than $`-1`$ and at most one. The following are all counts at one.

| Fixed source | Degree 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13–15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Star | 0 | 0 | 1 | 0 | 0 | 40 | 10 | 0 | 0 | 0 | 0 |
| Triangle | 1 | 9 | 54 | 102 | 132 | 126 | 84 | 36 | 9 | 1 | 0 |

Applying the functional to one proves mass at least 52. Equality forces every nonzero coefficient positive and its column tight. In particular each coefficient is at most one by evaluation at any extension of its column.

Suppose the degree at equality were at most seven. Only bare stars could occur as star columns. A transitive order with each possible winner forces coefficient one on each. Every triangle column must exclude **all** winners, since otherwise some assignment receives more than one. Hence every vertex must have a prescribed incoming edge, or it could be made the winner by completing the incident edges. Each such column has probability at most $`2^{-6}`$ on a uniform tournament. The stars account for $`6/32`$, so the triangle mass alone is at least $`64(1-6/32)=52`$. Adding the six stars contradicts equality. The partition therefore has the least degree at the optimum. It also minimizes support **among mass optimizers**, by the coefficient cap above. We make no minimum-support claim for lists of greater mass.

For comparison, the restricted value 40 in [§5.2 of the thesis](https://doi.org/10.6082/uchicago.3908) tests only tournaments without a winner. The restriction removes equations and changes the dual. Appending six bare stars to a list of cost 40 cannot solve the full problem, since even 46 is below 52.

Run `python3 -B six.py` beside [chunks.py](chunks.py) with the two cited parent generators. It checks the dual, the table, all 52 tight responses and exact coverage of all 32,768 tournaments. The table is a finite computer-assisted step. This is a candidate, without independent review.
