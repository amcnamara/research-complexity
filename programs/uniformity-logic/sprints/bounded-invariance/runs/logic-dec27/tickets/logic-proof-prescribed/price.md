# Making the first successful size vary inside the block

The [old construction](../logic-synth-minority/prefix.md) at `f38bdbf0abce50027f38075eff4eb6259878de41` forces the last size of a binary length. That gives a clock but no space for a varying input of the same length. We will leave a short interval of available sizes. Three problems then arise. A failed selector could defeat the tests. Multiple vertices at a single address could disagree about the history. A proposed input different from the queried one could be used. Two opposite orders of prefixes, replicated grids and an exact charge for a binary value address these problems.

## Statement

For each $`L\in\mathrm{NE}`$ there are a fixed sentence $`\theta_L`$ of the [specified form](tail.md) and fixed integers $`c\ge3,d\ge5`$. For a nonempty binary string $x$ of length $a$, allowing leading zeros, set

```math
 r=2c+1,\qquad m=ra,\qquad k=d+m,\qquad
 N=3\cdot 2^{k-2}-1,\qquad n(x)=N+\mathrm{val}(x).
```

Then

```math
 \theta_L\text{ qualifies at exactly }n(x)
 \quad\Longleftrightarrow\quad
 \exists y\in L,\quad |y|=a,\quad y\le_{\rm lex}x. \qquad (1)
```

The construction is effective from a machine with a stated exponential clock. The queried window lies inside $`[2^{k-1},2^k-1]`$ since $a\le k-2$. The unary query, including writing, costs $`2^{O_L(a)}`$. The integer $c$ will pay for the computation in [the grid](history.md). All tag sets are fixed once $c$ and the machine are fixed. Choose $d$ afterwards.

## Syntax and parsing

Here are the expansion rules, in particular for tests on unsuccessful graphs. All roles are unary formulas. For any unary formula $U$ put $`N_U(x)=\exists y(E(x,y)\land U(y))`$. The first predicate $F$ is an actual singleton set by the evaluation, so it can refer to the current root throughout a test. Unary substitutions bind the other name locally. A nonempty unary predicate can be required to be a singleton by a universal pair implication to equality. The constructions below do not require a third name even for statements involving another distinguished point. Such a point must have a singleton unary definition relative to the root before being used.

Set

```math
 C_+=2^{d-2},\qquad C_-=2^{d-3},\qquad C=C_++C_- .
```

Use selectors $I$, markers $M$, columns $R$, and **two disjoint families** of word roles. Each has carriers $A,B$ and copies with roles distinct from those in the other family. In the forward family of $`C_+`$ roles, three copies $`D_1,D_2,D_3`$ are required only for nonzero words. The others are full, including three roles $S,H,V$. In the reverse family of $`C_-`$ roles every copy is full. There is one additional charge role $P$ and a separate unrestricted padding role. Fixed tags on selectors and on forward $A,S,H,V$ are detailed in [the grid](history.md). Require $I$ nonempty.

Use the [two guide arms](../logic-synth-minority/prefix.md#recovering-common-roles) at the cited revision with **exactly** $2C-1$ fixed points. Here is the count and parsing argument in this use.

- With at most $q$ tags per role, choose a fixed $f$ with $`2^f\ge 2q+6`$. The center has disjoint otherwise bare path arms of lengths $`3,\ldots,g+4`$ with $g=1+d+f$. First steps of the shortest $g$ arms serve as a mandatory attachment and $d+f$ optional code bits. The last two arms have lengths $J=g+3$ and $J+1$. All non-arm data points are at distance two and have the mandatory attachment, a listed code and no other incidences to this skeleton. Data-to-data pairs are available for the tests. Use the codes for distinct roles with tags and for additional singleton fillers. With $`s=1+\sum_{\ell=3}^{g+4}\ell`$ choose $d$ so $`d\le s\le 2C-1`$. There are $`2C-1-s`$ singleton filler codes. Since $`q(C+5)+2C\le2^{d+f}`$ for large $d$, all codes fit. The padding role is distinct from the fillers and may be empty.
- Parse from the actual $F$ by bounded distance layers using iterated $N$. Require coverage through radius $2J+1$ and a singleton last layer. From its point take the singleton layer at $J+1$ if one exists, otherwise require and take the singleton layer at $J$. From this proposed center recover the terminal points at the listed depths by the absence of any neighbor one layer farther out. Require uniqueness and trace singleton inward neighbors. Enforce all disjointness, the listed skeleton adjacencies and absences, coverage by roles and the stated attachments and singleton counts. These are finite tests on unary predicates and pairs. Fail to false on a parse error.
- Any passing parse exhibits the layout. In it the farthest point from outside the longest guide is its tip. From depth $i\ge1$ on that guide the other tip wins since $`i+J\gt J+1-i`$. Neither guide has shortcuts. From the longer tip its layer at $J+1$ consists of the center. From the shorter tip the layer at $J+1$ has several first steps and that at $J$ consists of the center. At depths at least three from the center there are only arm points. The inward chains recover the same sites for every start. Extra data edges cannot alter this conclusion.

Give $d$ designated distinct points of the skeleton the answer true after parsing. Give every other point except a selector false. At a selector require **all** the following tests and those of [the grid](history.md). Call the selectors that actually pass *good*. No formula has a predicate for goodness.

## Checks at one selector

Use the actual root $i$ in $I$. Its column neighborhood is $`R_i`$. Require it to be nonempty and strictly comparable by inclusion with that of every other selector. This makes earlier and later unary, relative to $i$. For instance inclusion in $`R_i`$ uses $`\forall y((R(y)\land E(z,y))\to N_F(y))`$ on a proposed $z$, with the other name used locally in $`N_F`$. Add the strict-difference witness. All displays involving $z$ below use $z$ as one of the two names.

Require a unique $M$-neighbor of $i$, with no other selector neighbor. Say a word or charge vertex is at $i$ when it is adjacent to this marker. Require that each such vertex has no other marker. For a family, below means adjacent to some marker of an earlier selector and at or above means adjacent to one of $i$ or a later selector. **Reverse** the earlier and later tests in the reverse family. These are nested unary tests. At any two good selectors they give the actual comparisons for words at those levels. A word's bit at $i$ is $`N_F`$ on it.

Apply the following separately in the order of each family.

1. Require $B$ points at $i$ of both bit values. Every $A$ below $i$ must have a $B$ neighbor at $i$ of each bit. Every $B$ at $i$ must have an $A$ neighbor at $i$. On **all** edges between $A$ and $B$ whose $A$ endpoint is at or above $i$, require equal bits at $i$.
2. Require for each $A$ at $i$ a neighbor there in every full copy role. In the forward family require one also in each $`D_\ell`$ if the $A$ has any selector neighbor. On all $A$-copy edges of this family of words require equality of the $i$-bits, and likewise between forward $A$ and $P$. Require the tile tags to agree on forward $A$ edges to $S,H,V$. Also, every word **below** $i$ must have bit zero at $i$.
3. If a later selector exists, require a unique least later selector $z$ in that order. In the forward order a later $z$ must satisfy
```math
 \forall y\,((R(y)\land E(z,y))\to
          \forall z\,(\mathrm{later}_i(z)\to E(z,y))).
```
For the reverse order, take the greatest earlier selector in the original order. In addition to being earlier it must satisfy
```math
 \forall y\,((R(y)\land\exists z\,(\mathrm{earlier}_i(z)\land E(z,y)))\to E(z,y)).
```
Require for this distinguished selector the same private-marker condition as for $i$, including the absence of a second marker on any word at that marker. Require **each** $A$ at $i$ to have a neighbor $B$ at this distinguished next marker. This extra request applies even when the selector $z$ fails its own tests. A unary predicate saying “at the next marker” suffices in the request.

All pair constraints above are tests on named unary classes of the two endpoints. Witnesses specified separately for each bit or role are separate existential formulas. In particular the request in step 3 names the target marker via a unary formula and retains just the requesting vertex while seeking a neighbor.

## Population before trusting any selector

In a qualifying graph a passing parse exists. Write $p$ for the number of good selectors and $e$ for the others. The true count is $d+p$, so $`p\ge m`$. Sort the good ones by strict inclusion. There are at least $p$ markers and $p$ columns by privacy and a strict chain of nonempty sets.

In each order, at the $j$-th **good** level there is at least one $A$ and one $B$ for every word of length $j$ read on the first $j$ good levels of that order. At the first use the two required $B$ bits. For a step, every preceding good word on $A$ has extensions of both kinds on $B$ by step 1. Each earlier good bit is preserved, because the $A$ endpoint was at or above that bit. Transfer back to the same level's $A$ by the same equality test on all $j$ bits. This works across skipped levels. Roles and good markers separate all the populations. Step 2 gives at least $`2^j`$ per full role, counting the carriers, and at least $`2^j-1`$ per forward nonzero role. In the two sums $j$ denotes rank in the respective order. Only the forward sum loses three per level. Therefore

```math
 \begin{aligned}
 n&\ge (2C-1)+3p+e+\sum_{j=1}^p(C\,2^j-3)\\[0pt]
  &=2C\,2^p-1+e .
 \end{aligned}
```

At $p=m$ the base is $N$. At $`p\ge m+1`$ it already exceeds the entire length block. Hence $p=m$, and at most $`n-N=\mathrm{val}(x)\lt 2^a`$ further points can occur above the individual lower bounds.

**Why no failed selector can fit.** Suppose a failed one has $j$ good selectors before it. This is a cut in the good order since it is comparable with every good selector. If $`j\ge a`$, use the last preceding good selector in forward order. Its required least later selector must be bad. Its column set is contained in that of the failed one, hence it cannot be a later good one. Otherwise $`m-j\ge a`$. Use the first following good selector in reverse order and its required next selector, bad by the dual inclusion. This also covers both end gaps and makes no assumption on comparability between bad selectors.

The chosen good selector has rank $`b\ge a`$ in the chosen order. Its $`2^b`$ different $A$ words must each send a neighbor to the bad selector's marker by step 3. They need **distinct** $B$ vertices there, since the bits at every one of the first $b$ good levels have to be preserved by step 1. The marker is private and its word points admit no second marker, so none belongs to a good level. This costs at least $`2^a`$ additional points, impossible. We may henceforth trust all selectors, although duplicates of words are still possible.
