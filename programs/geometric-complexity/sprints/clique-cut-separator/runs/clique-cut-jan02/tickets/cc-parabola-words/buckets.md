# One witness for every sparse support

For the [star-compulsory test](anchor.md#result-on-the-same-full-table) there is also a simultaneous refit with no prescribed anchor. It covers every decomposition of a target even when the endpoints giving the compulsory zeros differ by entry. It preserves every word and every vertex on the entire [triple table](mass.md), including the rows outside the test.

## Price

Start with lift size $a$ and width $b$ on $m$ labels. Fix $`3\le s\le m`$ and let
```math
     l=\lceil(s+5)\log_2 m\rceil,\qquad d=6s.
```
There is a single witness with
```math
   a'\le a+lm,\qquad
   b'\le 2b+l\left(m+2\binom m2+\binom d3\right).                      \qquad (1)
```
At every price with at most $s$ labels of positive incidence, **all increases from two compulsory zeros are constant in the word at every vertex**. This also holds for any number of endpoints, in the sense that an entry paid positively at the target with a compulsory zero at each endpoint must be constant in the word. The support restriction concerns labels, not the number of vertices of the body or the number of different choices of labels. For instance all laws on at most $`\lfloor m^{3/4-\beta}\rfloor`$ labels, with fixed $`0\lt\beta\lt3/4`$, cost only a constant factor on the starting witness plus $`o(m^3/\log^c m)`$ for every fixed $c$. The statement by itself supplies no subcubic starting witness.

Use $M$ for mass and $`p_i`$ for label incidences, the incident pair sums divided by two. Fix $l$ maps $`h:[m]\to[d]`$ with the following property. For any subset $S$ of at most $s$ labels and any triple in $S$, some map puts each of its three labels alone in its own class within $S$. For independent uniform choices the probability of a collision involving these labels in one map is at most $`3(s-1)/d\lt 1/2`$. Extend $S$ to size $s$ for the union bound over at most $`m^{s+3}`$ tests. This fixes the maps before choosing any prices. Different triples of one law may use different maps. The statement is nonuniform, with no charge omitted for the inequalities using these maps.

For each map add one simplex per nonempty class $C$ with one score $`2p_j`$ per member. Its support is $`2P_C`$ for $`P_C=\max_{j\in C}p_j`$. For a column choose one representative $`r_C\in C`$ per class by decomposing the new vertex into sums of the old vertex and listed scores. Put $`r_i=r_{h^{-1}(h(i))}`$ with the class understood. The proof holds even on their whole Cartesian list. The contribution to the deficit is
```math
                        D_h=2\sum_C(P_C-p_{r_C}).
```
At a winning vertex every chosen representative maximizes its incidence, also when there are ties. Independent preimages in the sum lift use at most $`lm`$ inequalities.

## Which laws can use the new lists

In fact the test works whenever some law for $W$ can assign its positive triple masses to the maps so that every label $j$ of every assigned triple has
```math
             p_j\gt0,\qquad p_j\ge 2\sum_{i\in C\setminus\{j\}}p_i      \qquad (2)
```
in its assigned map. These are the incidences in **all** of $W$. A supported triple uses three different classes. At most one label in a class can be used by the assigned law. The sparse case follows for every law by isolation. Take any one successful assignment per reading when possible. This defines row functions of the pair readings alone, with no assumption that the generating measure is supplied. Such a choice is allowed in the real product model. It is not a uniform construction claim.

Elsewhere use the old joint list and pay $`D_h`$ by one entry per possible representative, independent of the word. At a successful row replace the old list by its duplicate using its star columns at all words. This pays the old deficit. In either case leave the unused copy at zero. It remains to pay the assigned word losses and the new deficits.

## Routing and correcting the words

For a fixed map let $`w_{jk}`$ be the pair masses of the assigned part, $`u_j=\frac12\sum_{k\ne j} w_{jk}`$ its incidences, and $`\nu_T`$ the total assigned mass on the triple of classes $T$. Use one product per class triple with row coefficient $`\nu_T`$. At a word, use the monochromatic indicator on the three representative labels. Give it column value zero on $`\ast`$. For each pair $`j\lt k`$ use two products, both with row coefficient $`w_{jk}`$. Write $`d_x(u,v)=1_{x_u\ne x_v}`$, taking it zero at $`\ast`$. Use the columns
```math
 \begin{aligned}
     &\tfrac12\big(d_x(r_j,r_k)-d_x(j,r_k)+1_{j\ne r_j}\big),\\[0pt]
     &\tfrac12\big(d_x(j,r_k)-d_x(j,k)+1_{k\ne r_k}\big).
 \end{aligned}                                                       \qquad (3)
```
Each is nonnegative because a change of one endpoint changes the cut by at most one and no change costs zero. The first two differences together correct the representative loss to the actual loss, since an ordinary triple has indicator one minus half the number of cut pairs. The mismatch terms total $`\sum_C\sum_{j\in C\setminus\{r_C\}}u_j`$. They are also present on the common star.

Finally use the same representative indicators as on the unassigned rows. For a possible choice $`r\in C`$ their coefficients here are
```math
                       2(P_C-p_r)-\sum_{j\in C\setminus\{r\}}u_j .
```
If a positive $`u_j`$ is missed, then it is the only positive assigned incidence in $C$, $`P_C=p_j`$ and $`2p_r\le p_j`$ by (2). Thus the coefficient is nonnegative even if $`u_j=p_j`$. In all other cases the claim is immediate. This completes the payment at all vertices, including strict losers. At zero set all coefficients to zero.

## Why a word difference cannot be forced in this way

At an assigned target, the original word-dependent list is off. The duplicate and the last indicators are word-independent. The class-triple entries are zero at every star column. Consider a positive coefficient on the first entry of (3). At any endpoint admitting a compulsory zero on this entry some winner misses label $j$, by inspection of that same star column. Consequently the endpoint satisfies
```math
                            p_j\le\sum_{i\in C\setminus\{j\}} p_i .
```
This is a linear inequality on the measured pairs. It cannot hold at **all** the endpoints of a mixture satisfying (2). The second entry works with $k$ in place of $j$. Splitting the correction into two entries is important because the missed label must be the same at each endpoint. This proves the claim even for arbitrary endpoint prices, different representatives, ties and different assignments of triple masses.

The test concerns the actual positive entries of winning star columns. A zero chosen on an unused entry is not by itself a compulsory zero. The result does not extend by this proof to arbitrary witness changes interpreted as compulsory, or to dense balanced prices for which no assignment passes (2).

## Checks

[Buckets.lean](Buckets.lean) checks the chord inequality, the unused deficit, nonnegativity of one correction and the three-pair identity. All four trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. [buckets.py](buckets.py) checks an individual map with three two-label classes. Its 483 laws include zero, common parity readings, ties, partial assignments, exact factor-two boundaries and weights $`10^{50}`$. All 251,160 entries at every representative and word passed, including 704 winning choices before the word loop. The assignment was nonempty on 376 laws. The simultaneous map family, other summands and transfer are hand arguments.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/buckets.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Buckets.lean")
```
