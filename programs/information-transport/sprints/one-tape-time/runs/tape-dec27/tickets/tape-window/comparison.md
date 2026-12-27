# Comparing the two December arguments on the same input

**Scope.** The [windows obligation](../../../../../../OBLIGATIONS.md) concerns time inferred from one catalogue comparison. Both proofs splice many pieces at once. The difference in their reported powers of the logarithm arises in how many input bits a donor can supply per work interval and what the proof pays for an interface.

## A common model without a threshold shift

Fix rational $`0\lt\mu\lt1`$, $`N=2^n`$ and $`S=\lfloor N^\mu\rfloor`$. For example $`\mu=1/1000`$ works eventually. Use the increasing binary address order, bit zero least significant, binary AND and OR, unary NOT, free input wires, free output choice and unrestricted fan-out. At all sufficiently large lengths use *exactly* the same YES set $Y$.

* Thistlethwaite allows no constant wires. Khanukov supplies both for free. In the latter circuit, propagate constants in topological order. At every gate retain a constant, an old wire or one new gate on nonconstant inputs. With $`n\ge1`$ and $`S\ge2`$ either constant output alone costs at most two gates by combining one input with its negation. The reverse inclusion is immediate. There is no uniform additive change to $S$ in this argument.
* Take one fixed finite-state local nondeterministic machine (deterministic included), separate read-only pausable one-way input with persistent end symbol and one initially zero binary work tape indexed by the naturals, left move at zero clipped. Both heads start at zero. Each step reads both symbols, writes the old work cell, moves the work head by at most one and advances the input by at most one. There is no length advice, oracle, reset or intermediate output. Acceptance means reaching a final state, including time spent after the last advance. Require a finite accepting path exactly for YES tables. An exact halting decider is a special case.
* To apply Thistlethwaite on the integer line, mark cell zero at initialization on an extra track and preserve its mark. Replace a left move there by stay. This costs one stationary step, a fixed alphabet and fixed control. Use his **length-local master lemma** and sources, so no assumption about tiny exceptional lengths is needed. Conversely a fixed two-sided alphabet can be folded onto pairs of tracks for $i$ and $`-i-1`$, $`i\ge0`$, with a sign bit in control and a marked origin. Encode each pair and mark in constant-length binary cells with blank code all zero. Read, rewrite and reposition in boundedly many microsteps with one input advance at most, accepting only at a simulated boundary. This preserves asymptotic bounds. Finite time constants below refer to the original model of each source.

Eventually $`n\ge8`$, the state count is at most $N$ and $`2^{21}n^3\le S\le N/(64n)`$ since both $`2^{\mu n}`$ and $`2^{(1-\mu)n}`$ dominate polynomials. Each lower bound chooses some YES word at each such length and applies to **every accepting path on that word**. The words need not coincide.

## Thistlethwaite

[Version 1, 12 December 2026](https://doi.org/10.5281/zenodo.25138444), [source §§2–5](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L76-L248), Git blob `0faa1f386ba3042215ed6a8fefe8c2e1b350745c`. Pick one short accepting run for each source entry and add a scan costing at most $N+2$. Write $`T_*`$ for the augmented budget. For a shifted tiling of width $r$ the mean of the crossing count $X$ is at most $`T_*/r`$ for one common shift. Each unit move crosses for just one shift. On each run at most $X$ blocks of $B$ input bits split, counting all observations of a block including stalls. Cut a tile before it owns another group of $k$ intact blocks. Put $`m=\lfloor N/B\rfloor`$ and $`D=\lfloor m/k\rfloor`$. There are at most $D$ internal cuts.

Match endpoint data, crossing times, states and heads, split block values, and adjacent tile snapshots. The active donor determines the transition. At a switch the other side agrees on the next public configuration. At a cut the tile contents agree. Each intact block has one owner. Split blocks and zero tail stay fixed. Thus the product of the numbers of **distinct** attainable tuples on the local record fibres is at most $`|Y|`$ by injection into accepted words, even though the donors come from correlated inputs.

With $g$ bits per cell, $h$ an upper bound on log catalogue size, overhead $A$ per slot including indexing and slack, and $F$ bits per crossing entry, the paper's Kraft and averaging argument gives, with upward rounding of $h$,

```math
Bm\le 1+\lceil h\rceil+(1+D)A+2grD+
        \big(B+A+2(1+F)\big)T_*/r .
```

The $B$ loss covers each split block and each crossing is logged at both ends. A projection onto a fixed set $J$ of at most $k$ blocks with min-entropy slack $`c_0`$ bounds each record frequency by the number of available tuples times $`2^{c_0-B|J|}`$ when $J$ is exactly the owned set. Coding even the location of present slots permits averaging these bounds with adaptive ownership. For $`B=\Theta(n)`$, $`r=\lfloor kB/(16g)\rfloor`$ and fixed machine and slack, $`A,F=O(n)`$. The master lemma yields order $Nk$. Theorem 1 uses $`k=\Theta(S/n^2)`$. Theorem 2 reaches $`k=\Theta_\mu(S)`$ with the external premise of binary multiplication tensor rank at most $8B$ in degrees $`B=2\cdot3^j`$ for every nonnegative $j$. The manuscript argues this premise on paper. The reported Lean coverage of the stronger result assumes it.

## Khanukov

[v1.0.1, 14 December 2026](https://doi.org/10.5281/zenodo.25208675), [source §§2–4 and 6–9](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L267), Git blob `344b1afca9f7deb42488990ad34f6f091402b4ce`. Extend a chosen fast acceptance to $T=L+N$ steps at budget $L$ by advancing in a final state, saturating at the end. Use a separate shift per path, stored in the record. For width $b$ there are at most $`U=\lfloor T/b\rfloor`$ spatial crossings. Recolor a region after every $k$ consumptions there, at most $`V=\lfloor N/k\rfloor`$ changes in total. A consumption is an advance below $N$. The consumption sets partition the word.

A color records the times of entering or leaving the active task, with next state, head, cursor **and symbol**, and its region contents at ownership changes. Matching port times and cursors fixes the set of consumed positions. If their consumption times differ, no port can fall between them because the two cursors would disagree there. For stalls, propagate agreement backwards from the next advance or the end. At a donor switch use the recorded next symbol. Marks preserve stored bits. This permits independent tuple choices and a single catalogue comparison.

For $u$ ports and $v$ marks the record price is $`m=3W+5Wu+(W+b)v`$ at field width $W$. The sums of $u,v$ are bounded by $`2(U+V),2V`$ respectively. For nonempty projections charge another $3W+d$ per record. The total upper bound is

```math
6W+d+2(11W+d)(U+V)+2(W+b)V .
```

For each cheap record with consumed set $J$ and tuple set $D$, the **unconditioned** chance of a fast occurrence is at most $`|D|2^{-|J|}`$. Only $`m\lt|J|`$ needs this test. With $W=3n$, $k=16b$ and row width $`P=2^{\lfloor\log_2 n\rfloor}`$, such a record meets at most $`|J|/P+u+1\le 32b/P`$ rows. Every incomplete row it touches is accounted for by a port or the final cursor. For $`r=\lfloor S/(64n^2)\rfloor`$, $`g=\lfloor\log_2 r\rfloor`$, $K=gr$ and $`b=\lfloor KP/32\rfloor`$, the packed source is uniform on $K$ rows. Here $g$ denotes the packing parameter. A union bound over colors, prices and deficient records with $d=n$ gives fast mass at most $1/N$ for each sound machine at $`L=\lfloor Nb/(4096n)\rfloor`$. Completeness then gives Theorem 1,

```math
2^{28}n^2t\gt NS\lfloor\log_2 S\rfloor ,
```

hence $`\Omega_\mu(NS/n)`$. The source precedes the machine. The bad seeds may depend on it. This uses neither uniformity on arbitrary $KP$ bits nor a common exceptional set.

## Comparison boundary

Both are external preprints. I read their versioned statements, proof arguments and machine and circuit definitions. I did not rebuild either formalization. Their shared operation is the simultaneous product with a single catalogue debit. Thistlethwaite's [research note, firewall 1](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L43-L53) already limits $`kB-c_0`$ by log catalogue size for a uniformity requirement. The remaining structural question is what an arbitrary selection of overlapping projections and charged interfaces can force **without** a global independence parameter.

## Later version and attribution

After the initial comparison I found [Khanukov v1.0.2, §10](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L274-L303), also dated 14 December, source blob `6ef648a7597526e371b13fb6f9992fd03b0f7321`. **That version already gives the comparison with Thistlethwaite**, including the origin mark, elimination of free constants, exceptional lengths and the external rank assumption. Its lines 58–273 agree with lines 57–272 in the v1.0.1 TeX source. The [verification paragraph](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L332-L335) reports the same Lean proof. The scope comparison is prior work. The separate claim here is the [schedule ceiling](ceiling.md) for a specified pricing rule.
