# Repeated tests on physical terminal blocks

Use the [fixed K3 setting and prices](merge.md#counting-after-the-two-numerical-tests). A positive row has a true terminal of weight $l$, a negative a false one of weight $`l+g`$. Only the terminal $V$ is used as data here. The [earlier numerical test](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#a-geometric-consequence-on-actual-rows) can be repeated after deleting rows for which one of the tests sufficed. There are two issues.

* An ordinary test for the existence of $`K+1`$ separated words, written with that many words, starts with length polynomial in $n$. We give an approximate test using only polynomially many **seed** bits. This allows a growing number of stages when eligibility of terminals has small ordinary descriptions.
* The high and low rows pass different tests. A positive circuit must exploit losses on either side without consulting either membership bit on the data. We give two such circuits with **no loss in directed advantage** from the number of stages or bags.

## Detecting large packing by volume

Write $`P_e(X)`$ for the maximum size of a subset of $`X\subseteq\{0,1\}^m`$ with distances strictly above $e$. Here $`e=\lfloor DL\rfloor`$, $`K=\lceil n^{J_0}\rceil`$. Put

```math
 R=\lfloor m/256\rfloor,\quad v_j=\sum_{i=0}^j\binom mi,\quad\space
 K'=16(m+1)K512^e,\qquad e'=\lceil\log_2(8K')\rceil .
 \qquad (1)
```

For sufficiently large lengths define a Boolean test $`\Phi(X)`$ with these two implications.

```math
 \Phi(X)=1\ \Longrightarrow\ P_e(X)\gt K,\qquad\space
 \Phi(X)=0\ \Longrightarrow\ P_{e'}(X)\le K'.
 \qquad (2)
```

It is increasing under inclusion of sets. It uses three blocks of quantifiers over polynomially many bits in $m$, with a matrix of size polynomial in $m$ plus the cost of one ordinary membership test. Both $`K'=n^{O(1)}`$ and $`e'=O(L)`$. The overlap of the two conclusions is intentional.

Let $W$ be the size of the union of balls of radius $R$ around $X$. If $`P_e(X)\le K`$, take a maximal packing. Its balls of radius $e$ cover $X$, so $`W\le K v_{R+e}\le K512^e v_R`$. Indeed $`v_{i+1}/v_i\le1+m/(i+1)`$ and $`R+1\gt m/256`$.

For centres at positive distance $`\Delta`$ the intersection of their two balls of radius $R$ has size at most $`2^{1-\Delta}v_R`$. It is empty if $`\Delta\gt2R`$. Sample uniformly from the first ball and write $h$ for the number of flipped bits. The probability that $`h\le R-\lceil\Delta/4\rceil`$ is at most $`255^{-\lceil\Delta/4\rceil}`$, since $`v_{i-1}/v_i\le i/(m-i+1)\le 1/255`$ for $`1\le i\le R`$, by termwise comparison. Otherwise $`h\gt R-\Delta/4`$. If $j$ of the flips are among the differing bits, membership in the other ball implies $`h+\Delta-2j\le R`$, hence at least $`\lceil\Delta/4\rceil`$ such flips. Conditional on $h$ the flipped subset is uniform. A union bound over subsets of differing bits gives probability at most $`2^\Delta(R/m)^{\lceil\Delta/4\rceil}\le2^{-\Delta}`$. This proves the intersection bound.

Let $b$ be least with $`2^b\gt (m+1)K512^e v_R`$. It is below $m$ eventually, since $`v_R\le(\mathrm e m/R)^R\le2^{m/2}`$ and $`\log_2((m+1)K512^e)=O(L)=o(m)`$. Define $`\Phi(X)`$ by

```math
 \exists A_0,\ldots,A_m\quad \forall y\in\{0,1\}^b\quad\space
 \exists i\le m,\ x\in X,\ w\in\{0,1\}^m\quad\space
 \mathrm{dist}(x,w)\le R\ \land\ A_i(w)=y .
 \qquad (3)
```

Each $`A_i`$ is affine on binary vectors, specified by its matrix and offset. The index is nonnegative. This definition has the asserted size and monotonicity. Success gives $`(m+1)W\ge2^b`$, proving the first implication in (2).

If $`W\ge2^{b+1}`$, take $`m+1`$ independent uniform affine maps. For a fixed $y$ the number of preimages in the union under one map has mean $`W/2^b\ge2`$ and variance at most the mean. Distinct words have independent uniform images by the random offset and the uniform image of their nonzero difference under the matrix. Chebyshev gives miss probability at most half. The probability of missing any $y$ with the entire list is below one by union bound. Hence failure implies

```math
 W\lt 2^{b+1}\le 4(m+1)K512^e v_R=K'v_R/4 .
```

But $`K'`$ centres at separation above $`e'`$ would already contribute at least $`K'v_R/2`$. Indeed subtract all pair intersections from the sum of the ball sizes, using $`2^{1-e'}\le 1/(4K')`$. This proves (2).

This use of approximate counting is related to [Stockmeyer's result](https://doi.org/10.1137/0214060) and in this run to [TABLE's fixed affine maps and existential tests](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#a-fixed-circuit-for-approximate-sizes). The second moment calculation is shared. Here the object counted is a thickening of the residual family. We use coverage of a whole label set in (3) to have a canonical monotone decision in the uncertain range. No exact count or list of $K$ words occurs in this predicate.


## Which rows survive a stage

Fix the context. Take $`X_0,Y_0`$ to be the actual sets of low and high $V$ words. More generally one can use any ordinary predicates for supersets consisting respectively of true and false words with the same prescribed block counts, or restrict the two domains if asking only for a test on the restrictions. Project laws onto the terminal whenever working with these sets. Repeated occurrences of one terminal count just once in a packing.

Use **all** physical bags $S$ satisfying

```math
 \prod_{j\in S}\binom{b_j}{a_j}\le M=\lceil n^C\rceil .
 \qquad (4)
```

This includes the empty bag. Denote this family by $`\mathcal B`$. For a union $`U=S\cup T`$ with $`S,T\in\mathcal B`$ and exact low value $z$ on $U$, define

```math
 \begin{aligned}
 X_i(U,z)&=\{x|_{\bar U}: x\in X_i,\ x|_U=z\},\\[0pt]
 Y_i(U,z)&=\{y|_{\bar U}: y\in Y_i,\ z\subseteq y|_U\}.
 \end{aligned}
```

Pad by zeros on $U$ when applying (2). Require the right counts in $z$. Call the value viable at stage $i$, denoted by $`V_i(U,z)`$, just when

```math
 g-g_U\gt d=\lfloor\alpha L/\lambda\rfloor,\qquad\space
 \Phi(X_i(U,z))=\Phi(Y_i(U,z))=1 .
 \qquad (5)
```

Here $`g_U=\sum_{j\in U}(b_j-a_j)`$. An offer of $y$ on a bag means **any** subword of $y$ there with the low counts.

* Keep $`x\in X_i`$ in $`X_{i+1}`$ if for **every** $`S,T\in\mathcal B`$ its projection to their union is viable.
* Keep $`y\in Y_i`$ in $`Y_{i+1}`$ if for **every** $`S\in\mathcal B`$ there is an offer $z$ on $S$ such that for **every** $`T\in\mathcal B`$ there is an offer $w$ on $T$ agreeing with $z$ on their intersection, with $`V_i(S\cup T,z\cup w)`$. This includes $`T=S`$.

Use the same sets for all comparisons within a stage. The second condition is one round of matching on each negative. In contrast to [iteration on slots of one given negative](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#one-shared-circuit-for-all-comparisons), we now update the **two populations supplying the extensions**. Requiring both tests separately is possible. In the fixed number of stages version one can also require full matching within each round by the earlier descending slot test on viable values and pairs. At that price the ordinary test on a given high word can explicitly list its offers and iterate to stability. We use only the displayed rules for growing stage counts.

## The advantage charges lost mass only once

For $t$ stages we claim two positive tests, subject to the prices below.

| Test | Accepts | Rejects |
|---|---|---|
| First | $`X_0\setminus X_t`$ | $`Y_0`$ |
| Second | $`X_0`$ | $`Y_0\setminus Y_t`$ |

Thus for laws $`\mu,\nu`$ supported in the initial sets one gets advantage at least

```math
 \max\{1-\mu(X_t),1-\nu(Y_t)\}.
 \qquad (6)
```

For a nonviable exact pair choose a positive circuit $G$ accepting all $x$ in its current low class and rejecting all $y$ in its current high class. Pin $z$ on $U$ and retain all remaining bits, as in [the local comparison](merge.md#exact-tests-on-a-projected-word). The truth on both sides is preserved. At small gap use the short interval. Otherwise (2) supplies a cover on at least one side with at most $`K'`$ balls of radius $`e'`$. Use the two ball guards after restoring the common pinned bits. At a viable pair define $G$ to be constant one. The size of a local test is bounded by a fixed polynomial $T_0$ covering

```math
 n^{A+5\alpha/2+o(1)}+K'2^{O(e'+r+1)}(m+1)^{O(1)}(n^A+1).
 \qquad (7)
```

At a stage use the [positive slots](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#comparing-offered-values-with-positive-wires) for (4), including their occupied flags. They offer the genuine word on a low input. On each high input one common list of maps is injective within every bag. Compute the following two tests for each list and take AND over lists for each output. In every pair require occupied slots on both sides and agreement on the overlap. Compute the signs of the union by taking the first bag on common positions.

* $`A_i`$ is the OR over all $`S,T`$ and slot pairs of the requirements above AND **nonviability** AND $G$. On $`X_i\setminus X_{i+1}`$ the true pair at a failing comparison suffices in every list. Every $`y\in Y_i`$ fails this test. On its good list each occupied pair meeting the requirements is exact, and either it is viable or $G$ rejects.
* $`B_i`$ uses AND over $S$, OR over its occupied slots, AND over $T$, OR over the occupied slots of $T$, of the pair requirements AND $G$. Every $`x\in X_i`$ passes by using its own projections throughout. On $`y\in Y_i`$ success requires, on the good list, exactly the matching condition for $`Y_{i+1}`$, since nonviable pairs are rejected by $G$.

In each test an occupied slot with extra signs on a low row can only enlarge the output. This includes the check for nonviability. It is dualized on parameter signs inside the comparison, never computed by negating the answer on the data. On a good high list no spurious pair is used.

Nest these gates backwards by

```math
 F_i=A_i\lor(B_i\land F_{i+1}).
 \qquad (8)
```

Set $`F_t=0`$ for the first test, $`F_t=1`$ for the second. Any low word that is discarded passes by $`A_i`$ at its first discard and all earlier $`B_j`$. A low word that survives passes all $`B_j`$. A discarded high word fails at its first discard and all earlier $`A_j`$ vanish. Surviving high words have every $`A_j`$ zero. This proves the table, without any membership bit for the input to (8).

One may append a different positive circuit at the end. For example if only one class remains, use the appropriate constant. If both are present one can use [the test by successive unions](merge.md#counting-after-the-two-numerical-tests) on the remaining classes at the end. In particular hard laws then require that nearly every high word both survives these stages and has no affordable tree when tested against **the survivors**.


## Two time scales at one fixed degree

Let $`s_i`$ bound the combined ordinary size of the membership predicates for the two sets at stage $i$, including their input lengths. In a formula for $`s_{i+1}`$, quantify the masks for $`S,T`$ and the candidate words. Test (4) by multiplication of hardwired binomials. All products have at most $`m+1`$ bits. Test (5) by (3), using a full member of the current set for the existential witness of a residual word. There is a fixed number of quantified blocks and a matrix of size polynomial in $`m+s_i`$. The [ordinary K3 transfer](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts) costs $`O((s+1)^{2A+2})`$ per block on size plus input length $s$. Consequently one may take

```math
 s_{i+1}+m+2\le (s_i+m+2)^a
 \qquad (9)
```

for a constant $a\gt1$ independent of the stage. All the auxiliary ordinary predicates at that stage fit in the same bound after increasing $a$. The large positive local circuits in (7) are **never** arguments of (9).

1. For the actual projected sets, ordinary membership follows by quantifying a complete annotated row and checking the [exact context](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#domains-and-observations), including the supplier. Thus $`s_0\le n^{O(1)}`$ and every fixed $t$ works. Here the exact threshold $`P_e\gt K`$ can replace (3) by the direct list of $`K+1`$ witnesses, adding a fixed polynomial in $n$ inside (9).
2. For predicates with $`s_0\le m^{O(1)}`$ take $`t=\lfloor c_0\log_2 m\rfloor`$ with $`0\lt c_0\log_2 a\le 1/4`$. By (9) we have $`\log_2(s_t+m+2)=O(m^{1/4}\log m)=o(L)`$. In particular this works for any allowed supplier size by **enlarging** the starting sets to all minimal true and all false terminals at the stated profiles and common stable bits. Membership uses the [seed restriction of ordinary size](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree) $`O_A(m^{3A})`$ under the all-length premise and $m$ deletions for minimality. One can require that adjoining to the high terminal the fixed positive bits of the stable part of the original root still gives a false word. Every actual high satisfies this extra condition by containment in its false root.

After such a growing phase intersect the remaining sets with the actual sets and continue for any fixed number of stages. The overall test on actual terminals just uses the second phase for $`F_t`$ in (8). Each actual row that reaches it belongs to the respective intersection. Further guards, including a tree test, can use **only actual survivors**. In the earlier growing phase, extended witnesses could be unrealizable unless the actual projected sets themselves had small initial descriptions. We do not infer that smaller size from the existence of the supplier.

Finally pay for the positive tests. For $`N=2^B`$ a label range $`2NM^2\le R_0\lt 4NM^2`$ of power-of-two size and $`m+1`$ lists suffice by union bound over the $`2^m`$ terminal inputs. A layered graph that counts the required ones within each successive block and chooses each one only at a present bit gives the offers, at size polynomial in $m$ per bag. Propagate all possible final labels and all signed output bits, for example by repeating the graph forcing each sign in turn. This costs $`R_0(m+1)^{O(1)}`$ per bag and list. The empty bag needs just a fixed flag.

For each pair of slots use [the prefix selector](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#circuit-and-price) on the *signed projected bits*. The description length is $`O((T_0+1)\log(m+T_0+2))`$. An existential completion and universal check over the current terminal classes per prefix suffice, using at most one more copy than this length. On nonviable projections a correct description exists by (7). Dualize the selected signs and evaluate positively on the data for $`O((m+T_0+1)^3)`$ gates. Let $H$ bound all of this, including (5), agreement and routing per pair, by a fixed polynomial in $`m+T_0+\max_i s_i`$ using the quantified block price. A loose bound for both outputs together is

```math
 O\left((t+1)(m+1)\left[N R_0 (m+1)^{O(1)}+N^2 R_0^2 H\right]\right).
 \qquad (10)
```

An appended tree pays [its own size](merge.md#intersections-of-the-same-slots-across-different-splittings) once. Equation (10) stays polynomial in $n$ with a single degree over the starts and contexts at fixed prices. The gates can be chosen separately for each context since the later gluing selects a description of the entire voted circuit.

## A consequence for false reservoirs

Suppose all singletons pass (4), as in the balanced assignment. Let $Y$ be any ordinary polynomial subclass of high terminals. Start from all actual lows and just $Y$ on the high side. Write $`H(Y)`$ for the actual lows such that **every** tested union of bags has a projection contained there in some member of $Y$. The member may vary with the union. We have $`X_1\subseteq H(Y)`$ by (2). If $`P_e(H(Y))\le K`$, the next empty-bag comparison makes $`X_2`$ empty. Thus one positive test accepts all actual lows and rejects all of $Y$, giving advantage at least $`\nu(Y)`$ on the original laws. More generally (8) gives at least $`\nu(Y)-\mu(X_t)`$ under this restriction.

For example take all high terminals contained in a single false word $Q$. Every true terminal has a position outside $Q$, seen in some singleton bag, so $`H(Y)`$ is empty. Polynomially many such pools can be handled by an AND of the resulting tests. In this special case OR of positions outside each pool also works directly. Thus a single false pool, however many separated offers it contains, cannot supply hard high laws in the balanced question. The same argument with the empty bag alone also excludes negative laws supported on polynomially many balls of radius $`O(L)`$ by the ball guards. The stronger condition here is on the packing of the **positive** words allowed by the various local projections of $Y$. A large $Y$ spread over many different pools could still have a small such family.


## Checks

[Volume.lean](Volume.lean) verifies the shared flip inequality, the two volume comparisons given the counting bounds, and the composition of the two outputs for arbitrary numbers of rounds from the four single-stage guarantees. [volume.py](volume.py) checks 112 intersection sizes at dimensions between 256 and 8192 and the affine moment bounds on 768 small supports with output lengths included. On an abstract eight-block example the exact packing rule at capacity two, $`e=K=1`$ and $`d=0`$ leaves the successive sizes

```math
 (112,64)\longrightarrow(16,64)\longrightarrow(16,0)\longrightarrow(0,0).
```

There are 1,056 checks of the two gate outputs across these stages. Here every nonempty class has a large packing. The first losses are on one side only and are needed to get the next losses on the other side. This control uses exact slots. The construction of the maps, asymptotic counting and gate bounds for K3 are hand proofs. No conclusion that either population must shrink on K3 follows from the control.
