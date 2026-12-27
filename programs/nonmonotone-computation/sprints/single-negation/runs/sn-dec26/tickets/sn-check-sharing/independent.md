# Recovering all ports before testing an edge

**Independent check of existence and cost.** I derived the following argument from the statement before inspecting the pinned proof. I already knew the paired construction in the preceding clip review and saw a truncated commit subject mentioning shared positive parity checks. The test is whether arbitrary missing cells can conceal the one port that matters, while the total price still includes the threshold.

Let $`K=4nd`$, with $`d=\max(1,\Delta)`$. Each of the $m$ vertices has $`nK`$ cells grouped into $n$ rows of $K$ cells. A letter in one cell will give partial information about a common list of $d$ messages of length $`2n`$ each. It suffices to recover the entire list once per vertex whenever any $K$ cells are live.

## A check family and a choice of positions

Take $K$ binary variables and $`K/2`$ parity equations. There is a choice of at most $`8K`$ incidences such that every nonempty set of at most $`K/128`$ variables meets some equation in exactly one variable. When $`K\lt128`$ no equations are needed. Otherwise have each variable independently choose eight distinct rows uniformly from the $`K/2`$ equations. If a set of $j$ variables has no such equation, it touches at most $`4j`$ rows. For $`1\le j\le K/128`$ the probability of this for some set of size $j$ is at most

```math
\begin{aligned}
\binom{K}{j}\binom{K/2}{4j}\left(\frac{8j}{K}\right)^{8j}
&\le\left[e^5 8^4\left(\frac{j}{K}\right)^3\right]^j\\[0pt]
&\le\left(\frac{243}{512}\right)^j .
\end{aligned}
```

Indeed each variable chooses without replacement, which only decreases the probability of remaining in fixed rows. The last inequality uses $`e\lt3`$. The infinite geometric sum starting at one is $`243/269\lt1`$. Choose good equations. Their binary nullspace has dimension at least $`K/2=2nd`$. Use any $`K/2`$ free coordinates for the message list, fixing other free coordinates to zero and filling dependent ones by a fixed linear map. For small $K$ the same rule just pads the message with zeros.

Give each cell a fixed list of

```math
b=128\lceil\log_2(8n)\rceil
```

positions among the $K$ variables, with repetitions allowed. The lists may be chosen so that the union for **any** $K$ cells misses fewer than $`K/128`$ variables. To see this, sample every entry independently. For fixed cells and a specified missed set of size $`\lceil K/128\rceil`$, the probability is at most $`\exp(-bK/128)`$. The union bound is

```math
\binom{nK}{K}2^K\exp(-bK/128)
\le (2en\exp(-b/128))^K\le (e/4)^K\lt1.
```

This also forces no missed positions for $`K\le128`$. The estimates use only $`\binom{v}{w}\le(ev/w)^w`$ for positive $`w\le v`$, immediate from the term of degree $w$ in $`(1+w/v)^v`$.

## Reading partial and contradictory data

Each cell consists of $`C=2^b`$ raw inputs indexed by all letters of $b$ bits. A live cell has at least one set input. A letter encoding a block's message list gives the variable values on the cell's positions. For each variable and each sign (zero or one), OR all inputs that display that sign at any occurrence of the variable. In particular, inconsistent repetitions can supply both signs.

For $K$ synchronous rounds, retain the current wires and OR in every sign implied by one equation from signs on its **other** variables. The implied bit is their XOR. A pair of wires for XOR is given by the two unequal products ORed together for one and the two equal products ORed together for zero. Start an empty XOR at zero. All gates are positive. There is no test for absence or for an erased position.

1. When all occupied inputs agree with one encoded list, every sign obtained agrees with that list. This follows by induction from the parity equations.
2. With at least $K$ live cells the set with neither sign initially has size less than $`K/128`$. If it is nonempty, an equation touching it once supplies a sign to at least one new variable. The same argument applies to each remaining subset. Thus every variable has a sign after the rounds, regardless of contradictions.
3. With at least one sign per variable, choose one of them independently at each position. The actual collection of signs dominates this precise Boolean assignment. Any positive test that would pass for every such precise assignment also passes on the actual wires. The selected assignment need not satisfy the equations.

[Signs.lean](Signs.lean) proves positivity, preservation of valid signs, completeness under the stated isolation hypothesis, and this last domination principle. In `complete` the list of possible erasures is only for induction. The circuit performs every update in parallel.

## One total bit with the required clips

Use the given $`H=[|x|\ge p]`$, $`L=f\lor H`$ and $`U=f\land H`$. Write $`Q(z)=[|z|\ge Kp]`$ on all raw inputs, counting multiplicity. Within vertex $i$ form two $n$-bit readouts $`a_i,c_i`$, respectively the AND and OR of the live indicators in each row. Call a vertex active if at least one cell is live.

Let $P$ be the disjunction of the following positive tests.

* Some cell has two set inputs, at least three vertices are active, or two active vertices are nonadjacent.
* Some $`U(c_i)`$ passes.
* On each edge $ij$ in fixed order, require at least $K$ live cells **per side**. Take the $`2n`$ recovered bits at the corresponding port of each endpoint and combine them by bitwise XOR. Split the result as $`(v_i,v_j)`$. Test

```math
f(v_i)\lor f(v_j)\lor[c_i\not\subseteq v_i]\lor[c_j\not\subseteq v_j].
```

The notation uses ordinary Boolean words for precise signs. Physically, apply the positive two-wire XOR above and run the ordinary circuit for $f$ with both signs. AND on true wires uses OR on false wires, OR uses AND, and a NOT swaps the wires. A failed containment uses a positive readout bit and the zero wire of the corresponding decoded bit. This specifies all gates even with partial or contradictory data. The ordinary circuit for $f$ is available within the given $s$.

Define

```math
g=\bigvee_i f(a_i)\lor(Q\land P),\qquad
L'=Q\lor\bigvee_i L(a_i),\qquad U'=Q\land P .
```

All three bits increase. Below the split $`K|a_i|\le |z|\lt Kp`$, giving exactness of the lower clip. At or above the split suppose $`f(a_i)=1`$ and the first two tests fail. As $`f(0)=0`$, at least one full row occurs at $i$. Since $`f(c_i)=1`$ and $`U(c_i)=0`$, there are at most $`p-1`$ live rows there. Without a collision this accounts for at most $`K(p-1)`$ raw ones. The remaining ones include at least $K$ live cells at a single neighbor $j$. Thus both sides recover signs. Every precise choice either has $`c_i\not\subseteq v_i`$ or gives $`f(v_i)=1`$. The domination principle proves $P$ even if the choices are inconsistent. This handles the exact tie and includes both endpoint splits. Hence

```math
L'=g\lor Q,\qquad U'=g\land Q,\qquad
g=U'\lor(L'\land\neg Q).
```

The definition with $`f(a_i)`$ proves monotonicity. Only the last formula is needed in the implementation.

## Projections and independence

Order the incident edges at each vertex and give them distinct ports. Fix any law on false words and draw $`X_i`$ independently from it. For every ordered edge $ij$ (using one orientation per undirected edge), draw an independent uniform $`2n`$-bit vector $`R_{ij}`$, independently of all the samples. Give the ports at its two ends the respective messages

```math
R_{ij},\qquad R_{ij}\oplus(X_i,X_j).
```

Unused ports are zero. Compute each vertex's list of designated letters as above. For any fixed list define $`\pi_i(x)`$ by wiring the input bit for a row to its designated letter in each cell in that row at vertex $i$, setting all other inputs to zero. The raw weight is $`K|x|`$ and the two readouts at $i$ equal $x$. No edge test is enabled. Thus $`g(\pi_i(x))=f(x)`$ on every $x$, which also proves nonconstancy. The lists are fixed when evaluating this identity on other $x$.

Each sampled word rejects. In an edge join the two blocks are disjoint, with no collision and at most two adjacent active vertices. Both readouts on each side agree with the corresponding false sample. Whenever the edge test is enabled both lists are recovered truthfully. Their port XOR gives the actual ordered pair, so neither an acceptance nor a failed containment occurs. If an endpoint is zero only a single block remains. In all cases the join rejects.

Condition on **all** samples. Within an independent set each incident edge contributes to at most one selected list. These contributions are independent uniform vectors, possibly translated by now fixed data. Their joint conditional law factors by vertex and is the same for all sample values. This remains true of the resulting projections, including at isolated vertices. In particular each is independent of its own sample. Combining with the independent samples yields mutual independence of the selected raw words, even when many vertices share one neighbor. The bit and all its gate descriptions were fixed before the sampling law was given.

## Physical costs

There are $`C\le(16n)^{128}`$ raw inputs per cell, so

```math
N=mnKC\le4mdn^2(16n)^{256},\qquad p'=Kp=4ndp .
```

Use the following binary-gate bounds.

| Computation | Price and justification |
|---|---|
| Raw threshold | A prefix table through $`Kp`$ uses at most $`2NKp=O(md^2 n^{132})`$ gates. |
| Live flags, collisions and initial signs | Even comparing every pair of letters in each cell costs $`O(mnKC^2)`$. Wiring the initial ORs takes $`O(mnKCb)`$. Both fit $`O(md^2n^{260})`$. |
| Row readouts, live cell thresholds and support | Use $`O(mnK^2)`$ gates for the per-vertex prefix tables and readouts. Counting three active vertices costs $`O(m)`$ and nonedges cost $`O(m^2)`$. |
| Sign propagation | In each equation take all prefix and suffix XORs. A constant number of gates per incidence then gives the XOR excluding that variable. Together with the updates, each round costs $`O(K)`$ per vertex even for high arity. This costs $`O(mK^2)`$ in all. |
| Edge and seed runs | Each vertex uses at most two separate copies of the given positive clips. Each edge uses $`O(n+s)`$ gates for the two-wire XORs, simulations, containment tests and gating. Binary reduction and the final one NOT and two binary gates fit $`O((m+\lvert E\rvert)(n+s))`$. |

Thus the total is $`O(md^2 n^{260}+m^2+(m+\lvert E\rvert)(n+s))`$ with absolute constants. Uniform construction is unnecessary. The choices of equations and positions specify wiring. The message encodings determine constants of individual projections in the coupling. The raw circuit pays for extracting and using the actual signs on its inputs.

## Formal scope and replay

Run from the repository root with the pinned toolchain.

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-sharing"
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/Signs.lean"
```

`positive` and `faithful` use no axioms. `complete` uses `propext`, `Classical.choice` and `Quot.sound`. `malformed` uses `Classical.choice`. The combinatorial existence bounds, physical compilation, switch and distribution proof here are hand arguments.
