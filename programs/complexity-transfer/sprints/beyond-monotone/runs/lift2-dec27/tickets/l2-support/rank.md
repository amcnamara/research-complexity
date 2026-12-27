# When exponentially many NOT patterns still admit a common restriction

The [projection](proof.md) can force every NOT to a constant even when the number of distinct NOT patterns is exponentially large on both sides. The parameter below concerns a given circuit. It gives a necessary condition on every small separator of the two closures. A finite check and a Lean proof of the rank argument accompany the hand derivation.

## Count strict increases between opposite answers

List all $h$ NOT **inputs** in any topological order. Let $t(x)$ be their actual bit string, read as a binary integer with the first gate most significant. Increasing the host word $x$ can only increase $t$ weakly. At a first difference, all earlier negated values agree and the current input is computed by an increasing circuit once those values are fixed.

Write $U$ for the whole upward promise and $V$ for the whole downward promise. Let $d$ be the largest number of intervals of the following form that are pairwise disjoint.

```math
(t(y),t(x)]\quad\text{with}\quad y\in V,\quad x\in U,\quad y\le x,\quad t(y)\lt t(x).
```

Only **comparable** pairs of legal words contribute. Different intervals can come from unrelated pairs. Endpoints may coincide between successive intervals, so $`(0,1]`$ and $`(1,2]`$ count twice. There is a hitting set of exactly $d$ thresholds. Repeatedly choose the smallest right endpoint among the remaining intervals, then discard all intervals containing it. Every survivor starts at or beyond this endpoint, so the intervals supplying the choices are disjoint. Conversely any hitting set needs one point per disjoint interval. This also gives

```math
d\le\min\{2^h-1,\ |t(U)|,\ |t(V)|\}.
```

The actual ordered bits matter here, including the tie convention. There is no penalty for computing this parameter in the proof. The circuit is never asked to compute it.

**Claim.** Put $`j=\lceil\log_2(d+1)\rceil`$ and use the $`T_j`$ projection on $`2^{j+1}-1\lt4(d+1)`$ leaves. Let $M$ be the corresponding monotone leaf cost. All NOT values can be fixed simultaneously on a single projected leaf cube if each of the $d$ chosen cuts $`[t\ge a]`$ has monotone cost below $M$. In particular it suffices that the union of the binary ancestors of the NOTs, counted once, plus $h$, costs less than $M$. Even without this assumption, every correct separator has total physical size at least $M$.

Consequently, under the two external hypotheses in the [quantitative calculation](proof.md#quantitative-inputs-and-scope), for any of the stated expanders and odd charges,

```math
s\ \ge\ 2^{\Omega_{\alpha,\Delta}(v/((d+1)\log_2 v))}
\qquad\text{when}\qquad
\frac{v}{(d+1)\log_2 v}\ge C_{\alpha,\Delta}.
```

In particular a polynomial-size separator needs $`d=\Omega(v/\log^2 v)`$ in **every** topological order. This remains necessary if $d$ is computed after the [exterior restriction](proof.md#pruning-audit-and-a-strict-extension) on the two smaller legal sets, with adjusted constants. The cut count may vary with the circuit. For a uniform statement on circuits with $`d\le D`$, choose $`j=\lceil\log_2(D+1)\rceil`$ before taking the minor. On [constructed hosts](regular.md) chosen for that $j$, the exponent improves to order $`v/(D+1)`$. For $d=0$ the transcript is already constant, as the bottom and top are legal.

## Price and force the cuts

1. Use the [supervisor's fixed comparison](https://github.com/amcnamara/research-complexity/blob/093459b74a1f5a536e5a2041c2db8c2a75f68831/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md#a-fixed-comparison-costs-one-binary-gate-per-not), complementing the transcript convention. For cut $a$, prescribe each NOT output to be the complement of its corresponding bit in $a$. Keep the resulting producer inputs $`p_i`$ with their shared positive computation. Start a backward sweep at one. At bit $i$ take OR with $`p_i`$ for a zero bit of $a$, AND for a one bit. On the first genuine mismatch $`p_i`$ is still correct and forces the comparison. Earlier positions pass it through. Equality returns one. The physical price of **one** monotone cut is at most the union cost plus $h$, hence at most $s$. No family of cuts is evaluated jointly.
2. Define $r(x)$ as the number of chosen thresholds at most $t(x)$. It is increasing and takes values from zero to $d$. Every nontrivial cut $`[r\ge i]`$ is the single comparison against the threshold at sorted position $i$. Initially $`0\le r\lt 2^j`$. With $l+1$ levels remaining assume $`b\le r\lt b+2^{l+1}`$ throughout the remaining cube. Test the middle cut at $`b+2^l`$, using constants outside the range. Compose it with all projections so far and fix the two recursive blocks to top and bottom respectively. This gives a monotone test on the fresh leaf without added gates.
3. If the test separates that leaf it costs at least $M$. Otherwise the [two alternatives](proof.md#two-sided-promises-and-the-first-not) preserve a whole copy of $`T_l`$ and force this cut to zero or one throughout it. The interval for $r$ halves. The branch choices are fixed for the circuit and independent of the surviving input. After $j$ steps $r$ is constant. Write $y$ and $x$ for the projected bottom and top of the surviving leaf. They belong respectively to $V$ and $U$, and $`y\le x`$ because all substitutions preserve order. If $`t(y)\lt t(x)`$, some chosen threshold separates them, contradicting $r(y)=r(x)$. Since every projected word is between these two, **every NOT input and output is fixed even on off-promise words of this leaf**.
4. Cut all these NOTs at their fixed values. The separator on the surviving leaf is monotone and uses at most the original binary gate count. It costs at least $M$. Thus either a single cut or this remaining circuit gives the stated price. The proof uses the rank only to select one substitution. It charges no search for a branch and adds no comparison gates to the residual separator.

Merely counting distinct transcripts on one side also gives a sufficient bound by the displayed minimum. Counting strict intervals can improve both estimates simultaneously.

## A family with two cuts, every port essential and both sign ranges exponential

Use the four-regular, one-charge control. For weight $w$ write $`B_w=[|x|\ge w]`$. Let $R$ indicate containment of the raw Alice word with every edge address zero, an AND of $v$ ports. Let $L$ be the OR of the charged block and $`B_{8v}`$. For each of the $15(v-1)$ nonzero tuples outside the charged vertex, use a pair of NOTs with these inputs.

```math
g_i=B_{v+1}\land(L\lor x_i),\qquad
h_i=B_{12v}\lor(B_{v+1}\land R\land x_i).
```

All producers are monotone and share polynomial cost, for instance $`O(P^2)`$ by the prefix count construction. For any port $j$, choose a word of weight $v$ omitting $j$ but containing a charged port. Adding $j$ flips every $`g_i`$. Choose instead weight $12v-1$ omitting $j$ and all zero tuples, possible since $`15v-1\ge12v-1`$. Adding $j$ flips every $`h_i`$. Thus every producer has full support. All are zero on raw positives and on the zero negative, and all are one on the top positive and on the raw negative $z$ enabling every port outside the charged block (Bob's tables are all zero). Each therefore varies on both sides.

In any topological order of these gates let $a$ be the integer with every $`g_i`$ bit one and every $`h_i`$ bit zero. Every positive of weight greater than $v$ contains a charged port and so has transcript at least $a$. All other positives have transcript zero. Every negative of weight below $12v$ has transcript at most $a$ since a negative cannot contain the fixed positive row. All heavier negatives have the maximum transcript. Thus every strict interval meets $`\{a,a+1\}`$. Both sides attain $a$. Use the all-one-address row plus one extra nonzero tuple at a vertex for a positive, and any $8v$ enabled ports of $z$ for a negative. Pair the tie positive with the bottom negative, and the tie negative with the top positive. These comparable pairs give two disjoint intervals, so $d=2$.

Both transcript ranges are exponentially large. On positives add any nonempty subset of $2v$ fixed indexed ports to the all-zero-address row. The $`h_i`$ bits record that subset. On negatives take just a subset of size greater than $v$ among those same $2v$ indexed ports. These words lie below $z$, and $`g_i=x_i`$ there. For instance fixing $v+1$ of them present still permits $`2^{v-1}`$ choices. Hence the two-cut criterion uses only seven leaves where either image count alone would give no large leaf. All $30(v-1)$ physical NOT outputs are fixed at once. The total number of producer gates and NOTs is eventually below $M$ at this scale.

To use every NOT in an actual separator, start with the upward-closure DNF $F$ and let $p$ be the AND of all ports enabled by $z$. For each producer $u$ above replace the current output $F$ by $`(u\land F)\lor(\neg u\land(F\lor p))`$, sharing the old output. Each step preserves the output because $p$ implies $u$. Fixing any one NOT alone to zero loses a raw positive and fixing it to one accepts $z$. This deliberately expensive example separates the criteria. An arbitrary expensive producer cannot always be fixed. Negating the upward-closure DNF itself precludes a constant value on any restriction retaining both legal signs.

## Why comparability can change the bound exponentially

Use one NOT per port and let the input of gate $i$ be

```math
p_i=B_{8v+1}\lor(B_{8v}\land x_i).
```

Each producer again depends on every port. For a change at $j$, take $8v-1$ ones avoiding $j$, including $i$ when distinct. Turning on $j$ changes $`p_i`$ from zero to one. Each producer varies on both legal sides by the same extremes as above. The shared monotone computation has quadratic size.

Below weight $8v$ the transcript is zero. Above it the transcript is maximal. At that weight it is exactly the input in gate order. Comparable distinct words have different weights. Thus each strict interval from a comparable pair starts at zero or ends at the maximum. The two cuts at one and at the maximum suffice. Again all NOTs can be fixed on the same hard cube.

Dropping comparability would allow at least $`2^{2v}`$ disjoint intervals in one gate order. Put $2v$ nonzero-tuple ports at uncharged vertices first, then the zero tuple at the charged vertex. For **each** prefix, choose a positive of weight $8v$ including the all-zero-address row and a negative of that weight avoiding the charged block. These choices are possible independently of the prefix. The remaining $`15(v-1)-2v`$ nonzero tuples outside the charged block suffice for both completions. The negative is below $z$, and the extra charged bit orders the negative before the positive. In prefix order the intervals are disjoint. Each such pair is incomparable. The first prefix's positive paired with the bottom, and the last prefix's negative paired with the top, also show $d=2$ in this order. This distinguishes the criterion from a count based on the two ranges alone.

## Checks

The [finite replay](rank.py) tests 99,949 comparisons with arbitrary producer bits after the first mismatch. All 65,025 pairs of nonempty subsets of eight ranks give the same minimum by greedy selection and brute-force hitting sets. For $`K_5`$ it checks the essentiality witnesses for 80 ports and 120 NOTs. The indicated samples give 1,026 distinct positive transcripts and 389 negative ones, with two cuts. The arbitrary-interval test covers all 32,768 subfamilies on six ranks, including ties at consecutive endpoints. The second example checks every producer and input coordinate on the same graph and realizes 1,024 disjoint intervals when incomparability is allowed. The quantitative lower bound is asymptotic.

[Lean](Force.lean) proves the halving argument for an increasing natural-valued rank with cheap-cut failures and the endpoint implication for a nondecreasing transcript. The calculation of the hitting set, the price of the comparison and the example above are hand arguments. See [verification and comparison](verification.md).
