# Equality and independent choices in one short MCSP ending

**SOURCE · [source](../../../../../../OBLIGATIONS.md) · candidate.** The entries of a prefix encode an arbitrary string and one bit per pair of choices. A common suffix supplies a string and any set of choices. Exact MCSP accepts if and only if **the strings match and every requested choice was selected**. After supplying the matching string, a fixed pair of suffixes gives opposite labels in both orders on equal fractions of the remaining histories. Each row accepts exactly $`2^k`$ of the displayed suffixes for $k$ independent choices.

There are two motion implications. A deterministic machine must move on many **rejecting** continuations as well as the matching one. A stronger crossing bound on **accepting** continuations requires a cap on earlier work and applies even to guessed paths. Each counts moves on one execution.

## Parameters and observations

Use base-two logs, $`N=2^n`$, fixed rational $`0\lt\mu\lt1/8`$ and $`S=\lfloor N^\mu\rfloor`$. Fix $`0\lt\epsilon\lt1/2`$ and put

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,\qquad m=\lfloor(1-\epsilon)SL\rfloor,\qquad a=\lceil\log m\rceil,\\[0pt]
1&\le k\le\lfloor L/16\rfloor,\qquad R=2^{4k+5},\qquad d=n-a-4k-5,\\[0pt]
b&=m+(R/2)2^a,\qquad c=S-2k-1 .
\end{aligned}
```

Take any such integer $k$. Claims hold for all sufficiently large $n$. Use the [sprint model](../../../../SPRINT.md) and [the same gate convention](crossed.md#the-cut-and-the-labels). All thresholds count gates of the function **represented by** the word. A threshold, circuit, seed, cut location or length is never sent to a machine as part of its input. The bounds even allow free common state, head and tape depending on length and threshold. One fixed finite control and alphabet, one local work head on the integer line, one forward pausable read-only input, permanent marker, no advice channel during execution, one exact verdict, including all work through halt. No support bit.

Addresses in increasing binary order have fields

```math
Z,\quad y,\quad X,\quad D_1,D_2,\quad r_1,r_2,\quad p
```

of widths $d$, one, $4k$, four single bits and $a$ respectively. The $4k$ variables form $k$ pairs of bundles, each bundle consisting of **two** variables. For a set $T$ of bundles write $`X_T`$ for the AND of their variables, with $`X_\varnothing=1`$. Let $A$ choose exactly one bundle from each pair. Independently draw a seed $U$, a uniform string $`u\in\{0,1\}^m`$ and a uniform $A$. Fix a public choice $`\beta\in\{0,1\}`$ for the experiment. Write $`E_\beta(p)`$ for one except at the last address of $p$, where it is $`\beta`$.

Cut after $N-b$ advances, before the next inspection. The remaining positions are the last $m$ bits with $Z$ final and $y=0$, followed by the whole final $y=1$ block. In those first $m$ positions $`X,D_1,D_2,r_1,r_2`$ are all ones. Use these common columns

```math
s(v,T)= v\ \Vert\ \mathrm{table}\big(E_\beta(p)\land X_T\big),
\qquad v\in\{0,1\}^m .
```

The second part ranges over $`X,D_1,D_2,r_1,r_2,p`$ in that order. The prefix $P(U,u,A)$ is specified below. For **each** seed the entire matrix satisfies

```math
\mathrm{MCSP}_S(P(U,u,A)s(v,T))=1
\quad\Longleftrightarrow\quad v=u\ \text{and}\ T\subseteq A . \qquad (1)
```

This includes inconsistent queries selecting both bundles of a pair. Thus for each fixed seed there are exactly $`2^{m+k}`$ distinct rows among these prefixes. Columns $s(v,B)$ with one bundle per pair form the identity. Each row accepts $`2^k`$ columns. Under the source a fixed consistent column has YES mass $`2^{-m-|T|}`$ and an inconsistent one has zero. Membership on independent uniform strings is very unbalanced.

A **second cut** after another $m$ advances on the matching string $u$ leaves only the second part of the column. Now for each fixed pair the two singleton questions give YES/NO and NO/YES with probabilities $1/2$ each, independently across pairs. An independent uniform choice of one singleton makes the answer balanced conditional on the question and conditional on the prefix. A suffix-only rule errs half the time even with advice about the length. At $`k=\lfloor L/16\rfloor`$ the entire first ending has length $`O(S^{5/4}\log S)`$, and for fixed $k$ it has length $`\Theta(S\log S)`$.

## Gate proof

Choose a core $`G=G_{U,u,\beta}(Z,y,r_1,r_2,p)`$ of minimum cost exactly $c$ as constructed below. It ignores $`D_1,D_2,X`$. Its required values are as follows.

* For $y=1$ it is zero except at the final $Z$, where it is $`E_\beta(p)`$.
* For $y=0$ and final $Z$ it is the string $u$ on the last $m$ addresses of $p$, with leading zeros. This is independent of the two $r$ bits.
* For $y=0$ a prescribed nonfinal $Z$ has value one everywhere. Other nonfinal positions carry dispersed data and the part used to attain exact cost.

Set the prefix equal to the restriction of $`G\land X_A`$. On a matching query with $`T\subseteq A`$ use the circuit

```math
G\land X_T\land (X_{A\setminus T}\lor y).
```

Before the last $y=1$ block this agrees with $`G\land X_A`$ because every earlier $y=1$ position has $G=0$. The last part has the requested values. If $`A\setminus T`$ is nonempty, make its conjunction, OR in $y$, AND with $G$ and the other variables. This takes $2k+1$ gates beyond the core, exactly the budget. When empty, omit the parenthesis and use $2k$ gates. No constant is needed on either branch.

For any candidate circuit set all variables of $`A\cup T`$ to one in succession. Each is essential at its turn. At the nonfinal marker with $y=0$ and other variables one we see each selected variable in $A$. On the last $y=1$ block choose any nonfinal $p$ to see each variable in $T$. These witnesses avoid the possible string error. Each restriction removes at least one direct reader by [constant propagation](crossed.md#why-an-extra-gate-matters). The output remains nonconstant since some earlier $y=1$ address is zero and the marker stays one. Thus at least $`2|A\cup T|`$ gates disappear even in a shared circuit. Set the remaining $X$ variables to one by restriction. This cannot increase cost.

The resulting function is $G$ except possibly on the last $m$ entries of the final $y=0$ block. If $`v\ne u`$, the change is nonempty and confined to $`D_1=D_2=1`$. Restrict first $`D_1=1`$, then $`D_2=0`$. Each bit is essential when restricted, and the latter choice restores $G$. Consequently **every** realization has size at least

```math
c+2|A\cup T|+2\mathbf{1}[v\ne u]. \qquad (2)
```

Either violation costs at least $c+2k+2=S+1$. The pair of variables per bundle protects against the one gate of available slack. These lower bounds hold even with free constants and the YES circuits work with paid constants, by propagation at the nonconstant core.

**Literal last bit.** On any YES in (1) the function ignores both $D$ bits and costs at least $S-1$ by (2). Flipping the last bit activates both, so the same two restrictions recover the YES table and prove cost at least $S+1$. Taking a fair mixture of the two public experiments, with $v=u$ and e.g. $T=A$, makes the two literal final bits a balanced crossed pair. At this last cut the only correct bit is $`\beta`$. Equation (1) concerns the common columns **within** each fixed experiment. We do not assign mixed-experiment labels at the first cut.

## A cheap starting circuit and exact saturation

The following uses the single field in the [supervisor comparison](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) with **both** tables packed. Put

```math
q=2^{\lfloor(\log(\epsilon SL/8))/2\rfloor},
\qquad D_0=\lceil4/\mu\rceil,\qquad K=\lfloor q/(4D_0)\rfloor,
\qquad H=\lfloor Kq/2\rfloor .
```

In particular $`\epsilon SL/32\lt q^2\le\epsilon SL/8`$ and $`H=\Theta_{\mu,\epsilon}(SL)`$. For $y=0$ assign the following disjoint regions.

1. Where $Z$ starts with zero use the address $(Z,p)$. Let $x$ be its low $`\log q`$ bits, contained in $p$. Treat $x$ as a field element in a fixed polynomial basis over the binary field. Group the remaining bits $w$ into consecutive $`\log q`$-bit coefficients with fixed zero padding. Let $`P_w`$ be the resulting polynomial over the field of size $q$. Use $`U_{x,P_w(x)}`$ for independent fair $`q^2`$ bits $U$.
2. Where $Z$ starts with $10$ begin with $`r_1`$. This region is available for increasing cost.
3. Use $Z$ beginning with $110$ for the constant one marker. Use the prescribed padded $u$ at the final $Z$. Set all remaining positions to zero.

For $y=1$ use the earlier specification. Computing $`P_w(x)`$ costs $`O_\mu(n^2)`$ by Horner evaluation. The degree is at most $`D_0`$ eventually. A step at width $i$ needs at most $`i^2`$ products, $`i^2`$ XORs for convolution, at most $`i^2`$ for fixed linear reduction and $i$ for addition. A four-gate XOR suffices. Address tests and branch selection add $O(n)$ gates.

For each of the two arbitrary lookups of length $`B\in\{q^2,m\}`$ use $`w_0=2^{\lceil\log(L^2)\rceil}`$ columns and groups of size at most $`p_0=L-4\lceil\log L\rceil`$. The length is padded to the next power of two with **leading** zeros. Decode both address fields by shared prefix trees and precompute subset ORs in each column group as in [the first construction](crossed.md#many-exact-cores-with-a-prescribed-ending). Only the last $`\lceil B/w_0\rceil`$ rows need combining. The cost is at most

```math
\lceil B/w_0\rceil(\lceil w_0/p_0\rceil+1)
+\lceil w_0/p_0\rceil 2^{p_0}
+O(B/w_0+w_0+n)
= B/L+o(S).
```

This includes shared negations and a zero wire. The two lookups and all other costs total at most $`(1-\epsilon+\epsilon/8+o(1))S\lt c`$.

Use the [one-gate substitutions](https://github.com/amcnamara/research-complexity/blob/11fba9bad1800d4c3825651c90aeaca160e35d01/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md) applied in [MOTION's six-ending construction](https://github.com/amcnamara/research-complexity/blob/c216646319f3b6fdeccea1786e9c13e46acf5b53/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/source.md). In region 2, from $`r_1\lor F`$ with $F$ initially zero, substitute $`r_1\gets r_1\lor r_2`$. Append one literal at a time to $`r_2`$ to test a point of the remaining $d-2+a$ address bits. For a positive literal use $`r_2\gets r_2\land x_i`$. For a negative one negate, OR with $`x_i`$ and negate by three successive substitutions. Finally substitute one for $`r_2`$. This adds the point to $F$ and preserves the form for the next point. Each intermediate substitution adds at most one gate by feeding one new wire at every use of an input to an optimal circuit. All other regions ignore both inputs and stay fixed.

There are $`2^{2^{d-2+a}}`$ possible endpoints by evaluating at $`r_1=0`$. The log of the whole YES catalogue is $O(SL)$ by [padded descriptions](../../../../CONTROL.md), while $`2^{d-2+a}=N/(4R)\gg SL`$. Hence some sequence exceeds $c$. Its first crossing has a predecessor of **exact** cost $c$. Fix such a choice for every seed and string before any machine, for instance in a fixed enumeration. Ignored inputs do not change this nonconstant cost. Generation of a certified predecessor has no efficiency guarantee.

## Deterministic work on a real rejection

At the first cut fix $U,A$ and range over $u$. Normalize early decisions by draining in remembered states. For a fixed deterministic decider with $Q$ states and work alphabet size $`J\ge2`$, group histories by the state and the relative tape within distance $r$ of the current head. Absolute position is invisible. There are at most $`QJ^{2r+1}`$ groups. For any $t$ the fraction of strings in groups of size at most $`2^t`$ is bounded by

```math
QJ^{2r+1}2^{t-m}.
```

Use $`r=\lfloor m/(8\log J)\rfloor`$ and $`t=\lfloor m/2\rfloor`$. Except on mass $`2^{-m/4+O_M(1)}`$, for **each** $`T\subseteq A`$ the matching suffix and at least $`2^t`$ wrong strings $v$ with that same query all require more than $r$ later work moves on this row. Indeed for $v$ from the same group compare the accepting run on its own row with the rejecting run on the current one. Before leaving the neighborhood on this common suffix both configurations undergo identical transitions, including every pause, write and marker step. Opposite verdicts require leaving. Use a different row as the rejector to get the matching-column claim. The two branches are alternatives from one common prefix configuration. This charges neither a sum over branches nor a particular tape layout.

The suffix **family** is fixed before the machine, but which wrong strings force this many moves can depend on it. The count need not give a constant fraction of independent wrong strings. A sound guess can prepare a different configuration on each accepted column. More importantly, completeness does not require acceptance from any specific alternative configuration, and common rejecting trajectories are not supplied by nondeterminism. When choosing one accepting path per matching string at a fixed query, the same collision count can still force a read on that accepting path and a long rejecting branch by replay. It does not couple all the other query paths to the same prepared configuration. A guessed machine could also include an immediate rejecting branch. No short guessed full-machine run is asserted here.

## A stronger price on acceptance after a cheap prefix

The following adapts the [supervisor's clipped crossing argument, equations (1)–(3)](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) to **separated** data chunks. Its equality graph does not need to be assumed. It gave a charge at scale $S$ on a different source with a contiguous initial data string. Here the scale is $SL$ and the number of designated positions is diluted by $R$.

Choose all parameters and the source before a machine, then fix one machine. It may also use local nondeterminism with full-domain soundness on every accepting path. Outside seed mass $`2^{-\Omega_{M,\mu,\epsilon}(SL)}`$, the next inequality holds simultaneously for every prefix $P(U,u,A)$ in either experiment, every accepting path on any extension of that prefix to length $N$, and every cut after $`i\in[N-b,N]`$ advances. In (3) write $P$ for work moves through the cut. Let $I$ consist of the edges between the extreme work positions reached through the cut, and $`H_e`$ count traversals of edge $e$ **after** the cut through halt. Then

```math
\frac{P}{\sqrt{SL}}+\frac{1}{SL}\sum_{e\in I}\min\{SL,H_e\}
\ \ge\ c_{M,\mu,\epsilon}\frac{N}{R} . \qquad (3)
```

The positive constant is independent of $k$ in its range. On $P=O(N)$ the first term is negligible since $`R\le32S^{1/4}`$. At least $`\Omega(NSL/R)`$ subsequent moves cross edges in the prefix span. For **fixed** $k$ at least $`\Omega(N)`$ of these edges must each be crossed $`\Omega(SL)`$ times, since the span has at most $O(N)$ edges. At the largest allowed $k$ the total after a linear prefix is $`\Omega(NS^{3/4}L)`$. All cuts can reuse the same transitions. No summation over cuts is made.

### Designated chunks

Use the leading-zero $Z$ region at $y=0$ with all $X,D,r$ bits set to one. The $p$ coordinates of each such block are contiguous. This gives $`M_0=2^{d-1+a}=N/(2R)`$ positions in disjoint chunks of $q$ consecutive bits each, all before the first cut. The intervening data are unrestricted for the crossing argument. The leading bit condition is on $Z$ and the condition on $X$ works for **every** $A$. All designated entries are seed coordinates independent of the outcome of saturation. Distinct $w$ give distinct polynomials of degree at most $`D_0`$, so two chunks share at most $`D_0`$ coordinates. In any $K$ chunks at least $`Kq-D_0\binom K2\ge H`$ different fair bits occur. This is a bound for every set of chunks. We will not condition the seed law on an adaptive choice of that set.

### Transfer of the crossing count

Fix one cut. Normalize early acceptance by draining with stationary work head in remembered states. Paths with $`P\gt Nq`$ already meet (3). Take $g$ bits per work symbol, $`W=\lfloor H/(32g)\rfloor`$ and tile the line at spacing $W$. Let $C$ count pre-cut boundary traversals and $B$ the sum of post-cut crossing counts capped at $W$ over tile boundaries in $I$. Averaging over the same offset for both gives a choice with

```math
qC+B\le (qP+\sum_{e\in I}\min\{W,H_e\})/W.
```

Assign advances to the departure tiles. At most $C$ designated chunks split between tiles, since each occupies a contiguous input interval. Sort intact ones by tile and then input position. Form $`J_0`$ consecutive groups of $K$ chunks, with at most one leftover group. Thus $`M_0\le q(C+K(J_0+1))`$. On each tile split its pre-cut visits into portions at the last advance of the earlier group's chunk when successive groups share the tile. Give each full group its corresponding portions, including visits between its chunks. A tile with no designated intact chunk need not be assigned. Crucially the **whole** portions move with the donor, including the nondesignated inputs they consume.

For clarity the following counts describe the replay used here.

* Record shift, tile identities relative to the initial head, ordered visits per portion, cursor, work offset, state, held input symbol and crossing, cut, halt and mark flags at ports. Include tile snapshots at marked ends. At most $`J_0`$ marks and $`C+J_0+1`$ pre-cut visits suffice. Ordinary counts and fields take $`O_M(n)`$ bits under the prefix cap, without timing the pauses.
* For a full group's final portion on a tile at the cut, either retain its exact cut contents or replace the later visits too. Use a snapshot on either extreme tile of the prefix span and if a bounding edge has at least $W$ later traversals. The remaining tiles record subsequent visits by entering and leaving side, state, held symbol, flags and the offset for an interior cut start. Record the exact advance count on each positive-advance visit. A crossing writes only its departing cell. Each bounding edge serves at most two tiles. Thus $`O_M(B+W)`$ pays for these snapshots and constant-size post-cut visit fields, with list lengths included in ordinary portion fields. At most $b$ positive visits need $O(n)$ bits each.
* A reference path may independently replace the owned portions of every full group by matching records. Keep unassigned portions and all work outside the prefix span as on the reference. Marked snapshots match at the joins. At the cut either the actual contents agree or the donor supplies its own later visits. Later advances per visit match, so the cursor sequence at visit boundaries is fixed. Both held symbols at a join agree with the reference, including through successive pauses up to the next advance or permanent marker. Initial tape and head are common. Concatenating consumed strings yields a legal accepting run even when nondesignated bits also change. No input clock, time constraint on the mixed run or output other than acceptance is needed.

With self-delimiting record lists (fixed-size counts first), the sum of full group record lengths is therefore at most

```math
O_M\big(n(C+J_0+1)+B+W+nb\big)+2gWJ_0 .
```

For one record $E$ of length $r$ let $`P_E`$ be the set of its patterns on designated positions over all occurrences, including all allowed extensions and accepting paths. Pre-cut cursors fix these positions and they include $K$ chunks. Occurrence has original seed probability at most $`|P_E|2^{-H}`$. If $`\log|P_E|\lt H-r-\lfloor H/8\rfloor`$ this is below $`2^{-r-\lfloor H/8\rfloor}`$. Summing prefix weights bounds the bad mass by $`2^{-\lfloor H/8\rfloor}`$. There is no union over strings or paths. On a reference path the selected patterns produce distinct mixed words since the recorded positions are disjoint. Thus $`\sum_E\log|P_E|\le O(SL)`$ over its full groups by soundness and the YES catalogue.

Summing the good inequalities, absorbing $`2gWJ_0`$ and $`O_M(nJ_0)`$ since $n=o(H)$, gives

```math
J_0 H=O_{M,\mu,\epsilon}(SL+nC+B+W+nb).
```

Use $`Kq=O(H)`$, $`n=o(q)`$ and $`SL+W+nb=o(M_0)`$. For the latter, $`nR^2SL=o(N)`$ follows from the given bound on $R$ and $`\mu\lt1/8`$. Hence $`M_0=O_{M,\mu,\epsilon}(qC+B)`$. The chosen offset and $`W=\Theta_{M,\mu,\epsilon}(SL)`$ prove (3). Union over $b+1$ cut indices preserves the stated tail. No assumption is made about which lengths have a fast prefix.

### Decision

On just the displayed matrix one can compare the strings and answer from the selected bundles. Under the promise and known positions a single earlier payload occurrence with $X$ all ones supplies the string. The nonfinal marker with all but one $X$ bit one reveals whether that bit is selected. This observation supplies neither a uniform full-domain upper bound nor an additive lower bound on extracting the answers. The crossing proof needs full-domain soundness. It also works on a sound guessed path. An early investment of order $`N\sqrt{SL}/R`$ can already satisfy (3). The deterministic rejection argument charges order $m$, which fits inside the order of the short input itself. Neither argument forces a gain beyond every fixed threshold power. The missing decision is how to charge a deterministic computation that has already paid for reorganizing the data before the suffix arrives.

### Checks and attribution

The [first matrix](crossed.md) in this ticket separates balanced questions from identity on a single set of histories using the exact one-wire rule. The construction here uses two independent gate losses per discrepancy, [MOTION's substitution source](https://github.com/amcnamara/research-complexity/blob/c216646319f3b6fdeccea1786e9c13e46acf5b53/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/source.md) and the supervisor's earlier counting argument. [LAYOUT's matching upper controls](https://github.com/amcnamara/research-complexity/blob/d68ab5ee65abcc0fa4e88bbaed01623ceac726b1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/tags.md) use cheaply generated data and enough spare gates for **every** matching tag. In this construction the nonconstructive saturation region is part of the earlier input and the diagonal is within one gate of the threshold. Whether comparably fast full-domain machines exist here is unresolved. In particular the absence of a supplied fast generator proves no lower bound.

The concurrent [PREFIX full-window calculation](https://github.com/amcnamara/research-complexity/blob/dbc4640bce7f24ff86a42c920a4cd3e0e1a48716/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix/windows.md) reaches the same logarithmic scale under a linear prefix cap for the historical small thresholds, with both final bits accepted. Here we work at fixed exponential thresholds and have genuine rejections. The gains overlap in scale.

The [Thistlethwaite research note, section 2 on guessing](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md) already explains why a bound applying to sound accepting paths faces a polynomial-in-threshold ceiling. Equation (3) concerns later traversals under a cap and gives no improvement on the reported total-time exponent. See the [version and search record](verification.md) for Li's independent-set construction and other comparisons. The source and transfer are hand arguments, with independent review and priority open.

Run `python3 -B late.py` and `python3 -B proofs.py` in this directory with the repository's Lean 4.19.0 pin. The [integer and finite tests](late.py) use these controls.

* Eight inputs $`Z,y,X,D_1,D_2`$ with one bit of $Z$, four of $X$, no $r,p$ fields, core $G=Z$, $k=m=1$, $u=1$, $`\beta=1`$ and $S=3$. In this toy set $`D_1=0`$ in the final $y=0$ block to test each selected input away from the payload bit. All 16 decisions over two prefixes, both payload bits and all four bundle sets match exhaustive enumeration of 6,794 YES tables. All four positive cells reject a final flip.
* All 256 three-bit truth tables are reached by the point substitutions with a separate fixed protected region in this small test. It checks preservation after each operation, not minimum sizes.
* Twelve integer tests with $`\epsilon=1/4`$, $`L\in\{256,512,1024\}`$, exponent denominators 9 and 16, and both endpoint choices of $k$ check the lookup allowance, field stages, space for saturation, tail and group margins. No enumeration of exponentially long tables is required for these estimates.

[Axes.lean](Axes.lean) imports the [circuit traces](Loss.lean). `pathLower` checks the accumulation of one gate per differing restriction along a specified path ending at a nonconstant function of known lower bound. `cornerLoss` checks the loss of two gates when the only change is on the joint one-slice of two fresh variables. [proofs.py](proofs.py) builds in a temporary directory with `--trust=0` and warnings as errors. All eight printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The choice of restrictions for (2), exact core construction, word layout, counting and machine arguments remain by hand.
