# What remains to compare after every price is known?

**QUERY · author result for [transfer](../../../../../../OBLIGATIONS.md).** Start at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. For a scalar sum on independent price blocks, the least possible worst number of **strict** comparisons adds exactly. This quantity lower-bounds the physical gate count. A single input realizes all the charges. A second statement reserves the actual remaining graph for the last block. Both statements allow arbitrary sharing. They also hold when minimizing over all positive supports after arbitrary common addition.

The [reviewed observation bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) at the starting revision allows arbitrary processing after the readings. Reading the entire input attains its dimension in one batch and puts the scalar evaluation inside that free processing. No extra work bound can follow in that model. Here the **entire scalar response**, with direct access to every input, has to be computed by the graph below. There is no timing assumption about which price arrives first.

## Cost on one evaluation

Fix a finite acyclic graph of real signed affine operations and binary maxima before seeing any input. Allow arbitrary fan-out, skip wires and cancellation, every depth and completely new graphs at each size. No randomness, implicit tables, support oracles or uncharged nonlinear postprocessing. All fixed problem data can be built into the graph. A lower bound for one fixed instance applies also when the instance and its score are both inputs, by fixing the instance wires. Charge each physical binary maximum once. Write $G(A)$ for their number in graph $A$ and set

```math
s_A(w)=\#\{i:\text{the two inputs of maximum }i\text{ differ at }w\},
\qquad S(A)=\max_w s_A(w)\le G(A).
```

A strict comparison can have either winner, including a zero ReLU output. Ignore ties in $s$ even when the gate is essential on other inputs. Count all gates in $G$. This auxiliary lower bound counts no work on a different invocation. It does not assert that an implementation knows in advance which tests are strict.

For a scalar function $f$ write $S(f)$ and $G(f)$ for the two separate minima over exact graphs. We use representable positively homogeneous functions on the entire real space, mainly supports $`h_P`$ of nonempty polytopes. Abbreviate $`S(h_P)`$ by $S(P)$, likewise for $G$. Linear output corrections and invertible linear input changes preserve both costs. Extra unused coordinates can be set to zero. Thus translations and affine coordinate changes on the affine hull preserve support costs.

Allowing any finite uniform absolute error on all real inputs leaves the minima unchanged. Evaluate at $tw$, divide by $t$ and send $t$ to positive infinity. Gate by gate the limits are obtained by deleting biases and constants, and the output limit is $f(w)$. Every strict gate of this homogeneous graph at $w$ is strict in the original graph at all sufficiently large $tw$, simultaneously by finiteness. Thus it suffices to prove lower bounds for homogeneous graphs. This argument gives no finite price radius or bit guarantee.

## How to charge disjoint gates

At a fixed input $a$ keep the winning incoming wire of each strict maximum and keep a binary maximum of the two incoming **directional derivatives** at every tie. Differentiate affine operations linearly, retaining sharing. Call this graph $`A_a`$. For each direction $v$, each wire value at $`a+\epsilon v`$ is its value at $a$ plus $`\epsilon`$ times the corresponding signal of $`A_a(v)`$ for all sufficiently small positive $`\epsilon`$. Indeed this holds at raw wires, commutes with affine combinations, and a strict gap persists while a tie compares the two first-order terms exactly. Induction and finiteness give a common interval for all wires. Hence

```math
G(A_a)=G(A)-s_A(a),\qquad
s_A(a+\epsilon v)=s_A(a)+s_{A_a}(v).                               \qquad (1)
```

Count the surviving gates before any pruning. The right interval can depend on $v$. The two sets in the sum have disjoint **original** indices. The old strict comparisons persist and the new strict comparisons were tied. In particular the second equality witnesses the charge at one real input. For support functions the derivative is $`h_{F_P(a)}(v)`$, where $`F_P(a)`$ is the whole maximizing face. Only the finitely many losing vertices need to be excluded for sufficiently small $`\epsilon`$. This uses no promise of a unique winner.

For $f(x,y)=g(x)+h(y)$ on independent real blocks, restrict any homogeneous graph to $(x,0)$. Choose $x$ maximizing its strict count there. This gives at least $S(g)$ strict gates. The derivative graph at $(x,0)$ in directions $(0,y)$ computes exactly $h(y)$, since $h$ is positively homogeneous. Equation (1) gives the lower bounds, and separate graphs followed by one free addition give the reverse bound for $S$. Iteration, reordering the blocks and multiplying each output by any nonzero real coefficient give

```math
\begin{aligned}
S\left(\sum_i c_i f_i(x_i)\right)&=\sum_i S(f_i),\\[0pt]
G\left(\sum_i c_i f_i(x_i)\right)&\ge
 \sum_i S(f_i)+\max_i\big(G(f_i)-S(f_i)\big).
\end{aligned}                                                        \qquad (2)
```

We have no general equality for total gate count. Whenever all but at most one block have $S=G$, the individual upper bounds match. A graph returning all individual answers also returns their sum at no extra comparison cost. The converse need not be assumed. A simultaneous substitution onto these price blocks, up to one linear output term, suffices. Merely having one substitution per block does not.

## Arbitrary additions, faces and dimensions

Write $`S^+(P)=\min_Q S(P+Q)`$, and similarly $`G^+(P)`$, over all nonempty polytopes in the same space, including a point. The designer can choose a summand coupling **all** blocks before receiving the prices. These are costs of evaluating the positive support. A graph computing the scalar difference itself has target $`h_P`$ and is charged by $S(P)$ and $G(P)$ regardless of how the difference was obtained.

For $`P=X\times Y`$, restriction to $(x,0)$ adds the support of the first projection of $Q$ to $`h_X`$. At $(x,0)$ the derivative on $(0,y)$ adds the support of the second projection of $`F_Q(x,0)`$ to $`h_Y`$. Both are permitted additions. Thus (2) holds also for products of polytopes with both cost symbols replaced by their $+$ versions. For the upper bound take the product of the chosen additions. Positive block scalings are invertible changes of coordinates. There is no assertion for negative combinations hidden in a positive summand.

Here is a useful dimension argument. Rewrite each maximum as its second wire plus the positive part of the wire difference and fold affine operations into that difference. In the homogeneous graph with input $w$, write

```math
r_i=\max(0,z_i),\qquad
z_i=u_i\cdot w+\sum_{j\lt i} a_{ij}r_j,\qquad
A(w)=\ell(w)+\sum_i b_i r_i.                                        \qquad (3)
```

This is an identity preserving each comparison and its tie. If $P$ is full dimensional of dimension $d$ and the target is $`h_{P+Q}`$, the raw rows $`u_i`$ span the dual space. Otherwise the graph is linear on an entire line through zero annihilated by the rows, whereas the width of $P+Q$ in that direction is positive. Any row independent of its predecessors gives a strict comparison on a dense open set. On each fixed previous branch its equality is contained in one proper hyperplane since its slope is that row plus a combination of earlier ones. There are finitely many branches. All $d$ such rows are therefore strict simultaneously off a finite union of hyperplanes. In particular $`S^+(P)\ge d`$.

Let $F$ be any nonempty face of $P$, of dimension $r$. Choose coordinates in the affine hull of $P$. The inputs constant on $F$ form a linear subspace $U$ of dimension $d-r$, and those exposing exactly $F$ contain a relatively open subset of $U$ by strictness on the other vertices. Restrict the raw rows to $U$. They span its dual. Thus some $a$ exposing $F$ makes at least $d-r$ original comparisons strict. The derivative at $a$ computes support of $`F+F_Q(a)`$. Restricting to directions parallel to the affine hull of $F$ projects the addition into the allowed space. Equation (1) yields

```math
B(P)-d\ \ge\ B(F)-r,\qquad B\in\{S,G,S^+,G^+\}.                    \qquad (4)
```

For the versions without addition take $Q$ to be a point. For the others the projection argument also shows invariance under embedding in a larger affine space. If $F$ is a product, (2) charges its blocks after these $d-r$ gates. Equation (4) cannot be summed over different exposed faces without another argument.

## Relevance to the earlier scalar bound

For any graph with $S(A)=s$, look only at full-dimensional open branches in its homogeneous form. Skip comparisons identically tied after the preceding substitutions. Any other equality is avoided on generic inputs, and each actual strict comparison costs one binary sign. There are at most $`2^s`$ leaves, since the strings of strict signs are prefix-free. Their closures cover price space by density and finiteness. Each closure has at most $s$ defining inequalities. On it the support is linear. On the relative interior of each face of the closure the entire target face is fixed, since each vertex slack is nonnegative and affine there and a zero in the relative interior forces identical zero. This also fixes the face of $P$ if computing $`h_{P+Q}`$. Indeed a maximizing pair at one price must maximize componentwise at every price with the same sum face.

A cone with at most $s$ inequalities in dimension $d$ has at most $`\sum_{j=0}^{\min(s,d)}\binom{s}{j}`$ nonempty faces, by choosing a basis of the rows tight on each face. Thus the earlier binomial count works for $s$, even if the physical graph is much larger. With the [ordered-prefix count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` **as a premise**, one obtains

```math
(m!)^t\le 2^s\sum_{j=0}^{\min(s,D)}\binom{s}{j},\qquad
S^+(C_n)\ge(1/4-o(1))n^2\log_2 n
```

for $`t=\lfloor n/2\rfloor`$, $m=n-t$, $D=n(n+1)/2$. Indeed for $`s\le n^2\log_2 n`$ the log of the sum is $`O(D\log\log n)`$, and larger $s$ already suffices. The same leading lower bound per independent copy therefore holds for **strict comparisons on one evaluation of the scalar sum**. No verdict on the prefix premise is supplied here. This does not increase the asymptotic order of the earlier total count.

The independent [matching test](matching.md) uses (1)–(4) and no prefix premise. The paid resource throughout is comparison work in one fixed graph. Rank alone, a general pair of lifts, a finite grid and an unrestricted algorithm with a free evaluator are outside the inference.
