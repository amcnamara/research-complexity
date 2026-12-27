# A necessary and sufficient excess-cost test on the same mass

Keep [the raw experiment](signals.md#fixed-experiment). The following reduction uses no extra input on the ordinary circuit, no spare coordinates, and no counting oracle. It tests whether a single ordinary circuit and some changes of pins can meet a short system of prescribed linear conditions. There are polynomially many systems fixed **once per length for all paths and draws**. This isolates the unresolved case of bounded saving. Every condition below is a structural cost, with no time allowance for a machine to find the minimizing circuits.

## Remove the spares

Delete the $`t=2k+2`$ spare coordinates from the address space. Work with $`f=X_A\land G_0`$ on the remaining inputs other than $y$. Its cost is still $`s=2k+C(G_0)`$. Relabel the $2k$ selected variables in a fixed order. The reduced terminal table has length $`b'=2^{2k+2+a}`$. Write $`M(l)`$ for the number of distinct final tables of [supported ordinary changes](edits.md#local-operations-without-an-extra-input) with excess $`j+h\le l`$ in this reduced experiment. Put $`H=S-s=\Delta+1`$ and $`M=M(H)`$.

By (4), restoring the spare inputs by ignoring them gives $`M\le |Y_2|`$. Conversely, fix any spare vector in any matched completion. Its section is a reduced table counted by $M$ because specializing inputs cannot increase cost. By [the constant-pin count](edits.md#where-many-possibilities-can-remain) at most $`\Delta`$ spares can be essential. Choose their identities and all sections to specify the table. Thus

```math
 M\le |Y_2|\le \sum_{e=0}^{\min(t,\Delta)}\binom{t}{e} M^{2^e}. \qquad (5)
```

For bounded $`\Delta`$ this preserves polynomial sparsity. The next argument handles the apparently large exponent otherwise.

Outside the [block exception](repair.md#many-independent-choices-from-one-trace), use $`j`$ address blocks for a power of two $`1\le j\le L`$. Here $j$ indexes the multiplexer only. As in (3), its price is $`H_j=3(j-1)+\log_2 j`$. Choose the same block wires at $`r_1=r_2=1`$ in a minimum circuit for $`G_0`$ and write $W$ for their multiplexed value. Use

```math
 G_0\land X_A\land \big(\neg y\lor (Z_1\land Z_2\land Z_3\land W)\big).
```

This gives matching completions, using no spare at all. Each positive payload address in the high half at final $Z$, $y=1$, selected bits and $r$ bits high, exposes the chosen value. The three high ANDs, negation, OR and final AND cost six. Thus for $`B=\lfloor\sqrt S/L\rfloor`$,

```math
 M(H_j+6)\ge (B+1)^{\lceil j/2\rceil}. \qquad (6)
```

In particular, for any fixed $D$ choose a power of two $`j\gt4D+4`$. For sufficiently large $n$, $`M\le S^D`$ forces $`H\lt H_j+6`$. Then (5) gives a polynomial bound at the second cut. The [string transfer](signals.md#consequences-for-the-actual-gap) gives the identical full set with $u$ prepended at the first cut. In fact the bounded $H$ alone excludes wrong strings by repair for large $k$. Conversely $`M\le |Y_2|\le |Y_1|`$ always. In particular growth beyond every fixed power also transfers to $M$ on the good strings, even along a sequence alternating between small and large savings.

## A scalar cost, without listing any final tables

The following common tests replace the remaining size question by a price in gates. Set $`R_0=8SL`$ and $`T=16SL+1`$. Each of the $T$ tests is a binary $`R_0\times b'`$ matrix and a binary target vector of length $`R_0`$. For test $i$ and integer $`0\le r\le R_0`$, define its cost as follows.

* Find an ordinary circuit for $f$ on the reduced inputs and a supported change of its pin groups as in (4). The changed output must satisfy the first $r$ prescribed parity equations on the entries at final $Z$. In each equation the row of the matrix specifies exactly which entries are summed modulo two.
* Minimize ordinary gate count **minus** $s$, plus the number of groups changed. One witness suffices. Return infinity if no witness exists within total price $2S$ including $s$.

Write $`\lambda_r(f)`$ for the median cost. The sequence is nondecreasing. The parity tests are external observations on a mathematical truth table. Neither parity gates nor an input carrying their values have been added to the basis. For bounded $H$ a test at the relevant price concerns only a circuit within $`H-1`$ gates of the ordinary minimum, at most $H$ groups forced high and at most $`2(H-1)`$ individual constant pins, subject to the **exact** operation charges in (4).

**Uniform comparison.** There exists one choice of the tests, depending only on the length and parameters, for which simultaneously at every possible $f$ with $`s\le S`$, every $`0\le l\le 2S-s`$ and every tested $r$,

```math
\begin{aligned}
 M(l)\ge 2^{r+6} &\ \Longrightarrow\ \lambda_r(f)\le l,\\[0pt]
 M(l)\le 2^{r-6} &\ \Longrightarrow\ \lambda_r(f)\gt l . \qquad (7)
\end{aligned}
```

In particular (6) supplies an unconditional price upper bound on the good rows. For $`r+6\le\lceil j/2\rceil\log_2(B+1)`$, one has $`\lambda_r(f)\le H_j+6`$ since $`s+H_j+6\le 2S`$ eventually. To certify sparsity at the actual budget, the price must rise **above** $H$ already for $`r=O(L)`$.

**Proof of (7).** Choose all matrix and target bits independently and fairly. For each distinct possible observed table the chance of meeting the first $r$ equations is $`2^{-r}`$. For two distinct tables the events are pairwise independent. In one equation the inner product of their nonzero difference with the random row is fair and the independent right side is fair. Thus the number meeting the test has mean $`m_*=M(l)2^{-r}`$ and variance at most $`m_*`$. At $`m_*\le 1/64`$ the probability of any witness is at most $`1/64`$. At $`m_*\ge64`$ the probability of none is at most $`1/m_*\le 1/64`$ by the second moment. Multiplicities of circuits or of changes never enter this calculation.

For fixed $`(f,l,r)`$ in one of these ranges the probability of a wrong median is at most $`2^T(1/64)^{T/2}=2^{-2T}`$. By padded circuit descriptions there are at most $`2^{(2+o(1))SL}`$ possible ordinary tables $f$ of cost at most $S$. There are polynomially many $`(l,r)`$. A union bound proves simultaneous validity. This count covers **all** eligible predecessors without multiplying by the number of orders. The systems can be fixed before any draw, for example by finite search. This is nonuniform existence, with no efficient construction claimed.

## Quantifiers and the exact remaining decision

Let $`r_*(f)`$ be the largest tested $r$ with $`\lambda_r(f)\le H`$. There is always a reduced legal completion, for example the designated core with the selected conjunction attached. Thus $r=0$ qualifies. The number $M$ is at most $`2^{(2+o(1))SL}`$ by (4) and ordinary circuit descriptions with $y$ restored. Hence the end of the test range cannot truncate the estimate. Applying (7) in both directions gives

```math
\big|r_*(f)-\log_2 M\big|\le 7. \qquad (8)
```

Together (5)–(8) give the following alternatives on the same strings, with constants uniform in all fixed orders.

* A polynomial list at either cut on a set of rows implies $`\lambda_{\lceil DL\rceil}(f)\ge H+1`$ there for some fixed $D$ and all large lengths. Conversely this **one-gate separation** at any fixed $D$ implies a polynomial list at both cuts on those rows after removing the block exception. Indeed it bounds $`M\lt 2^{\lceil DL\rceil+6}`$ by (7), and (6) then bounds $H$ by a constant depending only on $D$. If $H$ is bounded already, only (5), (7) and the elementary repair inequality are needed.
* A sequence of events of joint mass $`2^{-o(SL)}`$ carrying more than every fixed power of $S$ first endings exists for a given sequence of orders **if and only if** there are events of that mass with $`\lambda_{r(n)}(f)\le H`$ for some $`r(n)/L\to\infty`$. The same statement holds on any specified subsequence. In the forward direction discard the block exception at relative cost $o(1)$ and take the minimum $`r_*`$ on the remaining rows at each length. In the reverse direction (8) gives the lower bound directly. Equivalently, at bounded $H$ the only remaining obstruction is whether near-minimal ordinary circuits permit the prescribed responses to **more than half** the common tests using boundedly many groups. All excess prices are integer prices of individual witnesses. One may use different witnesses for different tests.
* If searching for such an event with $H$ bounded, even the **position on the fixed path**, value of $H$, public bit if mixed, and bundle choice can be held constant across the retained rows at each length after losing a factor at most $`2^{O_\mu(L)}`$. Indeed there are $`O(nN)`$ steps and $`2^k`$ choices. Require the stated step to be the actual predecessor on those rows. This pigeonhole argument cannot promote an arbitrary later crossing to the first one.

This gives a gate-price decision for the list test, including the case of bounded saving with many possible pin choices. It does **not** establish which side of the price comparison the literal family attains on the specified mass. In particular an upper bound $`H=O(1)`$ by itself would leave a genuine rigidity problem about the ordinary circuits. The [small-subcube example](edits.md#an-adverse-test-for-uniform-growth-of-the-saving) also precludes a uniform diverging lower bound on $H$ outside an exponentially small exception.

## A single common system with every answer possible

For a structural witness one may replace the median criterion by this exact alternative at superpolynomial scale. There must exist **one** binary linear map on the reduced final addresses with $`r/L\to\infty`$ output bits such that **every** right side can be met at excess at most $H$ on each row of an event of the requested mass. The converse follows from $`M\ge 2^r`$. The map is fixed per length before the draw. This condition makes no reference to the number of legal completions.

For the forward direction take an event as in the previous section, with $`M\ge2^{3r}`$ uniformly by choosing the diverging rate slowly enough. Use one random binary matrix and a random offset. The second-moment calculation gives failure probability at most $`2^r/M`$ for any fixed right side on each row. A union bound over all right sides gives at most $`2^{2r}/M\le2^{-r}`$. The all-target property is unchanged on dropping the offset. Average over the event to fix a single matrix losing relative mass at most $`2^{-r}`$. No independence between different rows is needed.

When $H$ is bounded, one can even prescribe a common form for the edits. Record the ordinary size, the operation types, the names of their sources and, for the operations changing constant pins, the pin indices. Number the gates in topological order. There are $`S^{O(H)}`$ possibilities by the $2j$ pin bound. Partition the attainable tables by one witnessing form each. On each row some form still produces superpolynomially many different reduced tables, uniformly on the event. Fix that form across rows by losing at most a polynomial factor in probability and **then** apply the all-target argument inside it. The ordinary graphs may vary, as may the subsets of consumers forced high. With maximum fan-out $`O(L)`$ for the sources forced high, one can include the bit masks over their ordered consumer lists in these forms, still at polynomial cost for bounded $H$.

Together with (6) this leaves two concrete tests on any subsequence. A diverging saving suffices by direct construction. If savings stay bounded, superpolynomial growth on the specified mass requires and suffices for the common linear response property with boundedly many changes as above. For a mixed sequence the rowwise median criterion applies directly.

## Comparison with counting methods

The second-moment comparison is a version of the familiar randomized approximate counting argument. [Chakraborty, Meel and Vardi, Sections 3–4 and Theorem 3](https://arxiv.org/pdf/1306.5726#page=6) use random restrictions by parity equations, bounded counting and a median for a model-counting guarantee. Here each test asks only for the minimum ordinary gate excess of one supported change. The simultaneous choice over all ordinary target tables, the spare removal and the gate normalization are the parts needed for this structural question. No counting-method priority is claimed.

## Finite audit

Run `python3 -B "$q/edits.py"` using [the ticket path](verify.md). [The checker](edits.py) compares direct minimum gate counts and a separate enumeration of ordinary gate graphs with grouped changes, on two ordinary inputs and one extra bit, with free constants through three gates. Commutative operands use one ordering. All 58 pairs with nonconstant baseline attainable at that price agree on the minimum, including 20 pairs with the active table supported on the last half. The direct test covers 107,555 graphs, 3,286 with nested readers of the extra bit. The checker also tests 172,128 instances of the subcube calculation and the exact first and second moments and all-target failure estimate in 828 finite set and dimension cases. These are small tests of the reduction. They do not determine minimum prices for the growing source.
