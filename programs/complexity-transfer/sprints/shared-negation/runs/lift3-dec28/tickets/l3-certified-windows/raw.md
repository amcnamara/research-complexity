# A single order with a complete raw bypass

**Candidate · circuit.** This test deliberately changes the label, after the [unchanged-order result](bypass.md). Take the [same fixed host, promises, charge, three lower inputs and gates](plateaus.md#fixed-decision-and-quantifiers). There is one full $`O(P^7)`$ separator in which **turning on any one raw port anywhere strictly increases the actual NOT-input word**. A family of $O(P/w)$ cuts still hits every certified interval obtained solely from the covered positives against **all negatives**, and the same cuts work with the covered negatives against **all positives**. This includes the earlier short-union construction and the compensated grid together, at the same order, with a quantitative reduction for mixtures of covered and uncovered comparisons.

## The inputs to the construction

* Use the reviewed full decision with word $`p=\lfloor R/7\rfloor`$. The [single-bin computations](../l3-window/proof.md#price-including-selection) and positive rank thresholds cost $`O(P^7)`$ for all labels, buying a separate positive answer $`G_i`$ for each. At $p=i$ it decides both full closures. No condition on other answers is necessary.
* Take a positive threshold vector for any $`T\in[0,H+1]`$ with $H=O(P/w)$, and positive circuits $`B_i`$ for $`1\le i\le H`$ deciding both full sides at $T=i$. Neither extreme has to have an answer. Price the thresholds and **all** these circuits. Require joint cost $`O(P^7)`$. Use integer $`w\to\infty`$ no larger than the width in [the local price](cuts.md#clipping-local-affine-tests-with-varying-exterior-rank).
* Include $`|x|`$ from every raw port. Allow an additional arbitrary increasing integer $b(x)$ in $[0,O(P)]$, with positive cuts costing $`O(P^7)`$ jointly. This can even be the actual word of another signed circuit with $`O(P^6)`$ gates and $O(P)$ word capacity. For each constant threshold cut all its NOTs at the guessed digits, folding lexicographically from the last input starting at one for weak comparison. Each threshold costs $`O(P^6)`$, even with shared producers and unrelated intervening uses. This builds its comparisons with positive gates, with no free signed inputs.

The example of $T$ is the [minimum and maximum selector](../l3-packed-drops/synchronize.md#combining-local-decisions) at `50a42c4caf1485d356836a72687b89c0dc251c16` on the [moving groups](../l3-packed-drops/groups.md#size-with-one-actual-selector). Use $w$ of order $`\ell/G`$ with the same growth parameter, decreasing its constant as needed. The [old short-union circuit](../l3-packed-drops/synchronize.md#full-physical-circuit-and-label-set) used leading zeros, so all interior labels were in one interval of cardinality $H$. Here buy each $`B_i`$ by supplying constant rails of the proposed index $i-1$ to that positive computation. Even separate copies for $H$ guesses at $`O(P^{17/4})`$ per pair of support and mask fit $`O(P^7)`$ with up to $P$ such pairs. Cut tables, raw tests, guard lookup and every tied-child test are included. One pair already permits [exponentially many trial interiors](../l3-packed-drops/products.md#how-large-a-class-is-covered). The premise is about simultaneous correctness for all inputs with the interior value, as proved there. This avoids any claim that an unexamined mask combination is compatible.

## The actual label and price

Set

```math
          q(x)=p(x)+wT(x)+|x|+b(x),\qquad
          d=q-p,\qquad e=q-wT .
```

All three counts have positive thresholds. Use triangular counts on the raw ports, repeated wires for $wT$, and count the unary inputs of each sum by another triangular table. This costs $`O(P^2)`$ additional gates. All labels lie in $[0,M]$ with $M=O(P)$. Use the true binary index of $q$ as the actual NOT-input word by a padded binary tree of depth $`\lceil\log_2(M+1)\rceil`$. At each depth use the OR of the currently flagged threshold tests, negate it once and generate the two children of each flag with the two polarities. There is exactly one active leaf, including at the extrema. For candidate leaf $z$ use the positive answer

```math
         \bigvee_i\big([p\ge i]\land[d\ge z-i]\land G_i\big).      \qquad (10)
```

At $q=z$ only $i=p$ passes. AND with the leaf flag and OR over leaves. This is the full decision, with $`O(P^2)`$ additional gates including masks, tree and physical NOTs. The joint price is $`O(P^7)=o(P^8)`$ and the NOT count is $`\ell+O(1)`$. Every raw port can change $q$ even with all other ports fixed, since the direct weight adds one and no term can decrease. In fact for any port choose a coherent address assignment using it, then delete that port from the exact row. The result has an empty vertex and is negative by taking constant edge tables transporting the charge to that vertex. Thus the port can even change the required sign. The two statements are different. This is a test of an exposed measurement, without an optimality claim about retaining that measurement under redesign.

## Both tails for the same new word

First consider $`U_T=U\cap\{1\le T\le H\}`$ and $`V_T`$ similarly. On **every** bin $[l,h]$ with $`h-l+1\le w`$, use

```math
\begin{aligned}
  A_{l,h}&=\bigvee_{i=1}^H
              \big([T\ge i]\land[e\ge l-wi]\land B_i\big),\\[0pt]
  C_{l,h}&=\bigwedge_{i=1}^H
              \big([T\ge i+1]\lor[e\gt h-wi]\lor B_i\big).
\end{aligned}                                                     \qquad (11)
```

The first accepts $`U_T`$ at $`q\ge l`$ using $i=T$. On any negative at $`q\le h`$, a passing term would require $T=i$, since $`T\ge i+1`$ would imply $`q\ge l+w`$. This contradicts $`B_i`$. Dually the second rejects $`V_T`$ at $`q\le h`$. On any positive at $`q\ge l`$, a failed clause would require $T=i$ since $`T\le i-1`$ implies $`e\ge l-wi+w\gt h-wi`$. Again $`B_i`$ settles the tie. The same argument works when $T$ changes by a large amount for a single raw edit or under a switch of active projections. One need not identify a single source of the slack.

Now take [the two families](bypass.md) $`U_0,V_0`$. They have old $p$-bin tests against all $V,U$ respectively. Lift either kind of test to $q$ by

```math
        \bigvee_{j=0}^{h}
          \big([d\ge j]\land[p+j\ge l]\land B_{[l-j,h-j]}\big),   \qquad (12)
```

followed by OR with $`[q\gt h]`$. Here use the corresponding clipped test on the old bin intersected with the old label range. Take zero on empty intersections. At $`l\le q\le h`$ the correct index $j=d$ passes, and every passing pair of guards ensures $`l-j\le p\le h-j`$. Below $l$ all guards fail. The same reasoning lifts any paid old bins with two tail guarantees. This is why one may have variable slack from genuine changes to the projected data **and** arbitrary raw bypasses simultaneously.

OR the two positive-side tests and AND the two negative-side tests. This yields one test $A$ accepting $`U_c=U_T\cup U_0`$ on its upper tail and rejecting all $V$ on the lower tail, and one $C$ accepting all $U$ on its upper tail and rejecting $`V_c=V_T\cup V_0`$ on the lower tail. They can share all earlier signals. Building every short bin involves $O(Pw)$ combinations with $O(P)$ terms each and the stated joint libraries, still $`O(P^7)`$. All comparisons have been made on the same $q$, with no assumption about which products the analyst considers or how they are selected.

## Global implication for changing the tops

Set $`U'=U\setminus U_c`$, $`V'=V\setminus V_c`$. Let $D'$ denote the packing (1) on these sets with $q$ and price $`P^8-C_0P^7`$ for a sufficiently large fixed constant $`C_0`$. Then on **both full closures**

```math
                D_{\rm full}(q,P^8)
                \le \left\lfloor M/w\right\rfloor+D'.              \qquad (13)
```

Indeed if a short bin admits a positive test $B$ at that reduced price on the uncovered tails, $`A\lor(C\land B)`$ solves the full tails there. Every full hard short interval survives intact on the uncovered sets. The longer ones consume $w$ integers apiece and cross a multiple of $w$. A proof changing its labels would not justify this argument. Any proof realizing the same integer word on the promised sets gives exactly the same tail subproblems at the same comparison budget.

For tests **solely** on either covered family, the multiples of $w$ hit the entire collection even at any comparison threshold above the joint price. In fact any single comparison on arbitrary promised words with every positive covered or every negative covered has the same bound. A union of incomparable hard-task claims cannot evade the common hits. At bounded $J$ this rules out every growing factor over $`P/\ell`$ by that method. At $`G=o(\sqrt\ell)`$ it rules out the midpoint, at $`G=o(\ell)`$ linear growth, and in general a factor growing faster than $G$. This applies along every subsequence. It holds with no restriction on gate sharing inside the challenging tests.

To see both kinds of variation on an actual chain, take the compensated grid with a fixed side witness and arbitrary exterior switches. With the positive side fixed successful, vary the padding through a linearly long nested sequence. Even switches erased by a projection contribute at least their raw weight change to $q$. An increasing integer with $O(P)$ range on this chain can now attain $`\Theta(P)`$ different labels. In particular the **old** numerical union bound is unnecessary. The paid cuts still work.

If instead all remaining short bins at multiples of $w$ have positive tests on the uncovered tails of joint cost $`o(P^8)`$, the same combination followed by one binary selection of $`\lfloor q/w\rfloor`$ gives the full decision with $`\ell-\log_2 w+O(1)`$ NOTs at the literal cap. Individual costs $`o(P^7)`$ suffice. The statement includes all-order and subsequence versions at their actual prices. It is conditional. Equations (10)–(13) give no such tests on $U',V'$. The term $`|x|`$ itself prevents sublinear label capacity for the uncompressed decision (10).
