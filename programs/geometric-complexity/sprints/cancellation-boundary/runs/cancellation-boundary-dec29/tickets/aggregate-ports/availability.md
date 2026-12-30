# One scalar beyond the row choices

There is a way to remove **all** individually priced products, including the readers. The primary test uses three availability rows per monomial and forces a match at the first. In particular there is a version keeping just the row choices and a single sum of XOR readings. The sign and singles in this reading matter.

## Two statements

Use the row pairs, exits, port injection, $s=9m/2$ and $q=\binom{n+1}2$ of [the alignment theorem](span.md#statement), with $n\ge3$. Write

```math
 a=2(n+1)(n-1)+q=5q-2(n+1).
```

1. Keep all bits with the rows and the **one** sum $`U=\sum_{b\in T,t\in[3]}z_{bt}`$ for any $k$ labels $T$. If $k\ge a+2q$, all $q$ independent switches onto arbitrary disjoint external pairs survive with full affine inverses on the displayed and three-port coordinates. The [dimension conclusion (1)](span.md#statement) holds for $P+Q=R$ and $`b\lt(3/2)^n`$, now using integral scores of magnitude at most $14$ with aggregate coefficient four. Here $b$ in the cost inequality denotes the positive lift size.
2. Keep just the row choices and $`\Delta=\sum_{i,t}(x_i\oplus Y_{j(i,t),i})`$ over all ports. Work in the equivalent coordinates replacing $\Delta$ by $`K=\Delta-\sum_{i,t}Y_{j(i,t),i}`$. This is an invertible integer change. Assume $m\ge a+2q$ and take external rows in **distinct groups**, where each label's three ports form one group, and the remaining rows form singleton groups. The same switch conclusion holds in these coordinates, using scores of magnitude at most $14$ with $K$ coefficient $-2$. In this version, with $h=s-6(q-1)$,

```math
 \dim Q\ \ge\ \dim W\ \ge\ \binom h2-3m+h(m-1)-(q-1).
```

In each case $W$ sums the intersections of the target and negative maximizing direction spaces at those scores. For the second version, work in the stated sheared coordinates for **all** three polytopes. The contrast directions in the unsheared chart include the corresponding change in the total own flags. The shear has $O(m)$ extra unit entries. In either version polynomial positive size gives a deficit $`O(m\log^2(2m))`$ from the full displayed dimension by choosing $n$ a large enough constant times $\log(2m)$. The optional removal of a bounded-depth component in [the last transfer](span.md#stronger-positive-resources-and-a-removable-term) works unchanged.

## A forced product in the matching coordinates

Use the same root $`X_0=1`$ and free bits $`X_1,\ldots,X_n`$. Exclude the at most $2q$ labels with external ports. For input $i$, use $2n+i-2$ active labels from the remaining pool, all distinct across paths. All active ports will be bound to their own copy bit. Consecutive copies use linked ports as in [the paired construction](paired.md#permissions-and-scores). The free ports in path order number $2n+i$. There are two at each end, one on each interior label. For $e=ij$, $i\lt j$, allocate two at $i$ and three at $j$, each incidence a consecutive packet. These are exactly the available counts. Consecutive packets share no copy because no packet has size one.

Use one port at each endpoint for the corresponding prescribed external gate, just as in [the independent switches](../../reports/2026-12-30-015116-rows.md#independently-changing-the-embedding-of-every-monomial). The **remaining three** ports now drive a private reader as follows. All four new row names $A,B,C,H$ per edge refer to spare rows in this same dictionary, excluding external and active port rows. Indeed $s\ge3a+6q$ by the budget. They are independent of the word.

* The remaining port at $i$ is allowed its own exit or a pair with $A$. At $j$ the corresponding two ports have the same rule with $B,H$ respectively.
* Allow the pairs $AB,AC,HC$. The rows $A,H$ have no exit. The rows $B,C$ have one prescribed fallback each. Every spare row outside all these devices takes a fixed exit. Use an inactive fallback label different from the row's own label on every private and unused row. There are at least two inactive labels.
* As before, the external gates permit their own exit or their pair with the corresponding external row. The external pair and both prescribed fallbacks are permitted. Forbid all unspecified choices.

Under the bindings, $A$ and $B$ are available exactly at $`x=X_i`$ and $`y=X_j`$ respectively. Since $H$ must match, $HC$ is used exactly at $y=1$, so $C$ is available exactly at $1-y$. Write $a',d'$ for the $AB,AC$ indicators and $b',c'$ for the $B,C$ exit flags. The local equations give

```math
 \begin{aligned}
 a'+d'&=x,\qquad a'+b'=y,\qquad d'+c'=1-y,\\[0pt]
 (a',d',b',c')&=(xy,x-xy,y-xy,1-x-y+xy).
 \end{aligned}
```

The second line follows on binary inputs by the first and nonnegativity. Conversely these are valid binary choices for all four inputs. **$`E_{AB}`$ is the reader.** It is a row coordinate common to both displays. This device has a single completion even when both inputs vanish.

## How the primary prices differ

Let $`A_0`$ pay two per permitted pair and one per permitted exit. Let $`F=s-A_0`$ count forbidden rows. Use $`y_{it}=Y_{j(i,t),i}`$. Write $J$ for the active labels. The first root bit is $`x_o`$.

**Bits and one product sum.** Use

```math
 u_0=A_0+x_o-\sum_{i\in J}\left(3x_i+\sum_t y_{it}\right)+2U
       -7\sum_{i\in T\setminus J}x_i-\sum_{i\notin T}x_i .
```

Each active disagreement costs one. A retired label can contribute at most six from $2U$, so its effective cost is at least its bit. Equality at $s+1$ requires every row legal, every binding satisfied, inactive bits zero and the root one. Then $`U=3\sum_i(2n+i-2)X_i`$, with $i$ now indexing input paths.

**No individual bits.** In the sheared chart $`K=3\sum_i x_i-2\sum_{i,t}z_{it}`$. Use an own flag $`y_*`$ of any active root port and take

```math
 u_0=3A_0+y_*-K-\sum_{i\in J,t} y_{it}.
```

On active ports the loss again counts all disagreements. For an inactive label write $`f_i`$ for the number of forbidden rows among its ports. At most one legal own flag is possible, by the grouping of external rows and the private fallback choices. Thus $`\sum_t y_{it}\le1+f_i`$ and

```math
 3f_i+3x_i-2x_i\sum_t y_{it}\ \ge\ f_i+x_i.
```

Consequently $`3s+1-u_0`$ is at least $F$, plus all active disagreements, the root flag loss and all inactive bits. Equality at the maximum $3s+1$ gives the same legal configurations and now $`K=-3\sum_i(2n+i-2)X_i`$. This proves uniqueness even over the dropped bits for each winning row assignment. Without the group condition the score can fail. If two external rows on the same unused label take their own fallbacks legally, the label can save one by setting its bit to one. For example take them as mates, both input bits one, switch off and the third port idle with a different fallback. The extra unit spoils the intended tie. This is a counterexample to that score, leaving other possible designs open.

## Independent switching, inverse and controls

In both cases double the primary score and add $`t_e-E_{AB}`$ at enabled switches and $`-t_e`$ at disabled switches, where $`t_e`$ is the external pair indicator. The magnitude bounds follow from the formulas. A positive contribution requires a taken external pair and a missing reader. If the rows of that edge's two incidence packets, their internal copy links and private reader were all legal and bound where required, the two gate bits would be one. Both packets agree internally, so the reader would be one too. The inspected rows are disjoint across edges. Each positive contribution consumes one unit of primary deficit. This includes two separate row losses for an illegal pair joining two packets.

The maximum is twice the primary maximum, with gap at least one. At each binary input, the external pair is forced to $`\epsilon_e X_i X_j`$ and the two exits are $`X_i-\epsilon_e X_i X_j`$ and $`X_j-\epsilon_e X_i X_j`$. All other indicators are fixed or specified by the local equations and bound paths. Before switching there are $`2^{\binom{h'+1}{2}}`$ choices for $h'$ selected nonroot inputs. At the final score there is just one. Selecting the $AB$ entries recovers all monomials, including singles. Every bit, bound or inactive product, path link, gate choice, reader and aggregate is affine in those entries. Thus both composites are identities throughout the faces, and all secondary ties transfer. To restore nonport cross products as well, exclude the fallback labels from active use at an additional cost of at most $2q$ labels as in [the physical inverse test](paired.md#the-full-host-and-an-actual-obstruction). The affine map, exposure and score costs of that note apply here with the new primary maximum. In particular $O(m\log(2m))$ indexed bits suffice per sparse placement and $O(D)$ bits per dense exposing score in either display. In a secondary score the aggregate range is at most $6m$ even in the sheared coordinates.

Only the external flag triple changes in a switch. The [column exchange proof](span.md#from-independent-columns-to-a-prohibited-lift) applies verbatim to arbitrary external pairs in version one. In version two take a largest independent contrast list modulo $W$ using distinct groups across **all endpoints**. It has size at most $q-1$. Remove the groups it touches, losing at most $6(q-1)$ rows, and take any $h$ remaining rows. All contrasts across distinct surviving groups are in its span modulo $W$. At most $3m$ pairs are internal to groups and may be absent. Every row still has a partner outside its group. Thus the entire exit-difference count remains, proving the displayed dimension estimate. In both versions the [linear common addition](span.md#a-linear-size-adverse-addition) applies with the corresponding aggregate pivot and bounded coefficient alphabet. It saturates the required individual normal kernels at polynomial cost without giving a cheap positive side.

## Replay

[Availability.lean](Availability.lean) checks the exact reader equations, retired-bit bound and two-exit failure. The first two declarations use `propext`, `Classical.choice` and `Quot.sound`. The last needs no axioms. Use the [pinned command](paired.md#adverse-tests) with `Availability.lean`. The global placement and dimension conclusions are hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/availability.py`. The [test](availability.py) exhausts the reader table, checks both sides of the idle-flag condition and replays $2544$ complete records with prescribed fallbacks through six free inputs. It checks all $64$ words at three inputs, reconstructs the sheared, bit-plus-aggregate, designated and full readings with protected fallback labels, and verifies all three-entry column changes. The clustered-row case uses non-own fallback exits. This satisfies the one-legal-flag condition even there.
