# What remains after selecting the tested cuts

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Consider the [single-section projection](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`. Allow it to choose **different** literal families at every word and even to cover the violations by a list of families. The following signed-grid copy has a useful property. On every forbidden word, any such cover of at most $`2^{R/6}`$ families preserves enough information to distinguish that input by the **set of loss values alone**. This holds regardless of renaming, enlarging the family, repeating parameters or forgetting multiplicities.

On genuine inputs there may be no violations to cover. A selector can route these away. The paid comparison below identifies the resulting cost precisely. Every retained genuine word is distinguished, and serving just the retained genuine words against all forbidden words still costs the full separator price up to the cost of the selector, a structural test of its output and linear overhead. The result gives no lower bound on that remaining price.

## Statement

Use the [source parameters](carrier.md#precise-transfer) of `71c0c84046bcb3d3c9fac66ca824af5485d147f9` through $r,m,T,R$. Write $`k=R^2`$ for the number of copies in this note and replace the final size by $`S=32kR+1`$. The label count is $3S$. This is still polynomial in $r$. A literal family of cuts assigns each label a constant bit, a free Boolean parameter or its complement. Parameters may repeat. The loss is homogeneous in the decoded array, with no normalization by mass. A single common nonzero scale on the readings is harmless.

There is a literal injection of every signed source word into positive canonical words at size $S$. All three classes are preserved in both directions. One may use a star or prescribed disjoint four-cycles with fixed singleton frequencies. The price equivalences [(17)](carrier.md#precise-transfer) hold at every admissible positive decrease with the new multiplicities $48mk$ and $192mk$ respectively.

There is a fixed designated section of cuts with $k$ independent blocks of axes. Call a family *full on a block* if its intersection with that section projects onto **all** choices of those axes. There is no condition on the choices in the other blocks. For any source word $z$ write $`\mathcal V(z)`$ for the set of all homogeneous loss values at its image, allowing every physical cut. Write $`\mathcal V(z,\mathcal F)`$ for the set on a union of literal families.

1. For a forbidden word, a list of at most $`2^{R/6}`$ families containing **all** its negative cuts must have a family full on a block. In the case of one family it must contain the entire designated section.
2. For **any** word, as soon as a family in the list is full on a block,
```math
              \mathcal V(z,\mathcal F)\subseteq\mathcal V(z')
                         \quad\Longrightarrow\quad z=z' .            \qquad (21)
```
Thus equality of two records of chosen polynomials cannot identify different retained words, even via different choices of families. No cost is assigned to extracting a word by enumerating the values. Only their mathematical distinction is used.

## A block with many common zeros

Use the intermediate positive array $B$ from [the canonical squares](../../reports/2027-01-02-canonical.md) at `d0926c5c4ef42eeb1013500c97093287f53984a5`. Its changing edges $`\mathcal E`$ form disjoint four-cycles, each vertex sum is constant and only the literal blocks $`z_e`$ vary. Use the polynomial $`P_B`$, data $x_i$, controls $u,v$, and $`D=R(R-1)`$ of [(18)](carrier.md#from-a-fixed-marginal-to-one-variable-slope-per-changing-edge). As before $`W_j`$ denotes field width at size $j$.

For each $`e=\{i,j\}\in\mathcal E`$ take three fresh bits with sum $`L_e`$. In place of the pair bit use $`1-L_e`$, with the penalty
```math
          q_e=x_ix_j+(1-L_e)(3-2x_i-2x_j)+8\binom{L_e}2 .
```
Writing $L=L_e$ and $`g(j)=(j-1)(j-2)/2`$, one has
```math
 \begin{aligned}
 q_e &= g(x_i+x_j+L)+g(x_i+L)+g(x_j+L)+5\binom L2,\\[0pt]
 q_e+1-L-x_ix_j&=2g(x_i+L)+2g(x_j+L)+4\binom L2 .
 \end{aligned}
```
Both are nonnegative sums of mask readings, since each pair monomial is one such reading. Checking the four counts gives
```math
 \begin{aligned}
          |1-L-x_i x_j|&\le q_e\lt32,\\[0pt]
                 q_e=0&\ \Longleftrightarrow\ L=1-x_i x_j,\\[0pt]
                 q_e=3&\ \Longleftrightarrow\ x_i=x_j=L=0.
 \end{aligned}                                                       \qquad (22)
```

Number the changing edges from zero by $i(e)$. Put $`U=2^{2W_R}`$, $`V=2^{4W_R}`$. On one block use
```math
 \begin{aligned}
       A_B &= P_B+D\sum_{e\in\mathcal E}B_e(1-L_e-x_i x_j),\\[0pt]
       J_B &= A_B+DU\sum_{e\in\mathcal E}32^{i(e)}q_e.
 \end{aligned}                                                       \qquad (23)
```
Only the linear coefficients on the three-bit groups vary because the vertex sums and the sum of varying entries are fixed. We have $`2|A_B|\lt DU`$ and $`2|J_B|\lt V`$. Indeed $`|A_B|\le2^{W_R}`$ times a polynomial in $R$, there are at most $R$ changing edges and $`W_R=\Theta(R^7)`$. The weights $`U32^{i(e)}`$ exceed all the $`B_e`$. Thus (22) makes the sign test exact, with the minimum for fixed data and controls attained at consistency. If $B$ is genuine, (23) is a nonnegative sum of mask readings by assigning weight $`DB_e`$ to the second identity and $`D(U32^{i(e)}-B_e)`$ to the first, in addition to $`P_B`$.

The block has zeros **common to every input**. Use empty data and any nonempty controls, or singleton data and one control, with each triple independently having exactly one bit on. For the full section take
```math
           \sum_{j=0}^{k-1}V^j J_B(\text{block }j).                  \qquad (24)
```
An original negative reading can be used on any one block, with all others at arbitrary common zeros. Conversely if the input is safe, every block is nonnegative. The same choice of other blocks shows that genuineness of (24) implies genuineness of $B$. Indeed restrict a putative sum of genuine mask readings to one block, freezing the others at common zeros. In that block choose the first bit in each triple equal to $`1-x_ix_j`$ and the other two zero. This recovers $`P_B`$ up to a common factor. Before imposing these identities the complement of the first bit is a free pair bit. Counts remain nonnegative for all unrestricted choices, so [the reverse pair argument](carrier.md#genuineness-in-both-directions) applies, including to masks acquiring extra constant hits from the frozen blocks. This proves the converse without recovering a hidden law.

## Literal realizations

Use [the physical construction](carrier.md#putting-the-slopes-in-actual-unsigned-fields) for (24). In block $j$ there is one pair of star edges or two disjoint squares **per triple bit** and changing edge. Switch the two endpoint roles in that construction and multiply both power-of-two factors by $`V^j`$. The required slope is now negative. In differences the unwanted constants still sum to zero since $`\sum_e z_e`$ is fixed. This costs exactly $3k$ times the old occurrences, with no digit reused in a single field. The same reference correction by isolated tight masks realizes the fixed coefficients and preserves every literal block.

There are $`k(3R+2+3|\mathcal E|)`$ axes. Even for the squares there is room, since
```math
    2k(3R+2+3|\mathcal E|)+18k|\mathcal E|+S+4\le 3S .
```
Use the remaining labels as fillers. The common center coefficient is $`2^{\lfloor W_S/2\rfloor}`$. All perturbations and the weights of the prescribed genuine sums are at most $`V^k`$ times a polynomial in $S$. As $`kW_R+S^2\log S=o(W_S)`$, the determinant bound in the physical construction absorbs the kernel difference. Every entry is positive and fits, and the bit substitutions can again be printed with polynomial bit work. All nondesigned cuts have value **larger** than $`V^k`$, while every section reading has absolute value below $`V^k`$ by (23) and (24). This separates the section values even when the selected family includes extra cuts.

## Why the cover must keep a block

In the designated section every literal family is a system of equalities of bits to constants, other bits or complements. Elimination preserves this form. Indeed each connected component either is inconsistent, is fixed by a constant or has one free bit with all others fixed relative to it. Projecting onto a block retains those relations among its own axes. Any proper nonempty projection therefore imposes at least one nontrivial literal relation there.

Use the following distribution on common zeros in a block.

* With probability one half take empty data and a uniform nonempty control pattern.
* Otherwise take a uniform singleton among $3R$ labels and a uniform one-control pattern.
* Independently choose each triple uniformly among its three singleton patterns.

Every nontrivial literal relation fails with probability at least $`1/(6R)`$. A data bit is one with precisely that probability. Two data bits differ with twice that probability and cannot both be one. Relations involving controls and data or two controls already have a failing pattern in the empty-data case. A triple bit has probability one third and two different bits within a triple cannot both be one. Between triples or from a triple to the other axes use independence.

Fix a negative assignment in the first block. Choose all remaining blocks independently by this distribution. Every resulting cut is a violation. A family with no full block projection has mass at most $`(1-1/(6R))^{k-1}`$, by applying a missing relation in each of the last blocks. Hence all such families together in an allowed list have mass at most
```math
     2^{R/6}(1-1/(6R))^{R^2-1}
                     \le 2^{R/6}\exp(-(R^2-1)/(6R))\lt1 .
```
This proves the list claim. For one covering family, any proposed nontrivial relation on the whole section involves at most two blocks. Put the negative assignment on another block. The common zeros allow the relation to fail, using independence if it crosses blocks. Thus even a single such relation is impossible.

## Why even sets of values suffice

Assume the containment in (21). First restrict attention to values below the cutoff $`V^k`$. Each equality of section values identifies the signed digits in (24) uniquely. Reduce successively modulo $V$, using $`2|J_B|\lt V`$. A full block projection on the left therefore implies containment of the complete set of possible values of $`J_B`$ in that of $`J_{B'}`$ on the right. This step only needs projection onto one block. The choices on other blocks can be correlated arbitrarily.

In (23) first recover the signed remainder $`A_B`$ modulo $DU$ since $`2|A_B|\lt DU`$. Then the ordinary base-32 digits recover each $`q_e`$. Fix any changing edge $f$. Select digit zero at $f$ and digit three on every other changing edge. By (22) every endpoint of a changing edge has data bit zero since even the endpoints of $f$ have another edge on their cycle. Thus $`L_f=1`$, all other counts are zero and this prescription is attainable. In particular it allows every choice of the other data bits and both controls.

On this prescription the values of $`P_B`$ form a single nonempty finite set independent of $B$. This follows from the fixed vertex sums and the vanishing of every changing data-pair monomial. Consequently the values of $`A_B`$ form a common finite set translated by $`-DB_f`$, since $`\sum_{e\in\mathcal E} B_e`$ is constant. Containment of two translates of the same finite nonempty set forces identical offsets by their extremes. Thus $`B_f=B'_f`$ for every changing edge. These entries contain every source bit, proving (21).

## Accounting for the selector

Suppose a deterministic paid map on the physical image can leave a word untouched, bypass it as safe, or assign a list as above. Every routed violation must have **all** its negative cuts in the union, and no violation can be bypassed. Assume these conditions only on the stated image. Give the chooser $C$ Boolean gates and its output description $L$ bits with explicit literal choices. Define a flag to be one on untouched words and whenever a family is full on a block. All forbidden words are flagged.

Testing this flag needs polynomially many gates in $S+L$. For instance expand the literal equalities into a graph on signed occurrences and a constant pair. Join both signs of every equality. Compute the connectivity relation by Boolean matrix closure, checking inconsistency and, for each block, whether two different axes or an axis and a constant are identified up to sign. This takes $`O((S+L)^4)`$ Boolean gates even with a separate cubic closure per family, using tables on at most $`O(S+L)`$ vertices. No evaluation over all cuts is used. With $L$ explicit the additional instructions can be printed within polynomial bit work. Nonuniform choices and their descriptions are charged to the supplied map.

Let $p$ be the source separator cost and $`p_*`$ the cost on the flagged genuine **source** words against all forbidden words. Use the same source cube of bit length $N$ for both. Then
```math
          p_*\le p\le p_*+O(C+(S+L)^4+N).                             \qquad (25)
```
The first inequality is restriction. For the second substitute the output literals into the chooser. In the cube lift the Boolean gates with the usual three inequalities per AND and equations for complements, using only a constant increase for OR. At binary inputs every gate is forced. For flag $t$ homogenize the retained lift to scale $t$. Explicitly replace the right sides of all inequalities and equations by $t$ times those constants, and the constant part of its projection likewise. Call this projected vector $v$ and impose $`0\le x-v\le1-t`$ on the source bits $x$ coordinate by coordinate. At flag zero the zero auxiliary vector suffices. At one the retained lift is imposed exactly. The source cube is paid for and arbitrary fractional behavior and unbounded fibers cause no problem.

Every flagged genuine word has a distinct record if one records the untouched words as themselves with a separate tag and otherwise records just the set of numerical values of the chosen families. This is (21). If there are at most $G$ such records, a simplex over the flagged genuine words gives $`p_*\le G`$ for nonempty lists. Its projection includes no other cube vertex. An empty flagged genuine list can be handled by forcing the flag to zero. This comparison is nonuniform, and hardwiring the simplex requires the actual $GN$ bits of its vertex list.

Writing $\sigma$ for the minimum exact shifted Hamming width over positive decreases and $`\sigma_*`$ for the restricted version, the [grid equivalence](../../../../MODEL.md#the-registered-test) gives
```math
         \sigma_*\le \sigma\le \sigma_*+O(C+(S+L)^4+N).
```
The comparison from a separator back to products may shrink the decrease. At a **fixed** decrease the exact scaling (17) still applies to the physical image and any retained sublists. Neither proof assumes any numerical division between products paying for observed distances and a residual.

The qualification about all negative cuts is essential. If one can supply just one negative cut when needed, a single constant assignment already covers that witness. Also, on genuine words alone the empty-data common zeros give a constant assignment with reading zero for **every** word. These facts explain why (25) charges the selector and keeps its flagged genuine words. No lower bound follows by charging the mere number of descriptions, polynomials or records.

## Checks and provenance

[Cover.lean](Cover.lean) checks both mask identities, the digit alternatives and sign bound (22), uniqueness with signed low digits and containment of translates. [cover.py](cover.py) tests 32 local assignments, 114,688 readings with 28 translated sets and 49 containment comparisons, and 4,464 literal restrictions on common zero distributions at five reduced sizes. The center and width estimates, projection bound and selector comparison are by hand. Use the [pinned commands](parity.md#provenance-and-checks) with `Cover.lean` and `cover.py`.

The fixed quadratic construction, [penalty source and checks](carrier.md#checks-and-sources) and [overlap comparison](../cc-parabola-overlap/section.md#precise-comparison) are the inputs. I also searched the program and cumulative indexes for covering literal families, equalities and cube projections with the [same coverage limits](parity.md#provenance-and-checks). The triple substitution, common-zero cover estimate and containment test are proposed deductions. No priority or independent review claim is made.
