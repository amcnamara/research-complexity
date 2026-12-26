# Which qualitative promises can be added to an unspecified separation?

**Candidate reduction for the attribution comparison.** Start with any contradiction $F$ on its used variables, with $m$ literal occurrences, and a pointwise integer identity of $k$ terms and degree $D$. Drop tautologies and repeated literals before counting. Exclude an empty clause, which gives one unit. Use the costs $S,L,U$ of [the integral correction](rounding.md). All variables introduced below belong to the new input. The proof language is unchanged.

I construct an exact three-literal CNF $G$ with $`\Theta(m)`$ variables and clauses and the following properties on **one formula**.

* A signed integer list has $`O(km)`$ terms, degree at most $D+6$ and coefficients copied up to sign. Label costs are logarithmic in $m$ per literal and source. The upper list can be printed in polynomial time from the original data.
* Resolution has width at most six and $`O(m)`$ steps. Unary Sherali–Adams has degree at most 13 and $`O(m)`$ units including slack.
* For absolute positive constants $c,C$ and large enough $m$, every unary proof of $T$ units satisfies
```math
 T\ge 2^{c\sqrt m}
 \qquad\text{or}\qquad U(F)\le (k+1)^2(T+1)^C. \qquad (1)
```

In particular the [reported separation](sources.md#what-is-proved-and-what-is-reported), **if assumed**, yields a qualitative separation with these simultaneous easiness conditions. One needs the additional arguments here. The communication gives no known bound on $D$ or explicit family. This construction makes no particular claim about its undisclosed witnesses.

## Protecting just the new bits

For a clause with falsification pattern $`R=r_1\cdots r_b`$ in literal notation add private bits $`y_0,\ldots,y_b`$. Forbid
```math
 1-y_0,\qquad y_b,\qquad
 y_{i-1}(1-y_i)r_i,\qquad (1-y_{i-1})y_i\quad(1\le i\le b).
```
For each old term $W$ with this source use the pointwise identity
```math
 W=W(1-y_0)+Wy_b+
 \sum_{i=1}^b W\big(y_{i-1}(1-y_i)r_i-(1-y_{i-1})y_i\big).
```
It telescopes since $`Wr_i=W`$. This pays for inputs with arbitrarily many changes of direction. Replace only the $y$ bits by XORs of private pairs, forbidding every full preimage of each violation. A word has width two, four or five. In width five place the old literal **between** the two pairs. Leaving old variables unchanged avoids a factor $`2^D`$ and leaves room for old variables of unbounded occurrence.

Apply [the split of UNARY](../ge-unary-three/split.md#a-split-and-its-upper-bound-on-arbitrary-assignments) at `f77a99d1d9875b277c90ed14b034949909bc30ad`. For width two use the two extensions with a private pad bit. Otherwise keep the first and last pairs as blocks, and give each intervening bit its own block. For $j$ from 1 to the number $b'$ of blocks, forbid agreement in block $j$ together with $`z_{j-1}=1,z_j=0`$, with $`z_0=1,z_{b'}=0`$ and private internal bits for each word. This produces exact triples on distinct inputs. Each old violation word partitions by the first zero in this sequence, so it lifts on arbitrary inputs at constant cost and with at most four pair coordinates and two extra internal bits on top of $W$.

## Adding separate upper witnesses

Adjoin the optional link $B$ and the pyramid $P$ on disjoint raw inputs from [the width-eight product](../ge-synth-simultaneous/product.md#one-formula) at `0678f4e969e162e882d25e0ae2932376702c2740`, using size parameter $`a=\max(32,\lceil\sqrt m\rceil)`$. Lift both with pairs and use the same split with the pairs consecutive. There are $`O(a^2)`$ new bits and clauses. The integer proof ignores them.

* In $B$ the signed unit violation sum gives $`(a+1)-\sum_v x_v=1+\sum_v(1-x_v)`$. Each slack literal requires two parity words. Partition only violation terms by the first zero or pad. A word of width at most eight adds at most five bits. Moving negative terms to slack if needed keeps the same total number of unit uses. For formal twins, expanding complements with saved axiom multiples at this bounded degree costs a constant per term.
* Recover each lifted $P$ clause by resolving along its split sequence, or resolving the two pads. The widths stay at most six. Use the lifted Resolution proof deriving both false-pattern prohibitions for each vertex and contradicting the opposite apex requirement. The work is constant per vertex.

The binary degree bound above is for pointwise terms. To convert a growing-degree list to formal twins with polynomial overhead use [BFS, Theorem 3.4](https://arxiv.org/pdf/2612.37676v1#page=12), giving degree $`O(D+1)`$. Charge polynomial bit cost in the full input and binary proof. Exponential expansion in that degree would be unjustified.

## Pulling arbitrary real replacements back to the old formula

Fix a finite real identity on $G$ with merged support $S$ and mass $L$. After seeing the entire support choose a single substitution into functions of the old variables and the raw $B,P$ variables. For each old clause set
```math
 y_i=\prod_{j=1}^i r_j .
```
Only the last endpoint $y_b$ can now fail, and it equals the old violation $R$.

Use the following version of [the split restriction](../ge-unary-three/split.md#restriction-lemma-for-all-mixed-tests).

1. For each pair pin a random one of its coordinates to a fair bit and set the other so that parity equals the indicated function. Choose each pad fairly. For every split word choose a fair direction independently. Put a single falling boundary at the first block with a mismatching position seen in that direction, using block one if there is none. Thus a substituted violation implies the whole preimage word.
2. For any prescribed new literal there is probability at least $1/4$ that it is constantly false. For a split bit, the end pair has a pinned disagreement with probability $1/2$. Reading from that end forces all split bits to the corresponding extreme. This uses a full pair at **both** ends.
3. Associate to a new bit the pair indices in its word, or just its own index for a coordinate. Each set has size at most four. An index occurs in fewer than 2000 sets. On $B,P$ the raw occurrence bound 21 gives $`2+21\cdot16\cdot5=1682`$. For a cut index there are only two adjacent transitions with at most two types, four words per type and two internal bits per word, plus endpoints. Old variables carry no such sets. Events forcing a false literal as above use disjoint coins for disjoint index sets, even if many prefixes use the very same old variables.
4. Among $w$ distinct new coordinates greedily select at least $w/8000$ disjoint sets. The term survives with probability at most $`(3/4)^{w/8000}`$. With $`r=\lceil8000\log_{4/3}(2S)\rceil`$ one choice kills every term with more than $r$ new coordinates, by a union bound. There is no bound on how many **old** literals it tests.

If $`4r\gt a/8`$, then $`S\ge2^{\Omega(a)}`$ asymptotically. Otherwise apply the product of the two normalized raw tests in [the reviewed calculation](../ge-check-ten/review.md), on $B$ and $P$ alone. Through width $4r$ each test kills all refinements of its own violations. Ordinary raw tests of width $u$ have absolute value at most $`3^u`$. For the optional link this follows by adding an edge in the partial matching moments, charging at most $`1+1/(a-4r)`$ before complementation. For the pyramid it follows by expanding complements in the pebbling test. **No positivity on the slack is assumed.**

The surviving part on $B,P$ depends on at most $4r$ raw bits. Expand it by complete assignments of the associated bits, at cost at most $`2^{4r}`$. A surviving source there forces the raw violation, since the source contains either a full pair and pad or a split bit whose associated set covers the whole word. Such terms vanish. On other terms the two tests together give a scalar bounded by $`6^{4r}`$.

For a remaining source, its old-clause part contains $R$ after substitution. Keep this factor explicitly. A pair coordinate is a constant, a prefix or its complement, costing at most two signed cubes. A split literal can be tabulated on two prefixes and at most one old literal, costing at most eight patterns with at most four signed cubes per pattern. Thus **every** survivor has an old-list expansion with at most $`32^r`$ unit signs before scalar multiplication. Products retain the factored source, even when prefixes overlap. The two raw tests preserve one. We have an exact real identity on $F$ with
```math
 S'\le S\,32^r,\qquad L'\le L\,32^r 6^{4r}. \qquad (2)
```

For a unary list $`S,L\le T`$. Substitution and testing need not preserve integrality. Apply [the source-preserving integer correction, (2)](rounding.md#keeping-the-sources) to this real list and the original $k$ integer terms. Since $`\log_{3/2}2\lt2`$ and $`r=O(\log(T+1))`$, this proves (1). Reliance on $S$ in the choice of restriction prevents inferring a real mass lower bound for unlimited support.

**Local checks.** Run `python3 -B cuts.py` here. [The test](cuts.py) verifies telescoping and the prefix projection for 174,760 assignments through length eight, 160 split assignments in widths four and five, and 96 directional pin tests. The first three lemmas of [Protect.lean](Protect.lean) prove the arbitrary-length cut identity on a refining term, the prefix endpoint and the absence of interior failures under projection. The signed transfer, probability estimate and asymptotic claim are hand arguments.
