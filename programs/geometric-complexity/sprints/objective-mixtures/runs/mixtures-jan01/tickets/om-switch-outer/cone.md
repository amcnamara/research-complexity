# A polynomial shrink without any symmetry of the label frequencies

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author result on a proper subfamily. Use the [direct model and transfer](menu.md#model-and-first-adverse-tests), the fixed uncentered comparison body $H$ and the same [zero-function signal premise](prefixes.md#1-what-must-be-certified-on-a-prefix) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`.

**Claim.** Fix integers $`J\ge3`$ and $`s\ge0`$. Call label $i$ rare in a mixture if its inclusion probability is less than $1/J$. One polytope $`Q\subseteq H`$ of lift cost $`n^{O(J+s)}`$ retains the support of $H$ on **every** mixture in which each positive-weight mask contains at most $s$ rare labels. The rare set can vary across the union. One finite $`\gamma\ge1`$ satisfies $`\gamma q-a_x\in\gamma H`$ for every point of $Q$ and every word. Thus one dictionary of width at most $2g$, twice the comparison count, pays all ties and actual losing deficits on the union by [the support calculation](prefixes.md#what-the-lift-retains).

This includes every law with all label frequencies at least $1/J$, without any restrictions on pair frequencies. In particular the [tilted law](prefixes.md#5-a-full-support-row-that-defeats-this-construction) qualifies with $J=6$, by the frequency calculation in section 4. It also includes any one row-dependent core of $r-s$ labels with an arbitrary law on the remaining $s$ choices. For $s=3$ compare [the reviewed costs for an unknown core](../om-check-edges/review.md) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Here the cost can have a large polynomial exponent, with the outer body fixed in advance.

## 1. A cone of valid signs can be used at every residual scale

The [endpoint constraints](gates.md#2-forcing-a-zero-of-an-intermediate-signal) enforce (3) of [the prefix note](prefixes.md#1-what-must-be-certified-on-a-prefix) at any touching facet. Use one system per copy and length $h$ as there, now with **one additional weight-one zero constraint on the terminal scale** $`A_{h+1}`$. Use the tests below in place of the class and count constraints.

Suppose $R$ is a cone of pair arrays on which all word readings are nonnegative. For each prefix ending at $`i\le h`$ require

```math
       z_i\in R,\qquad
       \left\| z_i-v_i-\sum_{j\lt i}t_{ij}v_j\right\|_\infty\le 1/C,
       \qquad t_{ij}\ge0.                                           \qquad (1)
```

If the digits are binary this certifies the weak word condition. At the first nonzero $`b_x^\top v_i`$ the earlier terms vanish. Nonnegativity on $z_i$ and $`H_0/C\lt1`$ exclude a negative integer. At a touching facet take only the live prefix. All its bits are binary. Termination there or at the forced final scale gives all word signs by the residual identity, precluding a mark. There is no assumption on the bits after termination.

Conversely, at an actual successful witness $`w\in R`$ with all declared scales live, write $`P_i=\prod_{j\le i}q_j`$. Unrolling gives (1) with

```math
        z_i=P_i w/A_i,\qquad
        t_{ij}=\frac{A_j P_i}{A_i P_j},\qquad
        z_i-v_i-\sum_{j\lt i}t_{ij}v_j=R_i/A_i .
```

This use of earlier vectors avoids rounding $w$ once at an absolute precision. The cones can even depend on discrete data forced at contact. For retention we only need the indicated witnesses.

Choose one finite cap $M$ for every nonnegative multiplier and other auxiliary witness needed below. There are finitely many vertices to retain. For each take just one eligible strict exposure and one successful copy there. Take the maximum over those finitely many witnesses after choosing them. The graph parameters and the size of this real number carry no bit charge. Replace each product of $`0\le t\le M`$ and a bit probability $p$ by $u$ satisfying

```math
                    0\le u\le t,\qquad t-M(1-p)\le u\le Mp .
```

This is exact at binary inputs. Decode linearly, including the signed leading digit. Additional conditional inequalities can be relaxed by a finite constant times the disabled flag. Bound auxiliary variables by finite boxes retaining the chosen witnesses, so a single sufficiently large constant exists. This is a real lift, with no requirement to enumerate the winners to certify the cost.

## 2. The cone for a partition

Call the two parts $D$ and $L'$ in this note, with $L'$ the part assigned the small count. Write $`P_i(y)`$ for the incident sum divided by $r-1$, $`M(y)`$ for the total pair sum divided by $`\binom r2`$, and

```math
 F_U(y)=M(y)-\sum_{i\in U}P_i(y)+\sum_{\{i,j\}\subseteq U}y_{ij}.
```

These are linear forms. Here $`P_i(y)`$ and $`M(y)`$ are distinct from the multiplier products and cap of section 1. On an actual mixture $P_i$ is the label frequency, $M=1$ and $F_U$ is the mode $01$ loss. Put $m=9J+s+2$.

Require $`y\ge0`$. For every $m$-set $`T\subseteq D`$ require

```math
               \sum_{\{i,j\}\subseteq T} y_{ij}\ge\sum_{i\in T}P_i(y).
                                                                    \qquad (2)
```

For every $`U\subseteq D`$ with $`|U|\lt m`$, allow nonnegative weights $`\lambda_{US}`$ on the subsets $`S\subseteq L'`$ of size at most $s$. Impose

```math
 \begin{aligned}
 \sum_S\lambda_{US}&\le F_U(y),\\[0pt]
 \sum_{S\ni i}\lambda_{US}&\ge P_i(y)-\sum_{j\in U}y_{ij} &&(i\in L'),\\[0pt]
 \sum_{S\supseteq\{i,j\}}\lambda_{US}&\le y_{ij} &&(i,j\in L',\ i\ne j).
 \end{aligned}                                                       \qquad (3)
```

**Soundness.** For $`W\subseteq L'`$ use all three lines on $`F_{U\cup W}`$. Its lower bound is

```math
       \sum_S\lambda_{US}
       \left(1-|S\cap W|+\binom{|S\cap W|}{2}\right)\ge0.
```

If $`|U|\ge m`$, sum (2) on all $m$-subsets of $U$. Each singleton is counted at least as many times as each pair, so the internal pair sum on $U$ covers its singleton sum. Add $`F_W`$ from (3) with empty dense part, and the nonnegative cross pairs. This proves the mode $01$ signs. The other modes use only pairs and singles.

**Acceptance.** Suppose $w$ is an actual mixture with at most $s$ members of $L'$ per mask. Suppose also that all but at most $s+2$ labels of $D$ have frequency at least $1/(3J)$. On an $m$-set in $D$ the mean hit count is then at least three. The pair count has expectation at least the quadratic evaluated at the mean by nonnegative variance. For a mean of at least three that value is at least the mean. This proves (2).

For (3) put mass on $S$ equal to the probability of missing $U$ and having mask intersection with $L'$ exactly $S$. The miss indicator is at most the loss at the actual integer hit count. The singleton demands are bounded by these masses since $`1-|A\cap U|\le\mathbf1_{A\cap U=\varnothing}`$. The pair mass can only decrease upon imposing the miss. Thus $w$ belongs to the cone. The weights for (1) use these same witnesses scaled by $`P_i/A_i`$.

## 3. Paying for the label split

For sufficiently large $r$ depending on $J,s$, use the first integer vector $v_1$ and the threshold

```math
             2J P_i(v_1)\ge M(v_1).                                 \qquad (4)
```

Use as $D$ all labels passing (4), plus an exceptional set of at most $s+2$ labels fixed per component. Take the union over all such exceptional sets. At a true successful witness, $`\widehat w=A_1v_1/q_1`$ is within $1/C$ of $w$ in maximum norm. Therefore $`|P_i(\widehat w)-P_i(w)|\le4/C`$ and $`|M(\widehat w)-1|\le12/C`$. In particular every label of frequency at least $`3/(4J)`$ passes, and every passing label has frequency at least $1/(3J)$.

The flag for each threshold is forced on binary digit inputs by a small polytope. Clear denominators to obtain an integer form. Take the convex hull of two copies of the bit cube, one restricted by nonnegativity of that form with output one, the other by value at most minus one with output zero. This costs two homogenized boxes, two inequalities and two weights, with free equations. At a binary input every positively weighted copy has that very input by extremality in the cube, forcing the output. Thus on **any** touching facet every flag is integral. Soundness of section 2 holds for every split, without any threshold promise there.

Use (2) and (3) over all subsets of the indicated sizes in the whole label list, activated by the flags for inclusion in $D$ and $L'$. Require zero weight on every set $S$ containing an ineligible label. Conjunctions cost linearly many inequalities by [the bit bounds](prefixes.md#2-the-bounded-polyhedral-test-on-the-actual-bits). This costs at most $`n^{O(m+s)}`$ inequalities per round. The threshold boxes are polynomial, the product links in (1) cost a polynomial in the retained digit count and $d$, and the exceptional sets cost at most $`n^{O(s+1)}`$ components. Take the convex hull over these, copies and lengths as in the prefix test. The projected pieces are bounded by $H$. All avoid all marks by (1). Thus the stated total cost and one common dilation suffice.

## 4. Support even at a degenerate law

For an eligible law put $`D_0=\{i:P_i(w)\ge1/J\}`$. It has size at least $r-s$. Enlarge by at most $s+2$ fixed exceptional labels to $`D_*`$ of size at least $r+2$. Consider all masks with at most two labels outside $`D_*`$. Their pair vectors span the whole pair space. The vectors on $`D_*`$ alone span its pair coordinates by two exchanges. With one outside label, the internal parts can be subtracted and the remaining incidence vectors of $`(r-1)`$-sets span its whole cross block by a single exchange. With two outside labels, subtract the internal and cross blocks to get their pair.

For this density argument take $`s\ge2`$, increasing it to two if necessary. The claim for a smaller fixed allowance follows from the larger one with the same order of cost. Mix an arbitrarily small positive amount of a law on the spanning masks into the eligible law. Every mask still has at most $s$ labels outside $`D_*`$. The original members of $`D_0`$ still have frequency at least $`3/(4J)`$. By the spanning claim choose the perturbation off all vertex ties. A strict winner at this actual witness has a successful copy with a terminal zero, and all its chosen endpoint/guard constraints hold over the whole vertex cone. Threshold (4) and the exceptions give a set $D$ containing $`D_*`$. Acceptance and (1) retain this winner. Choose one such witness per distinct retained vertex for the finite caps, including the perturbations needed in all the limits. Support at the original law follows by continuity.

The finitely many smaller dimensions excluded by the thresholds can use the [exposed list](../../reports/2027-01-01-exposed-list.md) itself at finite cost. For the earlier tilted law the mean mask weight is $`r(3r+1)/2`$ and the minimum weight is $`r(r+1)/2`$. A label's conditional mean given occurrence is at least half the unconditional mean, as also follows by taking the smallest possible label in $`i+(r-1)(k(k+1)/2-i)/(k-1)`$. Thus every label frequency is at least $1/6$.

## 5. A limit even after adjoining the class test

Fix $`s\ge2`$ and $J$. Use a common core of size $`r-t`$, $t=s+1$, and on the remaining $N=2r+t$ labels take all $t$-sets weighted by the sum of their local indices. Each outside frequency is at most $2t/N$. All outside labels fail (4) for large $r$ at any contact over this row, even with only weak contraction. At most $s+2$ of them enter by exception. But (3) at the empty set forces

```math
                     \sum_{i\in L'}P_i(z_1)\le sM(z_1).
```

Multiplying $z_1$ by $`A_1/q_1`$ puts it within $2/C$ of $w$ by (1) and the weak first guard. The left side after this rescaling is at least $`t-(s+2)2t/N-8k/C`$ and the right side at most $`s(1+24/C)`$. This fails for large $r$.

The frequencies of two distinct outsiders differ by at least $`2(N-t)/(N(N-1)(N+1))`$, by exchanging them in the tilted sum. Their pair readings against a core label differ by the same amount, larger than $2/C$. Thus the [class construction](prefixes.md#5-a-full-support-row-that-defeats-this-construction) needs at least $2^N$ count patterns at this row. These strict obstructions persist under a sufficiently small full-support perturbation. Even the combined hull of these two fixed implementations therefore misses some required winners. Raising $s$ by one handles this particular core. The argument does not limit a new intermediate body.

[Checks and an extension at tight centers](contacts.md) give verification coverage, including the earlier-prefix links. The result uses the terminal comparison. [DUAL's prefix obstruction](../om-dual-losers/prefix.md) at `ba7cafe066ab78ca3b4d938cdc600990621c5666` tests an earlier cutoff on a different body assignment.
