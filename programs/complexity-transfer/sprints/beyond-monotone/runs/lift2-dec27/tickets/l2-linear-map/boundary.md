# Three rows defeat the local count, even with a complete output row

This is a limitation of the [independent-mask proof](two.md), on the same graphs. It concerns the class permitted at the **next** scope size. It does not give a three-row map of the two full closures.

## No common affine bound on ports

Write $p$ for the activity probability of an output and $L$ for its actual expected number of eligible rejections divided by $`11/16`$. A bound of the form $`L\le\lambda p+(1-\lambda)/16`$ could be summed across the sixteen positions of each target row.

* At adjacent source vertices use the OR of all coherent tuple pairs where the second tuple has its four bits equal. This predicate of two rows has $`p=1/8`$. On an active point only a flip at the second vertex can be rejected. All seven nonzero even masks there reject it. Of the four weight-three masks, three include the common edge. In those three cases the necessary change to the complementary constant tuple is impossible just when the first vertex's three private mask bits vanish. For any other case the shared bit can be accommodated there. Thus $`L=(1/8)(7+3/8)/11=59/704`$. The putative bound forces $`\lambda\ge15/44`$.
* On a source triangle fix all six exterior bits. Test whether the three input lists allow those exterior bits with any setting of the three internal bits. On coherent points $`p=1/64`$. For any flip inside the triangle with the generating exterior assignment, the three parity equations sum to a contradiction. Thus $`L=3/64`$ and $`\lambda\le1/3`$.

Each test is a monotone disjunction of conjunctions of raw inputs. The two slopes are incompatible.

## Even charging sixteen positions together fails

Use one triangle in the common filler of the fixed host. Write its six exterior bits in consecutive pairs $`b_0,\ldots,b_5`$ by vertex. Index the sixteen ports of one target row by values of the following four-bit linear map over the binary field.

```math
b\longmapsto (b_1+b_0,\ b_2+b_0,\ b_3+b_0,\ b_4+b_5+b_0).
```

At each output port ask if the source triangle has an allowed assignment with this value. There are four boundary choices in each class and eight internal choices. Each port costs $`32\cdot2+31=95`$ binary gates by direct enumeration, or 1,520 for the row. Every coherent point selects **exactly one** output. Each has activity $`1/16`$. The row by itself is consistent with coherence elsewhere, for example by enabling all other target ports. That particular completion fails on negatives obtained by erasing a source row elsewhere.

Translate by the generating assignment. The boundary changes that preserve the selected value, viewed as integers with low bit first, are $`0,31,47,48`$. For each of the 512 masks on nine edges try these four boundary differences and every internal difference. An eligible flip at $u$ is rejected exactly when the resulting three parities never equal the unit vector at $u$. The [exhaustion](triangle.py) gives the following counts.

| Flipped vertex | Weight two | Weight three | Weight four |
|---|---:|---:|---:|
| First | 88 | 40 | 8 |
| Second | 88 | 40 | 8 |
| Third | 36 | 40 | 16 |

The row has $`364/(512\cdot11/16)=91/88`$ normalized rejections. Therefore even requiring a partition of the coherent points by sixteen active labels does not imply the unit bound for a three-row test. A stronger argument could constrain how different target rows interact, especially the requirement of a common Bob image on every negative. The [strip reduction](strips.md) separately shows why arbitrary local capacity need not be one even on a genuine self-map.

## What costs are currently sufficient at equal order

Let $`M(G,H)`$ again denote the minimum cost of a positive substitution. A direct fallback for either direction uses [the groups on this pair](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/rigidity.md#a-common-direct-upper-bound-at-the-literal-cap). Let there be $g$ groups, and write $`n_i,m_i,b_i`$ for their orders, internal edge counts and boundary degrees. Write $`D=\sum_i b_i`$. Build the extendible boundary strings for each group, using a conjunction per assignment of all its internal and boundary bits. Then enumerate the $`2^{D/2}`$ assignments of the common crossing bits. For each, AND the $g$ corresponding list bits and OR over the assignments. This single output is the indicator of the full positive closure. Repeating it on all target ports gives the required zero-error map, since the all-zero word is negative and the all-one word positive. One exact size bound for this implementation is

```math
M(G,H)\le \sum_i(n_i2^{m_i+b_i}-2^{b_i})+g\,2^{D/2}-1 .
```

The groups are bounded independently of $v$, and $`D+1\le v/1024`$ eventually on this choice. This is $`O(v2^{v/2048})`$, leaving a substantial gap above the linear lower cost. The earlier [wire-only map](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/transport.md) requires larger order.

One may equivalently test linear preprocessing between two **total** bits. Let $`F_G`$ be the indicator of having no Bob cover, and minimize the positive gate count $`M_F(G,H)`$ subject to $`F_G=F_H\circ f`$ on all inputs. The [local hull circuit](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#a-single-total-output-with-an-additive-price) at either end costs at most $`1185v`$. It takes words without a Bob cover to positives and covered words to negatives by binary affine inconsistency and edge offsets. Prepending it to a promise map gives a total reduction. Appending it to a total reduction gives a promise map. Thus $`|M_F(G,H)-M(G,H)|\le1185v`$. This equivalence permits mixing all sixteen positions of an output row, which can enlarge individual scopes.
