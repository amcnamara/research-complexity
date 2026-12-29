# Changes forced by exact projection

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

A verifier sees simultaneous binary names and a proposed address. If each auxiliary bit in some valid placement depends on few low digits, many such bits are necessary. The test uses ordinary locality-two inputs with a unique sink, even with the same colour throughout. A related bound prices a full-word sorting trace including its switch flags. These are **placement restrictions**. The signed threshold alone can discard the information used here.

## A bound for fixed wiring

Take $p$ rows and $`1\le k\le O(\log p)`$ independent digits per row, $`n=pk`$. Logs are binary. The public input consists of $`z\in\{0,1\}^{p\times k}`$ in fixed literal slots, together with arbitrary controls determined by a permutation $`\pi`$ of the rows. The verifier takes a supplied string with distinguished bits $Y$. For every $`\pi,z`$ there is an accepting string, and **every** accepting string satisfies

```math
Y_{\pi(i)}=\bigoplus_{h=1}^k z_{ih}\qquad(1\le i\le p).
```

One can append these bits and test a computed projection by equality if its cost fits the budget. Charge the whole test to one fixed circuit of constant AND and OR depth $d$ with signed wires and $`W\le p\log^c p`$ predecessor and output ports, counting repetitions. Constants in this note can absorb a fixed factor in the wire bound. Gates may be shared and controls may vary arbitrarily with $`\pi`$ at fixed pins. Gates and wires cannot be chosen after seeing $`\pi`$. No algorithm for finding a successful string is assumed.

Group terminals in fixed sites. Each public digit and each $Y$ bit has a separate site. Other sites may be bits or entire fields. Ignore sites never read. Suppose we can choose one successful placement for each $`\pi,z`$ as follows.

* A selector $`u=u(\pi,z)`$ picks a collection of functions for all sites. Arbitrary dependence on $`\pi`$ is free. For fixed $`\pi,u`$ each site is a function of at most $`\log^a p`$ digits of $z$, for a fixed $`a\ge1`$ (allow a constant factor). Each prescribed function is defined on the whole cube. Require the prescribed $Y$ bits to be the true parities throughout, which can always be arranged. No other validity away from the selected input is needed.
* Measure $`H=H(u\mid\pi)`$ under the uniform independent permutation and cube. Ordinary placements with no selection have $`H=0`$. One may also freeze any collection of nonlocal sites by putting their values into $u$ and charging their joint conditional entropy.

At $`\pi,z`$ flip each digit separately and recompute sites with **the same** $`\pi,u`$. Write $`D_{ih}`$ for the set of sites changing under the flip at $`(i,h)`$ and $`C=\sum_{i,h}|D_{ih}|`$. Put $`B=a(d+3)`$, increasing $d$ if necessary to include a final unary acceptance gate. There is a fixed $`\eta\gt0`$ such that if $`H\le \eta n/\log^B p`$ then

```math
\mathbb E_{\pi,z} C=\Omega\left(\frac{pk\log p}{\log\log p}\right). \qquad (1)
```

If $`H=o(n/\log^B p)`$, the same lower bound holds with probability tending to one. Without selection this counts actual changes of the chosen addresses under single flips. With selection it is a bound on the chosen **functions**, with the selector frozen, so one must use it accordingly.

## Large gates and exceptional directions

Mark every gate of fan-in greater than $`T=\lceil\log^A p\rceil`$, and the acceptance gate. Take $`A\gt B+c+3`$. At most $`r=1+W/T`$ gates are marked. At each mark, record the first controlling port in a fixed order (true for OR and false for AND), or null if none exists. Let $R$ be the joint record at the chosen placement.

Fix $`\pi`$. For any fixed selector value and proposed record consider the predicate on $z$ that the prescribed functions give exactly this record. A null entry requires every port to be noncontrolling. A specified first port must control and all earlier ones must fail to control. Thus the predicate is one conjunction of signed port tests. Substituting a DNF and its dual for each terminal polarity and duplicating gate polarities as needed gives depth at most $`d+3`$ and size $S$ with $`\log S=O(\log^a p)`$. This expansion is used solely to bound sensitivity. All support graphs below use the original paid wires.

Use [Rossman, *Criticality and Decision Tree Size of AC0*, 21 June 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6) as an external premise. For each such predicate under independent free probability $`\delta=\Omega(1/\log^B p)`$ and fair fixed values, the minimum restricted decision-tree depth $L$ satisfies $`\Pr[L\ge t]\le e^{-t}`$ for positive integral $t$. Choose one sufficiently small common $`\delta`$, permissible by further restriction. In particular $`\mathbb E 2^L\le 1+1/(e-2)\lt3`$.

For clarity, apply the [selected predicate argument](../bit-short-address/entropy.md#selecting-a-sensitive-predicate) to $`J=(u,R)`$. Draw $z$ first, choose $J$, then hide the free positions independently. Every hidden sensitive position of the selected predicate has to be read on the tree path at $z$, since a flip there would otherwise follow the same path. For an index of probability $`q_j\gt0`$, the conditional exponential moment of its depth is at most $`3/q_j`$. Jensen and averaging conditional on $`\pi`$ bound the expected number of directions changing the joint record, with the chosen functions held fixed. Averaging also over $`\pi`$, this gives at most

```math
\delta^{-1}\bigl(H+r\lceil\log(W+1)\rceil+\log 3\bigr).
```

The bound is $`o(n)`$ in the little-oh regime and at most $`n/16`$ for small enough $`\eta`$ and large $p$ otherwise. Call the other directions good. The selected string can be highly atypical. Applying an average sensitivity bound to a predicate selected after seeing the input without accounting for that selection would leave a gap.

## A necessary path

Build a fixed undirected graph on sites. For each **individual input port** of each marked gate, trace its cone back to terminals, stopping on reaching any earlier marked gate. Make all sites reached at this port a clique. Each cone sees at most $`T^d`$ sites, so there are at most $`WT^{2d}`$ edges. Use the physical cones even when some pins happen to be constant for a particular permutation.

For a good direction $`(i,h)`$ the graph induced on $`D_{ih}`$ connects the public digit to $`Y_{\pi(i)}`$. To prove this take the original and flipped assignments of all terminals using the same selector. In the original assignment replace just the sites in the component of the public digit by their flipped values.

Induct over marked gates. Earlier marked outputs are unchanged. At an individual port, all changed sites in its cone are in one clique, so either all or none of those changes have been made. The port therefore agrees with one of its two evaluations. A common controlling port still controls, and a common null record leaves every port noncontrolling. This proves the induction and preserves acceptance. Only the one public digit has flipped. If the destination were outside the component, its old report would violate soundness. This applies even to an invalid encoding assembled from different strings. Equal gate outputs alone would be insufficient, as the OR on $`10`$ and $`01`$ permits the hybrid $`00`$.

[Cut.lean](Cut.lean) formalizes this step with abstract port supports and dependencies on earlier marks. A controlling input to AND is represented in negative polarity, a controlling input to OR in positive polarity. `one_side`, `preserve` and `must_connect` check with Lean 4.19.0, `--trust=0 -DwarningAsError=true`, and report `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretation, external restriction estimate, counting and applications are hand arguments.

## Counting at the physical wire budget

Fix a column $h$. For each good row choose a simple path as above. Each internal site occurs on at most $`O(\log^a p)`$ such paths, because a visit requires the corresponding digit to change the site. Public digits and reports can appear only as their own endpoints within this column. In a fixed graph, replace every internal site by that many copies and every edge by the complete bipartite set between its endpoint classes. Singleton input and report vertices keep their names. The enlarged graph still has at most $`E=p\log^{O(1)}p`$ edges. Assign distinct copies to the visits at each site. Now the paths are vertex disjoint. The edge set alone gives their paired endpoints, without any decoding information about the selector, values or permutation.

Suppose at least $`p/2`$ rows are good and $`\sum_i |D_{ih}|\le l=\lfloor\alpha p\log p/\log\log p\rfloor`$. The union uses at most $l$ edges. The number of possible unions is at most

```math
\sum_{j=0}^l\binom{E}{j}
\le\binom{E+l}{l}
\le\left(\frac{e(E+l)}{l}\right)^l .
```

The first inequality pads with a canonical subset of $l$ fresh positions. Each union leaves at most $`\lfloor p/2\rfloor!`$ completions of the permutation. The log of the display is at most $`O(\alpha p\log p)`$ for sufficiently large $p$ with the leading constant independent of fixed $`\alpha\in(0,1)`$. Meanwhile $`\log(p!/\lfloor p/2\rfloor!)=(1/2+o(1))p\log p`$. Taking $`\alpha`$ small and allowing all $k$ choices of column excludes all but a $`2^{-\Omega(p\log p)}`$ fraction of permutations from having even one such cheap column for **any** word and selector.

By Markov, fewer than $`n/4`$ directions are bad with probability at least $`3/4`$, tending to one when the expected fraction vanishes. Then at least half the columns have at least half their rows good. Outside the exceptional permutations these columns each cost more than $l$. This proves (1). The counting gives a bound on visits through sites, even when a whole word and all its bit ports are treated as a single site.

## An actual endpoint with many independent low digits

Use the [printed two-pin model](../bit-linear-address/address.md#model). Take $`p=2^k`$ the largest power of two at most $`m/4`$, for large $m$. The following is a short variant of the [uncut clock](../bit-linear-address/address.md#independent-digits-in-a-colour). The colour at physical position zero is constant zero. Use positions one through four for clock bits $`t_0,\ldots,t_3`$. Use three data levels, numbered from zero.

* At $`p+j`$ write the constant parity of the $k$ low digits of $j$, for $`0\le j\lt p`$.
* At $`2p+i`$ copy the bit at $`p+a_i`$, where $`a_i`$ has independent digits $`z_{ih}`$. One aligned name gives each row of digits in fixed slots.
* At $`3p+\pi(i)`$ copy the bit at $`2p+i`$. These printed names depend only on $`\pi`$. Rows and reports here use zero-based indices.

These are the simultaneous data updates of $S$. It writes clocks $`(1,t_0,t_1t_0,t_2t_1)`$. The backward proposal $P$ writes $`(t_1,t_2,t_3,0)`$ and returns each bit at level $j$ multiplied by $`t_{j+1}`$. Everything unused writes zero. Each rule has at most two inputs. All name slots, including dummies, are fixed in position. Repeated names are allowed.

In a mutual tail $`P(S(x))=x`$ forces the clocks to be a prefix of at most three ones. At each level $j$ the stored datum equals $`t_j`$ times its update, forcing correct evaluation for levels below the prefix length and zero elsewhere. Conversely these four tails advance to the next prefix with the indicated data, since inactive copies take zero to zero. Thus there is a single path of four edges, $`P(0)=0`$, and a unique noninitial sink. The final level gives exactly the reports above. In the entire endpoint, each single flip changes only one row and one report. This family has $`\Theta(m\log m)`$ live printed bits even with the answer colour fixed.

Suppose some full face exists on every such input and every full face projects exactly to the endpoint. With width $`O(m\log m)`$ we can take a supplied least corner and triangle type, check range and three labels, and compare to a supplied endpoint in fixed depth and $`m\log^{O(1)}m`$ wires for the [fixed projection](../bit-fixed-depth/expanded.md) or any projection within that cost. For binary coordinates use the [dyadic prefixes](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) for increments and a prefix comparison against the complemented coordinate for the dyadic hypotenuse (or ordinary generate and propagate carries). Test the upper triangle with the extra unit of clearance. All copies of descriptions and addresses count. Use the selected face encoding as auxiliary sites, one per bit. Prescribe any copies of endpoint bits by their correct functions on the entire cube, even away from the chosen selector. The separately supplied endpoint, a bounded number of such copies and the public digits contribute only $`O(pk)`$ changes in total. Therefore for $b$ other supplied bits depending on at most $`s\le O(\log^a p)`$ digits each at fixed selector, under the entropy budget above,

```math
bs=\Omega\left(\frac{m\log^2 m}{\log\log m}\right). \qquad (2)
```

In particular the proposed logarithmic factor in width requires support at least of order $`\log m/\log\log m`$ or a violation of the placement assumptions. The actual average number of affected auxiliary bits per flip must itself grow as $`\Omega(\log m/\log\log m)`$ without selection. Duplicating coordinate fields costs their full length. For a stronger verifier where the projected endpoint is supplied separately the same proof already gives (2).

**Scope.** Arbitrary encodings can mix many low digits. The proof uses small supports for the chosen sites, or their conditional versions after a low-entropy choice. Outputting only the common bit is trivial on this family. In particular there is no inference from (2) to a general signed threshold lower bound. The [earlier unconditional bound at fixed depth](../bit-linear-address/address.md) uses a different family with varying colour.
