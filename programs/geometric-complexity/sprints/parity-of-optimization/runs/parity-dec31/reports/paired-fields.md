# Quadratically many comparisons each require exponentially many directions

**Supervisor result on [signed reuse](../../../../../OBLIGATIONS.md).** Suppose a graph of polynomial size satisfies the [parity requirement](../../../SPRINT.md). Near **one** winning word, on **one** slice, at least $`\Omega(n^2)`$ different physical maxima each need $`2^{\Omega(n)}`$ distinct records of their input slope differences at ties. This holds even after freeing any fixed number of shared wires separately at each price and quotienting by a separate fixed space of small linear dimension per comparison. All records in the main statement are binary.

This improves the simultaneous number of expensive labels at exponential variation in [row copies](row-copies.md). It also forces a cubic sum of dimensions of the response spaces. **Size remains Open.** A polynomial collection of local comparisons already passes the simultaneous rank tests on a patch of every indicated face.

## What is charged

Use one shared acyclic graph on the raw single and pair prices and zero, with exact addition and binary maximum. Let $g$ count physical maxima and $s$ count all gates once. Allow all depths, fan-out, repetition, complete redesign and every lattice $Q$ in $`C_n+2Q`$. The requirement is value parity on all signed integer prices with no bit bound. A word's point consists of its singles and distinct unordered pair products. By the [reviewed criterion](../tickets/po-check/review.md), on an open region with one winning word, the output slope on every full linearity cell agrees with that point modulo two.

Measure where the empty word wins. At a tied center choose a reference slope at every wire by resolving maxima coherently, choosing any winning input and using the same choice on all uses. This includes limiting slopes from the strict winner. The record at a tied maximum is the first input slope minus the second projected to specified selector times payload coordinates, reduced modulo two. A **common correction** at one center allows subtracting from each record any vector in the same subspace of dimension at most $h$. That space may vary arbitrarily with the center and choices. Thus one can stop each trace at any $h$ marked outputs, even nested or reused ones, and remove their contributions. The original minus truncated record is a combination of their actual slopes.

## A family with many separated coordinates

Take $m$ even with $`5m+1\le n`$, choosing the largest such $m$ for the rates. There is a nonnegative integer matrix $A$ with $`m/2`$ rows, $m$ columns and column sums four, such that its kernel $V$ modulo two has

```math
               \dim V\ge m/2,\qquad
   |\{j:x_j\ne0\}|\ge \Delta=\lfloor m/1024\rfloor+1
                        \quad(0\ne x\in V).                                    \qquad (1)
```

Here is a counting proof for completeness. Take four independent uniform row choices per column, allowing repeats and recording multiplicities. For a fixed support of weight $w$, zero sum requires all $`4w`$ incidences to pair up within equal rows. There are at most $`(4w)^{2w}`$ pairings by taking the first remaining object and choosing its partner repeatedly. Each pairing has probability $`(2/m)^{2w}`$. Over all supports of weight $w$ the probability is at most

```math
              \binom mw(8w/m)^{2w}\le (64 e w/m)^w.
```

For $`1\le w\le m/1024`$ these sum to less than one, since $`e\lt3`$. Dimension follows by rank. We only need existence. The sparse parity constraints and this elementary counting argument carry no priority claim.

Use $m$ selector bits $`y_i`$ and two payload bits $`z_{j0},z_{j1}`$ per position. Put $`x_j=z_{j0}+z_{j1}`$, $`u=\sum_i y_i`$, $`v=\sum_j x_j`$. In row $a$ of $A$ let $`l_a`$ sum $`\lfloor(\sum_j A_{aj})/2\rfloor`$ auxiliary bits dedicated to that row. They require at most $`2m`$ bits in total. Penalize all remaining bits by one. For a binary table $`\sigma`$ of shape $`m\times m`$ consider the price given by

```math
\begin{aligned}
  &-(2m+1)u(u-1)+(u-1)v-\sum_j z_{j0}z_{j1}\\[0pt]
  &\quad-\sum_a\left(\sum_j A_{aj}x_j-2l_a\right)^2
  -\sum_{i,j}y_i z_{j,1-\sigma_{ij}}-\sum_{\rm spare} x_{\rm spare}.
\end{aligned}
```

The last sum just denotes the remaining single bits. All expressions are quadratic on binary words, with squares of bits replaced by singles. For $`u\ge2`$ the first two terms together are strictly negative since $`v\le2m`$. For $`u=0`$ equality requires the empty word. At $`u=1`$ with selector $i$ active, equality holds precisely for words with no spare bits, payload $`x\in V`$, every chosen position using its indicated copy $`\sigma_{ij}`$, and the required auxiliary counts. All those counts exist by evenness. On one slice allow just the selector singles, selector by payload and selector by auxiliary prices to vary. Lowering all selector singles slightly enters the region of the strict empty winner.

## Why the binary conditions survive projection

At a center the desired measurement space $`W_\sigma`$ has independent rows. Row $i$ contains an arbitrary $`x\in V`$, placed at copies $`\sigma_{ij}`$ with zeros in the other copies. Thus $`r=\dim W_\sigma=m\dim V\ge m^2/2`$.

A real span of binary words can acquire additional integral points with the wrong parity. It is essential to use the selector times **auxiliary** coordinates before dropping them. In the ambient slope coordinates $p$, all tied word points satisfy

```math
 p_{y_i z_{j,1-\sigma_{ij}}}=0,\qquad
 \sum_j A_{aj}(p_{y_i z_{j0}}+p_{y_i z_{j1}})
             =2\sum_{\ell\text{ in row }a}p_{y_i\ell}.                           \qquad (2)
```

Indeed these are the forbidden-copy equations and the selector multiples of the count equations. Perturb the price by arbitrarily small linear combinations of their normals. The winning face stays fixed. There are finitely many formal slopes in the graph. For any two whose difference violates an equation, equality of their readings cuts at most a proper hyperplane in the perturbation parameters. Avoid those hyperplanes. The perturbations are on the same slice, and can be rational. Clear a common denominator if desired.

Every difference of attaining formal slopes at a tied comparison now satisfies (2). Its coordinates are integers. Hence after reduction and projection **each record belongs to** $`W_\sigma`$. The records also **span** it. For a fixed reference, changes of attaining slopes add at sums, and at a switch of maximizing child add the comparison record up to sign. Thus every output change nearby projects into the record span, including multiplicities from sharing. Each tied word can win uniquely nearby by a linear Hamming perturbation with a generic refinement. The reviewed parity criterion therefore supplies all differences from the empty word, giving every row of $`W_\sigma`$. These refinements prove spanning at the single center. We never add their gate counts.

## Simultaneous lower bound

Give each physical label at most $K$ fixed binary subspaces of dimension at most $d$. After a common correction, call a tied record covered if it lies in any space listed for its label. For a uniform table the probability of more than $h$ independent **original** records being covered, for any admissible perturbations as above, any references and any common correction, is at most

```math
                           (gK)^{h+1} 2^{d(h+1)-\Delta}.                           \qquad (3)
```

For a fixed nonzero vector to belong to $`W_\sigma`$, any one of its nonzero rows must specify at least $`\Delta`$ entries of the table by (1). If incompatible with the one-copy rule its probability is zero. Thus a fixed binary space of dimension $a$ meets $`W_\sigma`$ nontrivially with probability at most $`2^{a-\Delta}`$. Whenever $`h+1`$ independent records are covered, a nonzero combination kills their corrections. It gives a nonzero vector in both $`W_\sigma`$ and the sum of the $`h+1`$ chosen spaces. Sum the preceding bound over the ordered choices. This is the elimination step from [shared-face](shared-face.md#removing-a-common-space-of-changes).

Take $`h\lt r`$ and $`l=\lfloor\Delta/(4(h+1))\rfloor\ge1`$. Suppose $`g\le2^l`$. Select for every table any one allowed center, resolution and common correction. For each label quotient the residual records by any fixed space of dimension at most $`l-1`$. Even if chosen after seeing this entire collection, at least $`r-h`$ labels each have **more than** $`2^l`$ distinct nonzero images. For otherwise at every label with a small collection list the spans of its quotient kernel and a representative of each image, including the kernel alone when necessary. Each listed space has dimension at most $l$, and at most $`2^l`$ spaces suffice per such label. With fewer than $`r-h`$ other labels, every basis at every center includes $`h+1`$ covered records. But (3) is at most $`2^{-\Delta/4}`$.

For fixed $h$ this proves the headline and the cubic sum of dimensions for all polynomial-size graphs. Taking $h$ up to order $`n^{1-\delta}`$ for fixed $`0\lt\delta\lt1`$ still gives $`l=\Omega(n^\delta)`$. These are requirements per physical label over a table. They do not equate the number of responses, or the sum of their dimensions, with gate cost.

**Rational variant of (3) on the same parity graph.** Use the actual integral records before reduction. Allow arbitrary real common corrections but rational listed spaces. Test independence modulo two. The same bound holds. The real span of $`h+1`$ independent records intersects the rational sum of listed spaces nontrivially after eliminating corrections. Both spaces have rational bases. Choose rational combination coefficients for a nonzero intersection, clear denominators and divide by their common divisor. The coefficients are now primitive so the resulting integral record combination is nonzero modulo two. The reductions of all integral vectors in a fixed rational space of dimension $a$ span at most $a$ binary dimensions, since independence modulo two gives a nonzero minor over the rationals. Use the same union bound. This argument presupposes the parity graph. It does not extend the conclusion to graphs satisfying only the output-free wall test.

## Why this still misses cost

Here is a local adverse test. For each selector and each member of a fixed basis of $V$, consider just its prescribed tied word at the displayed table, using a fixed choice of auxiliaries for that member. The selector, the occupied positions and the auxiliaries are fixed. Only the copies used at those positions vary. On a small neighborhood of each displayed template the permitted copy can be recognized by one strict test. Its selector-product field $p$ is one, versus zero for the forbidden copy. Use $U$ equal to the negative price of one auxiliary single, which is four before perturbation. The tests $`8p-U`$ and $`8(p+q)-3U`$ for one or two required copies are positive precisely when all indicated fields are one at the template. All margins persist nearby.

Use the [strict masks](pivot-cuts.md#rates-and-a-failure-test) for the relevant single and pair fields of just this word. Their differences equal the required price or zero throughout the patch. Compare the two slots of the resulting signed sum. This gives a physical comparison with the word's slope difference, including the auxiliary fields and both types of selector products. The earlier pair identities require no negative physical input, and polynomially bounded field sizes allow $`O(\log n)`$ doublings per individual mask. Even using every field separately for every basis member and selector costs $`O(n^4\log n)`$ operations. Thus the required projected span, and consequently the large line counts, hold on an open patch of each indicated tie space. All comparisons can feed a doubled sum. No spare bit is read, so generic walls between zero and words involving that bit are missed. Nothing here gives a valid family. Matching with free independent coordinate choices lacks the even count equations on the full tie spaces used in (2).

A sufficient missing implication would give, after polynomial redesign of any size $s$ valid graph and for fixed $h$, lists of at most $`2^{(1+\log_2(s+2))^a}`$ spaces per gate of dimension at most $l$, for an absolute $`a\ge1`$. It need only cover some $`h+1`$ independent records per table after allowed corrections. Then (3) forces $`\log_2(s+2)=\Omega(n^{1/a})`$. Failure must survive all allowed redesigns. A full family with $`\log_2(s+2)=n^{o(1)}`$ on unbounded lengths would falsify this implication. The local example only refutes charging the table in isolation.

## Attribution and checks

Comparison through `2f726e547d76c4ca04b24690c9c71e3200340971`. [Row copies](row-copies.md) handles arbitrary fields and has a tradeoff between simultaneous rank and variation. [The earlier common-space test](shared-face.md) gives the same elimination argument for a shared sign pattern. [The two changing banks](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md) count fixed destinations in a different display. Here the auxiliary equations enforce minimum weight on **every nonzero projected row** while retaining quadratic dimension on a single true face. No priority or independent verification claim.

[Lean](PairedFields.lean) checks reduction of the integer equations, the finite agreement bound with overlapping covers and the two-copy threshold. [Elimination](RowCopies.lean) is verified over a field. [Exact replay](paired_fields.py) checks 2,048,000 population profiles, 4,096 tables with 35,720 nonzero projected vectors in total across their union, 3,925 signed integral records, and small even-occupancy counts. The projected example has rational rank six but binary rank four. This is why the auxiliary coordinates must remain available in the proof of (2). The existence argument, graph interpretation, generic perturbations, incidence application, cost and asymptotics retain hand steps. No unrestricted exclusion or class conclusion follows.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/paired_fields.py"
node graph/github_math.cjs "$r/paired-fields.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/PairedFields.lean"
)
```
