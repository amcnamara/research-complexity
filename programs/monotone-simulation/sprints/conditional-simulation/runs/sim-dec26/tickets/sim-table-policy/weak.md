# From the shared history to a paid weak witness

Use [the simultaneous estimates and bound (11)](count.md). We must supply one actual circuit with short proofs on the relevant positions, rather than short descriptions of successful histories.

## Pay only for the negative answers read

Represent each bit of the history by its Boolean value and its complement. Starting from constants, implement ordinary logic on these pairs by positive gates, swapping the two wires at NOT and taking the De Morgan dual at AND and OR. The pair costs at most two binary gates per ordinary gate. At each stage form positive signals $`a_i`$ from this paired history for the unique selected address, including a dummy address for a stopped history. Read the answer with

```math
\bigvee_i(a_i\land x_i),\qquad
\bigvee_i(a_i\land z_i),
\qquad (12)
```

with a constant genuine pair for the dummy. Then update the paired history. There are $`O(N^2)`$ binary gates for these reads over all stages, with all address, counting and update logic charged as in (11).

For an actual graph $Y$, let $`P_Y,B_Y`$ denote its read present and read absent labels and $`U_Y`$ its final unread labels. On the partial rails $`(Y,B_Y)`$ all history pairs remain **exact**. Induct over stages. All earlier history bits and their complements agree, so only the true address can contribute. Its pair is exact, including on a negative answer. In particular even a comparison that uses both signs of every earlier response incurs no extra negative labels. This property would not follow from an arbitrary ordinary realization of the same history.

## A terminal branch for a given set

For each fixed set $E$ of $m$ positions give the answer one branch per $`I\subseteq E`$ of size at most a fixed $h$. A branch tests HC of the following word.

```math
P_Y\ \cup\ (U_Y\cap Y\cap\bar E)\ \cup\ I.
\qquad (13)
```

In addition require all positions in $I$ to be high in the original graph. The subword must then be contained in $Y$, so there is no false acceptance anywhere. Compute both signs of (13) from the paired history, raw pairs **outside** $E$, and constants. In particular at a member of $`E\setminus I`$ the pair is just the history flag for read present and its complement, even if the actual unread input is high. A two-rail simulation of the ordinary HC circuit on (13) and the positive guard costs at most $`2N^A+O(N+h)`$ gates per branch.

Fix a true graph and any actual clique. Its unread internal edge set $R$ has $`|R|\lt t`$ by (11). When $`|R\cap E|\le h`$, choose $`I=R\cap E`$. The word (13) then contains the clique. That branch remains true with just $`B_Y\cup(\bar Y\setminus E)`$ enabled on the negative rail, by (12) and exactness of all pairs used in (13). Thus a proof exists with price at most $`|B_Y\cap E|/m`$. This bound is on distinct negative **inputs**, irrespective of repeated uses.

## One polynomial list and exact output

OR these branches for the sets in a fixed list to be chosen below, and include one ordinary HC circuit converted to two rails as an exact fallback. The fallback costs $`2N^A+O(N)`$ including input negations shared by all the circuits. The whole answer is exact on the cube. For each true graph fix the clique before the draw of $E$. An upper bound on the best price using this branch family and the fallback is

```math
X_Y(E)=\min\{1,\ |B_Y\cap E|/m+[|R\cap E|\gt h]\}.
```

For a uniform set of size $m$, independently of $Y$ and its history,

```math
\mathbb E X_Y(E)
 \le \frac{32V}{t} + \binom{t}{h+1}(m/N)^{h+1}
 \le \frac{32V}{t}+(tm/N)^{h+1}.
\qquad (14)
```

The first term uses exact single-position marginals and (11). The second follows by a union bound, since inclusion of a specified $`h+1`$ positions has probability at most $`(m/N)^{h+1}`$ under sampling without replacement. It is crucial that $`B_Y,R`$ were formed independently of $E$.

Under (9) put $`\xi=(1/2-\beta-\gamma)/2`$ and take

```math
t=\lceil N^{1/2+\gamma+\xi}\rceil,\qquad
h\ge0\text{ a fixed integer with }(h+1)\xi\gt\gamma .
```

Here $`V=O(\sqrt N)`$ and $`tm/N=O(N^{-\xi})`$, so (14) is $`o(N^{-\gamma})`$. Apply the sampling argument of [equation (2)](alternatives.md#sampling-and-paying) to $`X_Y`$ with mean budget $`N^{-\gamma}/2`$, **before** constructing the list-dependent gates. One list of $`L=\lceil8(N+1)N^\gamma\rceil`$ sets suffices for every true word. On this list the associated branches are available, so their average best price is at most $`N^{-\gamma}`$ on every true word. This realizes (9). The price beyond the shared history and fallback is at most

```math
 L\left(\sum_{i=0}^h\binom mi\right)
   (2N^A+O(N+h+1)).
\qquad (15)
```

All ORs are charged. All exponents are fixed for fixed $`A,\beta,\gamma`$. There is no cost-free branch selection. The graph, whereas it may determine which proof is cheap, does not change the wiring.

## Consequences of the quantifier change

1. For **each** graph law $`\nu`$ some member $E$ of this paid list has average cost at most $`N^{-\gamma}`$. Use a least-price proof on $E$ separately at every low graph. The average on the cheapest $m$ coordinates is at most that on $E$. This is the distribution-dependent policy, with (9) giving simultaneous exponents. It is available already under the ordinary premise.
2. Apply [the transformation (5)–(8)](veto.md) to this answer. For example take $`\beta=\gamma=1/6`$ and $`\alpha=1/12`$. Then the transformed exact two-layer answer has $`W_{\lfloor N^{1/12}\rfloor}=O(N^{-1/6})`$. Its polynomial masked list has failure fraction $`O(N^{-1/12})`$ per low graph. Yet every complete sound OR allowed by (6) has cost at least $`1/5`$ on the common-law test, for **every** requested support size. This is a counterexample to that conversion under the ordinary premise alone, at the assigned $`g=\lceil\sqrt{\log_2 N}\rceil`$.
3. A different statement requiring an **exact full-cube redesign** cannot recover the strong test either, conditional on the [sparse matching input and (19)–(21) at d3730bf6a](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/obstruction.md). For each fixed redesigned exponent $C$, such an answer also rejects at distance $`2\lceil c(C)\log_2N\rceil`$. At any polynomial $m$ the resulting $`D_m=\Omega_C(1/\log N)`$ excludes an inverse power. The contradiction uses a heavier no test that a redesign required to work only at the assigned gap need not satisfy.
4. Thus a general conversion from weak existence to strong existence by **unrestricted redesign on just the two promised layers** would establish the positive bands of [equation (23)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/redesign.md) under the ordinary premise. Conversely such bands directly give the conversion by replacing the answer. The argument has reduced the premise of a proposed conversion. It has not proved the conversion itself.
