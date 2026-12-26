# Fixed savings for a bounded number of falls

**Candidate for SEPARATION.** Even without making the output increasing, a one-fall family with ordinary polynomial-size circuits has polynomial size at every **fixed** additive saving from $`\lceil\log_2 N\rceil`$ eventually. The same holds for any constant bound on falls per chain. Thus a proposed adjacent separation of this kind at $r+1$ versus $r$ requires $`N/2^r\to\infty`$ along lengths where the required exponent diverges. This excludes the unpadded [control-pair scale](sources.md#the-control-pairs). It allows the [history scale](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/one.md#prescribed-counts-and-the-limit-of-the-implication), where $`2^r`$ can be much smaller.

Use one Boolean output $f$ on all $N$ raw bits and a size $s$ ordinary circuit. Every binary AND or OR and unary NOT, including input complements, costs one. Constants, inputs, wires and fan-out are free. Circuits are exact and nonuniform. Depth, shared subcircuits and redesign are unrestricted.

## Counting only the falls inside each band

Partition the weights $0,\ldots,N$ into consecutive intervals $`I_i=[a_i,b_i]`$, indexed from zero, each of at most $D$ layers. Let $`d_i`$ bound the number of falls on any increasing chain **inside** interval $`I_i`$. A fall means the answer goes from one to zero. One may take the exact maximum, at most half the layer count rounded down. Put

```math
B_i=\sum_{j\lt i}(d_j+1),\qquad K=\sum_i(d_i+1).
```

**Claim.** For the exact maxima (or upper bounds truncated at the layer bound), the following simultaneous costs suffice.

```math
\text{NOTs}\ \le\ \lceil\log_2 K\rceil,\qquad
\text{all gates}\ \le\ (N+1)^{D+O(1)}(s+1).
```

Assume $1\le D\le N+1$. The exponent hidden in $O(1)$ is absolute. No circuit for a global chain maximum is supplied. Knowing the bounds per band suffices, so no procedure for finding their exact values is claimed.

For $`|x|\in I_i`$, let $u(x)$ be the maximum fall count on an increasing chain inside that band ending at $x$. Clipping $f$ to zero below the band and one above adds no falls. Thus $u$ is the usual [Markov rank up to a point](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/Inversion/Decrease.lean#L162-L220) for the clipped answer, evaluated there. Define

```math
R(x)=B_i+u(x),\qquad S(x)=2R(x)+f(x).
```

Within one band a comparable pair preserves or increases $u$, strictly at each fall, by appending the upper input. Crossing bands strictly increases $R$ even if a fall occurs at the boundary. Thus $S$ is increasing and $`0\le S\lt2K`$. For $`2B_i\le t\lt2B_{i+1}`$, the cut $`[S\ge t]`$ is zero below this band and one above it. At $`t=2B_i`$ it is just a weight threshold. All other cuts in this range require only comparisons of $2u+f$ in this band.

Given the positive cuts, find the last true even cut by binary search, padding ranks with false cuts to a power of two. At one depth, exactly one node has its flag set. OR the products of each flag and its middle cut into one right-turn bit. Complement it once and AND the two alternatives into the corresponding child flags. This shares one NOT across that entire depth. OR the products of final flags with the corresponding odd cuts to recover $f$. There are $O(K)$ binary gates and $`\lceil\log_2 K\rceil`$ NOTs. The common rank and bisection are standard, compare [Fathi v1, Lemma 7 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8).

## One recursion for the local cuts

Fix a band $[a,b]$. For $`|y|\ge a`$, let $L(y)$ be the longest alternating sequence of answers starting with one along a chain of points below or equal to $y$, all at weights at least $a$. Allow the empty sequence. In the band, $L=2u+f$. Indeed, the endpoints of each counted fall give one pair in the sequence, after discarding repetitions. Append $y$ when its answer is one. Conversely every pair in such an alternating sequence contributes a fall, and a final one can be followed by a zero if $f(y)=0$.

For $`a-1\le q\le b`$, compute the following predicates on the remaining bits after fixing some coordinates to zero.

```math
G_{t,q}(y)=[|y|\gt q]\lor\big([|y|\ge a]\land[L(y)\ge t]\big).
```

Interpret the second term as zero below weight $a$. These predicates are increasing. At $q=a-1$ or $t=0$ use $`[|y|\ge a]`$. Otherwise, for each remaining position $j$, clear it to form $`y^{-j}`$. Compute one wire $`z_j=G_{t,q-1}(y^{-j})`$ for all uses at that node and value of $t$. Inside $`a\le|y|\le q`$, the recurrence with true literal signs is

```math
G_{t,q}(y)=
\bigvee_j(y_j\land z_j)
\lor
\big(G_{t-1,q}(y)\land[f(y)=t\bmod 2]\big).
```

An alternating sequence ending strictly below $y$ omits a present coordinate, so the first term suffices. If it ends at $y$, remove its last entry. For the reverse implication the preceding entry has opposite parity and hence lies strictly below $y$. The first entry needs no predecessor.

**Make the recurrence positive.** Compute the requested sign of $f$ using a De Morgan DAG with separate literal wires. Making both polarities of every gate costs at most $2s$ binary gates. Replace each remaining negative literal by $`z_j`$. Force zero below $a$ and one above $q$ by ordinary positive weight tests.

* Inside the band, when the desired cut is one and $`y_j=0`$, clearing that bit leaves $y$ unchanged. The shorter cut is still one. Every required true negative literal is supplied, so the positive DAG cannot lose the answer.
* Inside the band, when the desired cut is zero and $`y_j=1`$, the cleared word has weight at most $q-1$ and cannot meet the alternating-sequence requirement. Thus $`z_j=0`$. The supplied negative wires lie below the true negative literals, so no false acceptance is introduced.

This is the pseudo-complement step of [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) applied directly to a comparison. The same child serves as both a replacement literal and evidence for a shorter input. The source $f$ can be nonmonotone.

Compute $t$ in increasing order at each node, through $`2d_i+1`$ for this band. The recursion on $q$ has depth at most $D$, branching at most $N$. A node costs $`O(N^2+D(s+N+1))`$ binary gates for thresholds, signed copies, inheritance and clipping. At most $N+1$ bands and $`1+N+\cdots+N^D`$ nodes per band give the claimed price. Repeated zero restrictions can also share a node when they clear the same set. A simpler existence check enumerates the bounded deletion paths inside one band, then uses Lemma 5.1 on each increasing cut. That would pay separately for the enumeration and the positive simulation.

## Consequences and controls

1. Suppose each chain has at most $d$ falls for a fixed integer $`d\ge0`$. For a fixed integer $`c\ge1`$ choose $`D=(d+1)2^c+1`$. For $`N\ge D^2`$ the slot bound is

```math
K\le(d+1)\left\lceil\frac{N+1}{D}\right\rceil
\le \frac{(D-1)(N+D)}{2^cD}
\le \frac{N}{2^c}.
```

Hence the budget is at most $`\lceil\log_2 N\rceil-c`$. For $d=0$ this recovers the fixed-saving conclusion of [Kardeş, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10). For $d=1$ it applies to any ordinary polynomial source with one fall, including the proposed history. The degree depends on $c$ and $d$. It does not give an unbounded saving in one fixed degree.

2. More generally, a hard sequence at budget $r$ with a polynomial ordinary source must have $`\sum_i d_i\gt 2^r-\#\{I_i\}`$ eventually for **every** fixed layer bound $D$ and every such partition. Otherwise the displayed construction contradicts divergence of the size exponent there. The local maxima may come from different chains. For example, on five bits reject exactly words starting with $10$ at weight two or $01$ at weight four. Distinct zeros are incomparable. The global maximum is one fall but the bands $[0,2]$ and $[3,5]$ each need one in this calculation. Summing them gives an upper bound on slots, with no assertion of necessity for a different construction.

3. A large number of new positive inputs can be immaterial. Suppose the final bit is increasing and a signed realization uses negative literals on only $m$ distinct raw variables, with every other input read positively. Use weights only on those $m$ variables. Within every band $u=0$. The positive recursion needs only $t=1$ and clears only those $m$ positions. With all other inputs fixed the same proof works, and it uses them only positively throughout. Thus $`m\le C2^r`$ for fixed $C$ suffices for a polynomial redesign at $r$ regardless of the total number of positive inputs. For bounded $m$ fix those bits to each of the constantly many words. AND each residual positive circuit with the conjunction of the positions fixed to one and OR the results. Monotonicity gives equality. This applies, for example, if all raw ancestors of NOTs in a supplied circuit lie in such a set. Counting just the number of guards in place of $m$ would lose the argument.

## Evidence

[Bands.lean](Bands.lean) imports the actual Cslib decrease. It proves that clipping cannot increase it, the range and ordering of the shifted ranks, the score cut formula, decoding and the two one-sided rail conditions. The block index is any monotone map. The identification with alternating sequences, circuit construction and complexity accounting are hand proofs. [check.py](check.py) builds the recursive binary circuits, including a shared bisection, and compares every cut against an independent maximum over comparable points. [Replay and the power-of-two comparison](result.md) give scope and commands.
