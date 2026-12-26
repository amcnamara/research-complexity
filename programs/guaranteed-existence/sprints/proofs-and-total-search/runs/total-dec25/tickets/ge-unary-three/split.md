# Exact three-literal clauses via randomized completion

**Simulation candidate.** There are CNFs with exactly three distinct variables per clause, at most 336 occurrences per variable, a degree-at-most-13 integer proof of polynomial binary size and minimum unary mass $`2^{\Theta(N^{1/3})}`$ at unrestricted degree. Here $N$ counts all variables including the split bits. This note proves the bounded-occurrence step and a general restriction lemma.

The model is [the program ledger](../../../../../../STRATEGY.md). A proof sums weighted indicators of clause violations refined by arbitrary extra literals, of either sign, to one on **all** Boolean assignments. Collapse repeated literals, drop contradictions and merge identical cubes, retaining any one eligible source. Let $S$ be the number of surviving terms, $L$ their total absolute weight and degree the full width including the source. Input and auxiliary bits of the formula are treated alike. No proof extensions are allowed. A lower bound after this normalization also holds before it.

## Raw input and dependence on the count calculation

Use the cut version of [Shorter count chains](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867`, **before** XOR, using just the shrinking arm of [the core](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d`. Write $`n\ge512`$ and $`q=\lfloor n/8\rfloor`$. Here are the premises used and their derivation.

For $`1\le i\le n`$ take $2n$ fresh activity bits with sum $`C_i`$, taking $`C_0=n+1`$ constant ones. A link matches two lists of ports. Link $`C_{i-1}+n`$ on the left to $`2C_i`$ on the right, duplicating each activity as two separate ports, and finally $`C_n`$ to $n$ ones. A port $p$ with activity $`X_p`$ has a private cut with endpoints $`X_p,0`$ and one step per opposite port. Forbid each ascent and all complete local patterns where opposite ends of a pair disagree on whether their corresponding steps are descents. Simplify constants. There are $`\Theta(n^3)`$ raw variables and $`O(n^3)`$ clauses of width at most four.

A cut bit occurs at two steps. An activity appears at the first step of at most **three** ports, two as a right activity and one as a left activity. Each step uses at most one ascent and six mismatch patterns, since just one of four two-bit words descends. Thus raw occurrence is at most $`\Delta=21`$. This is specific to cut bits. An address bit tested at many slots would require a separate analysis.

At every port, descents minus ascents sum to its activity. For each pair expand the difference of its descent indicators as signed mismatch patterns. Add ascents with sign minus on the left, plus on the right. This realizes every parenthesis below by signed bare violations, even on arbitrary cut words.

```math
1=\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n). \qquad (1)
```

The raw lower bound needed here is that every real proof of degree at most $q$ costs $`L\ge2^{\lfloor n/2\rfloor}`$. To see the constants, use the signed law of the two pinned calculations.

* Independent activity layers have all-one moments $`(z_i)_{\underline j}/(2n)_{\underline j}`$ on $j$ specified bits, with $`z_i=n+2^{-i}`$ and falling factorials. The moment of $u$ specified ones and $v$ specified zeros is $`(z_i)_{\underline u}(2n-z_i)_{\underline v}/(2n)_{\underline{u+v}}`$ by inclusion-exclusion. These are probability marginals through $n$ bits. Against a monomial touching fewer than $2n$ bits in a layer, multiplying by the layer sum acts as $`z_i`$ by the successive-moment recurrence.
* Given the activities use independent signed link laws with inclusion weight $`1/(H)_{\underline j}`$ for $`j\le q+1`$ compatible edges on active ports, zero for all other nonempty requirements. Here $H$ is the formal left total. Finite inclusion-exclusion gives normalized measures supported on partial matchings. Put each matched port's descent at its partner, each unmatched active port's at the first slot, and keep inactive cuts zero. Ascents vanish. With latent edge bits $`e_{pv}`$, the descent to $v$ equals $`e_{pv}`$ plus the unmatched activity $`R_p=X_p-\sum_v e_{pv}`$ if $v$ is first.
* For a test $M$ consisting of at most $q$ activity literals and $`s\le q`$ required edges, write $j$ for the number in the current link. If $p$ is used then $`M R_p=0`$. Otherwise with $K$ the opposite formal total, the signed expectation satisfies $`\mu[M R_p]=(H-K)\mu[M X_p]/(H-j)`$. Appending an edge costs the two endpoint activities divided by $H-j$, summing over the free opposite ports replaces the total by $K-j$, and $`3q+1\le n`$ suffices for the activity estimate. Only the terminal left can have $`H-K\ne0`$, there equal to $`2^{-n}`$. Hence $`|\mu[M R_p]|\le2^{-n}(2/n)^s`$.
* Group a raw cube's internal cut tests by port. Each is a Boolean function $f$ of the partner slot, using slot zero for the first position or an unmatched port. Against an existing edge monomial an already matched port contributes a constant. Otherwise use $`f(0)+\sum_v(f(v)-f(0))e_{pv}`$ over unused opposite ports. At the price $`(2/n)^s`$ per monomial each port increases the total absolute price by at most $1+4n(2/n)=9$. A mismatch source fixes both descents, so multiplying its refinement by their difference changes at most its sign. The common edge cancels and at most one unmatched defect contributes. A refinement of width at most $q$ therefore has absolute evaluation at most $`9^q2^{-n}\le2^{-\lfloor n/2\rfloor}`$. Apply the signed test to the proof.

This lower bound needs no statement about the mass of a proof above degree $q$. The remaining task is to keep **every** term of a short replacement within this test after restriction.

## A split and its upper bound on arbitrary assignments

Replace each raw bit by the XOR of a distinct pair. Replace a raw violation of width $r$ by all $`2^r`$ words of width $w=2r$ giving its required parities. Order the positions by pairs. For one word, a position is called true if it differs from the word, so that the lifted clause is satisfied. When $w=2$ pad by a private bit with both assignments, obtaining two three-literal clauses.

For $`w\ge4`$ take $a=w-2$ blocks of positions. Group the first two and the last two, with singletons between. Give this word fresh internal bits $`z_1,\ldots,z_{a-1}`$ and use $`z_0=1,z_a=0`$. Forbid, for each $`1\le j\le a`$,

```math
z_{j-1}=1,\qquad z_j=0,\qquad
\text{every position in block }j\text{ agrees with the word}. \qquad (2)
```

After simplifying constants this fixes exactly three bits in every case. On an arbitrary assignment to the new bits the original word indicator equals the sum over $j$ of its product with

```math
[z_1=\cdots=z_{j-1}=1]\,[z_j=0].
```

This partitions the event by the **first** zero. Each product extends (2), at width at most $`2w-3\le13`$. The identity is valid with any number of later changes. The pad case uses both patterns. Applying this expansion to (1) costs a constant factor in unmerged term count and mass. The new bits have occurrence two, and a parity bit occurs in at most $`\Delta\max(16,2\cdot2)=336`$ clauses. There are $`N=\Theta(n^3)`$ variables and $`O(n^3)`$ clauses and unmerged proof terms.

## Restriction lemma for all mixed tests

For any raw formula of nonempty clauses of width at most four and occurrence at most $`\Delta`$, set $`B=2+80\Delta`$. Suppose every real raw proof at degree at most $q$ costs at least $A$. For the three-literal construction above, **any** real identity, at **any degree**, satisfies

```math
S\ge(4/3)^{q/(16B)}
\qquad\text{or}\qquad
L\ge A\,2^{-q}. \qquad (3)
```

First choose in each parity pair one uniform coordinate to pin to a fair bit. The other coordinate is the raw bit XOR this pin. All choices are independent across raw variables. For each split word independently choose forward or backward fairly. On every raw assignment select the first block in that direction with a true position. If none exists use block one. For a selected block $j$, set $`z_i=[i\lt j]`$. For a pad use an independent fair constant.

This defines a substitution of Boolean **functions** of the raw inputs. Exactly one boundary falls. When a split violation holds under this substitution, no block has a true position and the entire lifted word is present. So its raw source is violated. The same implication holds for padding. This property is one reason for using a completion that works simultaneously on all assignments.

For each output bit and either prescribed value the random substitution makes the bit constantly opposite to that value with probability at least $1/4$.

* A parity bit itself is pinned oppositely with probability $1/4$. A pad has probability $1/2$.
* For every internal split bit the first block contains a full pair, so one position there is pinned and differs from the word with probability $1/2$. Together with forward choice this gives probability $1/4$ of selecting block one on **all** raw inputs, setting all split bits to zero. The last block and backward choice give the same bound for one.

Merely introducing a deterministic XOR output as an input to a clause gadget would fail this test. After the pinning it is identically the **raw variable** and either of its literals can survive with probability one. This is an obstruction to that restriction argument alone.

Associate to each parity coordinate its one raw variable, and to every split bit or pad all raw variables of its source. These sets are nonempty and have size at most four. A raw variable occurs in at most $B$ such sets, counting two parity coordinates and at most $`16\cdot5`$ new bits per raw occurrence. Two disjoint sets use independent pins and independent word or pad coins, even if their clauses share other features of the construction.

Fix any noncontradictory term of width $t$ after collapsing repetitions. Choose a maximal collection of its bits with disjoint associated sets. It has size at least $t/(4B)$ since the union covers every remaining set by intersection. For the term to survive as a nonzero function, none of those independent bits can have been forced oppositely. This has probability at most $`(3/4)^{t/(4B)}`$. The sets can include bits from many different split clauses.

If $`S\lt(4/3)^{q/(16B)}`$, the union bound gives a choice killing every term of width greater than $q/4$. Every remaining term is a Boolean function of at most $q$ raw bits. Expand it into the full assignments of those bits at which it is one. Each assignment cube extends a violated raw clause by the source implication above, since the associated sets of the three source bits together include the entire raw source. This costs at most $`2^q`$ terms per survivor. Substitution preserved pointwise equality on the whole cube, so $`2^q L\ge A`$, proving (3).

For the short cut chains take $`A=2^{\lfloor n/2\rfloor}`$ and $`\Delta=21`$. Since $`L\ge S`$ over the integers, (3) gives $`2^{\Omega(n)}`$ unary mass at all degrees, matching $`O(n^3 2^n)`$ up to constants in the exponent by unit expansion of the binary witness. The latter uses $O(n)$ bits per coefficient including sign and possible merging, with $`O(\log n)`$ bits for the literals and source per term. Thus $`O(n^4)`$ proof bits and $`O(n^3\log n)`$ indexed formula bits suffice, constructible in polynomial time.

Formal Boolean and complement side terms vanish upon evaluation at all degrees. For the upper bound start from cubes with distinct variables, replace barred literals by their complements one at a time and save each multiple of the complement equation. Multilinear uniqueness gives a formal identity. The expansion tree costs a factor at most $`2^{13}`$ in unmerged mass and coefficient bits, still at degree at most 13. No such factor is applied to an arbitrary-degree lower-bound target.

## Control with copying before XOR

Alternatively give each occurrence a fresh raw variable and enforce agreement along a path per original variable with the two directed implications per edge. Occurrence is at most five. Restrict all copies to agree to recover the raw lower bound. For the binary proof use the first copy as representative. Replace the bits of each old cube one at a time by their designated occurrences. Each difference is a product of at most three untouched tests with a signed difference of two copies. Along the path use $u-v=u(1-v)-v(1-u)$ on each edge, giving refinements of equality violations of width at most five. This takes constant work per term here since each path has length at most 20. The proof holds also on inconsistent copies.

Then apply the construction to the copied clauses. In the binary proof lift each added test into its parity patterns. Only the designated source of a term needs the first-zero expansion. For a raw term of width at most five and source of width at most four this uses at most $`2\cdot5+5=15`$ bits, including split bits. The lower bound follows from (3) with $`\Delta=5`$, and parity occurrence is at most $`16+4\cdot4=32`$, since each copy serves just one original occurrence. This variant preserves the same asymptotic costs.

## Checks

[split.py](split.py) expands the raw identity and pre-copy path corrections for $n=1,2,3$. It constructs all clauses and binary terms of the direct transformation, checks source containment, and tests the whole transformed list by multilinear expansion at $n=1$ and on seeded assignments at all three sizes. The split identities are also checked on all 8,744 local assignments for widths two through eight in steps of two. For the 680 restrictions it tests every raw assignment and the frequency of both constant values for every output bit. Checking the zero word suffices locally by coordinate flips, which translate the raw parity and preserve the distribution of the pins.

[Split.lean](Split.lean) proves the disjoint support count and the two switch index properties. The only axioms printed by Lean 4.19.0 at trust zero are `propext`, `Classical.choice` and `Quot.sound`. The signed test, probability argument and application to all formulas are hand proofs. Run from here.

```sh
python3 -B split.py
file="$PWD/Split.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
