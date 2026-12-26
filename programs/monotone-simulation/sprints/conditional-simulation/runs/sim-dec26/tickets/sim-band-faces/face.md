# Loss of occupied runs on a fixed native face

**BAND · sim-band-faces · [partition](../../../../../../OBLIGATIONS.md)**. A signed K3 window is an extra assumption. No ordinary size bound is needed for the loss. The face below keeps **every graph** of the specified weights, even if the empty and complete graphs are both outside the promise.

## Fixed model

Use the [shared model](../../../../../../../negation-bounds.md) and [Kardeş v1, (1) and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$ and the original seed parameters. At sufficiently large $n$ put

```math
L=\log_2 n,\quad \ell=\log_2 L,\quad
v=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom v2,\quad
m=\min\{p\text{ prime}:p\ge L^2\ell^3\},\quad
j=\lfloor\log_2(Q/m)\rfloor,\quad r=2^j-1.
```

K3 takes the majority of two disjoint branches and the native HALF-CLIQUE bit on the $Q$ labelled edges with threshold $`b=\lceil v/2\rceil`$. Each branch contains $r$ disjoint $m$-bit Harnik–Raz seed occurrences joined by majorities. Each ballot preserves the two endpoints. At most $`2rm+Q\le3Q\le3n/16`$ positions are designated active. Fix the actual family at every length. All logs below are binary.

Suppose one exact nonuniform DAG of total size at most $s$ is correct at **all** words of total weights $`[P,P+d-1]\subseteq[\lceil n/3\rceil,\lfloor2n/3\rfloor]`$. Binary AND and OR and unary NOT each cost one, including input negations. Wires, constants and fan-out are free, with arbitrary depth, sharing and one output. Let $q$ be the number of NOTs. Outside this promise the output is immaterial.

Take the distinct attained keys on this promise. A key consists of the bits **entering** NOTs in one fixed topological order followed by the output $f$. Order keys lexicographically and count one plus adjacent falls from output one to zero. This is $`M\le2^q`$. Both answers at one address give two keys in order zero, one. Do not count gaps between addresses. Retain all original gates and this order when restricting. For graph weights $`I=[a,b']\subseteq[0,Q]`$ let $`M_I`$ count the runs on the subsequence attained by the fixed face at those weights. Even if other graph weights happen to fit, only $I$ enters this count.

## The face and its two prices

For a bit $g$ on a specified domain write $`w_s(g)`$ for the least width $u$ of one integer rank $`0\le R\le u`$ whose cuts $`[2R+g\ge t]`$ each have a positive circuit of size at most $s$. Each cut can have its own gates but all use the same rank. The cuts agree on the domain, with no further obligation. Allow infinite width if infeasible. A constant has width zero. This is [Fathi v1, (6)](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) on a cube.

Select any seed occurrences independently in each branch. In each selected occurrence one may keep the whole seed or a nonconstant restriction to a coordinate subcube. Pin all other inputs of the two branches to leave every selected ballot active. At a majority with one live child, set the other two to opposite constants. With two live children the other one may be either constant, giving AND or OR. With three keep the majority. An empty branch can be fixed to either required answer. In particular it is unnecessary to round the number of selected occurrences to complete subtree sizes.

In the left branch $X$ set the selected free bits **low**, so that its answer is zero. In the right branch $Y$ set them **high**, so its answer is one. Denote the respective numbers of free bits by $U$ and $V$, and the sums of the selected ballots' $`w_s`$ by $`D_X,D_Y`$. These choices, once made, never depend on the graph. Use just one ignored filling as specified below.

**Claim.** If $I$ has both labels and the padding test (2) holds, put $`D=D_X+D_Y`$. For this actual face,

```math
1+w_s(\mathrm{HC}_v\!\mid_I)\ \le\ M_I\ \le\ M-D. \qquad (1)
```

The widths of the two induced branches themselves can replace the sums. The loss applies simultaneously to any circuits meeting the hypothesis at the same $s$ and window. The pins need no rank information. With just one graph label the run count is one and the output is constant on $I$. We make no two-sided charge in that case.

## Exact padding test

Write $`W=\binom b2`$ and let $T$ be the maximum weight of a no graph. It is the number of edges of the balanced complete $`(b-1)`$-partite graph by [Turán's theorem](https://homepages.inf.ed.ac.uk/hguo/files/16.fall-adv.comb/Lecture_3_10.10.2016.pdf). In particular $`W/Q\to1/4`$ and $`T=Q-O(v)`$. Adding edges to a minimum yes and deleting edges from a maximum no shows the mixed weights are exactly $`[W,T]`$. Put $`c=\max(a,W)`$, $`e=\min(b',T)`$. Both labels in $I$ imply $`c\le e`$ eventually. Write $`w=b'-a+1`$ and $`x_+=\max(0,x)`$.

We require the entire fixed face on $I$, every downward variation in $Y$ at each yes graph, and every upward variation in $X$ at each no graph. The necessary and sufficient test for these exposures under one fixed ignored filling is

```math
w+\big(V-(c-a)\big)_+ + \big(U-(b'-e)\big)_+\ \le\ d. \qquad (2)
```

Indeed, let $z$ be the number of ones outside the graph at the face. The four requirements are

```math
P\le z+a,\qquad z+b'\le P+d-1,\qquad
P+V\le z+c,\qquad z+e+U\le P+d-1.
```

Intersecting their intervals gives (2) with the least choice $`z=P-a+(V-(c-a))_+`$. To realize $z$, subtract the fixed active ones outside the graph. The difference is nonnegative since even all the active ones plus the required graph ones use at most $`3Q\le P`$ positions. The difference is at most $`2n/3`$, less than the ignored capacity. At each mixed graph weight **both branches can vary independently at once**. The minimum and maximum changes are $`-V`$ and $U$. For a full Cartesian box even on the constant-label tails, the test is simply $`w+U+V\le d`$. Do not use the tail discount for that stronger assertion.

For whole seeds and $`I\subseteq[W,T]`$, the exact maximum number exposed at this interval is

```math
B_0=\min\!\left(2r,\left\lfloor\frac{d-w}{m}\right\rfloor\right)
\quad (w\le d). \qquad (3)
```

Split $`B_0`$ arbitrarily with at most $r$ per branch. On a longer interval maximize $`u+v'`$ over $`0\le u,v'\le r`$ with $`U=mu,V=mv'`$ in (2). For unequal subcubes the same test uses the actual sums of their dimensions. In particular no universal collection of endpoints in the graph cube is needed.

## Proof at the original gate price

On the original promised keys let $R$ count the falls up through the key, starting at zero. Then $R$ and $`R+f`$ never decrease as keys advance. Every cut of $`2R+f`$ is a suffix. Test its first key by freezing NOT outputs to the complements of the specified address bits. Start with the frozen answer for a last key bit of one, or constant one for zero. Fold the incoming NOT wires backwards, OR for a specified zero and AND for a specified one. The first disagreement determines the comparison. This uses at most one binary gate per removed NOT. Empty or full suffixes are constants. Thus every cut costs at most $s$, exactly as in [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), with only the **promised** keys determining which suffix to ask for. In particular even cuts imply monotonicity of $R$ between comparable promised inputs. Applying the argument again to the attained face keys proves the first inequality in (1).

Here are the width facts used in the reverse direction. At any nonconstant restriction with rank $R$, put $p$ equal to the minimum yes rank and $`z'`$ equal to the maximum no rank. If $`p\ge z'`$ one odd cut at $p$ gives the answer. Otherwise clip to $`[p,z']`$ and translate down by $p$. All nontrivial cuts are original ones shifted by $`2p`$, since the lower tail contains only no answers and the upper tail only yes answers. This gives width at most $`(z'-p)_+`$.

For a quota on disjoint nonconstant increasing cube ballots the widths add as a lower bound by [Fathi, Lemma 8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9). Briefly choose a positive-width pivot if there is one. Fix just enough other ballots high to make it decide and leave the rest low. Its yes minimum and no maximum bound the pivot width by their difference. At the attaining yes, varying the high group exposes their AND at or below the minimum yes rank. At the attaining no, varying the low group exposes their OR at or above the maximum no rank. Both inequalities are inclusive. Induct on the smaller groups, ignoring empty groups. When all widths vanish there is nothing to prove. This treatment also proves the assertion for the resulting trees by recursion.

Fix **one** no graph of a mixed weight. Vary both branches on the product permitted by (2). With two live branches the output is their AND, so $`M-1\ge D_X+D_Y`$. With one live branch use a graph of the sign exposing it, no for $X$ and yes for $Y$. With neither this bound is automatic. This addresses the case where the graph bit itself has width zero.

Next use the actual face, with $X$ low and $Y$ high.

* At **each yes graph**, vary $Y$ down from the face, keeping $X$ low. Majority computes $Y$. Its entire rank range lies between zero and the rank at the face. Hence the face rank is at least $`D_Y`$.
* At **each no graph**, vary $X$ up from the face, keeping $Y$ high. Majority computes $X$. Its ranks lie between the face rank and $`M-1`$. Translating the minimum is free, so the face rank is at most $`M-1-D_X`$.

If a retained one is followed by a retained zero, there was a full fall between their keys. So $R$ strictly increases at that transition. Clipping $R$ to $`[D_Y,M-1-D_X]`$ preserves every such strict increase by the two bounds. The clipped values are nondecreasing and the available difference is $`M-1-D_X-D_Y`$. This bounds **the number of falls actually retained**, proving (1). The clipping argument is an inequality on the old keys. It does not redefine their order or require an output circuit for the clipped rank.

## Consequences and distinction from the full-cube result

Take $`s\le n^B`$ for fixed $`B\ge1`$. The [reviewed odd-cut estimate](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md) applies to the same seed on an entire cube. With $k$ evaluation points and polynomial degree below $C$ in that seed, write $`\tau=k/m`$, $`p_0=\max(4,\lceil B L\rceil)`$. Then $`k=\Theta(\sqrt m)`$ and $`C=\Theta(k/\log m)`$, so $`2p_0\le C`$ eventually. The per-seed loss is at least

```math
w_s(h_m)\ \ge\space
\frac12\left\lfloor\frac{1}{2^{17}p_0\tau}\right\rfloor
=\Omega_B(\ell^{3/2}). \qquad (4)
```

The guaranteed total from (3) is this lower bound times $`B_0`$. For $`w=\lfloor d/2\rfloor`$ and $`d\ge2m`$, provided that many graph weights fit in the mixed range, the loss is $`\Omega_B(d/(L^2\ell^{3/2}))`$. For larger windows the number of graph weights must be capped. This order uses the specific lower estimate, leaving larger actual seed widths possible.

The [assigned comparison at c0a12eeae](https://github.com/amcnamara/research-complexity/blob/c0a12eeae2e071e5661f84122bf548f2fc07a391/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/face-runs.md) gets common faces for laws of circuits by alternating tests and both **graph** endpoints. The deterministic interval argument here is close to [GLOBAL's pivot proof](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals). Fixing the branch endpoints instead permits the conditional exposures at interior graph weights, with the same gate budget and direct accounting on the original subsequence. No assertion about randomized errors follows. The [earlier overlap control](https://github.com/amcnamara/research-complexity/blob/05f063d2aebb6de72e7c1abc26d9ad34fcd2cee4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap/result.md) tests a different implication involving a sequence of mapped input laws.

[Face.lean](Face.lean) checks the retained drops, loss arithmetic, padding equivalence and mixed product containment. Lean 4.19.0 at trust zero uses subsets of `propext`, `Quot.sound` and `Classical.choice`. [face.py](face.py) tests 93,849 key bounds including 28,336 with a retained key outside the clip, 143,640 interval choices including 12,600 using the tail discount, and all 33,792 graphs on five or six vertices. The circuit arguments and applications of the cited results are hand proofs. Priority and independent review are open.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces
python3 -B "$dir/face.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Face.lean")
node graph/github_math.cjs "$dir/face.md"
```
