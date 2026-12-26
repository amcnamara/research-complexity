# One short challenge chosen from the graph

**Conditional supply test.** For the second population in [the one-gap return](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/result.md#a-remaining-case-at-the-very-same-excess), one may ask for a response to just **one deterministic marking circuit** at a time. The marking circuit commutes with vertex permutations. It can see the old graph before choosing the challenge. The response can change with that circuit and need only work on average. No common good set of words is given. Under ordinary HC size this extra premise suffices for all the positive bands, and those bands conversely supply it. Ordinary size alone has not supplied the response.

## Orders and populations

Use binary AND and OR, unary NOT including input signs, free constants, wiring and fan-out and nonuniform size. HC asks for a clique on at least ceiling half the vertices. Suppose HC on $n$ edge bits has ordinary size at most $`n^A`$ for a fixed integer $`A\ge1`$ at every sufficiently large order. Fix these choices once.

* At old order $v$ take $`r=\binom v2`$, $`a=\lfloor r/2\rfloor`$, $`k=\lceil v/2\rceil`$. Use [the old family](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/cores.md) with $`t=\lfloor\sqrt v/16\rfloor`$, $`l=\lceil t/2\rceil`$, $`p=k-l`$, $`s=\lfloor\sqrt t\rfloor`$. Set the earlier $`\eta=\kappa=\xi=1/2`$. At weight $a$ there is a core of $`p+t`$ vertices with $p$ universal vertices there and a true $t$-panel with $`\binom{l+s}2-s`$ edges. Exterior vertices have degree at most $`\lfloor3v/8\rfloor`$. The set of core vertices of internal degree at least $`k-1`$ has size $`k+s`$, and each has degree at least $`k-1`$ within that set. The rest of the core have internal degree at most $`k-2-g`$. This is the population $W$ of [(14)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md).
* For the desired masked test use [the randomly labelled placement](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/slots.md#orders-layout-and-statement) with $`\beta=\gamma=1/4`$, $`\delta=1/8`$, $`\epsilon=1/32`$, singleton and three partial columns. Thus $`V_S=r^{256}`$, $`N_S=\binom{V_S}2`$, $`w_S=\lfloor N_S/2\rfloor`$ and $`g=\lceil\sqrt{\log_2 N_S}\rceil`$.
* Take **any** invariant family $`U\subseteq W`$ of simultaneous misses with $`|U|/|W|\ge2^{-s^{3/2}}`$. Use the exact [miss list](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#why-all-the-indicated-tests-miss) with both fixed excess constants one and the correction parameter $`b=9`$ in that file. The word is uniform on distinct labelled graphs of $U$. The constants in the claims below are uniform over $U$.

For the intermediate TABLE test use [its fixed outside and matching](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) with TABLE exponent $512$ and discount exponent $`1/4`$. In this note $V,N,w,G$ refer to that layout,
```math
 V=v^{512},\quad N=\binom V2,\quad w=\lfloor N/2\rfloor,\quad
 G=\lceil\sqrt{\log_2 N}\rceil,\qquad g\le G\le g+1
 \qquad (1)
```
eventually because $`N/N_S`$ tends to a positive constant larger than one. Put $`M=\lfloor V/2\rfloor`$, $`d=\lfloor M/(2(r+1)\lceil\log_2 V\rceil)\rfloor`$. Each data group has size $`2d`$ and threshold $`d+1`$. A separate reserve has size $`2d`$. The matching includes $r$ dummies. The fixed outside contributes $`w-rd-r`$ ones. On every setting of matching bits the physical graph represents HC of the thresholded data. This is a different physical distribution from the one at $`V_S`$.

## The response required

A TABLE entry $e$ includes its polynomial menu of guesses. It is positive on the signed rails, and must reject **every false layout input at** $`w+G`$. For $x$ of weight $a$ let $`F^e_x(E)`$ be [TABLE (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test), with precisely [the guarded copies (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure).

1. Draw a uniform menu pair $`c,J`$, $`c\notin J`$. Require $`x_c=1`$ and $`|x\setminus J|\ge a`$. At weight $a$ this means $`c\in x`$ and $`J\cap x=\varnothing`$.
2. At $c$ use $`d+1`$ random highs and blank the negatives at $G$ random zeros. On $J$ use $d$ genuine highs per group and genuine zeros elsewhere. In each other group put $d$ random highs and one remaining random live slot with the old bit and its sign. Inside $E$ set the live negative to zero. Use genuine signs at fixed slots. Keep $`r-a`$ dummies high and the reserve low.
3. Measure Boolean acceptance, allowing a proof chosen after all draws. Challenge $I$ is a set of at most $`2G`$ old edges. Set
```math
 \alpha=2^{-G},\qquad P_e(x,I)=\mathbb E_{T}F^e_x(I\cup T),
 \qquad T\text{ has independent inclusion rate }\alpha.
 \qquad (2)
```

Fix an integer $`B\ge2048`$, $`L=v^B`$, $`\rho=v^{-B}`$ and $`D=30(A+1)B`$. Allow entries described by at most $L$ bits, including explicit gates, all input indices and the menu. Use an ordinary binary description with at least one bit per gate or guess and at most logarithmic indexing overhead per wire. Increasing $B$ by a constant absorbs polynomial description overhead.

**Extra premise.** For all sufficiently large $v$, every such $U$ and every deterministic ordinary circuit $f$ of size at most $`v^D`$ marking at most $`2G`$ edges, with $`f(\pi x)=\pi f(x)`$ on all inputs for all vertex permutations, there is a permitted $e$ with
```math
 \mathbb E_{x\in U} P_e(x,f(x))\ \ge\ \rho .
 \qquad (3)
```
The entry may depend on the family and the entire rule. The challenge is imposed on top of the independent erasures. The entry gets no additional input giving the challenge. The universal degree in (3) is important. The adversary can be larger than the response. In fact we can restrict to rules vanishing on graphs with nonidentity automorphisms.

## Why one marking suffices

### Orbit masses and rigidity

The core is intrinsic by the degree gap. For any fixed allowable core graph, the exterior positions, including cross edges, have prescribed total weight with density tending to $`1/3`$. Sample independent bits at that density, condition at the binomial mode and impose the degree cap. The first conditioning loses at most a polynomial factor and the cap retains a fraction $`1-o(1)`$ by the union bound on binomial tails. The fill count is $`2^{\Omega(r)}`$ even for one such core. Admissible cores exist by the tied examples. Each orbit has at most $`v!`$ members, so for the orbit law $`p_z`$ of $U$,
```math
 m_0=\max_z p_z \le 2^{-\Omega(r)} .
 \qquad (4)
```

A permutation preserving the core and moving $i$ members and $j$ exterior vertices moves at least $i$ times the exterior size in cross positions. It also moves at least $`j(v-2)/2`$ exterior positions, since each moved exterior vertex has at most one fixed incident pair. Hence it moves $`\Omega((i+j)v)`$ exterior positions in total. In the cycles of its action on these positions one can take at least a third as many disjoint pairs of positions forced equal. For the independent bits the probability is $`\exp(-\Omega((i+j)v))`$. Sum over at most $`v^{i+j}`$ permutations for each pair of counts with positive sum. The conditioning costs only polynomial factors. Uniformly over the fixed cores this leaves $`\exp(-\Omega(v))`$ exceptional mass in $W$. Conditioning on $U$ costs at most $`2^{s^{3/2}}=2^{O(v^{3/8})}`$. Thus nonrigid words have probability $`o(\rho)`$. The argument is a fixed-weight exterior version of the classical [Erdős–Rényi asymmetry argument](https://users.renyi.hu/~p_erdos/1963-04.pdf).

### The game

Write $z$ for the lexicographically first member of its orbit. Use the payoffs
```math
 H_e(z,I)=\mathbb E_\pi P_e(\pi z,\pi I),\qquad
 H_\mu(z,I)=\mathbb E_{e\sim\mu} H_e(z,I)
 \qquad (5)
```
for a uniform vertex permutation $\pi$ and any mixture $\mu$ of allowed entries. The set of entries is nonempty even for a zero response. I claim that some mixture satisfies
```math
 \sum_z p_z\min_{|I|\le 2G} H_\mu(z,I)\ \ge\ \rho/2 .
 \qquad (6)
```
Suppose instead the left side is smaller for every mixture. For each $\mu$ fix a common sample of
$`K=\lceil 2048(r+1)/\rho^2\rceil`$ independent complete draws in (5), including the entry, relabelling, mask, guess and positions. By the bounded sample mean inequality and union bound over at most $`4^r`$ pairs $`z,I`$, some sample approximates all payoffs within $`\rho/16`$. Each draw is a circuit of size at most $`v^{2B}`$ on the old word and challenge bits. All random choices are fixed in its wires. The independent product draw in (2) can be fixed even for the challenged coordinates. Compute the sampled count by positive thresholds, at polynomial cost in $K$.

There is a rule of size at most $`v^{20(A+1)B}`$ that on rigid inputs returns the transported minimizer of that sampled count at the canonical representative, choosing the lexicographically first minimizer. On nonrigid inputs it returns the empty challenge. Here are the details of the ordinary price.

* A Boolean test of size $R$ with some existential Boolean inputs gives an HC projection of order $`O(R)`$ counting input occurrences in $R$. Use a part for each local gate record and input, require consistency on shared wires and a true output, and require the actual fixed input values by links to a singleton. Use both signs of the fixed variables as necessary. A clique taking every part gives a consistent assignment. Add fully joined singleton parts until twice the part count is at least the vertex count, then isolates to exactly twice the new part count. Now the half threshold is the part count. This gives ordinary size $`O(R^{2A}+R)`$ by hypothesis, padding small cases if needed.
* For a minimum finite binary string specified by such a relation, existence flags for successive prefixes suffice, testing the next zero extension with the previously determined prefix wired in. The same construction decides whether there is a nonidentity automorphism, specifies the least relabelling of a word and supplies a permutation realizing it. The permutation is unique on rigid words. Thus the output mark commutes with all relabellings. For the sampled score, test the $`K+1`$ possible count bounds and fix the least feasible one. The challenge relation includes the cardinality bound. Use prefix flags to select the least minimizing challenge and transport it back.
* The predicates above have size at most $`v^{6B}`$ eventually, since $`K\le v^{2B+4}`$, the count costs $`O(K^2)`$ and permutation checks and selection cost $`O(v^6)`$. There are at most $`O(K+v^3)`$ separate predicates with earlier outputs shared, giving the claimed coarse bound. This is an existence statement about ordinary circuit gates only.

The score of a sampled minimizer is within $`\rho/8`$ of the true minimum. On a rigid orbit, averaging the transported rule is exactly (5) at the chosen challenge. Nonrigid words cost at most $`\rho/16`$ eventually. Hence every mixture has a **single** short opposing rule with mean at most $`11\rho/16`$.

### One deterministic rule against all entries

Apply finite minimax to entries versus those short equivariant rules vanishing on nonrigid graphs. Payoff is (3). There is a distribution on the rules with mean at most $`11\rho/16`$ against every entry. By sampling a common list of $J$ rules, a power of two between $`2048(L+1)/\rho^2`$ and twice that value, one gets mean at most $`12\rho/16`$ simultaneously for all at most $`2^{L+1}`$ entries. These are the [finite minimax and small-support steps of Lipton and Young, Theorems 1–2](https://arxiv.org/pdf/cs/0205035v1#page=3).

Use the canonical graph to choose one list member. Let $`b=2(L+1)`$. Use a random $b$-wise independent function of the $r$ bits of $z$ into $`[J]`$. For instance take the first $`\log_2 J`$ bits of a random degree less than $b$ polynomial evaluated at $z$ over the field of order $`2^r`$. Interpolation gives the required independence. In a fixed binary basis, multiplication costs $`O(r^3)`$ Boolean gates by the bilinear table of basis products, and the whole evaluation costs $`O(br^3)`$. The coefficients are fixed after the following averaging argument.

For one entry let $`Y_z`$ be the payoff on orbit $z$ of the selected rule, averaged within the orbit, minus the corresponding list mean. These centered variables are bounded in absolute value by one. In the expanded $b$-th moment of $`\sum_z p_zY_z`$, a tuple having a singleton index contributes zero by independence. A pattern with multiplicities $`d_1,\ldots,d_j\ge2`$ contributes in absolute value at most
```math
 \prod_{i=1}^j\sum_z p_z^{d_i}\ \le\ m_0^{b-j}\le m_0^{b/2}.
 \qquad (7)
```
There are at most $`b^b`$ patterns. The probability that any entry's payoff changes by more than $`\rho/16`$ is at most
```math
 2^{L+1}(16b/\rho)^b m_0^{b/2}\lt1
 \qquad (8)
```
eventually by (4). The resulting **one** deterministic rule is still equivariant, uses $`J\le v^{4B}`$ copies of short rules plus selection and canonicalization, and fits $`v^D`$. Its mean against every entry is at most $`13\rho/16`$, contradicting (3). This proves (6). Without an ordinary premise the same argument works if (3) tests unrestricted equivariant rules, using pointwise minimizers instead of sampled minimizers.

## The common population and the paid circuit

Draw one entry from the mixture in (6) and independently permute old vertices uniformly before applying it. Define
```math
 F_x(E)=\mathbb E_{e,\pi} F^e_{\pi x}(\pi E),\qquad
 \delta_0=\rho/4 .
 \qquad (9)
```
For any $x$ with representative $z$ the minimum over challenges of $`\mathbb E_T F_x(I\cup T)`$ equals the minimum in (6) at $z$. This uses the same permutation on the word and challenged edges and invariance of the fresh product draw. The minimum is in $`[0,1]`$. Hence one invariant subset of at least fraction $`\delta_0`$ has minimum at least $`\delta_0`$. Only now do we have a common population. The erasure events and proofs can still differ for every challenge.

Here are the checks for using [TABLE's random transfer (7)–(12)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/transfer.md). Each individual copy of (9) is a valid local circuit on old coordinates, using both signs off $E$ and only positive inputs on $E$. The permutation merely changes the assignment of those coordinates to the fixed data groups. It preserves old HC and does not act on the physical outside. The guards are positive. When they pass on a false $y$ through weight $`a+G`$, the positive word represents $`\pi y\setminus J`$ of weight $`a'\in[a,a+G]`$. It is false by containment. Raising $`a+G-a'`$ blank marks at $c$ keeps the threshold word unchanged and gives genuine rails dominating the copy at weight $`w+G`$. This proves rejection for every such copy, with no average loss.

The [spread bound (1)–(6)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/spread.md) applies to **one decreasing function** $`F_x`$ in (9). The proof uses the scalar expectation over all draws, which is why no bound on the support size of $\mu$ is needed. With challenge size $`2G`$, $`h=2G+1`$ and $`\lambda=G/B_0`$, the chance of $`F_x(T_\lambda)\lt\delta_0/2`$ is at most $`(\kappa_0\lambda)^h`$ on the common set. Here
```math
 \kappa_0=256(\lceil\log_2(r+1)\rceil+\lceil\log_2(4/\delta_0)\rceil)/\alpha,
 \qquad B_0=\lceil G\kappa_0(2\mathrm e\kappa_0)^{G/(G+1)}\rceil .
```
In that proof, maximizing weighted mass of failed erasures containing a fragment selects a challenge of size less than $h$. The residual spread estimate forces failure on almost every fresh erasure at that challenge. The contradiction uses the lower bound for **that word** at the selected challenge. Moving the minimum outside the word average would not justify the step.

Assign coordinates independently to $`B_0`$ blocks. A union of $G$ specified blocks has the product law at rate $\lambda$. By the union bound, the failure probability on any of the required erasures is at most
$`(\mathrm e/\lambda)^G(\kappa_0\lambda)^{2G+1}\le2^{-G}`$.
Take $`r+1`$ partitions so that each good word has one successful partition. Put
```math
 Q=(B_0+1)^G,\quad M_1=1+(G+1)Q^2,\qquad
 K_1=\left\lceil2(r+1+\ln Q)/\delta_0\right\rceil .
 \qquad (10)
```
For each partition and erasure use $`K_1`$ fresh copies, now fixing the entries, permutations, guesses, positions and marks separately for each copy. The probability of missing any required word-erasure pair within one partition is at most $`2^r Q\exp(-K_1\delta_0/2)\lt1`$. No selection among exponentially many gates occurs on an input.

For completeness, [the positive hash step](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/blocks.md#proof-and-price) uses modulus $`M_1`$. Fix a linear form on block counts injective on all nonnegative increment vectors of total at most $G$. There are at most $Q$ vectors and each difference gives collision probability at most $`G/M_1`$ over independent coefficients, by one nonzero coordinate. For each hash, positive subset recurrences on size and hash test feasibility of size-$a$ subwords, and separately inclusion and omission of every coordinate. On a lower word the only feasible subword is itself. On any upper false input through $`a+G`$ every feasible hash gives the same removed-count vector among its subwords. Erase the at most $G$ blocks with positive removals. Off those blocks the inclusion and omission flags are the genuine signs. Supply these flags and raw positives inside the erasure to its local OR. That OR rejects. Thus AND over all erasures at the hash, require feasibility and OR over hashes and partitions. Below $a$ nothing is feasible. At weight $a$ every good word is accepted.

The total old positive size is at most
```math
 S_*=O\left((r+1)\left[r^3M_1+M_1 Q K_1 (L+r^2+1)\right]\right).
 \qquad (11)
```
Indeed each local copy costs at most $`L+O(r^2+1)`$ with guards and its share of OR gates. Only the fixed copies are charged. All hash flags including endpoint restrictions cost $`O(r^3 M_1)`$ per partition. We have $`\log_2 B_0=2G+O(\log G)`$ and $`\log_2 Q=O(G^2)=O(\log v)`$. This is one polynomial bound across all $U$. The dependence on $\rho$ and the ratio of slack to gap is retained.

Finally apply [the matching reconstruction (7)–(9)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/slots.md#comparing-success-at-the-same-orders) at $`V_S`$ to this **old** separator. Its rejection through $`a+G`$ covers $`a+g`$. Fix the extra old permutation by averaging over the invariant law. This costs $`S_*+V_S^{O(1)}`$ and gives masked mass at least $`(1-o(1))\delta_0`$. There are no negative rails on the entire priced matching, even when the one low per zero group and $`a+g`$ reserve negatives of [the original masks (18)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/masks.md#what-is-tested) are blanked. The decoder verifies all mandatory positive edges and a lower bound on the outside count. Thus every false graph at $`w_S+g`$ is rejected, even off the layout. TABLE alone did not impose this last condition.

This supplies [the all-start transfer (19)–(24)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#small-changes-around-every-word-of-the-same-family). Conversely positive native bands of span $`\lceil\sqrt{\log_2 n}\rceil`$ at one degree for all large triangular lengths include the entire physical band from $w$ through $`w+G`$ at $N$. Take that positive circuit as the TABLE entry, $`J=\varnothing`$ and a uniform high guess among all $r$ indices. Every challenge has acceptance $`a/r`$. One sufficiently large fixed $B$ fits the price for this entry independently of the degree of the marking rule.

## Verification

[Mark.lean](Mark.lean) proves the sampled response inequality, the collision class estimate and exponent in (7), and the extraction of the common population from (6). In Lean 4.19.0 at Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero and warnings fatal only `propext`, `Classical.choice` and `Quot.sound` occur. [mark.py](mark.py) checks 9,130 exterior actions, 69,904 collision tuples, 5,455 mixtures in a finite game and 720 distinct transports on a rigid example. Sample concentration, minimax, the orbit and circuit estimates and the application of the two published constructions are hand arguments. These are candidate deductions, without an independent review of TABLE.

```sh
python3 -B mark.py
sourceFile="$PWD/Mark.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
