# Logarithmic slack in alternating native laws

**Confirmed within the assigned scope.** I checked [equations (6)–(8)](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/slack.md) and the [native edge account](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/hall.md#total-cost-at-native-length) at `6bd0adae4a0e566d5e123e3033f4e860345c0b7e`. At a sufficiently high absolute polynomial test degree, a fixed positive fraction of yes words with at most logarithmically many extra flags forces

```math
K=O_{A,J,C,\rho}(N/\log_2 N).
```

Here $`N=\binom v2`$ counts all independent labelled edges of native HALF-CLIQUE with threshold $`\lceil v/2\rceil`$. Each forward pair is a finite mixture with a common index law. Within each component one fixed substitution by constants and possibly repeated positive wires realizes the host's perfect matching function on its entire flag cube. On the yes and no component laws every positive binary AND and OR DAG of at most $`\lfloor N^A\rfloor`$ gates has yes-minus-no acceptance gap at most $`N^{-J}`$. Inputs, wires, constants and fan-out are free. Arbitrary sharing, depth and redesign are allowed. Between consecutive pairs only the native wire inequalities in the forward direction of the list are assumed. The light mass $`\rho`$ is a lower bound on the probability of at most $`h+C\log_2 N`$ present flags under a uniform pair, its index law and its yes word.

I give no verdict on low test prices, tests available only after mixing, sharpness or larger slack regimes. This is a limit on constructing the specified alternating sequence. It establishes no new circuit lower bound for HALF-CLIQUE.

**Exposure.** I previously reviewed native projections, density, matching, placements, and related circuit and distribution claims. I knew the flags and the native input model. I did not recall reviewing this shifted test. I froze the full exposure statement and adverse test before receiving the revision and verified all 17 source digests via `git show`.

**Frozen challenge.** I tried to hide no inputs very close in weight to low-slack matchings, with uncertainty over which rows carry the extra flags. I tested a slack coefficient far larger than the price degree, a very small marked fraction, heavy tails, repeated wires of unfavorable bias and the error $`1/N`$. The key is to pay for the uncertain *extra* count in a row while allowing its first present edge to be unknown.

## Checking the positive circuit

Fix one bipartite host with $h$ vertices on each shore, maximum degree three and one flag per active edge. Write $`X_i`$ for the present positions in row $i$, padded to width three by fixed zeros, and $w$ for total weight. For integers $`\ell\ge0`$ and $`d\ge1`$, one positive test must accept every yes word of weight at least $`h+\ell`$ and reject every no word of weight at most $`h+\ell+d`$. These asymmetric promises include the whole intervening band. We need price at most

```math
(h+2)^{c_0}2^{c_1d\log_2(2+\ell/d)}
\qquad (6)
```

with absolute constants. The only external complexity premise is ordinary polynomial circuit size for bipartite matching. It follows from [Hopcroft and Karp, 1973](https://doi.org/10.1137/0202019) and [polynomial-time circuit simulation, Theorem 2.1](https://cseweb.ucsd.edu/classes/fa21/cse200-a/notes/6-boolean%20circuits.pdf). Fix the host by wiring absent edges to zero. A true and a false indicator per wire suffice to express the ordinary circuit positively on signed input indicators. At AND and OR use the dual operation for the false indicator, and exchange indicators at NOT. This requires no negation gate in the final positive test.

### Row ambiguity and the checksum guard

First allow signed count inputs with $`1\le p_i\le |X_i|`$. Permit a row name $U$ exactly when $`|U|=p_i`$ and its bits are present. With signed counts this is positive in the raw flags. With exact counts the only permitted tuple is the word itself. If the total count loss is at most $d$, at most $d$ rows have multiple permitted names.

Use row maps to $`2d`$ colors. Sequential exposure gives success probability at least $`2^{-d}`$ on each fixed exceptional set of size at most $d$. With $`(h+1)2^d`$ maps the union failure bound is $`2^h\exp(-(h+1))\lt1`$. For each map prescribe a three-bit XOR per color. Each row option must occur in a permitted tuple attaining that color sum. The positive support test can omit the row and propagate the eight possible sums of the rest, starting at zero. A transition is the OR of allowed previous-state and option conjunctions. The XOR determines the fixed wiring. It is never evaluated on input bits as a free gate.

Require at least one surviving option per row and zero prescribed sums on empty colors. This is equivalent to existence of a whole permitted tuple with the prescribed vector. One supported option witnesses a feasible tuple in its color, and different colors involve disjoint rows. By the same reasoning each surviving option extends globally. For each bit, OR the supports that set it to one and separately the supports that set it to zero.

* For exact yes counts, the true vector works for every map. Both indicators are exact.
* For no words, take a map separating the ambiguous rows. Two tuples giving the same vector agree outside those rows. At each ambiguous row, cancel all other terms of its color. The remaining names agree too. Thus an attainable vector has unique, coherent indicators. The resulting tuple is a subword and hence still no. Unattainable vectors fail the guard.

OR over vectors, AND over maps. This order allows a different vector for each map on yes inputs. On no inputs one fixed map for that no word suffices against all vectors. [Supports.lean](Supports.lean) verifies this argument at the level of allowed tuples and their supported bit values.

**Independent check of the price of uncertainty.** A second construction uses a linear map from the concatenated row names to $`3d+1`$ binary coordinates. For a fixed set of at most $d$ rows, fewer than $`2^{3d}`$ nonzero differences are supported there. Each falls in the kernel of a random binary matrix with probability $`2^{-3d-1}`$, by independence of its rows. With $`h+1`$ maps the probability that some row set has no injective map on its difference space is below one by the union bound over at most $`2^h`$ sets. For a prescribed total, propagate sums of fixed option images by the same positive recurrence, using $`2^{3d+1}`$ sum states. This independently gives a polynomial in $h$ times $`2^{O(d)}`$, without guessing exceptional row identities in the circuit.

### Eliminating signed counts

Reject empty rows by a final positive guard. Otherwise the $`2h`$ tokens $`T_{ij}=[|X_i|\ge j]`$ for $`j=2,3`$ have weight $`w-h`$. Put $`b=\ell+d`$ and $`M=\lceil 2b^2/d\rceil`$. For a fixed set of at most $b$ high tokens, a random map into $M$ colors is injective with probability at least

```math
\prod_{j=0}^{b-1}(1-j/M)\ge\exp(-b(b-1)/M)\ge\exp(-d).
```

Indeed $`M\ge2b`$ and $`1-z\ge\exp(-2z)`$ on $`[0,1/2]`$. Thus $`\lceil(2h+1)\exp(d)\rceil`$ maps suffice for all supports by a union bound. All maps are fixed before evaluation.

For one token map use one shared output per set $S$ of at most $d$ cleared colors. Omit their tokens. Set $`p_i`$ to one plus the **number** of remaining high tokens in row $i$. A two-bit truth table gives count equalities positively on both polarities of the remaining tokens. This counts correctly even if the lower threshold was omitted and the higher one remains. At a yes word with at least $`\ell`$ tokens and all colors of $S$ absent, counts are exact. At a no word with at most $b$ tokens, injective high colors and all of $S$ occupied, loss is exactly $`|S|`$ even if two omitted tokens share a row.

Treating negative token indicators as independent inputs, the auxiliary circuit is positive. We only need to preserve a true negative indicator on the promised yes side and a false one on the promised no side.

* At $`|S|=d`$, use the threshold for $`\ell`$ other remaining high tokens. A missing token on the yes side has enough others. A present token on the no side leaves fewer than $`\ell`$ others. For $`\ell=0`$ this last premise is impossible.
* Otherwise, for a remaining token of color $a$, OR the other tokens of that color with the output for $`S\cup\{a\}`$. If the token is low on the yes side, another high token of that color suffices, or the child retains the yes promise. When high on the no side, all same-color alternatives are low and the child has the no promise.

This is descending induction in the size of $S$. It uses a child for each **set** and no test of a promise. AND the empty-state results across maps. Every yes in scope passes them all, and on every no in scope some map separates its high tokens or the guard already fails.

### Absolute exponent and integer price

With binary gates, each prescribed vector costs polynomially many gates in $`h+2`$ for the eight-state computations, guards and ordinary circuit simulation. For empty classes one can hardwire an inconsistent vector to false. The row map count times $`8^{2d}`$ vectors costs at most $`(h+1)2^{7d}`$ such units. Token maps contribute at most $`(2h+2)2^{2d}`$. Per map, the state count obeys

```math
\sum_{j=0}^d\binom Mj
\le (\mathrm e M/d)^d
\le \left(3\mathrm e(1+\ell/d)^2\right)^d.
```

For the first bound evaluate the binomial expansion at $`d/M`$. For the second use $`M\le 3b^2/d`$. State references use free fan-out. Computing all other-token ORs and thresholds costs only polynomially many gates in $`h+2`$ per state, using unary counts and constants for unattainable thresholds. Color labels index fixed wires. There is no factor for enumerating ordered sequences of cleared colors.

Writing $`u=\log_2(2+\ell/d)\ge1`$, the exponential factors total at most $`2^{(7+2+4+2u)d}`$. Thus (6) holds with $`c_1=16`$ and some absolute integer $`c_0`$ absorbing polynomial factors, including combining gates and ordinary weight thresholds. Each threshold used below is a separate admissible test.

For $`L=\lfloor C\log_2 N\rfloor`$ it suffices that

```math
(N+2)^{c_0}2^{16d\log_2(2+L/d)}\le \lfloor N^A\rfloor .
\qquad (7)
```

In particular take

```math
R=\log_2 N,\qquad q=\lceil\log_2(C+2)\rceil,\qquad
\delta=\frac{1}{4096q},\qquad d=\lfloor\delta R\rfloor .
```

Eventually $`d\ge\delta R/2\ge1`$ and $`L\le N`$. Since $`2+L/d\le2+8192qC\le8192q(C+2)`$, its logarithm is at most $`13+\log_2 q+q\le15q`$. Hence the extra exponent in (7) is at most $`240R/4096\le R/16`$. Taking $`A_0=c_0+1`$ gives (7) with room for the floor at every fixed $`A\ge A_0`$. This works for $`C=0`$ and for $C$ arbitrarily large relative to $A$. The start of the asymptotic range can depend on $C$.

## Marginal accounting without coupling

Fix a forward component. Write $m$ for its essential flags, $Y$ and $Z$ for its yes and no words, $`\epsilon=N^{-J}`$ and $`e=d+1`$. The existence of a yes word forces $`h\le m`$. Each essential flag must appear in the full-cube projection or changing it would never change the answer. Thus $`m\le N`$ and (7) pays for (6) on this component.

Put $`B=h+L`$. For each integer $`1\le t\le m+e`$ do the following.

* Through $`t\le B+e`$, start the test at weight $`\max(h,t-e)`$. This means $`\ell=\max(0,t-e-h)\le L`$. All yes words have weight at least $h$. A no word of weight below $t$ is always rejected, since $`t-1\le h+\ell+d`$. The directed hypothesis gives $`\Pr[|Y|\ge t-e]\le\Pr[|Z|\ge t]+\epsilon`$.
* Above $`B+e`$, compare the ordinary positive threshold at $t$ on both signs. Use zero when it is unattainable.

The no tails sum exactly to $`\mathbb E|Z|`$. The number of charges to a yes word of weight $w$ is exactly

```math
\min(w+e,B+e)+\max(0,w-B-e)
=w+\min(e,\max(0,B+e-w)).
```

It gains $e$ for $`w\le B`$ and never loses on the heavier tail, even when $`B\gt m`$. Summation therefore gives a no-minus-yes gain in flag weight at least $`e\Pr[|Y|\le B]-(m+e)\epsilon`$. This compares the original laws. Conditioning them on light words would have required a new testing hypothesis.

Each additional occurrence of a flag can cost $`\epsilon`$ by its own wire test. There are at most $`N-m`$ such occurrences. High constants cancel inside the common projection. Averaging over the same mixture index law on the two signs gives a native gain at least $`e p_i-(N+e)\epsilon`$ on forward pair $i$, where $`p_i`$ now denotes its probability of the light yes event using each component's own $h$. A repeated flag of reversed bias is therefore fully charged, even if it fills nearly every remaining native position.

On each intervening link the wire inequalities alone give gain at least $`-N\epsilon`$. The actual marginals telescope from $`P_1`$ to $`Q_K`$ across all links. The total gain is at most $N$, and $`\sum_i p_i\ge K\rho`$. Hence $`Ke\rho\le N+K(N+e)\epsilon+(K-1)N\epsilon`$, which implies

```math
K\left((d+1)\rho-(2N+d+1)\epsilon\right)\le N.
\qquad (8)
```

At $`J\ge1`$, $`(2N+e)\epsilon\le3`$ eventually. Since $`e\ge\delta R`$, for every fixed $`\rho\gt0`$ the parenthesis eventually exceeds $`\rho\delta R/2`$. This proves the stated ceiling. No single component needs a specified light mass. The positive tests may change with the component. No common support, independence across pairs or ordering of individual words was used.

## Coverage and replay

* **Machine-checked steps.** [Supports.lean](Supports.lean) checks monotonicity in the permission inputs, exact signed indicators on a singleton, the two row guarantees, the count of ambiguous rows and uniqueness by cancellation in any additive commutative group. For the pinned construction take the group of three-bit vectors under XOR. The hypotheses include coverage by the row maps, an injective name encoding, an increasing predicate and correctness of its signed evaluator on coherent indicators. I also replayed the pinned [States.lean](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/States.lean). It verifies the recursion for a supplied token coloring given the auxiliary guarantees and positivity, and a pointwise shift inequality. It does not count the shared states. The two developments are separate. The gate realization, existence and cost of the families, and probability argument are hand proofs.
* **Axioms.** Under Lean 4.19.0, `#print axioms` reports `propext` and `Quot.sound` throughout, plus `Classical.choice` for `few`, `separate` and `reject` here and `noGate` in the parent. The independent file uses [Mathlib at the tested revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b).
* **Independent finite checks.** [controls.py](controls.py) exercises a four-row subcubic board over all 20,736 nonempty row and lower-count choices. Of these 6,095 omit two tokens in some row. The linear codes separate the permitted tuples on their covered exception sets. Using a constant row color alone leaves collisions in 914 no cases. At a colliding checksum a signed evaluator that also accepts any contradictory indicator pair is still correct on coherent signals and can give a false positive. This tests the need for a good map.
* **Arithmetic controls.** I checked 39,996 coefficients of the combined inequality over a small symbolic mixture with overlapping placements and repeated flags. Of these 5,052 have strictly positive surplus on the heavy tail. This isolates the accounting without claiming these synthetic placements realize HALF-CLIQUE. Forty integer price checks include $`C=2^{500}`$. I replayed [windows.py](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/windows.py), including its 14 ordinary matching bands with row floor one and its 129,640 tail cases. Only the assigned regime enters this verdict.

Run from the repository root with the tested dependencies built in `../math`. Both Lean invocations use the pinned 4.19.0 toolchain.

```sh
set -eo pipefail
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-slack
parent=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links
rev=6bd0adae4a0e566d5e123e3033f4e860345c0b7e
python3 -B "$p/controls.py"
git show "$rev:$parent/windows.py" | python3 -B -
git show "$rev:$parent/States.lean" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path; print(os.pathsep.join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$p/Supports.lean")
```

## Comparison and priority

[Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) pays a power of the input size growing with the number of layers. [Artsemyeu's colored band theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1025-L1051) shares states by cleared color set, with the upper window endpoint entering its cost. I checked that file against the pinned Cslib Frontier archive. Applying it directly to the original flags charges the first present flag in every row. The [prior restart protocol](https://github.com/amcnamara/research-complexity/blob/efdd66423cd8cb3116d5beb979471a0c4153a591/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md) uses colors on possible reverse exits. The [bottom nullity test](https://github.com/amcnamara/research-complexity/blob/e59ae9c3fac24cc6c83edc5fe6816f89103a1c5e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) pays exponentially in the nullity cap. The distinction here is separating the unknown row choices from the extra threshold tokens and pricing only a short shift at each start. The [earlier shifted tails](https://github.com/amcnamara/research-complexity/blob/33a3f22d4cbaea341184a349cddb0db32583e11b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md#the-cost-of-a-forward-link) concern a different seed product. Here the component supplies the testing premise, and the charge has to survive the actual native wires.

I searched the program, local, combined and public indexes by operation, checked primary statements and consulted reference and citation records. The local index and some vectors were stale. The partial S2AG CS snapshot was dated 2026-11-10 with citations from 2020 and abstracts from 2018. Crossref to arXiv was dated 2026-07, and arXiv metadata extended through 2026-12-25. The Kardeş preprint and the Hopcroft–Karp DOI had no resolved S2AG citation entry in this search. I did not establish publication-version equivalence or priority.
