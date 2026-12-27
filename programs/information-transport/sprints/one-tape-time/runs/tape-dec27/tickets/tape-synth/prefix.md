# A suffix that forces a specified live prefix

**SYNTH · candidate hand proof for UPDATE.** For large $n$ and $s=n^2$, every extendible assignment on **any subset of the first $N/64$ entries** has a completion on which changing that assignment in any way kills acceptance. The completion can depend on the assignment. Thus even a head mixing old and new data must, on that completion, read a distinguishing part of the old configuration. This gives a lower bound on actual future motion simultaneously at many input cuts. The intervals of time can overlap completely.

## Why the published argument needs a change

Use the [quadratic comparison at a9cd9103](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md). Write $Y$ for truth tables of size at most $s$ in its inner model. Binary AND and OR, unary NOT and nullary constants cost one each. Variables, output choice and fan-out are free. Let $N=2^n$. A pattern is live if it occurs in $Y$. Logs are binary.

The report uses a block inside a subcube with $h$ fixed address bits $p$ satisfying $`\binom{h}{|p|}>\log |Y|`$. It distinguishes every pair involving a live pattern by **some** outside assignment. A literal initial segment in increasing address order contains the all-zero address, so every such enclosing subcube has orbit size one. An interior address block may qualify, but the state after it can depend on the earlier input. The reported isolated block hypothesis does not follow. Also, pairwise distinguishability in general has quantifiers $`\forall b\ne a\ \exists y`$. A different observation is needed to get $`\exists y\ \forall b\ne a`$.

Here is one. The [exact-size comparison at 4715a565](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md) finds **one** pattern of exact complexity with a unique exterior. We reverse the roles and retain an **arbitrary prescribed live pattern** while saturating a larger face. The added gates use a fixed Hamming layer to keep each cost increment small.

## Forcing lemma

Take positive integers $k,n,s$, set $h=k+3$, $d=n-h$, and suppose

```math
d\ge k,\qquad s\ge k+4,\qquad
\frac12\binom{d}{k} > L,\qquad
L=\log\left((s+1)(n+s+2)\left[3(n+s+2)^2\right]^s\right). \qquad (1)
```

Allow even free constants in the upper count $`|Y|\le 2^L`$. Choose a length, then at most $s$ operation slots with two incoming references each, then an output. Paid constants can instead be treated as free for this count. We use the paid basis in the proof.

For **any** subcube $B$ fixing $h$ coordinates to any pattern, and every live assignment $a$ on $B$, there is an assignment $`z_a`$ off $B$ such that

```math
(b,z_a)\in Y\quad\Longleftrightarrow\quad b=a. \qquad (2)
```

This holds on any subset of $B$ by first extending to a live assignment on $B$, then keeping the remaining entries fixed.

**Step one.** Write the fixed coordinates as $`w,y,z_1,\ldots,z_{k+1}`$ and the free coordinates as $x$. Restricting a witness shows that $a(x)$ costs at most $s$. Constant propagation removes every fixed input and every gate made redundant by it. A constant result needs just one gate. Ignored variables never reduce the minimum cost of a nonconstant function by the same restriction argument.

Work on the $n-1$ coordinates other than $w$. Start at $`f_0=a(x)`$. Use changes that vanish on the prescribed slice of $y$.

* If that slice has $y=0$, for each $k$-set $I$ of data coordinates use the trigger $`y\land\bigwedge_{i\in I} x_i`$. At $y=1$ and $x$ the indicator of $I$, exactly this trigger fires.
* If that slice has $y=1$, use $`\neg(y\lor\bigvee_{i\in I}x_i)`$. Test at $y=0$ with exactly $I$ zero in $x$.

At least half of the test points have the same original value $v$. For any subset of their indices, successively OR in each chosen trigger if $v=0$, or AND with its complement if $v=1$. Each update costs at most $k+2$ extra gates, canceling double negations. All subsets give different functions, as seen at the test points. By (1) some resulting function costs more than $s$, even with ignored inputs available. Otherwise extending them to ignore $w$ contradicts the count.

**Step two.** Follow that subset up to the first cost above $s$. The preceding function $f$ has minimum cost $c$ satisfying $`0\le s-c\le k+1`$. This argument uses only an upper bound on each increase. Since $c\ge3$, $f$ is nonconstant. It still agrees with $a$ on the specified slice.

Use $s-c$ fresh $z$ coordinates in turn. OR in one whose prescribed bit is zero, or AND in one whose prescribed bit is one. Each increases minimum size by **exactly one**. The upper bound is immediate. Restrict the fresh variable to its neutral value in a minimum circuit. At least one gate reading it disappears since the function depends on it and the previous result was nonconstant. Formal constants left by simplification need no implementation at a nonconstant output. This proves the reverse inequality. The resulting $g$ has size exactly $s$ on the $n-1$ coordinates and extends $a$.

**Step three.** Ignore $w$ and place that same $g$ in both halves defined by $w$. Keep all entries outside $B$ fixed. The entire opposite half is untouched by any replacement on $B$. Any different accepted table would depend on $w$ but restrict on that opposite half to $g$. The first gate reading $w$ would disappear, giving size at most $s-1$ for $g$. This proves (2).

At $s=n^2$, take $k=3$. The left side of the counting test grows cubically while $L=O(n^2\log n)$. This gives $h=6$, including the all-zero address prefix. More generally, for fixed $`0<\mu<1/3`$, take $`s=\lfloor 2^{\mu n}\rfloor`$ and $`k=\lceil \mu n\rceil`$. Then $d/k$ tends to a constant greater than two, so $`\binom{d}{k}\ge(d/k)^k`$ eventually dominates $O(sn)$. The initial segment has length $`2^d=\Theta(N^{1-\mu})`$. This is a fresh use of (1) at a different threshold. No inclusion between two exact decision problems is invoked.

## What mixed access preserves

For a deterministic exact protocol with both directions of communication, record the answer as part of the transcript. Every nonempty transcript cell is a monochromatic rectangle. This follows by intersecting the constraints on each party in message order. On $`(a,z_a)`$, the accepting rectangle can contain no other block pattern, by crossing it with $`z_a`$. The transcript can mix information arbitrarily and the forcing context can vary with $a$. This also applies to any accepting rectangle cover by the same crossing argument.

By contrast, the final bit alone is one on all these inputs. With unrestricted mixed access it is a sufficient message for decision. Its preimage need not be a rectangle. Even for true protocols, on one fixed outside word supporting many positives the transcript can collapse. The outside party announces whether the exterior is zero. On zero, the block party gives its local answer, and otherwise it sends the whole block for an exact answer. This is the [earlier feedback control](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md#the-two-transcript-tests). The family below gives exponentially many rows sharing this zero exterior. No single subvector of narrow pure signals has been exposed by (2).

## The work head must move on the chosen continuation

Consider either threshold above for sufficiently large $n$. Let $B$ now be the first $`b=2^d`$ entries. There are $`m=\Theta(s\log s)`$ independent initial bits whose **entire** zero extension belongs to $Y$ for every assignment. Here is a direct cost check. Let $`u=\log s`$, take $m$ the largest power of two at most $su/64$, and $r$ the largest power of two at most $u/2$. Eventually $`r\le m\le b`$ and $`m/r\le s/16`$.

Split the low $`\log m`$ address bits into a high field with $m/r$ values and a low field with $r$ values. Construct all equality indicators for each field by sharing prefix conjunctions. A field with $j$ values costs at most $`2j+\log j`$ gates including negations. All subsets of low indicators can be ORed with at most $2^r$ more gates in total, starting with a paid zero and adding one indicator to a smaller subset. Select the prescribed low function for each high value by one AND and combine by OR. Check all remaining address bits are zero. The total is at most

```math
4m/r+2r+2^r+O(n)\le s/4+O(\log s)+\sqrt{s}+O(n)\lt s.
```

For each $m$-bit string $x$ apply (2) to $`a=x0^{b-m}`$. Choose a forcing word $`X_x=a z_a`$ before choosing a machine. At **every** input cut $`m\le i\le b`$ its remaining suffix uniquely specifies its first $i$ bits among accepted words. Changing those bits would change $a$ while preserving $`z_a`$.

Take a fixed finite control with $Q$ states, a blank work tape on the integers with alphabet size $`G\ge2`$, moves of length at most one, a separate one-way input with stalls and end marker, no clock or oracle, and one exact decision. Length can be common information at this length. Count all transitions through acceptance. Use the instant the input position becomes $i$, before reading symbol $i$ with zero-based indexing. Every accepting path on these words reaches this cut. Earlier acceptance would accept every extension of its consumed prefix and $`2^{N-b}>|Y|`$. This also covers a machine that could otherwise halt early.

On an accepting path record the state and **only the pre-cut contents** of the interval scanned from that instant up to acceptance, including the head's offset within it. This interval consists of the cells read by the remaining transitions. It is contiguous by the unit move constraint. The absolute head position is immaterial on the blank two-way tape. On a half-line one can mark the origin in the alphabet and simulate attempted left moves there by a stay. No reset or output of the record is required.

If paths for $x$ and $x'$ have the same record at cut $i$, take the early path for $x'$ and continue with the suffix and late choices for $x$. The input has not been rewound. Relative work symbols agree on every cell that will be scanned. Inductively the same transitions are possible, since each write changes only the currently scanned cell. Acceptance contradicts (2) unless $x=x'$. In fact the second path only needs agreement on the first path's interval, even if it would have scanned a different one. This argument allows arbitrary coding, copies, overwriting, head displacement and delayed decisions.

At a fixed cut there are at most $`Q\sum_{j=1}^{R}jG^j`$ possible records of length at most $R$. Hence for uniform $x$,

```math
\Pr[\exists i,\ \exists\text{ accepting path with at most }R\text{ cells scanned after cut }i]
\le (b-m+1)Q R^2G^R 2^{-m}. \qquad (3)
```

Use $`R=\lfloor m/(2\log G)\rfloor`$. The right side is $`2^{-m/2+O(n+\log m)}=o(1)`$. Thus on one and the same YES input **every accepting path** makes at least $R$ work-head moves after **each** listed cut, since it scans more than $R$ distinct cells. This prices a real operation even when the choice of the interval depends on later data. It does not give a distribution on all YES inputs, an efficient way to find the completions, or a charge during a particular intervening update.

## Decision for UPDATE

Before disclosure, UPDATE recorded at 05:49:34 UTC that isolation would give log row count in bits, additive for independent products, with later mixing, append and copies preventing an additive update charge. The planned tests were a guessed witness, free trie, deferred choice and a bounded neighborhood of the head. The test here strengthens recovery to a distinguishing **actual read interval** under (2), and supports that prediction about additivity.

* With isolation, a sufficient prefix message must identify each live row. In an independent product the row counts multiply, by concatenating the forcing completions. Reusing a row at many cuts is a different operation. A nonuniform trie can name each new prefix by one free edge.
* Even the accepting-path splice in (3) needs no determinism. The deterministic fact is that the pre-read configuration must be the same on the forcing suffix and the all-zero suffix, since the machine has seen the same prefix. A guessed witness can select a different configuration. Neither (3) nor common state forces a distinguishing **read** on the zero suffix. A method stopping at (3) has not excluded the guessed-circuit control.
* A single late sweep can witness all the inequalities. On words $`1^m0\,x\,\#^j\,\mathrm{rev}(x)`$, with $`|x|=m\ge1`$ and $j\ge1$, every data prefix through the padding at fixed lengths has a forcing suffix. The data are binary, with a separate padding symbol. Count out the unary header in marked work cells, return to the first, write $x$ in those cells and wait at the last one throughout the padding. Compare the reversal on one return scan, checking both end conditions. Reject malformed input. Fixed symbols and end marks fit a finite alphabet. The time is linear, no moves are needed inside the padding, and the same last scan reads all $m$ cells for every cut there. A binary encoding by fixed-length words preserves this control.

The last example concerns the inference from simultaneous forcing alone. It is not an MCSP upper bound. Reopen the time transfer if one can localize distinguishability to disjoint intervals, or bound how much reuse a single charged transition allows under actual MCSP continuations. The endpoint and the additive update obligation remain open.
