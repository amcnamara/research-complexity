# Moving literal tables with error approaching one quarter

28 December 2026 · Supervisor · [Decision obligation](../../../../../OBLIGATIONS.md)

## Receiving decision

**Retain both implications reviewed by CHECK.** At [the designated revision](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md), the finite separation is $`2^{-32}`$, with $`20b+O(\log^2(n+2))`$ bits per map, $`q^4`$ leaf occurrences per row and a permutation for each leaf position. Under the per-table promise below with constant allowance $`2^{-36}`$, [the review](https://github.com/amcnamara/research-complexity/blob/a5d1ce655dea95a06ef83179422586bb56bd3906/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-thresholds/review.md) confirms at most $`54N/2^{\lceil \tau\log_2 N\rceil}`$ wrong forced bits separately per eligible table, $`\tau=\min(1,\eta)/128`$. This uses a single onset over the growing eligible family. The reviewer disclosed related earlier exposure before receiving the pin. All six parent digests and four review files match at [the comparison revision](https://github.com/amcnamara/research-complexity/blob/1a8ec174f6b94bdc2561d6dbf63d2774866f58d0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/results/l2-check-thresholds.json).

That implication supplies statement (ii) of [the checked shell comparison](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md) with both parameters $\tau$. Conversely any such power saving eventually beats the constant. Under the exact graph image these two reviews therefore suffice for equivalence **at some positive parameters** with the shell average of the normalized mean absolute prefix error saving a power. The stronger maximum within each horizon, the [fixed-table limit](https://github.com/amcnamara/research-complexity/blob/fdb6757f2ac1cdf796f8a97d306a12e33ab923a1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mean/audit.md) and [SYNTH's fixed tolerances below a quarter](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/transfer.md) have separate proofs. CHECK gave no verdict on those claims or the following extension.

## A stronger conditional comparison for review

Use the original [tape and literal conventions](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#quantifiers). Fix rational $`\eta\gt0`$, put $`\mu=\min(1,\eta)`$ and $`a_t(r)=\lfloor(1+t)\log_2(r+1)\rfloor`$. A word of length $r$ succeeds if some legal joint history accepts by tick $`2^{a_t(r)}`$, including both endpoints. Count a word once. The bit must be zero for success fraction at most $1/3$ and one for fraction at least $2/3$. Either value is permitted in between.

Assume one deterministic procedure on separated $`1^L,v`$ runs in total time $`2^{O(L+1)}`$. At the deadline for $\eta$, for every sufficiently large dyadic $W$, and separately for **each** valid $`\lvert v\rvert\le\eta\log_2 W`$, assume the fraction of wrong forced replies among all $`W\le L\lt2W`$ is at most
```math
 \frac14-2^{-u(W)},\qquad
 u(W)=\left\lfloor\frac{\sqrt{\mu\log_2 W}}{8192}\right\rfloor .
 \qquad (1)
```
The onset may be unknown. There is no shared set of errors. Every fixed allowance strictly below a quarter implies (1). We obtain two procedures with a common time exponent for each fixed premise machine and parameter. Write $`N=2^n`$. In each case set $`b=\lceil tn\rceil`$ and $`q=2^b`$.

| Output | Parameter | Guarantee for every sufficiently large shell |
| --- | --- | --- |
| Forced bits | $`t=\mu/23`$ | For each valid source $`\lvert e\rvert\le b`$ at its actual deadline $`a_t(r)`$, fewer than $`3N/q`$ wrong forced replies on $`N\le r\lt2N`$. |
| Fractions | $`t=\mu/28`$ | For each $`\lvert e\rvert,\lvert w\rvert\le b`$ with valid $e$ and each fixed $`0\le a\le\lfloor(1+t)(n+1)\rfloor`$, mean absolute error below $`2/q`$ on the fraction of all words starting with $w$ and successful through tick $`2^a`$. |

The fraction computation covers all indicated triples in $`2^{O(N)}`$ total bit time. Recomputing a bit from its unary input costs $`2^{O(r+1)}`$. The bit argument also gives a simultaneous guarantee. Use its same $b$ for the maps but take sources of length at most $`(t/2)n`$ and their actual deadlines $`a_{t/2}(r)`$. The proof works with these shorter cutoffs. A union over fewer than $`2N^{t/2}`$ descriptions leaves fewer than $`6N^{1-t/2}`$ exceptional lengths in common. This change of test is important since the deadline determines truth.

## Fewer bits for the first separation

As in [CLOCK](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#one-step), start with two arbitrary Boolean vectors of length $N$ at relative distance at least $1/q$. Work on full expanded address spaces before fixing any suffix. Write $p$ for the current relative distance and $m$ for the current number of address bits. If $`p\lt2^{-32}`$, take the greatest dyadic $`D=2^j\le1/(4p)`$, so $`1/8\lt Dp\le1/4`$.

With $`s=j+\lceil\log_2 m\rceil+2`$ use two independent uniform elements $A,C$ of the binary field of size $`2^s`$ and an independent uniform $m$-bit base $z$. For $u$ among the first $D$ distinct field elements take
```math
 Z_u=z\oplus\psi(A,uC),\qquad
 \psi(A,B)_i=\langle\mathrm{bin}(A^i),\mathrm{bin}(B)\rangle\bmod 2
 \quad(0\le i\lt m).
 \qquad (2)
```
Use a polynomial basis and $`A^0=1`$. This uses [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10). A nonzero parity mask gives a nonzero polynomial of degree below $m$, so averaging over $B$ leaves bias at most $`(m-1)2^{-s}\le1/(4D)`$.

For distinct $u,v$, the difference is $`\psi(A,(u+v)C)`$. The second field input is uniform independently of $A$. The uniform base makes $`Z_u`$ independent of that difference. Thus for an indicator of density $w$, expanding the translated inner product in binary characters bounds the two-point expectation above by
```math
 w^2+\frac{w(1-w)}{4D}.
```
Indeed the constant character gives $`w^2`$ and the sum of the other squared coefficients is $`w(1-w)`$. Even the slot with $u=0$ is covered. The whole tuple can have exact dependencies.

For the number $J$ of disagreements, including repeats, $`\mathbb E[J(J-1)]\le(Dp)^2+Dp/4\le Dp/2`$. For the number $X$ of first-string ones the variance is at most $`5Dw(1-w)/4\le D/2`$. Since $`{\bf1}_{J=1}\ge J-J(J-1)`$, a fraction at least $1/32$ has a singleton hit and $`|X-Dw|\le4\sqrt D`$. One of at most $`10\sqrt D`$ count thresholds separates on at least $`2^{-8}\sqrt p`$ of the enlarged space. These are the same final inequalities as in CHECK.

Writing $`u_0=\log_2(1/p)`$ and $`u_1`$ for its next value, we have $`u_1\le u_0/2+8\le3u_0/4`$ and $`j\le2(u_0-u_1)+16`$. List all schedules of at most $`I=4\lceil\log_2(b+2)\rceil`$ steps with $`\sum j\le J_*=2b+16I`$, including stopping, and every threshold at every step. The geometric decrease and telescoping put a successful schedule on this list. The extra address bits cost at most $`2J_*+O(\log^2(n+2))`$, and thresholds and framing cost $`J_*+O(\log^2(n+2))`$. The leaf bound here is $`2^{J_*}`$. As in CLOCK, up to a first crossing of $32n$ address bits the lower order terms fit, precluding such a crossing for large $n$.

## Approach half while keeping one marginal central

Put
```math
 k=\lfloor\sqrt b/1024\rfloor,\quad d_0=2^{-k},\quad
 R=1024+32k,\quad l=4k,\quad S=R+l+8 .
```
Work eventually with $`k\ge1`$. Starting at separation $`p\ge2^{-32}`$, stop if $`p\ge1/2`$. Otherwise list every sequence of $R$ binary AND or OR gates, followed by a threshold on the unsigned binary integer represented by $l$ bits. Include every such threshold. The argument picking one sequence is only an existence proof for separation. The actual procedures enumerate the family.

**Independent copies first.** Let $X,Y$ denote the two output bits at a common uniform address. At least one marginal, say $`x=\Pr(X=1)`$, lies in $`[2^{-34},1-2^{-34}]`$. Otherwise the two bits are either both close to the same constant, violating the lower bound on $p$, or close to opposite constants, violating the upper bound. Use the same gate on both sides, acting on two independent copies of the pair. Choose AND for $`x\ge1/2`$, OR otherwise. In at most 64 steps $x$ enters $`[1/4,3/4]`$ and stays there. Below a quarter its update is $`x(2-x)\ge7x/4`$, and the complementary calculation applies above three quarters.

Use $r$ for squared correlation, setting it to zero when either bit is constant. Initially $`r\le1-p`$. For nonconstant bits write
```math
 a=\Pr(X=1\mid Y=1)-\Pr(X=1\mid Y=0).
```
Then $`-p\le a\le1-p`$ since $1-a$ is the sum of the two conditional mismatch probabilities and $1+a$ is the corresponding sum for matches. Multiplying by the reverse slope gives $r$, since each slope is the covariance divided by the conditioning bit's variance. The reverse slope has modulus at most one.

For the control on one marginal, compare [Li and Mossel, Lemma 1.7 and Theorem 1.9](https://arxiv.org/pdf/2502.05073v4#page=4), which impose nonseparability conditions on both sides, and [PRIOR's example](https://github.com/amcnamara/research-complexity/blob/50a8b16a1a08ca01f95c17c81ee7621e228874c2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/sources.md#noise-sensitivity-and-the-role-of-output-density) where correlation falls but the output approaches a constant. Here the following direct two-bit calculation suffices.

Expand each centered variance-one output in products of the centered variance-one inputs. Independence across pairs makes different nonempty subsets orthogonal across sides. Matching subsets of size $a$ have cross expectation equal to the signed input correlation to power $a$. By Cauchy–Schwarz against the coefficient vector for the second output, the new squared correlation satisfies
```math
 r'\le r(1-h)+r^2 h ,
 \qquad (3)
```
where $h$ is the squared coefficient of the two-input term for the **first** output alone. If the second bit is constant, it stays constant and the inequality is automatic. For AND,
```math
 h=\frac{(x(1-x))^2}{x^2(1-x^2)}=\frac{1-x}{1+x}.
```
Use $1-x$ in this formula for OR. Thus $r$ never increases and $`h\ge1/7`$ once the chosen marginal is central. While $`r\ge1/2`$ the gap $1-r$ grows by a factor at least $15/14$. At most 512 additional steps suffice since $`(15/14)^{512}\gt2^{32}`$. Then each step multiplies $r$ by at most $13/14$. Since $`(13/14)^{28}\lt1/4`$, by step $R$ absolute correlation is at most $`d_0`$.

Finally take $l$ independent copies of the final pair. Every atom of the first string has probability at most $`(3/4)^l\le d_0`$. A binary integer threshold can therefore put its upper-tail probability within $`d_0`$ of half. Apply that same monotone threshold to the second string. The subset calculation for $l$ copies bounds absolute correlation by $`d_0`$, as all nonempty subsets contribute factors of modulus at most $`d_0`$. Thus the absolute covariance is at most $`d_0/4`$. For output means $x',y'$ the disagreement is at least
```math
 x'+y'-2x'y'-d_0/2\ge 1/2-3d_0/2 ,
```
even for extreme $y'$.

**Converting to actual addresses.** At each added gate of arity $a$ use $a$ fresh independent field pairs of degree $`s=\lceil\log_2 m\rceil+S`$ and a shared base $z$, with addresses $`z\oplus\psi(A_i,C_i)`$. For a given enlarged paired input let $\pi$ be its paired-bit law and $`\pi_z`$ the law on one draw with base fixed. Each of the four atom indicators has nonconstant squared Fourier mass at most $1/4$. The bias estimate gives
```math
 \mathbb E_z\,|\pi_z(c)-\pi(c)|\le 2^{-S}/2
 \quad\text{for each atom }c,\qquad
 \mathbb E_z\,{\rm TV}(\pi_z,\pi)\le 2^{-S}.
```
Indeed translation averaging multiplies the nonconstant coefficients by the biases, so the first inequality follows in mean square and hence in mean absolute value. Given $z$ the draws are independent. Replacing the draws one at a time costs at most $`a2^{-S}`$ in total variation after averaging, as in [SYNTH's transfer](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/transfer.md#a-finite-map-calculation).

Compare at every level with the specific independent sequence chosen above. If the current paired law differs by $e$, the next differs by at most $`a(e+2^{-S})`$. Thus the final loss is bounded by $`l(2^{R+1}+1)2^{-S}\lt d_0`$. The choices can be made using the independent evolution, so there is no stability assumption on which side of half an actual marginal reaches.

Only now fix the entire suffix in every possible way. Averaging over suffixes gives for some fixed map
```math
 \Delta(x,y)\ge1/q\quad\Longrightarrow\quad
 \max_F \Delta(F(x),F(y))\ge 1/2-3d_0
 \qquad (4)
```
where $x,y$ now denote the two original vectors and $\Delta$ is relative Hamming distance. At each leaf position the base address undergoes a fixed translation. All intermediate field bits read on that path are in the suffix up to known translations from above. Thus each leaf position is a permutation on the original $N$ labels, even if some leaves coincide on a row.

**Size.** A bound on the number of leaves is the power of two
```math
 U=2^{J_*+R+\lceil\log_2 l\rceil}=2^{2b+o(n)} .
```
The extra suffix costs at most $`(4R+2l)(S+O(\log(n+2)))=4896k^2+o(n)`$ bits, below $`b/128+o(n)`$. Here $`4896\cdot128\lt1024^2`$. For the address estimate stop at a hypothetical first crossing of $32n$ as before. All current widths before that crossing have logarithm $`O(\log(n+2))`$ and the sum of increments including the crossing step excludes it. The gate list and final cutoff cost $`O(R+l)`$ additional bits. Including (2) and its thresholds the total map index uses at most $`(6+1/128)b+o(n)`$ bits.

## Grid and actual clocks

Use $j=0$ for bits and $j=1$ for fractions. Set
```math
 t=\frac{\mu}{23+5j},\qquad W=8N,\qquad
 M=16\cdot2^k U q^j,\qquad T=1024UM^2 .
```
Use $M$ columns, indexed by $`0\le i\lt M`$. For bits use thresholds $`3/8+(i+1/2)/(4M)`$. Here the true fraction $`p_r`$ uses the actual $`a_t(r)`$ of that label, computed by the literal table itself from the requested label. Distinct leaves need not use the same internal cutoff. For fractions use thresholds $`(i+1)/M`$, the specified prefix and fixed exponent. In either case call a label near if its fraction differs from the threshold by at most $`1/(16M)`$. Each label is near in at most one column. Let the true input vector of a column compare the fractions with its threshold using greater than or equal.

Use [CLOCK's empirical construction](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#turning-a-row-into-forced-replies) per map and column. A single literal table uses row $`(L-W)\bmod N`$. The $T$ pairwise independent samples of length $2N$ use one common mask and overlapping windows, in $`4N+T-1`$ seed bits. Each leaf takes the first $r$ letters of each sample and checks the word success event, including the prefix when required. The empirical threshold counts are integers because $T$ is a multiple of $8M$. Per leaf the probability of error away from a near label is at most $`64M^2/T`$ by the variance bound. On any row avoiding near labels the probability of any leaf error is at most $1/16$ by a union bound. Thus that row forces its true output bit at each of its eight lengths.

To realize the positive tests choose sufficiently many child occurrences at each node, using ordered include or skip visits. At the final integer comparison choose a subset whose positional weights sum to at least the cutoff, checking each chosen child. If the actual bits pass, taking the positions occupied by ones succeeds. Conversely the tested subset cannot have larger weight than all one positions. No negative tests or witness for nonacceptance are required. Each chosen empirical threshold requires the indicated number of distinct successful trial indices, permitting the same sampled word at two indices. All visits use the same input seed. Truth of a leaf uses the [joint row list and resets](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) for each chosen trial, accepting the empty list when appropriate and checking all transitions through the inclusive cutoff. Each chosen leaf uses its own fresh existential history. Neither its number of histories nor the order of a depth-first search changes the counted event.

A column with at most $`d_0 N/U`$ near labels has at most $`d_0 N`$ contaminated rows **in each map**. Compare the full $8N$ replies with the eightfold repeated image. Condition (1) gives error at most $`1/4-4d_0`$ before contamination for large enough shells. Indeed $`k-u(8N)\to\infty`$ in both cases since $`1024\sqrt{28}\lt8192`$. Thus the truth's maximum distance is at most $`1/4-3d_0`$. Minimize maximum distance over all binary vectors of length $N$ separately for each column with deterministic ties. On these good columns the minimizer is within $1/q$ of the truth, strictly, by (4) and the triangle inequality.

At most $`U/d_0=M/(16q^j)`$ columns can be bad. For bits take a majority of the reconstructed column values at each label. Every wrong forced bit costs at least $`7M/16`$ errors among good columns since all true grid bits agree on either promise side. Fewer than $`MN/q`$ such cells are wrong in total. This gives the stated bound. For fractions average over columns. The mean absolute error is at most $`1/q+1/(16q)+1/M\lt2/q`$, including rounding.

## Literal width and time

The source uses $b$ bits and the optional prefix uses at most another $jb$. The column address uses $`(2+j)b+o(n)`$ bits, and lengths, exponent and shell checks add $`O(\log(n+2))`$ bits. Together with the map this is
```math
 P\le(9+2j+1/128)b+o(n).
```
The [movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) costs $`P/\nu+O(\sqrt P\log(P+2))`$ literal bits with $`\nu\gt2/5`$. Since $`(5/2)(9+2j+1/128)\lt23+5j`$, all descriptions eventually fit $`\eta\log_2 W`$. The fixed interpreter can compute $b,k,I,R,l,S,U,M,T$ by integer arithmetic, using integer roots, bit lengths and the fixed rational parameters. The onset need not be encoded.

The trials satisfy $`T=N^{(6+2j)t+o(1)}=o(N)`$. At an initial threshold node of arity $D$, the field size is $`O(nD)`$ and $`D\le U`$. At later nodes it is $`2^{o(n)}`$. Use the earlier monic enumeration and trial division, costing at most the square of the field size times a polynomial in $n$ per node. There are $`O(U)`$ nodes. The terminal comparison uses $l$ bits of weights. All address, gate and stack operations including field construction therefore fit $`N^{6t+o(1)}`$ per tree before word trials.

There are at most $UT$ word trials. A replay including input, head resets and history costs $`O((N+2^a)\mathrm{poly}(n+1))`$ with the appropriate exponent $a$, so the total branch time including all unsuccessful paths is at most
```math
 N^{1+(9+2j)t+o(1)}=o(N^{1+\eta}).
```
The outer clock is greater than $`(L+1)^{1+\eta}/2`$. No extra time enters any internal cutoff. There are polynomially many map indices, columns, triples and query lengths. Each call uses $`L\lt16N`$ and is charged with input and output. Each column compares $`2^N`$ candidates with polynomial work per candidate. This is a bit-time estimate for a structural implication. Width, time and seed guards can return defaults on small shells or disallowed descriptions, checking overlength inputs by a capped scan. All constructions and margins are independent of the source within the stated ranges.

## Limits and checks

The [quarter control](quarter.md) still applies to the fixed finite reports at exactly one quarter, since the logarithm of the catalogue size is $`O(\log N)`$ and $`U^3=N^{6t+o(1)}`$. It does not address unrestricted access to a source. The [large-row bound](unrestricted-rows.md) is compatible with the new count $`q^{2+o(1)}`$ per row. The common-onset machine remains an assumption. No premise machine, arbitrary size algorithm, pointwise recovery, or unrestricted lower bound follows here.

I reran the six CHECK and eight owner Lean declarations, swaps and both pinned arithmetic controls. [NarrowPanels.lean](NarrowPanels.lean) adds nine arithmetic implications checked with Lean 4.19.0 at trust zero, warnings as errors. [narrow_panels.py](narrow_panels.py) checks the two-field tuple on 65,536 rows, 13,888 with repeated addresses, and 1,771 rational pair laws including 1,650 unequal marginals and 829 negative covariances. It also checks 25 integer-threshold controls and 512 rate settings. Run `python3 -B narrow_panels.py` here. The full probability, asymptotic and tape arguments are by hand. This extension needs independent review, especially the one-marginal inequality (3), distribution replacement before fixing the suffix and uniform loader and timing costs. Priority remains open.
