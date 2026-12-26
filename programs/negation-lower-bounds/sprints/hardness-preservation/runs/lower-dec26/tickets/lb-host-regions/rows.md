# Local information needed by each accepting term

**HOST · family · candidate lower bound for unrestricted mixing.** At [every weight on the fixed strip](reserve.md#target-and-model), a polynomial OR covering the pivotal winners and rejecting even just the **one-missing** losers has a winner at which every accepting term needs $`\Omega(m)`$ bits of regional summaries. The term can compute **any function** of those summaries. For regional linear measurements this forces field rank $`\Omega(m/\log m)`$ even after ignoring the best $`\lfloor m/512\rfloor`$ columns per term. This order is sharp for free postprocessing. The proof uses the locality of a basis, without bounding its rank in advance.

The result also concerns the Boolean functions computed by the terms themselves. On many disjoint cuts, even a protocol receiving $`O(c)`$ bits of help from the rest of the input has to send a linear number of bits from the cut. The help may be interactive. A single winner works for a prescribed family of protocols. Large communication requirements alone do not exclude all mixed clauses.

## A change that preserves an arbitrary label

Take $h$ positions, a map $f$ on all their Boolean words with at most $M$ labels, and a word $x$. For a set $R$ let $`B(x,R)`$ be the set of positions $i$ **outside** $R$ such that every word of the same label agreeing with $x$ off $`R\cup\{i\}`$ agrees at $i$ too. This set can only shrink when $R$ grows.

Choose $x$ by independent bits of bias $`\beta\in[1/8,7/8]`$ and $R$ uniformly of size $r$, independently of $x$. Then for $`0\lt\delta\lt1`$,

```math
 \Pr[|B(x,R)|\ge\delta h]
 \le \sqrt{M(1-\delta/8)^r}.
 \qquad (1)
```

Expose the positions of $R$ in random order with prefixes $`R_j`$, keeping $x$ fixed. Increment a count $`F_j`$ from $`F_0=0`$ whenever the next position belongs to the previous blocked set. While $`E_{j-1}=\{|B(x,R_{j-1})|\ge\delta h\}`$ holds, the probability of this is at least $`\delta`$. Since the events decrease,

```math
 \mathbb E[{\bf1}_{E_r}(7/8)^{F_r}\mid x]\le(1-\delta/8)^r .
```

Conversely fix the order and the bits outside $R$. For each label make the binary tree of its possible strings on $R$ read in **reverse** order. Every increment along a string forces a single child. Indeed all bits off the earlier prefix and the current position are known, and the child with opposite bit would contradict blocking. Split mass at a two-child node according to the original bias and pass the full mass to a sole child. Each increment raises the ratio to the original probability by a factor at least $`8/7`$. Summing leaf masses gives $`\mathbb E[(8/7)^{F_r}]\le M`$ after summing over labels and averaging. Cauchy–Schwarz gives (1). For a uniform $s$-set with $`s/h\in[1/8,7/8]`$ the bound gains a factor at most $`h+1`$ by conditioning at the mode with $`\beta=s/h`$.

Compare [the earlier movement lemma](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/movement.md) and [Paturi, Pudlák and Zane, §2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf#page=3). Here the blocked positions depend on the **entire original word**, and there is no addition law on labels. Using this stronger observation requires paying for how that word was chosen.

## The scale of a cut

Use $`L=\log_2 n`$, $`\ell=\log_2 L`$, the least prime $`m\ge L^2\ell^3`$, $`\lambda=\log_2 m`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$ and $`m^c\le2^{k/2}`$ as in [the seed definition](reserve.md#target-and-model). Put

```math
 b_*=\left\lfloor\frac{mc}{4096k}\right\rfloor,\qquad
 \eta=2^{-22},\qquad \rho=k/m .
```

Fix polynomially many terms. For each we can set aside a preassigned set $J$ of at most $`m/512`$ positions. Group its whole prescribed regions, keeping the positions of $J$ in their groups, until each group reaches $`b_*/2`$ and restart. Since each original region has size $`o(b_*)`$, this gives groups $U$ of size $d$ between $`b_*/2`$ and $`b_*`$ plus at most one smaller remainder. There are at most $`2^{14}k/c`$ groups including the remainder, eventually. One may also prescribe any such grouping with no reference to regions. All these choices are before the draw.

Fix a nonnegative integer $a$ with $`a\le 2^{-33}c\lambda`$. It measures help from outside the group and is unrelated to the negative promise radius. Set

```math
 \delta=2^{-2^{28}(1+a/c)},\qquad
 H(d,a)=\delta d/4096 .
 \qquad (2)
```

For each full group allow at most $`2^{a+1}`$ maps of the inside word to arbitrary labels. Each map may specify at most $`2^{H(d,a)}`$ distinguished labels for each weight $s$. These maps and lists may even be prescribed separately for every possible local pool $`D\subseteq U`$ defined below. The bits on $`J\cap U`$ may also be used in choosing the maps and lists. They cannot see the hidden pivots or the exterior. Throughout, $`d=\Theta(m/\lambda)`$ and $`\delta d\gg c\lambda`$ since $`\delta\ge 2^{-2^{28}}m^{-1/32}`$.

**Claim.** There is a common pivotal winner $X$ with a contained witness $W$. For each term, $`\Omega(k/c)`$ full groups $U$ have this property. For every one of their maps taking a distinguished value on $`X\cap U`$, there exists a weight $p$ loser that agrees with $X$ outside $`U\setminus J`$, has the same label and misses exactly one member of $W$. Different maps can use different losers. We can impose this simultaneously for every integer $a$ in range and polynomially many such menus.

### The winner and the eligible groups

Sample the pool $P$ by independent bits of probability $`1/10`$. Independently sample the unconditioned polynomial image $S$. With probability tending to one, $`m/12\le |P|\le m/8`$ and $`d/12\le |P\cap U|\le d/8`$ on every full group, by binomial tails. Also $S$ is valid and every witness misses more than $`k/16`$ positions from $P$, by [the pool estimate and interpolation](reserve.md#draw-a-pool-independently-of-the-polynomial). In particular

```math
 \Pr[I\subseteq S]\le \rho^{|I|}\quad (|I|\le c)
 \qquad (3)
```

holds **before** requiring any of these events. Choose $`K\subseteq S\setminus P`$ inclusion-minimal making $`P\cup K`$ true and a witness $`W\subseteq P\cup K`$ by fixed rules of $`P,S`$. Then $`W\setminus P=K`$, $`|K|\gt k/16`$, and every true subset of $`P\cup K`$ contains $K$. Choose $X$ uniformly among the $p$-subsets of $`P\cup K`$ containing $W$. This makes every position of $K$ pivotal.

All groups, including remainders, have at most $`c/128`$ image positions except with probability $`o(1)`$. For each use (3) with $`j=\lceil c/128\rceil`$, giving at most $`(128\mathrm e/4096)^j`$ for at least $j$ image positions. Enlarge each $J$ to $`J^+`$ by including every group more than half of whose positions lie in $J$. Then $`|J^+|\le3m/512`$. The probability of at least $`k/32`$ image positions there is at most

```math
 \frac{\binom{|J^+|}c\rho^c}{\binom{\lceil k/32\rceil}c}
 \le (192/512)^c
```

eventually by counting $c$-subsets. The unions cost $`2^{O(L)}=2^{o(c)}`$.

In each grouping discard $`J^+`$, the remainder, groups with fewer than $`\eta c`$ remaining pivots and groups with more than $c$ witness positions. This loses at most

```math
 k/32+c/128+2^{14}\eta k+(k/c)(c/128)
```

pivots. More than $`k/64`$ remain eventually. Thus $`\Omega(k/c)`$ full groups satisfy

```math
 T=K\cap U,\quad \eta c\le t=|T\setminus J|\le |T|\le c/128,\quad
 |W\cap U|\le c,\quad |U\setminus J|\ge d/2 .
 \qquad (4)
```

For these groups put $`D=(P\cap U)\cup T`$, $`h=|D|`$ and $`s=|X\cap U|`$. Then $`d/12\le h\le d/7`$ eventually. With the same binomial tail estimates impose also $`h'=|D\setminus J|\ge d/24`$, using $`|U\setminus J|\ge d/2`$. We may require $`1/8\le s/h\le7/8`$ simultaneously. Given $`P,S`$, take independent bits in $`(P\cup K)\setminus W`$ of bias $`(p-|W|)/(|P\cup K|-|W|)`$ and condition on their total at its mode. The bias is between $`8/33`$ and $`13/16`$ eventually. Since $`c=o(d)`$ the probability of a violation is at most $`(m+1)\exp(-\Omega(d))`$ per eligible group. This argument permits the witness to depend on the whole pool. It does not condition the interpolation bound on the witness.

### Charge the witness locally

Fix one term, full group, map index, $a$ and local size $s$. For each $D$ and each fixing of the bits on $`D\cap J`$, color the words on the remaining $`h'`$ positions by their distinguished labels at total size $s$ in $U$, giving **all** other words a single extra color. Here the bits on $`U\setminus D`$ are zero. This keeps at most $`M=2^{H(d,a)}+1`$ colors per fixing. Use $`B(x,R)`$ for the blocked set on these $`h'`$ positions, always holding the bits on $`D\cap J`$ as in $x$. If the actual color is distinguished, equality preserves the weight and original label.

Under (4) draw a set $R$ uniformly of size $`r=\lfloor h'/2\rfloor`$ in $`D\setminus J`$ avoiding $`W\cap U`$. If the conclusion fails for a distinguished value, then

```math
 T\setminus J\subseteq B(X\cap U,R) .
 \qquad (5)
```

Otherwise change an unblocked $`i\in T\setminus J`$ and any permitted bits in $R$ preserving color. This loses $i$ and keeps the rest of $W$. The resulting word inside $`P\cup K`$ is false by minimality. It has the same size, exterior and label. This works for **every** avoiding $R$ on a failure.

Given $`P,S,s`$, the actual local word is uniform among $s$-subsets of $D$ containing $`W\cap U`$. This follows by counting exterior completions. For comparison take an unconditioned pair $`x,R`$ of independent uniform subsets of $D$ and $`D\setminus J`$ of sizes $s$ and $r$ respectively. The chance $x$ contains $`W\cap U`$ is at least $`16^{-c}`$ and the chance $R$ avoids it is at least $`4^{-c}`$. Indeed in each product of at most $c$ successive ratios the numerator starts at $s$ or $`h'-r`$ and loses at most $`c=o(h')`$. Thus for fixed $`P,S`$ satisfying the requirements, the probability of failure **and this size** is at most

```math
 64^c\,\mathbb E_{x,R\mid D,s}\,{\bf1}\{T\setminus J\subseteq B(x,R)\}.
 \qquad (6)
```

We bounded the probability of the size by one. The comparison pair no longer depends on $W$ or the way $D$ was split into the original pool and the added pivots.

### Remove the dependence on the image

Sum (6) over possible $D$ and $`T\subseteq D`$ with (4). Write $`\mu`$ for the Bernoulli law of $`P\cap U`$. A given pair requires $`P\cap U=D\setminus T`$ and $`T\subseteq S`$. Discarding all other restrictions on these draws gives probability at most

```math
 \mu(D\setminus T)\rho^{|T|}=\mu(D)(9\rho)^{|T|} .
```

Here we used (3) jointly with the original pool event, before any choice of the actual pivots. For fixed $`D,s`$ the **same** blocked set in (6) applies for every candidate $T$. The sum over $`T\cap J`$ contributes at most $`(1+9\rho)^d\le\exp(9c/4096)`$, using this relaxation only after (3) has been applied for the allowed sizes. Thus the sum is bounded by $`64^c\exp(9c/4096)`$ times the $`\mu`$-average on admissible $D$ of

```math
 \mathbb E_{x,R\mid D,s}
 \sum_{\eta c\le t\le c/128}\binom{|B(x,R)|}t(9\rho)^t .
 \qquad (7)
```

This is a sum with the original masses, without renormalizing them.

For $`|B|\ge\delta h'`$, bound the sum inside by $`\exp(9\rho d)\le\exp(9c/4096)`$. Take product bits of bias $`s/h`$ on $D$. Apply (1) conditional on the bits in $`D\cap J`$, then average and condition on the total size $s$ at cost $`h+1`$. There is no union over the fixed bits. This case has probability at most

```math
 (h+1)\sqrt{(2^{H(d,a)}+1)(1-\delta/8)^r}
 \le\exp(-\Omega(\delta d))
```

since $`r\ge d/72`$ eventually. This pays even for $`64^c`$, the help menus and all the size and term choices since $`\delta d\gg c\lambda`$.

For $`|B|\lt\delta h'`$, the summand for each $t$ is bounded by

```math
 \left(\frac{9\mathrm e\delta}{4096\eta}\right)^t
 \le 2^{-2^{27}(1+a/c)t}
 \le 2^{-32(c+a)} .
```

The factor $`64^c\exp(9c/4096)`$, at most $`2^{a+1}`$ maps at this $a$, the choices of $`t,s,a`$, and the polynomial number of groups and terms leave a vanishing total probability. This proves the claim. Using the whole word in the conditioning step would have introduced a cost exponential in $k$ where this last sum can pay only for an exponent of order $c$ when $`a=0`$.

## Consequences on the actual slice

Take any correct polynomial OR, and fix an accepting term $F$ at the common winner. The groups in (4) are determined by the draw and the prescribed grouping alone. Fix the bits on $`J\cap U`$ as in $X$ throughout each comparison. The exterior is the complement of $U$.

**Different rows.** Label an inside word of weight $s$ by the Boolean function of the exterior of weight $`p-s`$ obtained by fixing that word in $F$. Take $`a=0`$ and distinguish the $`\lfloor2^{H(d,0)}\rfloor`$ most frequent labels on the inside slice, or all if fewer. Break ties in a fixed order. If the actual label were distinguished, the same row would accept a required loser with the actual exterior. Therefore in each of these groups the slice matrix of $F$ has more than $`2^{H(d,0)}`$ distinct rows, and the row used by $X$ has relative frequency at most $`2^{-H(d,0)}`$. Even restricting possible inside words to $D$ gives the same conclusions by taking the lists there.

This is a deterministic one-way bound in the direction **from the group**. See [Klauck, Fact 2.7, p. 5](https://arxiv.org/pdf/cs/0111062#page=5) for the usual row count. In [the rectangle estimate](reserve.md#what-a-mixed-clause-has-to-do) the cost of a nondeterministic choice was only forced to order $k$. Here $`\Theta(d)=\Theta(m/\lambda)`$ bits in one direction are necessary in a different model. We make no claim of that cost for nondeterministic rectangle covers.

**Interaction.** More generally fix a deterministic binary protocol for the term on each cut, with the exterior deciding the answer. Each node specifies who speaks next using only the public transcript. Fix any candidate exterior string of up to $a$ transmitted bits. Simulating the inside player against that string labels the inside word by its own transmitted string, using a separate failure value if the supplied string is exhausted prematurely or is left over. Distinguish the strings of length at most $`\lfloor H(d,a)\rfloor-1`$. These choices fit the two list sizes. With equal inside strings for the actual exterior transcript, induction down the protocol gives the same transcript and answer at the unchanged exterior. The claim would give an accepted loser. Consequently for each of the indicated cuts, whenever the exterior sends at most $a$ bits on $X$, the inside sends at least $`\lfloor H(d,a)\rfloor`$ bits. This remains linear in $d$ for $`a=O(c)`$, with the constant depending on that bound. No restriction on the number of rounds is needed. A final bit by the inside player can always transfer the answer.

The statement is simultaneous for one fixed polynomial list of protocols, chosen before $X$. To infer a worst-case lower bound one can in particular preselect a purported cheap protocol on every cut. Compare the [richness lemma in Miltersen, Nisan, Safra and Wigderson, §1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=3). Here we count blocked positions on a single local slice and need no lower bound on how many winners a fixed exterior accepts.

**Regional summaries and rank.** Suppose the term is any function of labels of its individual regions and of all the bits in $J$. The product of the numbers of possible regional labels within each of the indicated groups must exceed $`2^{H(d,0)}`$, even with the bits in $`J\cap U`$ fixed to their actual values. Indeed two words with the same regional labels give the same Boolean row. Each label can still depend on its own region's bits of $J$. Summing over disjoint groups requires $`\Omega(m)`$ bits of local information. All predicates used solely as separate regional conjuncts cost at most one extra bit per region in this argument, however many there are.

For the actual [modular atoms](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data), stack the scalar coefficient rows, including the rows of vector tests and singleton rows of signed literals. We may even omit atoms used only in clauses wholly internal to one region, retaining one bit for their conjunction per region. Delete any chosen $J$ of at most $`\lfloor m/512\rfloor`$ columns and take a basis of the remaining matrix from its rows. Write $q$ for its dimension. Each basis row meets at most a fixed number $z$ of regions, where $`z=1`$ in the assigned problem. Give each region's partial sums in the basis rows that meet it, using only the positions outside $J$. Knowing also the bits on $J$ recovers every original measurement and hence every clause. The sum of the logarithms of the alphabet sizes is at most

```math
 G+z q\log_2 m
```

for $`G=O(\ell^5)`$ regions. The lower bound forces $`q=\Omega(m/\log m)`$ since $`G=o(m)`$. For each term preselect a minimizing $J$. One common winner then forces this bound on the **minimum** rank for every term accepting it. This strengthens [the earlier observation test](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/vectors.md#price-and-promises) in the local model. Dense rows across unboundedly many regions can pay for too many partial sums per basis vector for this consequence.

For single-region atoms, the vector of just the Boolean outputs of the distinct predicates used in mixed clauses also suffices as a regional label, with the same one-bit allowance for all local clauses. Hence at least $`\Omega(m)`$ distinct such predicate outputs are needed, in total, even for arbitrary predicates. These conclusions charge information that can cross a cut. They do not bound the rank of the nonliteral part alone if all the signed literals are used in mixed clauses.

## What the information test can decide

The rank order is tight **when the final decision on the observations is free**. Use nearly equal regions of allowed size $`b=\Theta(L^2/\ell^2)`$, so $`\log_2 b=\Theta(\log_2 m)`$. [Lindström, 1964, (1.4)](https://real.mtak.hu/189070/1/cut_MATKUTINT_1964_1_-_2_pp195_-_207.pdf#page=2) gives the needed order for detecting matrices. Here is an elementary argument for this comparison.

On a region of size $b$ use $`\lceil 8b/\log_2 b\rceil`$ subsets with independent fair membership bits. For two different raw words let the difference have $w$ nonzeros of which $v$ are positive. The probability of a tie for a single count is $`2^{-w}\binom wv`$, by complementing the negative coordinates of the random row. This is at most $`1/2`$ and at most $`2/\sqrt w`$ by the central binomial bound. There are at most $`2^{O(\sqrt b\log b)}`$ possible differences with $`w\le\sqrt b`$, so the first estimate excludes all such ties across every row with probability tending to one. For $`w\gt\sqrt b`$ use $`3^b`$ differences and the second estimate raised to the number of rows, at most $`2^{-2b+o(b)}`$. Thus suitable subsets exist on every region. Each count is exact modulo $m$. The $`O(m/\log m)`$ regional counts recover the entire word. Even giving each possible count its own equality test would have polynomial description price in $m$. The remaining problem is to implement the decision by the **specified OR of CNFs** at one polynomial price in $n$.

For example, groups can require many distinguishable rows just for equality between strings, tested by pairs of literal implications. Also [SYNTH's positive control](https://github.com/amcnamara/research-complexity/blob/74873d5a7b15dcb20901dec243b282630bf307ff/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/matrix.md) forces large rectangle lists without rejecting the required losers. The result here needs rejection, with a different loser allowed for each map. It gives no cover for the seed and no claim that large row counts suffice.

## Checks

[Rows.lean](Rows.lean) proves the per-label reverse moment with denominators cleared, the empty case, monotonicity of blocking and the implication that a change at one unblocked pivot with a witness-free reserve loses exactly that one witness bit. For (1) the integer weights are proportional to the two probabilities, for example $`h-s`$ and $s$ at the mode. A unary edge receives multiplier eight in place of seven. The four axiom reports at trust zero used at most `propext`, `Classical.choice` and `Quot.sound`. The forward estimate, selection of pools, averaging over the image, group and protocol bounds and sharpness comparison are hand arguments.

Run `python3 -B rows.py` in this directory. [The finite checks](rows.py) cover all Boolean labels on three positions, further examples on four and five positions, 37,632 paths, 22,608 reverse bounds and 8,832 forward bounds. The local comparison uses a uniform two-set in six positions in place of the image. It checks 311 reweighted choices with a pivot rule depending on both random objects, 10,926 local cases including 4,686 with some bits fixed, and 5,464 successful changes with an unblocked pivot. These finite controls test the changes of measure and the forced-bit mechanism separately from the asymptotic parameters. The lower bound awaits independent review. No priority claim.
