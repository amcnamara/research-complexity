# Localization and products still force a joint direction

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate method obstruction.** The [earlier necessity](probe.md) at `658cdd05704324de0ca5196ceff43f0242de809d` allows unrestricted additional low-degree squares but only scalar weights on individual integer hits. Here take actual **subset** hit counts of arbitrary size. Allow every product of the generated tests up to the indicated length, multiplied by arbitrary low-degree squares chosen from the **entire input**. The same simultaneous extraction and [rank and communication lower bounds](rank.md) at `4987c732cfa54e7ef1f02b5c4abd151c565078c3` still hold. The proposal list is charged once even if many products reuse it.

## Claim

Take the bounded-degree graphs from [the rank construction](rank.md#an-interaction-graph-for-all-splits) and its genuine arrays at all sufficiently large $r$. Keep the parameters $`m,h,e`$ and the fixed sets $`T_{ij}`$ of record labels. Here $`e=\Theta(r)`$ by the crossing matching and the maximum graph degree is at most 64. There are $`k=3r`$ word bits. Put $`t=\lfloor r^{1/25}\rfloor`$ and $`\tau=2^{-46}`$. For each input generate a list of arbitrary subsets $A$ of labels, including unpadded sets if desired. Use $`J_A(x)=\sum_{i\in A}x_i`$ and $`g(j)=(j-1)(j-2)/2`$. Form any finite certificate

```math
 U(x)=\sum_\alpha \|P_\alpha(x)\|^2
                     \prod_{A\in\mathcal L_\alpha}g(J_A(x)),              \qquad (1)
```

where the vectors have polynomial entries of degree at most $t$ on the word cube, and each $`\mathcal L_\alpha`$ is a list of at most $t$ generated sets, with repetition allowed. Include the empty product. Suppose $`U(0)\ge1-\tau`$ and $`U(x)\le F_u(x)+\tau`$ on all words, where $`F_u`$ is the normalized mode $`01`$ loss. Then some **one generated subset** satisfies

```math
           |A\cap T_{ij}|\equiv u_i u_j\pmod 2
           \quad\text{on all but at most }e/65536\text{ edges}.           \qquad (2)
```

In particular if the list generator works on every family member its output parity ranks obey [the same bound (1)](rank.md#price-statement). With a separately chosen balanced input split per slot, the logarithm to base two of the number of proposed sets plus half the maximum communication is at least $`h/16`$. Neither the number of terms in (1) nor communication used to choose and mix the products enters this lower bound. It holds even with the fixed full-support addition in [the arrays](probe.md#the-arrays). It concerns this form of proof. The [product generator](overlap.md) supplies a polynomial list on the very same inputs when joint computation is available.

The difficulty is that a multiplier could vanish on a test that witnesses failure of its subset. We will bound the **total** change of multipliers on the test words. All estimates are uniform in the number of terms.

## A random word estimate

Choose any disjoint family of at most $r$ nonempty sets of at most 32 labels. Give each set a trigger. Independently turn on each of the $k$ labels and each trigger with probability $p$. A trigger additionally turns on all its labels. Write $X$ for the union and $`\mathbb E_p`$ for expectation. Each output bit is a polynomial of degree at most two in at most $`4r`$ independent trials. Even if no triggers are used, the ordinary label trials are retained. Since the size of $X$ is at most 32 times the number of successes,

```math
         \mathbb E_p U(X)\le \mathbb E_p F_u(X)+\tau
                      \le C(1+rp)^2                                    \qquad (3)
```

for an absolute constant $C$, by the second moment of a binomial variable. This uses only the existence of a mask law. For any fixed subset $A$ of size $s$, $`J_A(X)`$ dominates a binomial with parameters $`s,p`$. Hence

```math
        \Pr[J_A(X)\lt sp/2]\le \exp(-sp/8).
```

Indeed apply the exponential moment with factor $`1/2`$ per success and use $`(1-p/2)^s\le\exp(-sp/2)`$. Outside this event, when $`sp\ge8`$, we have $`g(J_A(X))\ge (sp)^2/32`$.

**A polynomial cannot put much weight on a sufficiently rare failure.** For $`0\lt p\le1/2`$ and any nonnegative function $W$ of the trials of polynomial degree at most $`D\ge1`$,

```math
         \max W\ \le (8r/p)^D\,\mathbb E_p W .                            \qquad (4)
```

Expand in the orthonormal products of $`(b-p)/\sqrt{p(1-p)}`$ over subsets of at most $D$ trial bits $b$. Orthogonality follows from independence. There are at most $`(8r)^D`$ products and their squared values are at most $`p^{-D}`$. Apply Cauchy at a maximum, then $`\mathbb E_p W^2\le(\max W)\mathbb E_p W`$ and cancel a positive maximum. This includes arbitrary nonnegative polynomials, which matters when some hit factors remain inside $W$.

Use $`p_D=1/(16D^2)`$. If

```math
               s p_D \gg D\log(8r/p_D)                                  \qquad (5)
```

with the ratio tending to infinity, then for $`p_D\le p\le1/2`$ at least half of $`\mathbb E_p W`$ comes from outside the failure event. The same holds outside the union of two such failures, by (4). Each summand can use its own sets, so there is no union bound over the list.

**Return to zero.** If $Q$ is a nonnegative polynomial in $p$ of degree at most $D$ on $`[0,1/2]`$, its maximum on that interval is at most twice its maximum on $`[p_D,1/2]`$. Indeed the classical [Markov inequality, Theorem 1.1 in Pierzchała](https://doi.org/10.1007/s00208-015-1294-9) gives $`\max |Q'|\le4D^2\max Q`$ after rescaling. Moving to $`p_D`$ costs at most a quarter of the full maximum. All expectations below are polynomials in $p$ of degree bounded by the multilinear degree in the trials, since a squarefree monomial of size $a$ has expectation $`p^a`$.

## Removing two kinds of products

Use thresholds

```math
              B=\frac{r}{65536 t^3},\qquad S=t^6 .
```

Eventually $`B\gt S`$. Order factors within a term by decreasing subset size. Use size zero for a missing factor. At the empty word every factor equals one.

**Largest size below $B$.** These terms include all unmultiplied squares. On the [pooled words](probe.md#the-empty-word-needs-a-hit-term) selecting whole clean groups, each such term involves at most $`tB`$ groups through its hit factors. Unused labels are off. For that term alone average its vector $`P_\alpha`$ over the uniform $j$-subsets of groups avoiding all those touched groups. At the layers $`1,2,2048i^2`$ for $`1\le i\le t`$, the avoidance probability is at least $`1-jtB/r\ge31/32`$. On the event, all its factors equal one.

Each conditional vector mean is polynomial in $j$ of degree at most $t$, by averaging monomials on the remaining groups. Concatenate these means for all terms in this class. Its squared norm is at most $`32/31`$ times the **ordinary** layer mean of $U$, by Jensen and nonnegativity applied term by term. The different avoidance sets do not have to agree. The interpolation estimate in [the pooled argument](probe.md#the-empty-word-needs-a-hit-term) now bounds the norm at the origin by $`\sqrt{32/31}/8`$. The total contribution here is below $`1/32`$.

**Largest size at least $B$ and second size at least $S$.** For each term drop the two largest factors temporarily and call the remaining nonnegative polynomial $`W_\alpha`$, including the square weight. Its degree in the independent trials is at most $`D=8t`$. Condition (5) holds already at size $S$ since $`S p_D`$ is of order $`t^4`$ and $`D\log(8r/p_D)=O(t\log r)`$. Apply (4) to $`W_\alpha`$, without taking a square root of the remaining product. Where both large hits succeed their product is at least $`B^2 S^2 p^4/1024`$. Therefore for $`p_D\le p\le1/2`$, by (3),

```math
         \sum_\alpha\mathbb E_p W_\alpha
              \le O\left(\frac{r^2}{B^2 S^2 p^2}\right)=O(t^{-2}).
```

The return-to-zero estimate gives the same order at zero, where restoring both hits costs nothing. We may use an empty trigger family for this calculation.

## A single large factor must pass most tests

In each remaining term the largest set has size at least $B$ and **all** other sets have size below $S$. The product of the other factors is a nonnegative function of at most $`tS`$ bits. Write it as a sum of squares of assignment indicators with nonnegative weights. Multiply through the original squares. Collect by largest set, so these terms now have form

```math
                \sum_A g(J_A(x))\,\|V_A(x)\|^2 ,
                   \qquad \deg V_A\le t+tS\le2t^7 .                     \qquad (6)
```

The expansion can be huge. It is used only to prove necessity, and no indicator is charged as a proposal. Write $V$ for the concatenation. By the estimates at zero, $`\|V(0)\|^2\ge1/2`$ for large sizes.

For every disjoint trigger family take $`D=8t^7`$. The squared norms after substitution have trial degree at most $D$. Condition (5) holds for size $B$, since $`B p_D`$ is of order $`r/t^{17}`$ and $`r/(t^{24}\log r)`$ tends to infinity. Thus on $`[p_D,1/2]`$ each term in (6) pays at least $`B^2p^2/64`$ times its expected squared norm. Apply (3) and return to zero to get

```math
              \max_{0\le p\le1/2}\mathbb E_p\|V(X)\|^2
                       \le O(r^2/B^2)=O(t^6).
```

Consider $`Q(p)=\mathbb E_p\|V(X)-V(0)\|^2`$. It has the same degree bound and maximum $`O(t^6)`$ by the squared triangle inequality. It vanishes at zero. The coefficient of $p$ is the sum of the squared changes when **one** independent trial succeeds, because the no-success term is zero. The one-label changes are nonnegative. Thus for any disjoint trigger family $`\mathcal B`$,

```math
      \sum_{x\in\mathcal B}\|V(x)-V(0)\|^2
               \le Q'(0)\le O(D^2 t^6)=O(t^{20})=o(r).                 \qquad (7)
```

Here each set is identified with its indicator word. This step controls all multipliers together, even when every coefficient depends on every input bit.

For each edge take [the clean tie probes](probe.md#local-tests-force-2). The entire list across edges splits into a constant number of disjoint families as required in (7). Color edges greedily with at most 127 colors by the degree bound, then take a single probe number per color. Edges in one matching use disjoint labels. Use at most $`2^{20}`$ numbers per color, skipping absent probes. Summing (7) still costs $`o(r)`$.

If subset $A$ is bad on an edge, some probe $x$ on the edge has $`g(J_A(x))\ge1`$. At this probe,

```math
      \|V_A(0)\|^2\le 2g(J_A(x))\|V_A(x)\|^2
                                  +2\|V_A(x)-V_A(0)\|^2 .
```

Sum over bad sets and edges, charging each set once per failed edge. The first terms cost at most $`2e\,2^{20}(\tau+2^{-50})`$ by the comparison on the probes. The second terms cost $`o(r)`$. Dividing by $e$ gives less than $`1/131072`$ for sufficiently large sizes. Since the total origin weight in (6) is at least $`1/2`$, some generated set is bad on fewer than $`e/65536`$ edges. Good edges give exactly (2) by the local label argument.

## Moment scope

For example take normalized readings on all Boolean polynomials through degree $`2t`$ and require nonnegative values on all products in (1) with the square included and **total formal word degree at most $`2t`$**. This includes the unweighted square tests. If the list has no set satisfying (2), some such reading has $`F_u\le-\tau`$. Indeed otherwise the [closed cone argument](probe.md#consequence-for-moment-tests) gives (1) with $`U=F_u+\tau`$. For a fixed product the cone of its square multiples is closed here by first restricting the square bases to the points where the product is positive. This is a finite-dimensional linear space of restrictions. The normalized weighted square averages give a positive definite norm there, so the unit sphere has compact image after squaring and multiplying. There are finitely many products. The normalization and separation argument then applies unchanged.

This includes arbitrary reuse and choice of products after the list has been generated. It also applies to histories that expand to (1) within its budgets. The product may involve different sets, including small sets, and its coefficient may depend on every input bit. The proof gives no charge on a gate for each expansion path. It does not handle arbitrary extra moment inequalities, localizing the negative objective inequality itself, unrestricted branching on the word, or unbounded final degree after expanding a history. The generator is free to compute a joint direction at high communication cost. Consequently this is a method obstruction and leaves unrestricted polyhedral size open.

## An explicit escape by localizing the objective

There is a sharp distinction on these very inputs. Let $`\delta\gt0`$. Allow the extra tests $`\mathcal L((-F_u-\delta)q^2)\ge0`$ for each polynomial $q$ of degree at most 80, together with $`\mathcal L(1)=1`$ and positivity on squares through base degree 81. Every point evaluation with $`F_u\le-\delta`$ satisfies them. On the family above **no** such reading exists, even with no generated subset hits.

Indeed separate the clean and uniform parts $`F_0,F_1`$ using the minimum subtraction of [the product rule](overlap.md#an-ordered-input-rule) at `b2c23059446aac620cb812358bb6dc5762b5322d`. Each positive singleton of the clean part has probability at least $`1/16`$, and the uniform probability is $`1/3`$. Apply [the support calculation](../cc-rational/support.md#a-local-certificate-from-small-cuts) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` separately with cutoffs 16 and 3. The small cuts pass by genuineness. It gives $`D_iF_i=P_i`$ with $`D_i-1,D_i,P_i`$ sums of squares of base degrees at most 66 and 14 respectively. For uniform weight $`\epsilon`$ put $`D=D_0D_1`$. Then $`D-1`$ and

```math
          DF_u=(1-\epsilon)P_0D_1+\epsilon D_0P_1
```

are sums of squares of base degree at most 80. Thus $`0\le\mathcal L(DF_u)\le-\delta\mathcal L(D)\le-\delta`$. All products have formal degree at most 162 in the comparisons, with Boolean reduction understood. The case of a missing component just uses the other identity. This applies for any uniform weight. It uses the specific support comparison, separately from the lower bound.

The work for this escape can be paid directly. Decode, reject negative entries, accept zero and subtract the common minimum. Check the two component support hypotheses and every small cut up to 32 and 6 respectively. They suffice by the cited identities. This takes $`O(k^{32})`$ tests of polynomial bit cost in addition to the entry and support scans. They can be written by enumerating those subsets, using only scaled rational comparisons, and imposed by the [same circuit rule](overlap.md#physical-costs-and-explicit-inequalities). The proof does not assume a free decision procedure for the enlarged moment system. General mixtures can have arbitrarily many tiny positive singletons after subtraction.

## Verification

[Local.lean](Local.lean) checks the evaluation estimate given the two quadratic bounds on coefficients and basis values, the weighted loss to an exceptional event, the endpoint comparison and the bad-set inequality. Use [the pinned invocation](probe.md#verification) with `Local.lean`. All four axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The basis expansion, random word, polynomial, scaling and covering arguments are hand proofs.

Run `python3 -B local.py` here. [The check](local.py) tests the independent trigger derivative and product basis reconstruction, 16 conditional layers and the threshold arithmetic on six scales, checking tail domination at the larger scales. These finite controls do not establish the asymptotics. The Markov estimate is classical. I checked the statement of Theorem 1.1 in the linked 2016 volume. The local publication identifier had no resolved citation records. Index queries included polynomial Markov inequalities and localized multipliers with the [same limitations](face.md#verification-and-comparison) at `fc1d272a1131af2265db267d54b2229ab9438cc9`. Compare [the earlier product induction](../cc-moment-selective/history.md) at `a0cf4324ddd0f9e74149bddf253087e84081bb5b`, which permitted unrestricted exact depth within a restriction on word observations. Here generated sets can see arbitrary rows and the cost restriction is on joint dependence of the output. No priority or independent verdict is claimed.
