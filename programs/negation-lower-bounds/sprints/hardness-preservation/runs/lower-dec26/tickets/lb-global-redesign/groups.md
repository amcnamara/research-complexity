# Where a general separation would have to occur

Use the [finite model](lift.md#finite-statement-for-any-action) and [directed distances](games.md#comparing-both-games). We can dispense with a representative map if we have ordinary circuits for certain invariant decisions on a **single weight layer**. The decisions can be chosen separately, with no common rule for ties. This gives a necessary obstruction to a counterexample even for arbitrary permutation groups.

## The local question

Fix a positive test $G$, a weight $w$, a level $`\tau`$ and a tolerance $`\eta\gt0`$. Set $`p(x)=\Pr_{\pi\in\Gamma}[G(\pi x)=1]`$. On the weight-$w$ layer ask for an ordinary Boolean circuit $A$ satisfying

```math
p(x)\ge\tau+\eta\Longrightarrow A(x)=1,\qquad
p(x)\le\tau-\eta\Longrightarrow A(x)=0.
\qquad (9)
```

Require its answer to be constant on **every** orbit in the layer, including those between the two promises. Impose no conditions on other layers. Call this an invariant completion. Polynomial samples fixed by the union bound decide the two promises at inverse polynomial tolerance for a polynomial-size test, but may disagree within an intermediate orbit. A cheap representative map suffices by thresholding a sample accurate to $`\eta/2`$ on the representative. One only needs a bit here.

## From separate bits to one invariant rank

Suppose we have a rank of capacity $K$ with joint cut price $B$. Put $t=2K-1$ as before. Include $`C_0=1`$ and $`C_{t+1}=0`$. For their orbit means $`p_i`$, take

```math
\eta=\frac1{16(n+t+1)},\qquad
\tau_{i,w}=\frac34-4\eta(i+w),\qquad
0\le i\le t+1,\quad 0\le w\le n .
\qquad (10)
```

Assume (9) for these tests and levels with ordinary price at most $a$ each. Use constants for the two exterior addresses since the levels lie in $[1/2,3/4]$ and $`\eta\le1/32`$. There is an invariant rank of capacity $K$ with all cuts together of positive price at most

```math
2(n+1)n^2+mB+2tm^2+(n+1)t(2a+3)+t,\qquad
m=\left\lceil 2(n+\lceil\log_2(t+1)\rceil+2)/\eta^2\right\rceil .
\qquad (11)
```

Indeed, fix one sample of $m$ permutations giving frequencies $`u_i`$ within $`\eta`$ of $`p_i`$ everywhere, by the [same union bound](lift.md#taking-one-sample-for-every-graph-and-every-cut). Comparisons of $`u_i`$ to fixed constants use positive counters. Simulate each ordinary completion positively on its intended layer by the [two input rails](lift.md#positive-implementation-of-the-invariant-cuts), with resulting bit $`Q_{i,w}`$. Take

```math
T_i(x)=\bigvee_{w=0}^n
\left([|x|\ge w]\land [u_i(x)\ge\tau_{i,w}-2\eta]
\land Q_{i,w}(x)\right).
\qquad (12)
```

At weight $k$ this equals the chosen completion for $k$. Acceptance there implies $`p_i\gt\tau_{i,k}-\eta`$, so the raw guard passes. Any accepting branch at a lower $w$ forces

```math
p_i\ge u_i-\eta\ge\tau_{i,w}-3\eta\ge\tau_{i,k}+\eta ,
```

hence also acceptance on layer $k$. Higher branches are disabled. This proves exact invariance of every $`T_i`$. Take $`T_0=1`$ and $`T_{t+1}=0`$.

Now fix $x$ and $`i\bmod 2\ne F(x)`$. On every relabelling the two adjacent source cuts agree, so $`p_i(x)=p_{i+1}(x)`$. If $`T_i=1`$ then

```math
p_{i+1}(x)\gt\tau_{i,k}-\eta
                 =\tau_{i+1,k}+3\eta ,
```

forcing $`T_{i+1}=1`$. Therefore the address before the **first** failure has parity $F(x)$ and belongs to $[0,t]$. Its prefix tests $`\bigwedge_{j=1}^i T_j`$ are exactly the new score cuts. This uses no nesting of the separate completions. The tables for the weight and omitted inputs, one raw sample with counters, the simulated decisions with their three combining gates per branch and the final prefixes cost (11).

The shift with address has a purpose even at fixed weight. Let $F=z$, $R=x$ on three bits with the group swapping $x,y$. On the orbit of $(1,0,1)$ the second and third source cuts both have mean $1/2$. Independent completions at that same level can answer one and zero respectively. With the first cut accepted this gives score two and the wrong parity. All the answers can be made invariant by making the choices orbit by orbit. The spacing in (10) rules this out.

## A characterization by pairs of laws

Fix a sequence of coordinate permutation groups. The following three **uniform bounds** are equivalent. The prices are nonuniform in the circuits but have one polynomial bound over all indicated instances for each fixed source polynomial and inverse polynomial tolerance.

1. For every polynomial test price $s$ and every inverse polynomial $`\eta`$, all instances of (9) with $`\tau\in[0,1]`$ have polynomial ordinary price.
2. For every polynomial $s$ and inverse polynomial $`\epsilon`$ there is a polynomial $S$ with $`d_s(P,Q)\le d^{\rm inv}_S(P,Q)+\epsilon`$ for **all** invariant laws.
3. The same comparison holds when both laws are supported in a common weight layer.

For 1 to 2, fix a test $G$. Take $`0\lt\epsilon\le1`$, $`J=\lceil 8/\epsilon\rceil`$, $`\eta=\epsilon/(32(n+1))`$. Simulate the $J$ tests at levels $`\tau_{j,w}=j/J-4\eta w`$ by (12), with the same raw frequency accurate to $`\eta`$ everywhere. For negative levels take the constant true decision. These tests are globally invariant and positive by the layer proof. At weight $k$ every $j$ with $`j/J\le p(x)+4\eta k-\eta`$ passes and every $j$ with $`j/J\ge p(x)+4\eta k+\eta`$ fails. Thus their mean differs from $p(x)$ by at most

```math
(4n+1)\eta+1/J\le\epsilon/4 .
```

This holds also at the clipped endpoints of $[0,1]$. Applying the mean to $P,Q$ proves 2 as in [the directed comparison](games.md#comparing-both-games). Clearly 2 implies 3.

For 3 to 1 choose the two promise sets in (9) on the specified layer. If either is empty use a constant. Otherwise every pair of invariant laws supported respectively on them satisfies $`d_s\ge2\eta`$ by the test $G$ and invariance of the laws. Take $`\epsilon=\eta`$. The invariant advantage is at least $`\eta`$ at price $S$ for all such pairs. This remains true for arbitrary laws on the sets by averaging them before applying 3. By finite minimax there is a mixture of invariant positive tests giving expected drop at least $`\eta`$ across **every** ordered pair from the two sets. Sampling $`L=\lceil8(2n+1)/\eta^2\rceil`$ tests gives strict total drop for all pairs simultaneously, since $`2^{2n}\exp(-L\eta^2/2)\lt1`$. Threshold the count just above its maximum on the low set. This gives a globally invariant positive completion of price $`LS+2L^2`$, stronger than required. This is the [two-law criterion](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md) applied to a gap around one orbit mean.

In particular, suppose **some** polynomial-capacity rank family of polynomial price has no invariant family at that capacity and polynomial price. Fix **any** such cheap source family. At each length take a hardest instance in (10) for that family. By (11) the ordinary minima for these instances have no eventual polynomial bound. This is a necessary consequence of separation, independent of a malicious choice of rank.

More precisely choose increasing lengths where the selected minima exceed $`n^j`$ for increasing $j$. On those lengths there must be invariant laws in a common weight layer with $`d_B\ge2\eta`$ but $`d^{\rm inv}_{n^c}\lt n^{-c}`$ for every fixed positive integer $c$ eventually along the sequence. Otherwise for some such price and margin the preceding sampling argument would produce a polynomial completion on infinitely many selected lengths. To see the simultaneous choice, for each $j$ use the largest $`c\le j`$ with $`Ln^c+2L^2\le n^j`$ for $`L=8(2n+1)n^{2c}`$, omitting finitely many small $j$. This $c$ tends to infinity. Take a violating pair for that price and margin. The converse characterization concerns uniform directed comparisons. A bad pair alone need not exclude a rank for a specified output.

## A complexity consequence for arbitrary groups

There is a separate general implication even if the sequence of groups has no uniform description. For **any** sequence $`\Gamma_n\le S_n`$, if $`\mathrm{NP}\subseteq\mathrm{P/poly}`$ then there are polynomial-size ordinary representative maps. Here is a direct advice argument.

Let $`H_i`$ fix the first $i$ coordinates pointwise inside $`\Gamma_n`$. For every image $j$ of $i$ attained under $`H_{i-1}`$, choose one $`\sigma_{ij}\in H_{i-1}`$ sending $i$ to $j$. Write products as composition, rightmost acting first. Every element of the group is the product of one choice per row in order $1,\ldots,n$. Indeed, for a residual element $`g\in H_{i-1}`$, the next residual $`\sigma_{i,g(i)}^{-1}g`$ belongs to $`H_i`$. At the end only the identity remains. Conversely all products belong to the group. The table contains at most $`n^2`$ permutations and takes $`O(n^3\log(n+1))`$ bits.

Use one fixed language on a table, a string and a proposed output prefix. A witness chooses one listed permutation in each row so that the product sends the string to a string with that prefix. This language is in NP on arbitrary syntactically valid tables, with malformed encodings rejected. It requires no assertion about generating a group. Use fixed-length padded fields. Under the stated inclusion, the decision on these polynomial lengths has polynomial ordinary circuits. Hardwire the table and wire $n$ copies for successive prefix bits, trying zero as in [the HC construction](lift.md#why-native-half-clique-supplies-its-own-representative-map). This gives the lexicographically least orbit member.

It follows by (1) that even an arbitrary invariant monotone control separating the two polynomial rank regimes at a polynomial capacity would imply $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$ and hence $`\mathrm P\ne\mathrm{NP}`$. No explicitness of the control or uniform computation of its action is needed. The same consequence follows for a failure of the uniform comparisons above, by (7). These are consequences of a hypothetical separation. **No separation is obtained here.**

There is also a general bound using [Babai, STOC 2019, Theorem 2.2 and the definition immediately above it](https://par.nsf.gov/servlets/purl/10179675#page=2), [published version](https://doi.org/10.1145/3313276.3316356). That preliminary report states quasipolynomial-time string canonization and sketches its proof. It supplies an orbit member, with the group given by generators. The table above supplies generators. Applying the stated theorem to binary strings and unrolling the deterministic computation with polynomial overhead in its running time gives **quasipolynomial** $A$. Equation (1) preserves polynomial capacity exactly at quasipolynomial price when the source is polynomial. This use of the external theorem is separate from the polynomial family proofs.

For a simple fallback at polynomial price for every group, take rank $`|x|`$ of capacity $n+1$ when this enlargement is allowed. The source supplies an ordinary circuit for $F$ from its cuts. Even cuts are weight tests. At address $2w+1$ use the OR of $`[|x|\ge w+1]`$ with $`[|x|\ge w]`$ AND the positive simulation of $F$ at weight $w$. This has polynomial joint price regardless of the group. It gives no preservation at a narrower requested capacity.

## Fixed K3 and all negation inputs

The prefix decision above is also available from ordinary polynomial HC circuits on all large orders. To avoid any dependence on the uniformity of the parameters, take a polynomial-size verifier with the row choices as witness and use the following direct size estimate.

For a fixed input length, write the verifier as $r$ local constraints on Boolean wires. Use one constraint for each fan-in two or unary gate relation, fix the answer to one, and impose equality of each external input wire with its supplied bit by a unary constraint. Constants are pinned too. Witness bits remain free. Every constraint has at most four satisfying local assignments. Make a graph with four slots per constraint, pad unused slots by isolates, and ignore incompatible assignments at the input pins by isolating their slots. Edges join assignments of different constraints exactly when both are valid and agree on shared wires. For $`r\ge2`$, an $r$-clique is exactly a consistent satisfying choice. Join $2r$ universal vertices to get order $6r$ with threshold $3r$. Thus ordinary HC there tests the prefix. The graph bits are constants or fixed comparisons and conjunctions of pin values, with $`O(r^2)`$ gates in total. Pad by redundant constraints so that $r$ grows with the length. One can take $r$ polynomial by the polynomial-size table, row selections, permutation composition and prefix comparisons. The construction uses only a polynomial number of copies, including the prefix calls.

For the [fixed K3 with its full graph ballot](https://github.com/amcnamara/research-complexity/blob/4cc1215976375bb39b1e872816bf5e0d83751d69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-contribution-of-the-root), suppose there is a polynomial-price rank family at any polynomial capacity schedule on **all sufficiently large lengths**. Reading the odd cuts against the following even cuts gives ordinary K3 circuits of polynomial size. At length $`8w^2`$ fix the two recursive branches to the all-one and all-zero inputs respectively. This exposes exactly HC on $w$ vertices, with polynomial size in its edge count. In particular $w=6r$ supplies the verifier reduction just given. There is no need for the new circuits to retain those fixed branches. Hence every sequence of input permutation groups preserving K3, even its full automorphism groups, admits the same-capacity implication (1) and the game equivalence. The argument also covers **any** preserving action on native HC. For its usual vertex action [the smaller order](lift.md#why-native-half-clique-supplies-its-own-representative-map) suffices. No analogous HC restriction is assumed for the constant-root controls.

For either target and any $`q=O(\log n)`$, set $`K=2^q`$. A family with at most $q$ NOTs and polynomial total size gives polynomial cut price by the [single comparison circuit](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md#a-comparison-with-no-address-promise). Apply (1) and decode the rank as [described after (4)](lift.md#positive-implementation-of-the-invariant-cuts). This gives a polynomial-size family with **every actual NOT input invariant** and at most the same $q$. The internal binary gates need no symmetry. Conversely, such a family is allowed in the unrestricted model. Thus a superpolynomial obstruction to this invariant form at a given budget is enough to exclude every polynomial family at that budget. Neither a canonical ordering of NOTs across circuits nor a lower bound at a new budget follows.

## Formal and finite checks

Run the [Lean command](lift.md#verification) replacing `Lift.lean` with `Slice.lean`. [Four lemmas](Slice.lean) check the layer guard under (9), implication to the next address for a common mean, endpoint inequalities and parity of the first failure with its full array of prefix cuts. The inequalities use integers after clearing denominators. The choice of a sample, circuits and resource counts, group argument, minimax and complexity implications are hand proofs. The table decomposition was exhaustively tested for subgroups on four bits in [the game checks](games.md#checks).
