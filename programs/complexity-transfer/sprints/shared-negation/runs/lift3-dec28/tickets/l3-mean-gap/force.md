# The price of complements of computed signals

**PRODUCT · circuit · candidate.** The [hidden failure](hidden.md) can also obstruct giving a classifier the opposites of arbitrary monotone functions of each piece. The relevant charge grows with the number of bits needed to certify that a signal is one. A second factor accounts for signals crossing many pieces. Coarse thresholds give an escape at the predicted scale. The result concerns the approximation step and leaves the full mean inequality open.

## Force a certificate

Here is a second proof and extension of [the score](edits.md) at `c54f32877a5c7a26854864890ad67a5b35167508`. On $n$ raw bits take $`q'`$ nonconstant monotone signals $`H_j`$ and a test $T$ using raw positive inputs and the outputs $`1-H_j`$ by positive gates. It may use all the positive computations as well. Drop constants. Let $`b_j`$ be the **largest size of a minimal one-set** of $`H_j`$, capped at $w$. Thus $`1\le b_j\le w`$. Put

```math
 r(x)=\sum_j b_j H_j(x),\quad B=\sum_j b_j,\qquad
 C_d(x)=\min\big(\{r(x)+d\}\cup\{r(y):y\ge x,\ T(y)=0\}\big),\quad 1\le d\le w. \qquad (11)
```

One min/max circuit computes $`C_w`$ exactly. The inputs are at the endpoints of the chain from zero to $`B+w`$. To construct $`C_d`$, clamp the test at $`r(x)`$ below and $`r(x)+d`$ above, with its binary gates implemented as min and max. Supply the opposite of $`H_j`$ by

```math
 \begin{cases}
 b_j+\sum_{h\ne j} b_h H_h(x) & b_j\ge d,\\[0pt]
 \displaystyle\min_{A\in\mathcal M_j} C_{d-b_j}(x\vee A) & b_j\lt d ,
 \end{cases} \qquad (12)
```

where $`\mathcal M_j`$ lists all minimal one-sets of $`H_j`$. In the second line all sets really have size at most $`b_j`$. The first line just counts, even if an actual certificate could be much larger than $w$. This is a positive computation throughout.

Induct on $d$. If $`T(x)=0`$, then for every high $`H_j(x)`$ the rail in (12) is at most $`r(x)`$. In the recursive case some certificate is contained in $x$, so the child returns $`r(x)`$ by induction. Thus the clamped answer is exactly $`r(x)`$, by comparison with the actual Boolean rails at each larger cut. By monotonicity and the cap this gives the upper bound in (11) on all $x$. Conversely let $`r(x)\lt t\le C_d(x)`$ using the target value in (11). Then $`T(x)=1`$. Every low $`H_j(x)`$ gets rail at least $t$. In the first case this is immediate. In the second case the new rank is at least $`r(x)+b_j`$ because the signal was low. The reduced cap still reaches $t$, and every rejecting extension in the child is one in the parent. Induction proves the required rail bound and the test accepts at the cut. [Force.lean](Force.lean) proves this equivalence for abstract positive tests given the displayed recursion, the certificate properties, and monotonicity of the circuit in the raw input.

A useful refinement is that when $`C_w(x)\lt r(x)+w`$, a minimizing rejection can be reached by adding **fewer than $w$ raw positions**. Given a minimizing $y$, take one certificate inside $y$ for each signal changing from zero to one. Each such signal has weight strictly below $w$ because their total weight is $`r(y)-r(x)\lt w`$. Unite these certificates with $x$. The resulting word lies below $y$, has exactly its signal vector and still rejects by positivity in the other raw inputs. This proves the claim.

Writing $`R=\sum_{h\lt w}\binom nh`$ with out-of-range terms zero, a gate bound with $s$ the original size including producers is

```math
 O\left(wR\big(s+(q'+1)(B+1)^2+q'R+1\big)\right). \qquad (13)
```

Indeed a state is determined by the union of all forced sets and the remaining $d$. The union has size at most $`w-d`$. Each state can afford fresh threshold tables with repeated wires for each count, including every omitted signal, plus at most $R$ children per signal. The lists are fixed during circuit design. The count terms in (11) and (12) use the minima with shifted indices and maximum as in the earlier score. No numerical arithmetic gate is free. For one selected positive cut use AND/OR with cut constants.

Consequently [the comparison (4)](edits.md#distributional-implication) holds with the mean difference of this $r$, error term $`(B+w)\epsilon`$ and the nearby rejections taken over **all** raw additions of size below $w$. The proof again sums all cuts, using the minimizing rejection claim. Taking each $`H_j`$ to be a raw bit gives a shorter way to handle the erroneous classifier in the first construction.

## One price vector, arbitrary sharing

Use the same model, full remaining signs, fixed exponent $`a\ge4`$, one all-owner graph and hard pieces as in [the hidden construction](hidden.md#statement), with the same three external inputs. Strengthen (6) there by taking $`A_0=4a+20`$, $`\epsilon=P^{-A_0}`$ and positive tests up to size $`P^{A_0}`$. This only changes fixed constants. Indeed the sampled separation in case of failure costs $`O(\ell P^{3A_0}+\ell^2P^{4A_0})`$. Take $`\lambda C_0\gt768(4A_0+3)`$ in the packing proof and choose $`c_*`$ afterwards for $w$ and $`R\le P^{1/4}`$. Use just the $`m=\Theta(P/\ell)`$ hard pieces with fixed exterior.

Change each outside law $`\zeta_i`$ to an equal mixture of the former edited law and a uniform coherent logical row with independent fair additions at every position. The uniform row draws one independent uniform label per retained logical edge. This change preserves all signs, the formula for $`d_j`$, the tiny upper bound on $t$ and $`\Delta=\Theta(\ell)`$. Indeed the empty-edit and sum-of-squares bounds now use $`2R_i`$ in place of $`R_i`$, while conditioning at the hidden index is unchanged. The exterior law is still the product of these new marginals on all other pieces.

Consider any physical size at most $`P^a`$ classifier using raw inputs and the opposites of increasing signals $`H_j`$ with a common positive producer, followed by an arbitrary positive continuation. Charge raw opposites as signals too. Use at most $`P^a`$ such NOTs and include the producer and all gates in the physical cost. For each signal let

```math
 c(H_j)=t+\mathbb E_\nu H_j-\mathbb E_\mu H_j,\qquad
 t=\delta_{P^{a+1}} .
```

These are nonnegative. At piece $i$ sample the other pieces from their reference product. This gives a random restriction $h$ of $`H_j`$ as a Boolean function of just the free positions of $i$. Let $`p_{ijh}`$ be the probability of this **function**, combining every exterior yielding it. For a nonconstant $h$ let $`b(h)`$ be the capped certificate weight in (11). Set

```math
 K_j=\max_{i,h}\ b(h)\min(P,1/p_{ijh}), \qquad (14a)
```

using only positive-probability nonconstant restrictions and zero for the empty maximum. Then every classifier in this class satisfies

```math
 w(\mathbb E_\mu F-\mathbb E_\nu F)
 \le \sum_j K_j c(H_j)+o(1). \qquad (14b)
```

The error is uniform. The signal list and classifier may be chosen after the laws. Reusing a complemented signal costs one term, even in a continuation with unbounded sharing.

**Proof.** Use the empirical test in [the variance comparison](hidden.md#why-even-dispersed-actual-prices-work) with $`N=P`$ outside draws. For fixed draws keep one restricted signal for each pair $`(j,h)`$ that appears, dropping constants. Copies of the same restricted function from one producer share a rail. There are at most $`P^{a+1}`$ such signals and the total weight $B$ is at most $`wP^{a+1}`$. Their positive computation can retain one representative pinned producer per draw. Before applying (13) the total size is $`O(P^{a+1}+P^2)`$. Equation (13) thus costs at most $`P^{A_0}`$ eventually. The same empirical threshold argument applies since every relevant rejecting extension needs fewer than $w$ added raw positions. All conditional variance terms in (10), even multiplied by $w$, are $`o(1)`$, as is the cut error $`(B+w)\epsilon`$.

It remains to average the new mean rank difference. Put $`d_i(h)=\mathbb E_{\beta_i}h-\mathbb E_{\alpha_i}h`$. This is at least $`-\epsilon`$ for every possible restriction. The probability of appearing at least once is $`1-(1-p)^N\le\min(1,Np)`$ for $`p=p_{ijh}`$. Thus each expected term in the mean rank difference is at most

```math
 b(h)(1-(1-p)^N)d_i(h)\le K_j p(d_i(h)+\epsilon).
```

One must add the error **before** enlarging the coefficient because the difference could be negative. Sum over restrictions, adding back the constants on the right with their zero mean difference. Average in $i$. For producer $j$ this gives at most $`K_j(\mathbb E_\nu H_j-\mathbb E_\mu H_j+\epsilon)`$. The same index and unedited special law on the two sides are essential for this identity. Finally $`\epsilon\sum_j K_j\le\epsilon wP^{a+1}=o(1)`$. Using $`t\ge0`$ proves (14b).

## Two consequences and an escape

* If each signal is confined to any one piece after pinning the exterior, its nonconstant restriction there has probability one. Arbitrary sharing, overlaps and positive computation throughout the rest of the circuit are allowed. Signals with all minimal certificates of size at most $b$ then need **total actual price $`\Omega(\ell/\min(b,w))`$** for fixed positive advantage. In particular $`b=o(\ell)`$ precludes bounded price, even if each producer reads its entire piece.
* Suppose each signal depends on at most $D$ raw bits from **any** pieces. Write $`J=4q^3`$ with the original alphabet $q$. Then $`K_j\le\min(w,D)J^D`$. To see this, take a realizable exterior pattern on $`k\le D`$ positions. In each touched piece it contains the projection of a coherent row, since both components of the reference law contain such a row on every word. Fix the labels of its at most three incident logical edges per observed tuple to reproduce that row projection. The probability of the joint label conditions is at least $`q^{-3k}`$. Choosing the fair-addition branch on each touched piece costs at most a factor $`2^k`$ and realizing all the extra bits costs at most another $`2^k`$. Thus the entire pattern, hence its corresponding restriction, has probability at least $`J^{-D}`$. No assumption of a common partition for the producers was used. This proves a price lower bound $`\Omega(\ell/(D J^D))`$ when $`D\ge1`$.

Normalizing these prices by the **raw** total $`\Delta+Pt=\Theta(\ell)`$, a budget $`1/(2W)`$ is therefore impossible for any $`b=o(W)`$ in the first case or $`D J^D=o(W)`$ in the second, for diverging $`W=O(\ell)`$. For example $`D=\lfloor L/(4\log_2 J)\rfloor`$ eventually excludes both targets even for arbitrary overlaps across pieces. This normalization is a diagnostic for computed signals. The actual charge in the parent support inequality is their sum of prices.

**A correct bounded-price classifier on all these inputs.** Let $`r_i`$ be the raw local count. For each piece use the complements of just its thresholds $`[r_i\ge h]`$ at positive multiples of $w$. These are positive producers with large certificates. They locate one of $`O(1)`$ bins per piece by AND with the previous lower threshold, with endpoint constants. Compute each clipped exact predicate by the parent's [local recursion](../l3-linear-data/states.md#costs-and-adverse-tests) at width $w$ and OR the masked answers. AND across pieces. All gates including $`O(m)`$ NOTs fit below $`P^4`$ eventually since there are $`O(P/\ell)`$ pieces of size $`O(\ell)`$ and at most $`P^{1/4}`$ states per local calculation up to polynomial factors in $`\ell`$. The classifier works on every assignment in the restriction. Each complemented threshold has price at most $`t+1/m`$ by conditioning on the index. Thus the total actual price is $`O(1)`$, matching the order for unrestricted certificates inside pieces by (14b). This price is a vanishing fraction of the raw total. The auxiliary circuit uses too many NOTs for the full comparison. The common selector is priced separately.

[The finite audit](force.py) checked 225,280 weighted score values including overlapping and repeated producers and 1,620 sampled restriction inequalities. The proof gives no exclusion for general low-cost complements of large or rarely occurring restricted functions, and no unrestricted lower improvement.
