# A common exterior count on every capped face

**Cost candidate.** With the stated exact decision premise, the listed signals recover a large family on every face with a per-block cap, after one choice of the other rows. The choice makes **every block** half full. It works even when the signals depend on the ordered vector of the separate exterior block weights. In fact only their behavior on blockwise balanced tables is needed.

## Setting

Let $`N=2^n`$, and let $Y$ be the tables of Boolean functions on $n$ address bits computed with at most $`s=n^2`$ paid De Morgan gates. Each constant, NOT, binary AND and binary OR costs one. Input references, output choice and fan-out are free. Write $`H=\log_2|Y|=O(n^2\log n)`$ by listing gate types and at most two references of length $`O(\log n)`$ per gate, followed by an output index.

Partition the table by $`h=n-m`$ prefix positions into $`L=2^h`$ blocks each of size $`B=2^m=\Theta(n^4\log n)`$. The prefix positions can be any fixed set of address coordinates. For all but a set of blocks covering $`u_0=o(N)`$ rows, a fixed list of signals in one DAG has values $`M_p(x,|y|)`$, where $x$ is block $p$ and $y$ is its exterior. Require

```math
M_p(x,|y|)=M_p(x',|y|)\ \Longrightarrow\ 1_Y(x,y)=1_Y(x',y)
\qquad\text{for every fixed }y.
\qquad (1)
```

Allow arbitrary nonlinear dependence on the count, different for every bit. Let $C$ be the joint list, of total width $`d=o(N)`$. No wire computing a count, restriction on sharing, or decoder is prescribed.

Further omit from the recovery requirement each prefix $p$ with $`Q_p=\binom h{|p|}\le H`$. Each of the $`h+1`$ possible prefix weights discards at most $H$ prefixes this way. The union of exceptions covers

```math
u\le u_0+B(h+1)H=o(N)
\qquad (2)
```

rows. Call every other block retained. We keep the same observed vector and will never vary an exceptional row in the face argument.

## Separation on the balanced tables

Take $`t=\lfloor n^2/32\rfloor`$ and a fixed suffix literal $b$ viewed as a word of length $B$. Its weight is $`B/2`$. Let $A$ consist of the patterns of weight $`B/2`$ differing from $b$ on at most $`2t`$ rows. Every $`a\in A`$ can be repeated on all prefixes by a paid inner circuit within budget, for all sufficiently large $n$.

Indeed, $`m=4\log_2 n+\log_2\log_2 n+O(1)`$. Split the suffix into at most five chunks of at most $`\lfloor\log_2 n\rfloor`$ bits each. In a chunk of $j$ bits build all equality indicators with shared negations and partial conjunctions at cost at most $`j+\sum_{i=2}^j2^i\le4n`$. Conjoin at most five indicators per changed row and OR over the changes. A zero change set can use a constant. XOR this indicator with $b$ using at most four paid gates. The total is at most $`20n+10t+5\le n^2`$ eventually. This uses the suffix construction in [the earlier parity calculation](../mag-charge-semantic/parity.md#witness-budget-and-orbit-margin) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`, following [Zhang v1, §5.2](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=16).

**For every retained prefix**, if $`a\in A`$ and $`a'`$ is any other pattern of weight $`B/2`$, then

```math
M_p(a,(N-B)/2)\ne M_p(a',(N-B)/2).
\qquad (3)
```

Suppose instead the two values coincide. Start with $a$ repeated on all prefixes. On any prefix of the same weight as $p$, replacing $a$ by $`a'`$ preserves the decision whenever all blocks are balanced. To see this, permute the prefix coordinates to move that copy to $p$. This reindexes the exterior, preserves its weight and relabels inner inputs reversibly at no cost. Apply (1) at $p$ on the current exterior and undo the permutation. This requires no lists on the other copies, which may even be exceptional. It uses the [supervisor's prefix transport](../../reports/2026-12-27-035444-prefix.md) at `a9cd91032731962ef6b95e59ead42905e0f9f3d1`.

Every substitution leaves all blocks balanced. Each subset of the $`Q_p`$ copies can therefore be changed, one at a time, giving $`2^{Q_p}\gt |Y|`$ distinct accepted tables. Only the starting table needs a constructed circuit. This proves (3). The proof uses the same exterior setting on all blockwise balanced tables. Thus it also works with **any** vector of exterior statistics constant on these exteriors, including all the individual exterior block weights, even if the signal behavior elsewhere is unrestricted.

## Fixing the other rows once

Let $I$ be an arbitrary set of positions in retained blocks with $`a_p=|I\cap p|\le t`$ in each, writing $p$ also for its block. Put $`P=|I|`$. We will vary only the entries of $I$. The following construction precedes any choice of their values.

In block $p$, match each of the $`a_p`$ free positions to a distinct position outside $I$ in the same block carrying the opposite literal value. If the free set contains $k$ ones of $b$, then there are $`B/2-(a_p-k)\ge k`$ available zeros, and similarly for the ones, since $`a_p\le B/2`$. The $`2a_p`$ positions in those pairs contain exactly $`a_p`$ literal ones. With $`j_p=\lfloor a_p/2\rfloor`$, fix the matched outside positions to any one word of weight $`a_p-j_p`$. Leave every other outside position at its literal value. Use the literal on all exceptional blocks.

Now allow **every** word of weight $`j_p`$ on the free positions of each block independently. This is a product of middle layers within one face. There is no further adjustment depending on the free bits. All patterns are in $A$ and all global weights equal $`N/2`$. By (3) equal joint observations identify each retained pattern. The exceptional rows were fixed. Thus for this one fixing $v$ of the outside of $I$,

```math
|C(\{0,1\}^I,v)|\ge
\prod_{p\ \mathrm{retained}}\binom{a_p}{\lfloor a_p/2\rfloor}
=2^{P-\sum_p c(a_p)},\qquad
c(j)=j-\log_2\binom j{\lfloor j/2\rfloor}.
\qquad (4)
```

The sum may include empty blocks since $`c(0)=0`$. In particular $`c(j)\le\log_2(j+1)`$, by comparing the largest binomial coefficient to the average. This is a single joint image bound. The recovered points can be rejected tables. The exterior in (1) is held fixed only within an individual substitution, while (3) is an inequality of messages at the common count.

## The proposed guard and fill

The supervisor proposed testing a common global weight with repeated sparse copies under a fixed prefix guard and a threshold fill elsewhere. That construction also works. Fix two prefix bits to agree with $p$ and permute the remaining $`h-2`$ positions. If the remaining prefix weight is $w$, keep $`\binom{h-2}w\gt H`$, losing at most $`4B(h-1)H`$ rows for this test. Repeat a cheap suffix pattern of weight $r$ on the guarded quarter. For any integer $`W\in[N/4,3N/4]`$, fill exactly

```math
W-2^{h-2}r\in[0,3N/4]
```

other rows. To implement this, order the two guard bits first and negate them as necessary so the guarded quarter comes last. On the other rows use the test that the resulting binary address is below the required count. For a fixed threshold, recursion from the low bits uses AND with the negated address bit at a zero threshold bit and OR with it at a one bit, starting with false. This and the guard cost $`O(n)`$ more gates. Every replacement by an equal-weight pattern stays inside the guard and preserves exterior count $`W-r`$. Hence the same separation holds on those copies at that count. The main argument chooses balanced local words, so repetition already supplies $`W=N/2`$ and no guard is needed.
