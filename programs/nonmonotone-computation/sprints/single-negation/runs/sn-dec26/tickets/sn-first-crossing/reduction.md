# One deletion at any budget reduces to the last NOT

**COMPOSITION · saving · candidate for independent review.** A universal polynomial simulation for one NOT implies a universal polynomial simulation from $q$ to $q-1$, with degree independent of $q$. Conversely any superpolynomial adjacent separation gives one at $q=1$. This corrects the direction left open in [the sprint comparison](../../../../SPRINT.md#the-comparison-that-counts). Neither alternative is assumed true here.

Use exact single-output circuits on the full Boolean cube. Count binary AND, binary OR and unary NOT gates once per physical gate, including NOTs on inputs. Constants, wires, inputs and fan-out are free. Allow arbitrary depth and nonuniform redesign. All functions in a size comparison are increasing. Write $`S_q(f)`$ for the minimum size with **at most** $q$ NOTs and set

```math
D_n(s)=\max\{S_0(g):g\text{ increasing on }n\text{ bits},\ S_1(g)\le s\}.
```

## One circuit for all prefix values

Suppose a circuit of size $s$ for $f$ uses $k+d$ NOTs in topological order. Write $`U(x)`$ for the **outputs** of the first $k$, earliest bit most significant. There is one increasing function $H$ of $n+k$ independent bits such that

```math
\begin{aligned}
H(x,z)&=[z\gt_{\rm lex} U(x)]\lor\big([z=U(x)]\land f(x)\big),\\[0pt]
S_d(H)&\le s+3k,\\[0pt]
S_{k+j}(f)&\le p+S_j(H)\quad (j\ge 0),
\end{aligned}\qquad (1)
```

where $p$ is the number of gates through the first $k$ NOTs, ending at NOT number $k$, or zero if $k=0$. In particular $`p\le s-d`$.

* For $`x\le x'`$, the first differing prefix NOT sees equal values at all earlier NOT outputs. Its input can only increase, so its output can only decrease. Thus $`U(x')\le_{\rm lex} U(x)`$. Increasing $x$ lowers the comparison threshold or leaves it fixed and can only increase the tie value. Increasing $z$ coordinatewise also increases it in the weak lexicographic order. This proves joint monotonicity including unattained words.
* Replace all uses of prefix NOT output $i$ by $`z_i`$, a fresh raw input. Keep its incoming wire $`g_i`$ in this modified circuit. Keep the $d$ later NOTs, with all dependencies on the modified wires. Start $y$ at the modified output. For $`i=k,\ldots,1`$ set

```math
y\ \gets\ (g_i\land z_i)\lor\big((g_i\lor z_i)\land y\big).
```

At the first difference of $z$ from $`U(x)`$, the frozen incoming bit is correct and equals $`z_i`$. This forces the answer to $`z_i`$, regardless of every later computation. Earlier pairs are complementary and pass the answer through. On a tie all pairs pass the true output. The sweep uses four binary gates per canceled NOT and shares the original incoming wires. Its size is $`s-k+4k`$. No list of prefixes is built.

* Compute the true prefix once and connect its $k$ outputs to **any** circuit for $H$. Equality in the comparison reconstructs $f$ on its original inputs. The prefix precedes the new circuit so there is no feedback. This proves (1), charging even duplicated binary gates. The lower bound $`S_j(H)\ge S_{k+j}(f)-p`$ therefore allows every redesign of $H$ and uses a fully optimized right side.

Take $`s=S_q(f)`$ with $`q\ge1`$. If the optimum uses fewer NOTs, $`S_{q-1}(f)=s`$. Otherwise take $k=q-1$, $d=1$, $j=0$ to obtain the uniform one-step inequality

```math
S_{q-1}(f)\le s-1+D_{n+q-1}\big(s+3(q-1)\big). \qquad (2)
```

This is a reduction to the worst price of a single NOT. It does not bound that price by a polynomial unconditionally.

## Linear sources suffice for the universal question

Let $`W(s)`$ be the largest $`S_0(g)`$ over all input lengths for increasing functions with $`S_1(g)\le s`$, and $`A(s)`$ the largest $`S_{q-1}(f)`$ over all lengths and $`q\ge1`$ with $`S_q(f)\le s`$. A connected output DAG with $B$ binary gates and $h$ unary gates reads at most $B+1$ different raw bits. Indeed its $2B+h$ incoming wires must accommodate at least one outgoing wire per distinct nonoutput node. Discard unreachable gates. Deleting unused inputs or adding ignored ones preserves all minima by fixing them to constants in the reverse direction. The maxima are finite, $`W(s)=D_{s+1}(s)`$, and

```math
W(s)\le A(s)\le s+W(4s). \qquad (3)
```

The lower bound uses $q=1$. Also $`W(s)\ge s`$ by AND on $s+1$ inputs and the same wire count. In the nontrivial case of (2), $`q\le s`$. Thus even the infimum of admissible polynomial degrees in **source size** agrees for the two problems. The same argument compares dropping a fixed or variable $d$ NOTs with removing the last $d$ together by taking $`k=q-d`$ in (1).

Suppose, only for the case $`S_1(g)\le m`$, that $`S_0(g)\le m^b`$ for all large $m$ and a fixed $`b\ge1`$. Equation (3) gives $`A(s)\le s+(4s+1)^b`$ for large $s$. Hence for every fixed $`a\ge1`$, $`S_q(f)\le n^a`$ implies $`S_{q-1}(f)\le n^{ab+1}`$ for all sufficiently large $n$, uniformly in $q$. Use $`A(\lceil n^a\rceil)`$ to cover even bounded $s$. The converse follows by taking $q=a=1$.

**A family in the other direction.** Suppose a family has $`S_q(f_n)\le n^a`$ eventually and superpolynomial cost at $q-1$ infinitely often. Choose an integer $`c\ge\max(1,a)`$. At length $`m\ge4`$ take $`n=\lfloor(m/4)^{1/c}\rfloor`$. Where a source of size $`s\le n^c`$ uses exactly $q$ NOTs, take its $H$ from (2), padded to $m$ bits. Both $`n+q-1`$ and $`s+3(q-1)`$ fit in $m$. Otherwise use zero. At lengths with a genuine jump every such source uses the full budget. The lower bound is $`S_{q-1}(f_n)-s+1`$ there. Every large $n$ occurs and $`m\lt4(n+1)^c`$. This gives a single increasing family with **linear** one-NOT source, preserving both the infinitely-often version and, if given, the eventual version. This is an existence assertion. A generator for the source DAGs and their budgets would make the construction effective. A fast evaluator for $f$ alone need not supply such a generator.

## Same-length check

A second inequality keeps the $n$ original coordinates even for the auxiliary functions. Fix $z$ in (1) with $d=1$. Each sweep gate group now needs just one AND or OR, so $`S_1(H(\cdot,z))\le s`$. Compute $`J=2^{q-1}`$ positive redesigns at cost at most $`J D_n(s)`$. Combine the leaves as a binary decision tree in prefix order. At each node the two values $`L\le R`$ are ordered by monotonicity in the next bit, with the remaining selector bits held equal. Use $`L\lor(U_i\land R)`$. Thus when all $q$ NOTs are used,

```math
S_{q-1}(f)\le s-1+J D_n(s)+2(J-1). \qquad (4)
```

For $`q\le\lceil\log_2(n+1)\rceil`$, $`J\le n`$. Thus a superpolynomial adjacent jump already gives a one-NOT witness on the same number of raw inputs, with no increase in the source cap. Choosing the most expensive leaf need not be efficient. The leaf need not compute $f$.

For larger $q$ a direct polynomial bound suffices. Bisect the $n+1$ possible input weights, padding by vacant terminal positions up to the next power of two. Compute weight thresholds by positive prefix counts. At each depth, OR the right-half tests gated by their active-node flags, negate that common answer once, and AND each sign with each active flag to get the next flags. Exactly one flag is active. For input $i$ take the OR over weights $t$ of the final flag AND the threshold of at least $t$ ones outside $i$. This gives its complement. All tables cost $`O((n+1)^3)`$ binary gates, including the separate counts outside each position. Compute both signs of every original gate by De Morgan duality, crossing wires at NOTs. This costs at most $2s$ more binary gates and uses at most $`\lceil\log_2(n+1)\rceil\le q-1`$ NOTs overall.

## Boundaries and provenance

The [earlier repair identity](https://github.com/amcnamara/research-complexity/blob/4a70c256a84d8588b8c95538b141699f5a1ba60d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md) uses the same majority with a supplied monotone test. Here the replacing bit is **independent** on the entire enlarged cube. The true lexicographically nonincreasing word is reconnected only after positive redesign. [Fathi, v1, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) freezes a full transcript to a constant and sweeps backward to price a positive cut. [Earlier rank clipping](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md#the-distinction-between-fixed-and-growing-budgets) iterates for a fixed number of deletions. Here one variable comparison handles all prefixes simultaneously at linear gate cost, leaving any suffix. The comparison is unconditional and uses no graph premise.

A nonmonotone answer can fail on a tie. For example a dummy constant prefix followed by $`f(x)=\neg x`$ still falls at that prefix. The [Cslib Frontier transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) attaches controls with falls and does not supply the increasing source needed here. [Kardeş v1, Theorem 5.2 and Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=10) concern fixed savings from the logarithmic allowance and a separate class threshold. Equation (2) gives neither a growing saving at one fixed degree nor a class consequence. Priority and independent review are open.

## Finite checks

Run `python3 -B check.py` in this directory. The [replay](check.py) enumerated 720,416 gate lists on two bits and constants with one to four gates, final gate as output, and unordered distinct operands at binary gates. Unused gates and repeated uses are allowed. The 334,666 increasing outputs with at least one NOT gave 434,258 lifts leaving at least one NOT, with 900,832 point checks for nonempty prefixes. These checks include the gate counts, joint monotonicity, the lexicographic formula, fixed sections and reconstruction. Omitting the sweep left 15,706 nonmonotone outputs. Sweeping forward changed 7,390 tables. A six-gate rejoining example separately tests shared uses before the final NOT. No finite test here measures minimum circuit size.
