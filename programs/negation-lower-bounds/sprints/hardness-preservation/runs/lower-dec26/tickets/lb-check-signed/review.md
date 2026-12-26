# CHECK of the signed bound on the fixed matching sequence

**Confirmed under the stated positive premise.** At `6cdd841b892771762b6a9fe07eafe85f7fbde3e1` I checked [equation (9)](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/signed.md#decreasing-ranks-on-winning-inputs) of `lb-copy-signed` for ordinary lists, including [restriction (8)](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/seeds.md). For integers $`h\ge 1`$ and $`q,d\ge 0`$, both exact circuits and the specified randomized circuits satisfy

```math
H=\frac{h}{2^q(q+1)^{17/16}},\qquad
H\ge H_0,\quad d\le\epsilon H
\quad\Longrightarrow\quad \log_2(s+2)\ge cH .
```

The constants are absolute for the designated sequence. This verdict excludes weighted gates and other applications. The [record](../../results/lb-check-signed.json) preserves the frozen adverse test and all 17 source hashes.

**Imported result.** I use the deterministic case of [equation (18)](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/result.md#the-quantifiers) only. For sufficiently large side $b$, an exact positive circuit of size $S$ on this same graph has $`\log_2(S+2)\ge\alpha b`$ if $`d\le\delta b`$, for fixed positive $`\alpha,\delta`$. The [earlier review](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md#host-and-external-inputs) covers its expansion and table estimates. The new work must produce many copies inside the prescribed graph and eliminate the NOTs at the smaller scale. Hardness for an unspecified sequence would not justify either step.

## Testing the restriction

### Which graph is available

The input consists of three slots per left vertex of [the specified graph](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). The predicate $`F_h`$ asks for a perfect matching among flagged edges. Flags in a row can occur together. Each neighbor has its own bit and unused slots are irrelevant.

I traced the [block size](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L110-L115), [colors and numbering](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L52-L126), [path split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L39-L60) and [generators](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L92-L108) at the original construction. Before splitting there are $`B_*=2(L_*8^{17}J_{P*}+1)\gt224`$ indices per point on each shore. Here $`L_*`$ and $`J_{P*}`$ are the original block count and pigeon length at degree $`8^{17}`$. The colors combine all local permutations with stays, all length-seventeen words and their inverses. Eight cancelling pairs pad any single move. With $p$ colors the split has $`C=B_*(2p-1)`$ kinds per point on each shore. The large side $h$ uses $`R=\lfloor\sqrt{h/C}\rfloor`$ and isolated padding pairs.

For $`t\ge1`$ and an absolute $`K\ge2`$ take

```math
\ell=\left\lceil K\sqrt{t\log_2^{17/16}(t+2)}\right\rceil,\qquad
r=\lfloor R/\ell\rfloor,\qquad b=Cr^2,\qquad R\ge\ell .
```

The goal is one restriction of the slots, with disjoint full $`3b`$-bit words $`x_j`$, giving

```math
F_h\big|_{\mathrm{pins}}=\bigwedge_{j=1}^t F_b(x_j),\qquad
b=\Theta\!\left(\frac{h}{t\log_2^{17/16}(t+2)}\right).
\qquad (8)
```

The order of $b$ follows from $`CR^2\le h\lt C(R+1)^2`$ and $`R/(2\ell)\le r\le R/\ell`$. The smaller graph is the actual split graph without padding. In each copy pair the two shores by **name** to form labels. This pairing supplies no edge. A self-edge needs just its label. For each other edge use one identity step inside the point or a specified word of length seventeen between points. Introduce private labels at all intermediate steps, including repeated points. A request is a segment between distinct labels or a singleton for one label. At most seven requests touch a label by the two degree bounds and the singleton. At most $`J=C+3C\cdot16\cdot8^{17}`$ labels lie at one logical point in one copy. Each word prefix determines a unique source point by inversion, with at most $`3C`$ outgoing edges. Inverse words belong to the same alphabet of words.

### Load at a point

I checked [the routing argument](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/routing.md) including the possible coincidence of representatives. Sample independently **per label**, using $`X_u=\lfloor\lambda u\rfloor+a_u`$ for a label at point $u$ (suppressing its separate label index), with $`\lambda=R/r\in[\ell,2\ell)`$ and each offset uniform on the square of side $\ell$ starting at zero. The cells are disjoint, since adjacent floors differ by at least $\ell$ and the final boundary is $R$. For $`v=Mu+c_0-rk`$ the displacement after the linear part is

```math
\Delta=X_v-MX_u+Rk
=\lambda c_0+(X_v-\lambda v)-M(X_u-\lambda u).
```

The left expression is integral even across the seam. The three terms on the right have sup norms at most $`2\ell,\ell,2\ell`$ by the unit shift and the row sums of the shear or identity. This includes steps that loop modulo $r$.

The load estimate uses a fixed short translation for each displacement. For the product $A$ of the two positive shears, $`A+A^{-1}=3I`$ gives $`A^j+A^{-j}=\tau_j I`$ by the second-order recurrence in (2). Starting with denominations $`1,3,7,18`$, the subsequent ratios are between two and three since a ratio $x$ gives $`3-1/x`$. Greedy digits of magnitude at most two suffice. For each coordinate form two sums, one using the powers of $A$ and one using the powers of its inverse. In each sum, process nonunit digits high to low by conjugating the previous translation by the corresponding matrix and appending a bounded unit shift. The final conjugation has zero unit digit. Add the units once. Each conjugation uses the previous word once and a unit shift uses an inverse shear then a shifted shear. Thus every prefix is a permutation, with at most $`P=O((1+\log K)\log(t+2))`$ positions per request.

Fix a physical point $z$. Write $`p_e(z)`$ for the probability that request $e$ visits it. Group segments by move, integer displacement and prefix length. Reversing the prefix from $z$ fixes the start, hence its cell, and fixes the end modulo $R$. There are at most $`3Jt`$ candidates for this pair. Each requires two specified independent label values, of joint probability $`\ell^{-4}`$ even when those values coincide. This calculation takes place before conditioning on displacement. Adding singletons gives

```math
\sum_e p_e(z)\le Jt/\ell^2+9(10\ell+1)^2P\cdot3Jt/\ell^4
\le \mu=4000JtP/\ell^2 .
```

Forbid 17 requests visiting one point with pairwise disjoint label sets. Their probabilities multiply. Summing the probabilities of such events containing one request gives at most $`\sum_z p_e(z)\mu^{16}\le P\mu^{16}`$. An event touches at most 34 labels. The sum over its closed dependency neighborhood is at most

```math
34\cdot7P\mu^{16}
=O\!\left((1+\log K)^{17}/K^{32}\right).
```

The powers of $`\log(t+2)`$ cancel exactly. Choose $K$ large enough for a bound of $`1/4`$. Nonneighbors jointly use disjoint randomness from the event. Using twice each nonzero event probability as its parameter leaves a neighbor product at least $`1/2`$, as required by the [local lemma, Theorem 1.1](https://arxiv.org/pdf/0903.0544v3#page=1). In a good placement take a maximal subcollection of visitors with disjoint labels at each point. Its at most 32 labels cover all visitors, giving at most 224 requests. After concatenation and loop erasure, each interior index needed there charges a distinct edge's segment, and each real label charges its singleton. Hence the original local capacity suffices.

### Test by counting extensions

Give each logical name and each interior of a simplified path a separate old index at its point, on both shores. Coincident endpoints use a direct pair. In [the path construction](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/projection.md#wiring-along-a-path) I get a bijection of matchings. At each private index the twin plus incoming usage equals one, and the same twin plus outgoing usage equals one. Thus a path is used throughout or bypassed throughout. Only the first forward pair reads the flag. Pin every later forward pair and each private twin to one. The twins on unused indices are compulsory. There is no automatic twin on a logical label and every other pair is disabled. A path used throughout therefore represents one chosen logical edge. Private interiors and simplicity of the logical graph ensure no two flags share a pair. Given logical matchings the choices on all private indices are forced.

For every retained pair enable just one realizing color, setting duplicate external choices to zero. All internal edges are one. Each split path has $p$ ports and $`p-1`$ links. The links must occupy distinct adjacent ports, leaving just one external choice. Conversely deleting the chosen port leaves two even paths, each with a unique internal matching. The padding pairs are forced. This proves the count identity, hence both directions of (8) for all flag subsets. Any deletion of host edges absent from all perfect matchings preserves every extension. A logical flag with no surviving realization is irrelevant and can use a dummy slot.

Each first port on the old left has at most one internal and one external edge. This supplies at least $`B_*R^2`$ ignored slots. Increase $K$ to ensure $`5C/K^2\le B_*`$. Then $`t(3b+2)\le5Ctr^2\le B_*R^2`$. Even the ignored bits fit separately. Each relevant bit already has its own external slot in the prescribed ordering. The resulting disjoint cubes and constant pins are fixed independently of any circuit or law.

## Testing the signed implication

The shared DAG can be redesigned freely. Every gate costs one, including every NOT on an input or internal signal. There are at most $q$ NOTs and $s$ total gates in each draw. Besides binary AND and OR the gates are increasing functions on finite lists, zero below an integer weight $a$ chosen per gate and one above $`a+d`$. Constants, descriptions, fan-out and wires are free. Repeated list positions count with multiplicity. Require success on every input, either exactly or with probability at least $`2/3`$ under one input-independent finite law. Exact circuits give point masses.

### A common block by counting changes

Take $`t=12\cdot2^q`$. Start every block at all ones, which accepts by taking a single blueprint color and extending it. In one draw record the input bits of the NOTs in topological order, most significant first. Read them as a rank in $`[0,2^q-1]`$. The number of bits is fixed for that draw. On decreasing the raw input, the first different bit must fall, because all preceding NOT outputs agree and the rest of the computation up to that bit is increasing with those outputs fixed. Later bits may rise.

As a separate test of the stopping argument, form an entire chain. Visit blocks in order. At each step choose a winning word maximizing the probability of a strict rank change from the current common input, and install it for all draws. Call that maximum $`p_i`$. The choices use the law and finite block cubes. Along this fixed chain each draw changes at most $`2^q-1`$ times. Therefore

```math
\sum_{i=1}^t p_i
=\mathbb E[\text{number of changes}]
\le 2^q-1\lt t/12 .
```

There is a step with $`p_i\le1/12`$. Return to its **pre-step** input $X$ and vary just that block. Maximality ensures the bound for every winning replacement $z$ there. All other blocks win. This uses neither independence of the changes nor rational masses. Selecting a different block inside each draw would not give this common cube.

### A positive conjunction

Freeze each NOT output at its value at $X$ and retain the wires entering those gates. At $`X[z]\le X`$ let $`f_i(z)`$ be the retained input, $`a_i=f_i(\mathbf 1)`$ the recorded bit and $`Y(z)`$ the frozen output. Use

```math
V(z)=Y(z)\wedge\bigwedge_{i:\,a_i=1} f_i(z).
```

The positive DAG ensures $`f_i(z)\le a_i`$. The OR steps of the pinned fold for a recorded zero consequently have no effect here. Up to and including the first difference the actual and frozen inputs agree by induction through the DAG. On a drop the corresponding conjunct vanishes regardless of later bits. On equality the real output survives unchanged. This gives the pinned test (10), even for nested NOTs, repeated uses and a NOT at the output. It uses at most one binary AND per removed NOT. Lists can retain pinned constants in place, keeping the same multiplicities, tables and span.

On a losing word the vote can only remove false positives, so error is at most $`1/3`$. On a winning word the union of a drop and original error has probability at most $`1/12+1/3=5/12`$. Take $`T=144(3b+1)+1`$ independent votes. By [Hoeffding's inequality, Theorem 2.2](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2) the majority error per word is at most $`\exp(-T/72)`$. Multiplying by $`2^{3b}`$ gives less than one. Fix a single successful list of draws. The span-zero majority yields an exact positive circuit of size $`S\le Ts+1`$.

### Rounding and the cost when few bits survive

Put $`W=2^q(q+1)^{17/16}`$. Since $`q+1\le\log_2(t+2)\le4(q+1)`$, we have

```math
LW\le\ell^2\le UW,\qquad L=12K^2,\qquad U=48K^2\,4^{17/16}.
```

For $`H\ge4CU`$, $`h/(4C)\le R^2\le h/C`$ gives $`R\ge\ell`$, and flooring $`R/\ell`$ costs at most a factor two. Hence $`H/(16U)\le b\le H/L`$. Choose $`\epsilon=\delta/(16U)`$. Increase $`H_0`$ to meet the positive theorem's size threshold and ensure $`\log_2 T\le\alpha b/2`$. Then

```math
\alpha b\le\log_2(S+2)\le\log_2(s+2)+\log_2 T,
\qquad c=\alpha/(32U)\ \text{suffices}.
```

With $`q=0`$ the transcript is empty and the conjunction returns the draw. At the opposite extreme take $`h=\lceil W\log_2\log_2(q+4)\rceil`$. Then $H$ can grow far more slowly than $`\log_2 q`$. A polynomial factor in $q$ or $h$ could spoil the inference there. Charging actual removed gates and amplifying on only the final cube avoids that loss.

## Verification coverage

I checked the pinned sources by `git show` and matched their SHA-256 digests. The general packing, circuit interpretation, probabilistic argument and size calculation above are mathematical checks. The formal and finite tests cover the following parts.

* [Progress.lean](Progress.lean) proves binary rank descent with the assumed prefix agreement and frozen bound, the conjunction test given output agreement on equal records, and the per-draw change budget on any decreasing rank chain. `#print axioms` reports `propext` for `correct` and `propext` plus `Quot.sound` for `descent` and `budget`. Deriving these trace hypotheses from arbitrary circuits and averaging over a law are hand steps.
* [validate.py](validate.py) enumerates split matching extensions in a toy blueprint with two complete two-by-two logical components, three private indices, one unused index and two colors per old pair. The four terms have masks 102, 105, 150 and 153, each with coefficient one. The product count holds on all 256 flag words. Enabling a free twin or two cross edges produces 21 or 39 false positives respectively. In a separate twelve-draw test with 48 blocks and up to two nested NOTs, the first two worst winning changes have masses $`2/12`$ and $`1/12`$. On the selected block the vote gives at least seven yes votes on wins and at most four on losses. Dropping the guard allows seven on a loss.
* I reran the parent's [Paths.lean](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/Paths.lean) and [Descending.lean](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/Descending.lean) at the pin. Their checks cover the translation identity, the local path rule, the fold and integer mass arithmetic. The reported axioms were `propext`, `Quot.sound` and, for two path lemmas, `Classical.choice`. The pinned [incidence](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/incidence.py) and [segment](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/segments.py) tests also passed, including 25,800 wrap pairs and 2,978 coincident pairs. These finite cases do not instantiate the enormous asymptotic host.

Replay the independent checks from the checkout root with Lean 4.19.0.

```sh
ticket=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-signed
python3 -B "$ticket/validate.py"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/Progress.lean")
```

## Prior exposure

Before disclosure I had reviewed the earlier partition, native, large-block, width, orbit, matching, odd-cut, density, unrestricted arity and invariant redesign claims. I knew the matching graph, previous signed rank and expected-block arguments, parts of earlier signed matching notes and related literature including Nunley. I had seen the arity applications summary and transfer headings. I was a returning reviewer. I froze the adverse tests and this history before opening new evidence for this assignment.

## Comparison and limits

[Earlier induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/matching.md) constructs its own matching host. [Krivelevich and Nenadov, Theorem 1.4](https://arxiv.org/pdf/2503.06826#page=4) concerns minor universality with a denominator depending on the whole graph size. Neither supplies the particular slot restriction with loss depending on the copy count here. [The earlier AND transfer](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean#L110-L142) already uses disjoint conjunctions. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) gives an OR comparison using distributional indistinguishability. [Nunley v1, section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) already uses lexicographic rank cuts and backward combinations. The present check concerns the particular host and the cost of amplifying on only one surviving block.

The program and public index searches covered matching, expander copies, negations and transcript arguments. Scholar title and citation searches are partial, some local vectors were stale, and the [Cruz download](https://eccc.weizmann.ac.il/report/2026/361/download/) returned a 503 page. Priority remains open. For the `copies` obligation the applicable conclusion is the fixed-sequence implication above. Reassess if the host or the positive premise changes. Removing the logarithmic loss would require additional evidence about packing on this same graph.
