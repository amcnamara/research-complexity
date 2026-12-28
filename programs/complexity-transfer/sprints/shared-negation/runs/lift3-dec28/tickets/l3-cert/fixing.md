# Paying once for a whole prefix

CERT · circuit · candidate finite bound

Start with any one $M$-factor product on the [same experiment and cap](rank.md#which-products-and-which-circuit). Use any correct separator, any topological order of its $k$ NOT gates and $`0\le j\le k`$. Take $`Q=2^j`$. Fixing means setting whole factors to positive choices, leaving **every** choice available on every remaining factor. Write $`p(x)\in[0,Q-1]`$ for the integer of the first $j$ actual NOT **inputs** on the positive product. Increasing any coordinates to their all-ones choices can only increase $p$ weakly. At a first differing bit all earlier NOT outputs coincide, so only positive gates matter there. This works at arbitrary depth with bypass wires, repeated labels and arbitrary sharing.

**Guarantee.** One can force all $j$ inputs on positives while retaining at least $`\lfloor M/Q\rfloor`$ free factors. This is sharp for general adaptive producers. For the reviewed correct separator, even choosing a new product and doing arbitrary preliminary fixing gives at most $`O(P/(Q\log_2 P))`$ surviving hard factors with one common prefix, by [the rank obstruction](rank.md). Thus the order of the general guarantee cannot be improved on a starting product of order $`P/\log_2 P`$ by appealing solely to validity and the size cap. This last comparison is conditional on having that starting product.

## Exact cost of overlapping tests

There is a version for allowing any interval of up to $B$ consecutive prefix integers, where $`1\le B\le Q`$. Use $`B=1`$ for a single common prefix. For any positive word $x$ let $`S(x)`$ contain all factors where it differs from the all-ones choice. Require those factors to keep their values. On the remaining indices form the hypergraph

```math
 {\cal H}_B(x)=
 \left\{\{i:y_i\ne x_i\}: y\text{ positive},\space
 y|_{S(x)}=x|_{S(x)},\quad p(y)+B\le p(x)\right\}.
```

Let $`\tau`$ be the minimum number of indices meeting every edge, zero for an empty family. The minimum number of lost factors is **exactly**

```math
 L_B=\min_x \bigl(|S(x)|+\tau({\cal H}_B(x))\bigr).
 \qquad (5)
```

Indeed fix the non-top choices in $`S(x)`$ and fix a minimum transversal to top. No surviving prefix exceeds $`p(x)`$ or falls below $`p(x)-B+1`$. Conversely, given any successful restriction let $x$ be its completion by top on all free factors. Every non-top position belongs to the fixing. The other fixed positions must meet each edge since otherwise the corresponding completion survives. This proves equality even if there is no least positive in a factor.

For $`B=1`$ partition the edges by the first position of disagreement. For each edge at position $t$, the earlier values are the actual common prefix and the changed bit goes from one to zero. All the edges can therefore be tested with the **same** cut DAG, replacing every NOT output of the prefix by the guessed complement from $x$. Use the first differing producer and ignore all later readings. In particular the union of the edge families needs just **one** transversal. Equivalently choose a transversal of each family to minimize the cardinality of their union. When a factor hits changes in several queries it is paid for once. No bound on the computational work to find this certificate is assumed. Neither the cut DAG nor a traversal of its paths is installed in the original separator. The hitting-set interpretation of certificates is standard, for example [Lemma 2.1 here](https://arxiv.org/pdf/2610.17100v2#page=5). The use of a canonical completion and only decreases in (5) exploits the positive product.

## A worst case and a necessary condition for near equality

Define $`g(U)=\min_{S(x)\subseteq U}p(x)`$. It decreases weakly under inclusion. If $`U\subseteq V`$ and $`g(U)-g(V)\lt B`$, take an attaining assignment for $U$, fix $U$ to it and fix everything outside $V$ to top. All positive completions have prefix at most $`g(U)`$ by monotonicity and at least $`g(V)`$ by definition. Thus $`V\setminus U`$ is entirely free. This uses just one attaining assignment. Minimizers for different sets need not be compatible.

Group the $Q$ integers into $`q=\lceil Q/B\rceil`$ consecutive bins of at most $B$ integers. On a maximal chain of the $`M+1`$ nested subsets one bin holds a run of at least $`\lceil(M+1)/q\rceil`$ minima. Use its two endpoints. Writing $`m_B=M-L_B`$, we obtain

```math
 m_B\ge\lceil(M+1)/q\rceil-1=\lfloor M/q\rfloor .
 \qquad (6)
```

For one prefix let $`r=m_1+1`$. At most $r$ successive entries of a chain can have equal minima. On a chain through any specified $U$, counting required decreases on either side gives

```math
 \left\lfloor\frac{M-|U|}{r}\right\rfloor
 \le g(U)\le Q-1-\left\lfloor\frac{|U|}{r}\right\rfloor .
 \qquad (7)
```

In particular if $`M+1=Qr`$ every support minimum is determined by the size alone. This need not hold for all assignments attaining a given support. A violation of either side at a proposed $r$ certifies at least $r$ free factors. The minima in (7) reoptimize the past. They must not be substituted for the actual sequence in [the weighted test](../../../../CONTROL.md).

## Nested and shared producers

For sharpness use one exposed positive wire per factor that can attain both zero and one, independently across factors. This is available on a hard factor with all-ones top on a wire projection realizing both signs. If every exposed wire always took value one on its positives, the AND of the distinct exposed wires would accept them. Every negative must miss one or its image with the positive exterior would equal the positive top image. That AND costs at most $P$ gates.

Let $a$ be the number of ones on these $M$ wires. Fixing some wires high and some low leaves $m$ free factors exactly when it fixes $`M-m`$ of them. The possible counts span $`m+1`$ consecutive levels. Consider the following two prefix networks.

* Use $j$ nested thresholds of $a$ at nondecreasing levels. Each bin between thresholds, including tails, has a constant transcript. An interval of $n$ count levels permits $`n-1`$ free factors, by pinning enough highs for the lower endpoint and lows for the upper endpoint. This is exact for a full bin. The greatest such number is at least $`\lfloor M/(j+1)\rfloor`$ and repeated thresholds add no cost to the fixing.
* Use the $j$ bits of $`B\lfloor qa/(M+1)\rfloor`$ in decreasing significance. The largest value is below $Q$. Any interval of $B$ prefix integers contains at most one of these multiples of $B$. Its largest bin has exactly $`\lceil(M+1)/q\rceil`$ levels. This attains (6), also when some bins are empty. For $`B=1`$ the same network designed to any depth gives these balanced partitions at **every** earlier depth, by integer division by powers of two.

Compute all unary count thresholds once by a prefix table using $`O(M^2)`$ gates. At any binary decision node the right child corresponds to a threshold of the count, possibly constant. OR the conjunctions of current flags with the respective thresholds, negate this single aggregate once, then AND with the two signs to obtain child flags. One live parent gives the true decision. For the second network this costs $`O(Q)`$ additional binary gates and $j$ NOTs, even with all padding. Each early producer can see every piece. These examples price the prefix only. They do not supply a host continuation. [The affine example](rank.md) supplies one at the literal cap with a different count.

## Interface to PRODUCT and PREFIX

For any valid projection supplied by PRODUCT, apply (5) once to its actual induced positive function. Retain $`m_B`$ factors. Fixed factors are positive constants, so every promised completion on the remaining factors still has its required sign and the same hardness per factor. All on-product positives have prefixes in the chosen interval. Feed its indicators to PREFIX, enlarging to exactly $B$ valid prefix values if necessary. Then $`W=B/Q`$ and $`\alpha=1`$ for the minimizing sequence on **that restriction**. By [the guard proof](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md),

```math
 2^k\ \ge\ \frac{Q}{B}\left(1+M-\min_x (|S(x)|+\tau({\cal H}_B(x)))\right).
 \qquad (8)
```

At each attempted step all $k$ NOTs are cut globally. One binary guard per cut replaces them, passing a tie and deciding on the first discrepancy. With size $s$ the cost is at most $`(s-k)+k=s`$ for the one comparison that would separate a factor if a step failed. No agreement on negatives is needed. A bound only from (6) cancels the desired prefix gain up to rounding when $`Q\ll M`$. Improving the count by an unbounded factor requires more information than this worst case. For the rank separator the $B$ consecutive prefixes span at most $`B2^{k-j}`$ transcript integers, so by (1) actually $`m_B b\le B2^{k-j}-1`$. This remains true after all choices in (5).

## Verification

[Fixing.lean](Fixing.lean) proves the canonical transversal equivalence at $`B=1`$ for each prescribed set of pins and prefix value. It proves a single free product of any size $m$ with $`qm\le M`$ for any ordered coloring with $q$ values, applicable to the binned prefix. [Witness.lean](Witness.lean) checks (3) for an affine top given an additive map to the space of additional readings, by injection using one representative per reading. The identification of the local equations and the $`2^d`$ possible reading bound are by hand. Its greedy alternative to sampling takes $`2^h`$ choices to halve the unhit systems by double counting. Repeating for the bit length of their count gives (4) up to the constant. It also checks width-four rounding given a far positive and the spacing implication for the endpoints of a run. Circuit realization, arbitrary group wiring, asymptotics, (7) and the mean-score deduction are hand proofs.

Both files pass Lean 4.19.0 at trust zero with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The union of printed axioms is `propext`, `Classical.choice` and `Quot.sound`. [fixing.py](fixing.py) compares (5) to every face for every ordered coloring of two incomparable choices plus top in two factors with two to four colors, and three factors with two colors. All 22,106 tables passed (5)–(7), including 7,734 saturated instances of (7). It checks 14,904 spaced counters separately.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cert
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Witness.lean Fixing.lean
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f")
done
python3 -B "$d/affine.py"
python3 -B "$d/fixing.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
