# Identical message lengths at every unary cutoff

**SYNTH · decision · candidate for review.** Fix an arbitrary binary language $A$ in $`\mathrm{NE}`$. There are two fixed exact-balance sentences with the following properties, using the reviewed [square compiler and timer](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md).

* One spectrum has a linear-time deterministic unary test. The other receives $A$ by a deterministic polynomial-time many-one reduction of linear binary output length.
* **At every horizon** $M$, the two spectra have exactly the same optimal number of **fixed-length bits** across any nontrivial cut of a unary sum. The optima hold simultaneously on every tree. The whole sequence of optimal bit costs for the encoded spectrum has an elementary arithmetic description independent of the answers on the encoded inputs.
* **Precision matters.** For the encoded spectrum, computing the minimum number of labels to additive error $`\lfloor\sqrt M\rfloor`$ in deterministic polynomial time on $`1^M`$ is equivalent to polynomial unary decision. The coarse estimate $M+1$ always has error $`O(\sqrt M)`$ with a different constant.

Taking a complete $A$ gives the comparison on a complete sentence. It is a variant of the historical clock, with extra accepting times. The unrestricted decision question remains open. Nothing here assumes a separation of the two time classes.

Both spectra use one simple undirected graph of maximum degree three at the prescribed positive size. Each counts singleton marks satisfying its own fixed two-name first-order sentence on that graph and requires exactly half of them to succeed. Both reject zero. The decision input is just the unary size, with no horizon, decomposition, table or witness supplied.

The [transfer comparison](transfer.md) strengthens the first measurement to one common optimal-width merge rule. It also distinguishes a cost of encoding from a necessary cost of decision.

## One state for every cut

Use the following restricted measurement of a unary predicate $f$. Fix a public horizon $M$. Distribute nonnegative block lengths of total at most $M$ across any fixed finite tree with at least two leaves. A leaf sees its own length. Each edge toward the root carries one fixed-length message. Internal vertices combine incoming messages and the root returns $f$ of the total. Zero lengths are legal. Each side of a measured cut contains at least one leaf. The maps are deterministic, exact on every legal tuple, free to compute and allowed to depend on $f,M$. The same cost applies to a serial scan in which each party adds a length and the last party answers. Lengths describe pieces of the same unary word. A cut receives no free absolute time stamp or head position.

Write $K$ for the least $`j\in[1,M+1]`$ for which there exists $`0\le i\lt j`$ with

```math
f(i+z)=f(j+z)\quad\text{for every integer }0\le z\le M-j. \qquad (1)
```

The empty comparison at $M+1$ guarantees existence. Equivalently subtract the length of the longest suffix of $`f(0)\dots f(M)`$ occurring earlier, allowing overlap, from $M+1$. This is the known formula for deterministic unary automaticity in [Pomerance, Robson and Shallit, Lemma 2](https://cs.uwaterloo.ca/~shallit/Papers/auto2.pdf#page=4).

**Claim.** Each edge needs $K$ distinct labels. One construction uses $K$ on every edge. Thus the minimum per edge in bits is $`w_f(M)=\lceil\log_2 K\rceil`$, including zero for $K=1$.

For the lower bound vary one leaf below the edge over $`0,\dots,K-1`$. Set the others there to zero. Any collision would permit the rest of the computation to see the same message on two different partial sums. Put an arbitrary legal common continuation at one outside leaf. Exactness forces (1) before $K$. This argument applies to each cut in isolation too.

For the upper bound pick $i$ witnessing (1) at $K$. Start at zero and advance on one unary symbol, returning from $K-1$ to $i$. Let $`\lambda(x)`$ be the resulting label after $x$ symbols. For $`K\le x\le M`$ the answer at $x$ equals the answer at $`x-(K-i)`$ by (1). Iteration proves $`f(\lambda(x))=f(x)`$ through $M$. Equal states stay equal under any common number of advances. Hence the commutative associative operation on reachable labels

```math
u\star v=\lambda(u+v),\qquad
\lambda(x)\star\lambda(y)=\lambda(x+y) \qquad (2)
```

implements every merge. All labels below $K$ are reachable. Each merge costs one new message, with peak state measured separately from total traffic. This is the unary specialization of the dissimilarity argument for deterministic finite cover automata in [Câmpeanu, Sântean and Yu, WIA 1998, Theorems 1 and 3](https://cs.smu.ca/~nic.santean/art/coverwia.pdf#page=8), also [TCS 267 (2001)](https://doi.org/10.1016/S0304-3975(00)00292-9). Here the external horizon can exceed the longest accepted word. The argument proves the needed version directly.

## Hiding an arbitrary subset in the bit costs

Take powers of two $P$ and $R$, with $`R\ge128`$. Fix a common integer $d$ with $`P\le d\le33P/32`$. Use the baseline positive sizes $`d k^2`$ for all **positive even** roots $k$. Allow arbitrary additional **odd** roots $s$ in the union of the intervals

```math
9R/8\lt s\lt5R/4,\qquad R=2^a,\quad a\ge7. \qquad (3)
```

At such a root the additional size is $`d s^2`$. All other sizes are negative. We prove equality of the optimal bit costs with the baseline at every $M$, for every subset of the allowed roots.

**Unique gaps.** Each consecutive pair of positive answers has root step one or two. After dividing by $d$, a step ending at $b$ gives $2b-1$ or $4(b-1)$ respectively. Parity distinguishes the two lists and each list increases strictly with $b$. Every gap between consecutive ones occurs once. If such a pair starts at size $u$ and ends by $M$, then $K\gt u$. Otherwise (1) shifts the entire pair and all intervening zeros back by $K-i$, giving the same gap earlier.

Let $k$ be the last positive even root with $`d k^2\le M`$. If there is none or $k\lt6$, both words coincide. Otherwise the last two ones start no earlier than $`d(k-2)^2`$, so in both words

```math
d(k-2)^2\lt K\le M+1\le d(k+2)^2. \qquad (4)
```

**Near a change.** Suppose any inserted odd root $s$ is among $`k-3,k-1,k+1`$. Even if its position is just beyond $M$, (4) puts both counts in the same interval

```math
P R^2\lt d(s-3)^2\lt K\le d(s+5)^2\lt 2P R^2. \qquad (5)
```

Indeed $`s-3\gt141R/128`$ and $`s+5\lt165R/128`$, and $`(33/32)(165/128)^2\lt2`$. The endpoints in powers of two prove equality after taking the ceiling of the logarithm.

**Away from a change.** In the remaining case both words end with the same three positives at roots $`k-4,k-2,k`$, followed by $r$ zeros. Write

```math
L=d k^2,\quad r=M-L,\quad g=4d(k-1),\quad h=4d(k-3).
```

The gaps into the last two positives are $h$ then $g$. Every earlier gap is smaller than $h$, even when there were insertions. The initial zero run has length $4d$.

* For $r\lt g$, the longest repeated suffix has length $h+r$. Take $h-1$ zeros, one, and $r$ zeros. This occurs also at the penultimate positive. A longer copy containing two ones repeats a unique gap. A longer copy containing one would need at least $h$ zeros before an earlier positive.
* For $r\ge g$, no earlier positive has room for those $r$ trailing zeros. No earlier zero run has length $r$. The terminal run itself gives a shifted copy of length $r-1$.

Thus both exact counts have already returned to the same value

```math
K=\begin{cases}
L+1-h & r\lt g,\\[0pt]
L+2 & r\ge g.
\end{cases} \qquad (6)
```

This proves equality of the bit costs **for every horizon**, with no independence assumption on the insertions. In particular (6) for the baseline, and a fixed finite initial table, suffice to compute the common bit cost using polynomial time in the binary length of $M$. By (4) the error in reporting $M+1$ is less than $`8dk\le8\sqrt{dM}`$ for $`k\ge6`$.

[Lean](Cuts.lean) checks both counts and return indices in (6) given explicit spacing hypotheses. In `shortTail` every earlier peak at an index at least $h$ has a predecessor within $h$ positions, since the first peak is at $4d\lt h$ and all gaps before $g$ are at most $h$. In `longTail` every block of length $g$ starting by $L$ hits a peak, since $4d\lt g$ and each gap through $L$ is at most $g$.

**Adverse control.** At $d=262$ insert just root $129$, outside (3). At $M=4359942$ the baseline and changed counts are $4161609$ and $4292609$, straddling $`2^{22}`$. This is a numerical test of the window condition.

## Two fixed sentences

Use the [one-isolate square construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) for one-sided multitape blank machines. A legal accepting transition count $t$ contributes exactly the size $`2c(t+1)^2`$, and only those sizes occur. The [port count](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) gives $`c=3+8(q+11)`$ with product alphabet size $q$. Enlarge both alphabets by forbidden letters up to $`q=2^{p-3}-11`$ for one sufficiently large $p$. Reject any such letter as a local rule violation. The set of systems satisfying every local rule is unchanged, so the nonempty-system corner property and the balance argument still apply. Now $`d=2c=2^{p+1}+6`$ meets the common-scale hypothesis with $`P=2^{p+1}\ge256`$.

The baseline machine permits an accepting stop at every odd positive time and nowhere else. A two-state parity control suffices. Its spectrum has a deterministic linear unary test. Count the symbols in binary on a work tape, paying for the carry and return at each increment. Summing the numbers of visits over bit positions gives linear total work. Then use division by fixed $d$, a perfect-square test and root parity, in polynomial bit time in $`\log(n+2)`$. Reject zero. The work space is $`O(\log(n+2))`$ bits using digit arithmetic.

The second machine keeps that branch and can instead run the [parallel timer](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) with a fixed test on a guessed positive unary $j$. Use the union of both sets of first transitions at a new nonaccepting initial state, with disjoint later controls. This costs no extra tick. The timer hits only on test success at

```math
T(j)=2j+3+(j+2)^D,\qquad s=T(j)+1=(j+2)^D+2(j+2). \qquad (7)
```

The test converts $j$ to binary, requires a fixed leading header followed by a binary word $y$ and one final bit equal to one, and tests $y\in A$ nondeterministically. The header comparison uses one scan with a finite control, with the same step bound for every header. The remaining computation has a fixed bound exponential in $`|y|+1`$, hence polynomial in $j+2$. Choose a fixed integer $`D\ge2`$ making the timer strictly longer than this whole test, including setup. This choice can precede fixing the header.

Choose $`h\ge7`$ and an integer $H$ with

```math
9/8\lt (H/2^h)^D\lt ((H+2)/2^h)^D\lt6/5.
```

Such a dyadic interval fits by taking $h$ large. Use the $h+1$ bits of $H$ as header. At word length $m$, including the empty word, put

```math
j=H2^{m+1}+2\,\mathrm{val}_2(y)+1,\qquad
U=2^{h+m+1},\qquad R=U^D.
```

Take the empty value as zero. The known header width and final bit preserve all leading and trailing zeros of $y$. Since $`H/2^h\le(j+2)/U\le(H+2)/2^h`$ and $`2(j+2)/R\le4/U\le1/64`$, (7) gives (3). The odd $j$ gives an odd root. Distinct possible timer roots are separated by more than four since $`D\ge2`$ and $`j\ge1`$. Strict increase and the fixed parsing exclude all unintended hits. In particular the even baseline cannot supply a yes at the query size.

The map $`y\mapsto d s^2`$ uses fixed-degree binary arithmetic, costs polynomial time and has binary length $`O(m+1)`$. Writing unary still costs $`2^{O(m+1)}`$. For a complete instance take $A$ to test a machine, a word and a unary exponent $a$ for some accepting run within $`2^a`$ steps, using a self-delimiting linear encoding and rejecting malformed strings. One fixed nondeterministic simulation runs in exponential time in the encoding length. Each language in $`\mathrm{NE}`$ uses a fixed machine and $`a=C(m+1)`$ for a sufficiently large constant $C$. This is the [historical universal test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md) with new padding. Membership of the resulting binary spectrum in $`\mathrm{NE}`$ follows by guessing a single adjacency table, checking it, and counting successful singleton evaluations in polynomial numeric time. This argument does not require a verdict on the historical universal step. The two new sentences and the padding need independent review.

## Recovering the answer from finer counts

For a syntactically eligible timer root $s$, take $`M=d s^2`$ and $`L=d(s-1)^2`$. A hit makes the last gap start at $L$, so $K\ge L+1$. On a miss the last three even roots are unchanged because distinct timer roots are more than four apart. Now $`k=s-1`$ and $`r=d(2s-1)\lt4d(s-2)`$. Formula (6) gives

```math
K=L+1-4d(s-4)\qquad\text{on a miss}.
```

The separation $`4d(s-4)\gt2\sqrt M`$ permits classification by the midpoint even with integer error at most $`\lfloor\sqrt M\rfloor`$ on either answer. For an arbitrary size, test the square and parity first, invert (7) by binary search and check just the header and terminal bit. Remaining odd queries have precisely this form. Therefore one deterministic polynomial-unary estimator suffices for decision. Conversely a polynomial-unary decider supplies the entire answer table through $M$ with polynomial work, and direct comparisons in (1) compute $K$ exactly in polynomial work. For the complete variant either capability is equivalent to $`\mathrm E=\mathrm{NE}`$ by the linear reduction and binary membership above.

**Decision consequence.** A lower bound depending only on the sequence of optimal fixed bit widths would apply verbatim to the easy member. Even optimizing all the cut encoders jointly cannot distinguish them in this model. A finer label count can carry the answer itself. A cost argument still needs a reason why an arbitrary unary decider incurs the proposed cost, with construction and readout charged.

## Checks

Run `sh programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth/replay.sh` from the checkout root. [Lean](Cuts.lean) proves existence of the first collision, the alphabet lower bound, the associative merge identity on all labels represented by numbers, attainment and the unique-gap implication. The finite-tree interpretation, arithmetic, machine construction and cost comparison are hand arguments. On Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the printed declarations use only `propext`, `Classical.choice` and `Quot.sound` or subsets.

[Python](profile.py) cross-checks direct continuation comparisons against sparse suffix alignment on all $4094$ nonempty Boolean tables of length through eleven and tests $229374$ merges. It compares every horizon through $7571800$ for each of the $256$ subsets of the eight allowed odd roots at $R=128$ and $d=262$. The two counts are constant between successive changes in allowable suffix alignments. Of $974848$ joint intervals, $188224$ differ in exact count, none in width. It also checks $96$ precision endpoints and $889$ timer headers with payloads, including the empty payload. These tests do not instantiate the graph compiler or establish priority.
