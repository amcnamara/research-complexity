# A subexponential shrink for every mixture

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof conditional on the supplied comparison premise. Put $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. Take the fixed [uncentered outer polytope](../om-switch-local/local.md) with [all retained signals](../om-switch-local/checks.md) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. Use the [direct mixture family and its known zero winner](menu.md#model-and-first-adverse-tests) only. Let $Z$ consist of **all** vertices winning on an open part of the actual simplex.

**Claim.** For any integer $`1\le s\le k-2`$ set

```math
 h=\left\lceil\frac{k\log(d+2)}{s+1}\right\rceil .
```

There is one polytope $Q$ and one finite real $`\gamma\ge1`$ with

```math
 \begin{aligned}
 &Z\subseteq Q\subseteq H,\qquad
 \gamma q-a_x\in\gamma H &&(q\in Q,\ \text{every direct word }x),\\[0pt]
 &\mathrm{xc}(Q)\le k^{O(s+h)} . &&
 \end{aligned}                                                     \qquad (1)
```

With $`s=\min(k-2,\lceil\sqrt{k\log(d+2)}\rceil)`$ this gives

```math
            B(n)\le \mathrm{xc}(Q)+2g
              \le \exp\big(O(\sqrt r\,\log^{3/2}(r+2))\big),          \qquad (2)
```

where $g$ is the polynomial number of comparison maxima. Logs here are natural. This rules out a linear exponent in a lower bound on this particular test under the premise. It leaves polynomial cost open. The one-way transfer to the [full price](../../../../MODEL.md) gives no such upper bound on that price.

The central observation is that a mask hitting a mandatory label needs **no further information** to justify a lower estimate on all extensions of that word. A mask missing the mandatory labels only needs its intersection with the labels still allowed. Certify words containing one more label separately. Once all such words for a label are covered, removing that label shortens the intersections needed in the remaining certificate. Several removals can become possible only after previous ones. The polyhedral cost below includes the complementary witnesses needed to know which removals hold.

## 1. What the outer geometry must supply

Use the [endpoint constraints](gates.md#2-forcing-a-zero-of-an-intermediate-signal) and the [prefix transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale), with the forced terminal zero. Their external premise is V4, [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Sections 6–7](https://hexagonmath.org/pdf/2612.00451v1#page=15), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19), for the already supplied zero-function comparisons. [The local review](../om-check-local/review.md) concerns that input. Here are the exact uses.

For each copy and declared length put a piece inside $H$. At contact with a facet, the bit, guard and terminal conditions force, through every live step,

```math
 R_0=u,\quad A_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_i R_{i-1}-A_i v_i,\qquad C\|R_i\|_\infty\le A_i,               \qquad (3)
```

where $u$ is the touching normal, $`q_i\ge1`$ and $`v_i`$ are integral and their bits are forced. The chain terminates, possibly early. At a true strict exposure $w$ of a required vertex we can use a successful copy and length with all its declared steps live. The same endpoint conditions are feasible at that vertex. The number of bits, lengths, copies and the cost of these conditions are polynomial. No later bit is needed after an early termination.

Write $`b_x=r(r-1)a_x`$, an integer vector, $`\|b_x\|_1\le H_0`$ and $`C=16H_0+2`$ as in [the reference calculation](prefixes.md#1-what-must-be-certified-on-a-prefix). Fix a prefix ending at $i$. Call an array $y$ admissible for this prefix when

```math
       \left\|y-v_i-\sum_{j\lt i}t_jv_j\right\|_\infty
             \le 1/C,\qquad t_j\ge0                               \qquad (4)
```

for some multipliers. At the first nonzero digit pairing of a word, if **any** such $y$ has $`b_x^\top y\ge0`$, the integer $`b_x^\top v_i`$ is positive. All earlier terms pair to zero, and the error is at most $`H_0/C\lt1`$. By (3) this gives the positive sign at contact too. Vanishing through termination gives zero. We may use different admissible arrays for different words.

Conversely at the successful copy at $w$ the array $`y=(\prod_{j\le i}q_j)w/A_i`$ is admissible at every prefix by unrolling (3), as in [the transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale). We only use these arrays to prove that all required vertices survive.

## 2. A certificate for one family of words

Within a prefix let $U$ be a fixed mandatory set and $D$ a disjoint optional set. The words in this section have mode $01$ and label set $`U\cup W`$ for $`W\subseteq D`$. For a pair array $y$ write $`P_i(y)`$ for its incident sum at label $i$ divided by $r-1$, $M(y)$ for total sum divided by $`\binom r2`$, and

```math
 F_U(y)=M(y)-\sum_{i\in U}P_i(y)+\sum_{\{i,j\}\subseteq U}y_{ij}.
```

Define the bit $`B(U,D)`$ by nonemptiness of the following polyhedron. Use one $`y\ge0`$ satisfying (4) and nonnegative variables $`\lambda_S`$ for $`S\subseteq D`$ of size at most $s$. Require

```math
 \begin{aligned}
 \sum_S\lambda_S&\le F_U(y),\\[0pt]
 \sum_{S\ni l}\lambda_S&\ge P_l(y)-\sum_{j\in U}y_{lj}
               &&(l\in D),\\[0pt]
 \sum_{S\supseteq\{l,m\}}\lambda_S&\le y_{lm}
               &&(l,m\in D,\ l\ne m).
 \end{aligned}                                                     \qquad (5)
```

This is the [small intersection estimate](cone.md#2-the-cone-for-a-partition) with just one mandatory choice. It has two implications.

* If $B(U,D)=1$, the same array has all the desired signs, since $`F_{U\cup W}(y)\ge\sum_S\lambda_S g_0(|S\cap W|)`$ where $`g_0(j)=1-j+\binom j2\ge0`$ on integer hits. This follows by applying (5) to the constant, singleton and pair terms in that order.
* At a true successful witness, fix a law on masks representing $w$. If every positive mask $A$ missing $U$ has $`|A\cap D|\le s`$, then $B(U,D)=1$. Use the scaled $w$ from section 1, and scale the probabilities of $`A\cap U=\varnothing,\ A\cap D=S`$ by the same factor for $`\lambda_S`$. The miss indicator is at most $`g_0(|A\cap U|)`$. The singleton demand is covered since $`1-|A\cap U|\le\mathbf1_{A\cap U=\varnothing}`$. The pair budget only decreases on restricting to misses.

The second implication is sufficient. A successful bit need not come from such a law.

## 3. Why the bit has a small polyhedral description at contact

The membership bits of $D$ will themselves come from other constraints. The following construction forces the **unique truth value** of $B$ when those bits and the prefix bits are binary, allowing multiple preimages on either side.

List variables for all $s$-or-smaller subsets of the full label set. Require zero on an ineligible subset using $`(1-D_l)\lambda_S=0`$ for every $`l\in S`$, where $`D_l`$ is its label's membership flag in $D$. Turn on the singleton inequality by multiplying its difference by $`D_l`$ and keep all pair inequalities, since $y$ is nonnegative. At fixed bits these and (4)–(5) are a linear system $`A z\le b`$, with free variables and signs encoded by inequalities. The entries of $A,b$ are affine in the bits, including the terms multiplying $`t_j`$ in (4). Split equations in two if necessary. There are $`k^{O(s)}`$ rows, columns and entries, counting all bits of this prefix.

For $`0\le p\le1`$ use separate witnesses $z,\mu$ with

```math
 A z\le p b,\qquad
 \mu\ge0,\qquad A^\top\mu=0,\qquad b^\top\mu\le -(1-p).             \qquad (6)
```

At fixed binary data, positive $p$ gives feasibility by division. Positive $1-p$ gives a contradiction to feasibility by pairing. By Farkas' lemma one of the two normalized witnesses always exists. At $p=1$ the dual variables can be zero, and at $p=0$ the primal variables can be zero. Thus (6) forces the bit exactly, including when (4) or (5) is tight.

For each possible binary input choose one finite witness for the applicable side. There are finitely many inputs. Bound all witness coordinates in a common box large enough for these choices. Every product in (6) is now a bit times a bounded variable, including products with $p$. For a bit $x$ and $`0\le z\le M`$, use $`0\le u\le z`$ and $`z-M(1-x)\le u\le Mx`$ for the product. Translate a signed interval first. This gives an ordinary real polyhedron of cost $`k^{O(s)}`$. The caps are on the witnesses **after** forming the alternative for the original system. No bound on coefficient precision is assumed. Fractional data may have other behavior. Only binary inputs will be used at live contacts and at the chosen exposures.

## 4. Nested word families

For this same prefix define bits $`B_j(U,D)`$ for nonnegative depths $j$. Put $`B_0=B`$. At a positive depth use $`D^0=D`$ and the following $k$ successive sets, all on this one prefix.

```math
 \begin{aligned}
 D^{a+1}&=\{l\in D^a:B_{j-1}(U\cup\{l\},D^a\setminus\{l\})=0\}
                      &&(0\le a\lt k),\\[0pt]
 B_j(U,D)&=B(U,D^k).
 \end{aligned}                                                     \qquad (7)
```

At each step the optional set decreases. Once unchanged it stays fixed, since all the indicated bits are forced. There are at most $k$ strict decreases, and after $k$ such decreases it is empty. Thus $`D^k`$ is stable.

**Soundness by depth.** When $`B_j(U,D)=1`$, every word in this family has some admissible array with its required sign. For a choice $`W\subseteq D`$ lying in $`D^k`$, this follows from (5). Otherwise take the first step at which a member $l$ of $W$ is removed. The entire set $W$ still lies in $`D^a`$. The child requiring $l$ has bit one, so its guarantee covers $`W\setminus\{l\}`$ together with the enlarged mandatory set. This proves the induction, including simultaneous removals.

**Completeness by the number of large intersections.** At a true strict exposure, use a law for $w$ on at most $d+1$ masks, by convex decomposition in pair space. This does not change the actual pair readings or any of the losses. Fix the same law throughout the argument. Put

```math
 N(U,D)=\#\{A\text{ in its support}: A\cap U=\varnothing,\ |A\cap D|\gt s\},
 \qquad \rho=1-(s+1)/k .
```

At every prefix of the successful copy we have

```math
                N(U,D)\rho^j\lt1\quad\Longrightarrow\quad
                       B_j(U,D)=1 .                                 \qquad (8)
```

At zero depth this is the sufficient case in section 2. Suppose the conclusion fails at positive depth, and write $`D'=D^k`$. Rejection of $B(U,D')$ implies $`N'=N(U,D')\gt0`$. Across these $N'$ masks there are at least $`(s+1)N'`$ incidences with $D'$. Some $`l\in D'`$ is therefore in at least $`(s+1)N'/k`$ of them. On making it mandatory no additional mask can enter the count, so

```math
              N(U\cup\{l\},D'\setminus\{l\})\le \rho N'
                                                    \le\rho N(U,D).
```

Induction implies that this child has bit one. Stability contradicts its presence in $D'$. This proves (8). The use of the **final** optional set in this count matters. The label need not have had a successful child at the first step.

At the depth $h$ in the claim, $`(d+1)\rho^h\le(d+1)/(d+2)\lt1`$. Thus the root $`B_h(\varnothing,[k])`$ is one for every chosen exposure, for every live prefix, without knowing the support masks in the lift.

## 5. One lift and all its costs

Impose $`B_h(\varnothing,[k])=1`$ at **every** declared prefix of each piece. These are separate systems sharing the comparison bits. For one occurrence of (7) fix the set $U$ by the labels on its path. The input $D$ has membership flags. In all $k$ rounds include each child for each label outside $U$, even if that label is currently absent. Ignore its output in that case. The next membership flag is the conjunction of the old one and the complement of the child bit, using the usual three linear bounds for a conjunction in the unit cube. Deleting one label from a child's input only sets that flag to zero. The previous level's polyhedra are included with their own witnesses. Only (4)–(5) at the end of a node require (6). There is **no dualization of the entire nested system**.

All these links are exact on a binary prefix, first by induction on depth and then over rounds within the level. The same inductions show that feasible witnesses exist for every binary prefix with its actual output bit, since every unused child has one of the two feasible sides too. This ensures compatibility across all occurrences. If $`T_j`$ bounds the cost of a node including all descendants, then

```math
       T_0\le k^{O(s)},\qquad T_j\le k^2 T_{j-1}+k^{O(s)} .
```

Thus the entire system costs $`k^{O(s+h)}`$ inequalities, including the polynomial prefix, copy, length and comparison factors.

Every open winner survives by (8) with a true witness. Conversely at any touching facet the live prefixes have forced bits, so section 4 supplies all mode $01$ signs by section 1. The root always includes the final feasible (5) with a nonnegative $y$ satisfying (4). This one array suffices for the other three modes at that prefix. An early termination only shortens the needed chain. Thus no marked facet touches a piece.

Take the convex hull of the images of the nonempty pieces with homogenized weights summing to one. Every projected image is in $H$ and a zero-weight piece contributes zero in projection even if its fibers are unbounded. This costs one extra inequality per piece. The hull still avoids every marked facet. On each such facet its minimum slack is strictly positive by compactness. Taking a single $`\gamma\ge1`$ above all outward word movements divided by those slacks gives (1) by [the facet test](gates.md). Unmarked facets allow all translations. This includes every extra point, with no choice of scale per word.

The open list gives equality of support on the whole simplex by closure. The [support identity](prefixes.md#what-the-lift-retains) now gives one nonnegative dictionary of width $`2g`$ from fixed outer preimages of all translated points at the vertices of $Q$. Its entries for the scaled negative body are exactly

```math
          w^\top a_x+\gamma(h_Q(w)-w^\top q)
```

at every actual mixture, including ties and losing vertices. This proves (2). The [one-way and fixed-order checks](menu.md#model-and-first-adverse-tests) are unchanged.

For fixed $s$ the proof also gives polynomial cost if the support of a representing law is covered by a fixed number $l$ of families, each containing its own common set with at most $s$ further labels per mask. Indeed take depth $l$. At a stable rejection some mask avoiding $U$ has more than $s$ optional hits. One of those hits is in the common set of its family. Making that label mandatory eliminates this entire family from the count. Induct on the number of families still having masks missing $U$. This includes the [moving-core example](hidden.md) for arbitrary weights. Different components may now each have many masks.

## 6. What has been checked

[Trace.lean](Trace.lean) checks exclusivity in (6) by weak duality, the word split at a removal, the incidence average, the inductive depth bound given the rejection implication, and stabilization after $k$ steps. Its five trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Cone.lean](Cone.lean) checks the sparse estimate and integer perturbation step. The existence side of Farkas' lemma, the realization by (6), the comparison premise, the combined induction, asymptotics and full lift geometry remain hand arguments.

[Exact controls](trace.py) use the sufficient mask condition alone as a stricter leaf test. They check the explicit witnesses, all represented words at accepting nodes and the count reduction on rejection. For $s=1$ and the optional set $`\{0,1,2,3\}`$, the masks $`\{0,1,2\},\{0,3,4\}`$ have weights proportional to $`10^{70},1`$. At depth one the stricter test removes $0$, then $1,2$, then $3$. Stopping after one removal round leaves an oversized intersection. For $s=2$ on the full 84-mask law at $r=3$ the stricter test rejects at depth three and accepts at depth fourteen from the support-size estimate. Two smaller support fixtures accept at both their respective charged depths and at depth three. Integer power comparisons check 1,022 choices of $r$. These are tests of implications on actual mask laws. They do not implement V4 or test infeasibility of (4)–(5) when the sufficient condition fails.

The key change from [the comparison obstruction](after.md) is the use of the entire prefix in (4) and **two polyhedral witnesses** in (6) to determine a varying optional set. There is no one common polyhedron for a fixed list of first-nonzero signs. [The earlier table payment](grid.md) and [the pooled width estimate](../om-kernel-radial/pools.md) at `c43927edd` still pay an exponential rate. [DUAL's conditional estimate](../om-dual-losers/conditional.md) at `f7042b78f` concerns the supplied body as the negative body. [KERNEL's layer argument](../om-kernel-radial/layers.md) at `633e803f7` uses the incidence of two optional labels to treat overlapping components with one exceptional label. In (8) the count is of distinct masks after convex decomposition, irrespective of their weights. The [independent review](../om-check-clearance/review.md) covered only [the initial full-list bound](all.md). The program and academic comparisons in [the earlier checks](checks.md#related-work) and further semantic checks on Farkas witnesses and binary data did not establish priority. This result has no independent verdict here.

The first remaining gap is the simultaneous cost of the full set of conditions in (7). A fixed depth and fixed trace length would be polynomial. The argument requires a growing budget in (8) and has no such general bound. It gives no obstruction to an entirely different intermediate lift.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/trace.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Trace.lean")
```
