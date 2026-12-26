# A menu on each labelled degree vector

**SYNTH · native HALF-CLIQUE · conditional.** Any **constant** menu size per profile suffices, even when the list has arbitrary polynomial length and a different member wins on each graph. For growing menus there is a more general sufficient test (2). The proof compares the laws of complete placements. The earlier [reverse count (22)](https://github.com/amcnamara/research-complexity/blob/f76c0d0ab83f014745e350892082602ff05c9e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/spread.md#counting-backwards-from-a-final-vector) compared only the laws of the final degree vector.

## Quantifiers and price

At every sufficiently large labelled order $V$ let $`N=\binom V2`$, $`K=\lceil V/2\rceil`$. The bit is existence of a $K$-clique. Retain the standing ordinary size hypothesis $`N^A`$. **Additionally** suppose there are $`1\le L\le N^D`$ signed answers, each of size at most $`s\le N^C`$. These are positive binary AND and OR DAGs on genuine edge and complement rails. Charge all gates including input NOTs. Fan-out, wiring and constants are free. Every entry rejects every false graph of weight $`w+g`$, where $`N/3\le w\le2N/3`$ is integral and $`g=\lceil\sqrt{\log_2 N}\rceil`$. Low means weight $w$.

Index $j$ names a matching $`E_j`$ with $`m_j\ge N^\beta`$ edges. It wins on $Y$ if it has an accepting proof there using at most $`t_j=\lfloor m_j N^{-\gamma}\rfloor`$ distinct negatives on that matching. A proof takes both children of AND and one of OR, with true leaves. All exponents are fixed, $`\beta,\gamma\gt0`$. In particular $`\beta\le1/2`$. The following hypothesis suffices, for any fixed positive integer $h$.

```math
\begin{aligned}
&\forall d\text{ a labelled degree vector of low true graphs},\space
 \exists A_d\subseteq[L],\quad |A_d|\le h,\\[0pt]
&\qquad\forall Y\text{ low true of degrees }d,\quad
 \exists j\in A_d\text{ winning on }Y .
\end{aligned}
\qquad (1)
```

Thus the cost test can vary even between two graphs with identical degrees. Neither the map to menus nor the winning proofs have to be computable. The conclusion is one polynomial size bound for **positive** circuits on all intervals of $`d_r=1+\lceil\sqrt{\log_2 r}\rceil`$ consecutive weights of every sufficiently large old native length $`r=\binom v2`$. The exact NOT count and charges are in (8).

## Growing menus and sampling

Fix $`0\lt\delta\lt\min(\beta,\gamma)`$. We allow any law on nonempty subsets $B$ of the list of size at most $`k\le\min(L,N^{\min(\beta,\gamma)-\delta})`$. Use one law per old weight $a$, fixed before the input. Only its support and the probability below matter. Choose $`0\lt\epsilon\le\delta/4`$ and $`V=\lceil r^{8/\epsilon}\rceil`$. Let $`\mu_a`$ be uniform on the labellings of the common low degree histogram constructed below. It is enough, for every old positive weight containing true words, that for some fixed $`F\ge0`$,

```math
\Pr_{B,\ d\sim\mu_a}
 \big[\text{every low true }Y\text{ of degrees }d
       \text{ has a winner in }B\big]\ge N^{-F},
\qquad B\text{ independent of }d .
\qquad (2)
```

In fact the same probability lower bound on **having a winner in the reference draw** below, separately for each old true word, suffices. It can include the abort mass as failure. This distinction matters for average error.

* Under (1) use a uniform $k$-subset with $`h\le k\le L`$, replacing $h$ by $`\min(h,L)`$ as needed. It contains a specified menu of size at most $h$ with probability at least
```math
\frac{\binom{k}{h}}{\binom{L}{h}}
 = \prod_{i=0}^{h-1}\frac{k-i}{L-i}.
\qquad (3)
```
For fixed $h$ take $`k=\min(h,L)`$ and $`F=Dh`$ with the original $h$. For growing $h$ the exact test for this bound to be inverse polynomial is $`\sum_{i=0}^{h-1}\log((L-i)/(k-i))=O(\log N)`$.
* Alternatively the menus may lie within a polynomial list of larger feasible sets $B$, or be contained in just one such set on inverse-polynomial profile mass. A uniform guess over the list in the first case, or a fixed choice in the second, pays only a polynomial. This allows **polynomially growing** menus even for a much longer list.
* Formula (3) is minimax sharp for blind **containment**. Against a uniform $h$-subset any draw of size at most $k$ attains at most (3), by counting subsets. Thus there is some requested subset at or below this probability for each law. A graph might have other winners, and a different construction might identify a menu. This observation supplies no lower bound on those possibilities.

## One common histogram

Write $`u_j=1+t_j`$, $`P=\max_B\sum_{j\in B}u_j`$ over the support of the law. Choose

```math
 b_j=2\lceil N^\epsilon u_j\rceil,\quad
 b=2\lceil N^\epsilon P\rceil+2k,\quad
 H=(r+1)b .
\qquad (4)
```

We can use $k$ equal to the maximum size actually used, hence $`k\le P`$. We have $`r=O(N^{\epsilon/16})`$, $`P=O(N^{1/2-\delta})`$, $`H\log V=o(V)`$. Each $B$ fits in $b$ slots per group.

Use $r$ data groups and one reserve group. At each data group the bit tested is at least $`b/2+1`$ high slots. The reserve is ignored. Use the [record verifier](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) as in the [threshold layout](https://github.com/amcnamara/research-complexity/blob/f76c0d0ab83f014745e350892082602ff05c9e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/degrees.md#data-roles-and-spare-vertices), with a **distinct** singleton anchor for each slot. Explicitly, count each group, guess $`\lceil v/2\rceil`$ vertices by membership bits with a count check, and require every pair of chosen vertices to have a true data bit. This needs $`O(H\log V)`$ binary gates. Include a separate input part per slot and parts for guesses and consistent gate records, enforcing a true output. Records in different parts are joined exactly when assignments agree on their common wires. Each slot's value-one input record has its edge to its anchor high exactly when the slot is high. Include both values in reserve parts. Pad with fully joined singleton parts to $K$. A transversal realizes a verified subword of the high slots. Increasingness makes the answer exactly HC on the data bits.

Write $`p=K+O(H\log V)`$ for core order and $`z=V-p`$ for the number of spare vertices. Make spares independent, all missing two fixed padding singletons. No clique meeting a spare can reach $K$. Final data fills have $`b/2+x_i`$ ones in group $i$, reserve zero. At old weight $a$ the core count $J$ is fixed. The only degree changes from varying the fill are at the two ends of each slot edge.

For a first choice of padding, use [the central allocation (19)](https://github.com/amcnamara/research-complexity/blob/f76c0d0ab83f014745e350892082602ff05c9e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/spread.md#one-layout-with-variable-attachments). Put $`X=w-J`$, $`q=\lfloor X/(p-2)\rfloor`$ and $`D_0=p-1+q`$, $`D_1=D_0+1`$. The ratio $`X/(pz)=2w/N-1/2+o(1)`$ stays bounded away from zero and one. Give each slot endpoint $q$ cross links plus the number of missing core links when low. Thus its total degree is $`D_s`$ at value $s$. Give two disjoint linear-sized groups of padding rows $q$ and $`q+1`$ links respectively. Give other exceptional rows $q$. Balance the total to $X$ evenly over the remaining linear number of ordinary rows, with deviations $`o(V)`$ by the sublinear exceptional count. Allocate to spare columns cyclically, continuing at the next column after each row. Row sums are fixed independently of the fills. Column degrees are fixed by the total.

Only the following properties will be used. The role graph apart from the slot bits can be sampled independently of the fill with fixed degrees when all slots are low. Endpoints have initial degree $`D_0`$ when low and $`D_1`$ when high. Final counts $`n_s`$ at $`D_s`$ satisfy $`p_s=n_s/V=\Omega(1)`$ for $`s=0,1`$. The histogram depends on $a$ and the fixed sizes, never on $B$, the winning entry or the particular word. Every labelling occurs on a low true graph when the old layer has a true word, by filling and arbitrarily permuting the roles.

## Two ways to generate a placement

Given $B$, reserve vertex-disjoint submatchings inside its matchings. In order of increasing $`m_j`$ retain $`\lfloor m_j/(4k)\rfloor`$ edges per entry. Each earlier edge destroys at most two options in a later matching, so at least half are still available. Partition each retained set evenly into $`r+1`$ pools, one per group, with sizes $`c_{ij}\ge m_j/(8k(r+1))`$ eventually. In each group give entry $j$ a disjoint block of $`b_j`$ designated slot roles. Indeed

```math
 \frac{b_j}{c_{ij}}=O\left((r+1)N^{\epsilon-\delta}\right)=o(1),
 \qquad b_j\ge2N^\epsilon .
\qquad (5)
```

Fix an orientation of every pool edge. In both experiments draw a labelled degree vector and fills as specified next. Given them, map the designated high slots in each block by a uniform injection into its pool edges with **both** endpoint degrees $`D_1`$. Map the designated low slots likewise using $`D_0`$. Map a slot's anchor to the first endpoint. On insufficiency abort to constant zero. Assign the remaining roles by a uniform bijection within each remaining degree. All choices use only the indicated restrictions. Both experiments have all reserve slots low.

* **Reference at a fixed true $x$ of weight $a$.** Draw $`d\sim\mu_a`$. Independently in each data group choose a uniform fill of $`b/2+x_i`$ high positions. Complete the placement as above. There is no distinguished winning index in this law.
* **Actual wiring.** Choose $j$ uniformly in $B$. Draw a uniform vector from the histogram with $`n_1-2a`$ ones of degree $`D_1`$ and $`n_0+2a`$ of degree $`D_0`$, leaving the other counts unchanged. Independently fill each data group with a uniform $`b/2`$ high positions. After placement choose one uniform low position from the block of $j$ in each data group, aborting if unavailable. Wire its positive rail to the corresponding old bit and its negative to zero. Independently suppress the negative rails on a uniform $`a+g`$ positions in the reserve block of $j$. Use genuine constant pairs everywhere else. Buy just the circuit of $j$.

An old false word of weight $`a'\le a+g`$ is rejected by **every** draw. Its filled graph has weight $`w-a+a'`$. Turn on $`a+g-a'`$ of the suppressed reserve positions. This changes no verifier bit. The genuine rails of the resulting upper false graph dominate the wired rails, proving rejection by positivity. This is why the selector never has to know the old weight at runtime.

## Reverse a specified placement

Fix $B$, and write $`e=1/(32r)`$. With probability $`1-o(N^{-D'})`$ for every fixed $`D'`$ under the reference law, simultaneously in every pool and both classes, the number of available edges is within relative error $e$ of $`c_{ij}p_s^2`$. For one class start with independent vertex indicators of mean $`p_s`$. In the matching pool the pair indicators are independent. Condition on the correct vertex count at a binomial mode, losing at most a factor $`V+1`$. The binomial tail is $`2\exp(-\Omega(c_{ij}/r^2))`$ before conditioning. Likewise in each data block the number of high slots is within relative error $e$ of $`b_j/2`$. Start with independent fair bits and condition on a mode or one above it, at cost at most $`2(b+1)`$. The tail before conditioning is $`2\exp(-\Omega(b_j/r^2))`$. Apply (5) and a polynomial union bound within this $B$. The bounds are uniform, so averaging over $B$ needs no union over its support. These good draws do not abort.

Fix one such **fully specified** final vector, fill, ordered assignment of all roles and padding draw. For a chosen index $j$ and a group $i$ with $`x_i=1`$, let $`C_{i1},C_{i0}`$ count the two available pool edge types on the final vector. Let $`h_i,l_i`$ count the high and low designated slots for $j$ there. Any one of those $`h_i`$ high positions could have been live. Reverse it by lowering both degrees and changing its fill to zero. This removes one available high pair and adds one low pair, with no change in any other pool. The number and degrees of all unplaced roles, and the labels remaining to receive them, are unchanged. Each reversal is possible. Distinct choices specify disjoint histories.

With $`(c)_b`$ denoting the falling factorial, the ordered injection probability on the block changes in the ratio

```math
 \frac{(C_{i1})_{h_i}(C_{i0})_{l_i}}
      {(C_{i1}-1)_{h_i-1}(C_{i0}+1)_{l_i+1}}
 =\frac{C_{i1}}{C_{i0}+1}.
\qquad (6)
```

Each individual fill probability changes by $`\binom b{b/2+1}/\binom b{b/2}`$. The live choice has probability $`1/(l_i+1)`$. Sum over reversals and integrate out live choices in zero groups and reserve masks. Conditional on buying this $j$ in $B$, the ratio of actual to reference mass at the specified outcome, before testing acceptance, is therefore

```math
 \frac{(n_0+2a)!\,(n_1-2a)!}{n_0!\,n_1!}
 \prod_{i:x_i=1}
 \frac{b}{b+2}\frac{C_{i1}}{C_{i0}+1}\frac{h_i}{l_i+1}
 \ \ge\ (1-6e)^a\ge 1/2 .
\qquad (7)
```

Indeed the first ratio counts labellings in the opposite order and is at least $`(p_0/p_1)^{2a}`$. Distribute this among the $a$ factors. Normalize the two pool counts by $`c_{ij}p_s^2`$ and both slot counts by $`b_j/2`$. For the pool quotient the numerator is at least $`1-e`$ and the denominator at most $`1+2e`$. For the slot quotient, absorb $`b/(b+2)`$ into the **denominator**. It is still at most $`1+2e`$ since $`1/b_j=o(e)`$. Each quotient is at least $`1-3e`$. Multiplying gives the stated estimate.

## Paying the circuit

If the reference graph has any winner in $B$, fix one and its winning proof before seeing hidden live positions. For every inverse history for this winner, each zero group has a uniform low live choice among at least $`b_j/3`$ positions. The reserve mask is still uniform. A lost negative request must be on one of these choices. As the blocks are disjoint, the total probability of a conflict is at most $`(3+a+g)t_j/b_j=o(1)`$. Positive leaves at true input positions are preserved.

By (2) at least $`N^{-F}/2`$ of the reference mass has a winner and is good, for each true old word of weight $a$. The same holds under the weaker reference success test. Equation (7), proof survival at least half, and a uniform guess within $B$ give success probability at least $`N^{-F}/(8k)`$ per paid draw. Use $`R=\lceil8k(r+1)N^F\rceil`$ independent draws. The chance of missing any of the at most $`2^r`$ true old words on that layer is at most $`2^r\exp(-(r+1))\lt1`$. Fix successful wires and take the OR. Empty true layers use zero.

Take the OR over the weights of any one band. A false word below a tested weight is already rejected by the same reserve argument, and the band span is at most $g$. This costs at most $`d_rR(s+1)`$ positive gates. For the exact function let $`M=\lceil r/d_r\rceil`$ and $`u=\lceil\log_2 M\rceil`$. The [selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) charged as in [the prior (9)](https://github.com/amcnamara/research-complexity/blob/f76c0d0ab83f014745e350892082602ff05c9e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/stars.md#pay-the-positive-conversion) gives at most $u$ NOTs and size at most

```math
 r(R(s+1)+1)+2r^2+4(2^u-1)+u+2M+1 .
\qquad (8)
```

This is one polynomial because $`N=\Theta(r^{16/\epsilon})`$. Zero weight is false for sufficiently large orders, nontriangular lengths use zero and finitely many small orders can be hardwired separately. An exponent depending on $A$ alone would require bounds on the extra parameters in terms of $A$. The implication uses only the additional witness. A positive band covering the two required endpoints would already supply a zero-price entry. No ordinary-only improvement follows here.

## Verification

[menu.py](menu.py) compared 3,960 exact probabilities of specified labelled placements, including 1,908 outcomes with both candidate reversals, 19,008 low-group masks and 5,065 containment counts. [Menu.lean](Menu.lean) verifies cancellation after expanding the two falling factorials in (6), the normalized one-step estimate and product lower bound in (7). Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound`. The assignments, probability model, tail estimates, graph construction and circuit conclusions are hand proofs. From this directory with the sibling Mathlib checkout, run

```sh
python3 -B menu.py
sourceFile="$PWD/Menu.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
