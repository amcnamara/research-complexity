# Why correcting only the final scalar can cost almost the entire minimum

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author obstruction to a repair strategy**
[Signed combination](mixture.md) at `a5fb9c43d32f58900532adca8eb04054bf233ca1` · [Record criterion](../../../../SPRINT.md#the-test-at-a-hard-length)

## 1. Claim with the order of choices

Fix **any** exact homogeneous graph of size $M$ and let $`k=\lceil2\log_2(m+1)\rceil`$, $`n=m-k`$, $`p=\lfloor n/2\rfloor`$. We construct a homogeneous graph computing the same $`h_m`$ everywhere. It has a prefix of $`N=O(m^2)`$ physical maxima feeding one original copy. The input change is nonzero on some prices. Take either of the following tests.

* **Prescribed points.** Before constructing the prefix, take $`r=O(m^2)`$ distinct weights of the opening register on the $p$ labels $x$, with one exposing point per weight sufficiently close to the corresponding square. The points can be generic for the original graph. They may be special points for the enlarged graph.
* **Generic test on a spanning list.** Take the $`p+1`$ weights $`0,e_1,\ldots,e_p`$. Construct the prefix **before** choosing the points. Each point may then be chosen anywhere sufficiently near its square within the normal cone, including generically for the entire enlarged graph.

In both cases use the ordinary retained input as base. After seeing everything, choose **arbitrary real coefficients** summing to one on the base and the listed probes. Replace each physical maximum by the same affine combination of its base and probe operations, evaluated on its two current inputs. This is the [signed rule](mixture.md#1-the-proposed-graph-and-all-exceptions) with general weights. A maximum becomes linear precisely when the sum of coefficients of the probes strict there is one. Write $F$ for those labels. Charge one per other maximum.

Either $F$ is contained in a single probe's strict set, or the resulting circuit supplies **zero** to every input of the original copy on **every** child price. The latter conclusion also holds for every ordinary sublist of at least two alternatives with weights one and the compensating base weight.

Now freeze the resulting circuit. Permit any downstream correction graph reading the child input and **every internal signal**, with arbitrary signed affine maps and sharing. It may ignore or replace the scalar. In the second case its additional comparison cost $R$ satisfies

```math
 R\ \ge\ G(n)-(N-|F_{\rm pre}|),                              \qquad (1)
```

where $`F_{\rm pre}`$ counts linearized prefix labels. In particular the additional cost is $`\Omega(m^2\log m)`$ by the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. This tests the cost of returning the **actual smaller support**, with full access to the taps. It does not prescribe any linear decoder.

At $`M=G(m)`$ the graph supplied to the combination is within $`o(M)`$ of minimum. At putative near-cubic or fixed-degree records (1) gives $`R\ge (1-o(1))M`$. The first case offers no advantage in this accounting over deleting the strict gates at that one probe. In the second, even restoring all available interactions at the output can be prohibitively expensive. Section 6 gives the cheap **internal** escape. The distinction precludes a conclusion at exact minima.

## 2. Preparing the prefix

Write $`w=(w_{\rm ret},w_{\rm aux})`$ for retained prices and all other prices, and $`z_0`$ for the low register bit. The base lift of $u$ is $`(u,0)`$. Each selected probe $`q_j`$ exposes the full child by completing the register to the weighted sum. There are scalar nonnegative functions $`h_j`$ and a retained price vector $`\pi`$ computed using only $`w_{\rm aux}`$ with these properties.

1. At most one $`h_j`$ is positive anywhere.
2. At $`q_j`$ only $`h_j`$ is positive, and $`\pi(q_j)=(q_j)_{\rm ret}`$.
3. All are homogeneous and cost $`O(m^2)`$ comparisons together.

For prescribed points use $`\beta=-w_{z_0}`$ and

```math
 \alpha=\frac12\sum_{i=1}^p (m+1)^{i-1}w_{x_i z_0}.
```

The ratios $`d_j=\alpha(q_j)/\beta(q_j)`$ are distinct and the denominators positive by taking the points close enough. Take disjoint open intervals of positive radii $`\delta_j`$ about these ratios and put

```math
 h_j=\frac{[\beta-|\alpha-d_j\beta|/\delta_j]_+}{\beta(q_j)},
 \qquad \pi=\sum_j h_j (q_j)_{\rm ret}.
```

At the prescribed points these are Kronecker values. The maps to all retained entries cost only linear operations. To see a genuine price change in Section 3, one can append the zero weight if absent, taking its square as an extra interval. This extra interval need not be a selected alternative. If a zero-weight point is already present, its retained price is zero throughout that cone.

For the spanning-list test number the zero weight by zero, and use

```math
 \alpha=\tfrac12\sum_{i=1}^p i\,w_{x_i z_0},\qquad
 h_j=[\beta-2|\alpha-j\beta|]_+ .
```

At the square for $`e_i`$ the register word has $`z_0=x_i`$ and higher bits zero on the winning face. The price is constant there, with value zero since the origin wins. Substituting this relation gives the only possibly nonzero retained coefficients

```math
 w_{x_i}=-w_{z_0}-w_{x_i z_0},\qquad
 w_{x_i l}=-w_{l z_0}\quad(l\ne x_i\ \text{retained}).
```

This holds throughout that relative normal cone by uniqueness of the multilinear coefficients. At weight zero all retained coefficients vanish. For each $i$ clip each **right side** above to the interval $`[-4h_i,4h_i]`$ and add into the indicated coordinates of $`\pi`$. The other intervals are inactive near the chosen square, and this interval passes every relevant coefficient unchanged by strict slack at the center. This proves the three properties uniformly on the indicated neighborhoods. Even a retained pair receiving contributions from two intervals is correctly centered. There are at most $`pn`$ clippings.

## 3. Preserve the whole parent

Define the residual vector, its size and the disjoint capped readings

```math
 x=w_{\rm ret}-\pi,\qquad H=\max_i|x_i|,\qquad
 d_j^*=H-[H-h_j]_+,\qquad W=\sum_j d_j^* .
```

Here $x$ denotes a price vector. The index in $H$ ranges over every retained single and pair. At a genuine parent input $`0\le W\le H`$. Use the field of each retained label $i$ to define a second scalar

```math
 f_i=w_i+\sum_{l\ne i}[w_{il}]_+,\qquad
 D=[-\max_{i\ {\rm retained}} f_i-|\beta|/16]_+,\qquad
 E=[D-H/4]_+ .
```

Choose $`0\lt \epsilon\lt 1/(2m)`$ and put $`L=r+1`$ for the number of list members **including the base**. Use a shared cap

```math
 Z=|H-W|+\sum_j |d_j^*|,\qquad
 C=(L+1)H-L Z-\epsilon E .
```

For each retained coordinate give the supplied graph

```math
 w'_i=\pi_i+\min([x_i]_+,C)-\min([-x_i]_+,C).
```

All auxiliary prices pass through unchanged. Charge every displayed comparison. Absolute values, field computations and comparisons of all retained prices use $`O(m^2)`$ maxima. The interval and cap terms cost $`O(r+1)`$ beyond centering. Compute each shared reading once.

At every actual input $`Z=H`$ and hence $`C=H-\epsilon E`$. If $`D=0`$ this gives the identity. In general $`|w'_i-w_i|\le \epsilon E\le\epsilon D`$ for every changed coordinate. For nonnegative $C$ this follows by clipping. For negative $C$ both minima equal $C$ and the error is at most $`H\lt \epsilon E`$. If $`D\gt 0`$ every retained field is at most $`-D`$ before the change and at most $`-D+m\epsilon D\lt 0`$ after it. Every maximizing word therefore has all retained labels off at both inputs. The two scores agree on every such word. The same [domination proof](guard.md#3-correctness-on-all-prices) yields exact equality of supports for all real prices.

There is a real change of the supplied price. In the spanning-list construction, at the zero-weight square take all retained singles down by $`1/2`$ and leave all other coordinates as at the square. Here $`\pi=0,\ H=1/2`$, the zero interval reading exceeds $H$, all retained fields are $`-1/2`$ and $`E\gt 0`$. The cap trims the magnitudes of the retained singles. In the prescribed-point version choose the zero point sufficiently close to its square so the same strict inequalities hold there after reducing its singles, since its retained prices are zero.

## 4. What the signed combination actually computes

At every listed probe the entire residual vector is zero. Thus all comparisons in the norm computation are tied there. The guards $`D,E`$ vanish there too. Indeed for each retained label a winner has it on, hence $`f_i\ge0`$. In computing $E$ its final hinge is therefore tied, even though earlier guard choices can be strict.

Let $`\lambda_0`$ be the weight of the **base execution**, and index the $r$ listed alternatives by $`j=1,\ldots,r`$ for this calculation, separately from their digit or interval names. The sum including the base is one. A hinge with total strict weight $t$ and positive strict weight $s$ becomes $`(1-t)[v]_++s v`$ on its current gap $v$. Swapping its slots gives the same two-input function because reversing the gap replaces $s$ by $`t-s`$. A hinge tied at all listed probes remains a hinge. Thus use of the original majority orientation makes no difference.

On child input $u$ all functions of the auxiliary prices alone give zero, in **every** such combination, by homogeneity. In particular all centering and interval computations give zero. The residual now equals $u$ and $`H=\|u\|_\infty`$. The last hinge in $`d_j^*`$ was strictly off just at its own probe and tied at every other probe. Its contribution now is $`(1-\lambda_j)H`$. Any extra unselected interval contributes zero to $W$. Consequently

```math
 d_j^*=\lambda_j H,\qquad
 W=(1-\lambda_0)H,\qquad Z=\left(\sum_{j=0}^r|\lambda_j|\right)H .
```

All the absolute values in $Z$ were tied at every probe. So were the two minima per coordinate, the two raw positive parts and the final hinge in $E$. Whatever the earlier changes, the mixed value of $E$ is nonnegative. Write $`V_-=\sum_{j=0}^r[-\lambda_j]_+`$. The cap is now

```math
 C=(1-2L V_-)H-\epsilon E .
```

If $`L V_-\ge1`$ the cap is nonpositive, both minima at each coordinate coincide, and the input to the suffix is exactly zero. In particular every ordinary sublist of size at least two does this. This conclusion uses the signed changes in the prefix, without a hypothesis on the suffix's internal resolutions.

## 5. Why a gain over all single probes triggers the obstruction

For each linearized label $i$ the set $`O_i`$ of probes strict there has weight exactly one. The all-tied base belongs to none. Suppose $F$ is contained in no individual strict set and is nonempty. For every member $j$ of the list, including the base, some such $`O_i`$ omits $j$. Its complement has total weight zero. Hence $`\lambda_j\le V_-`$ since all other negative weights in that complement have magnitude at most $`V_-`$ in total. Summing gives $`1\le L V_-`$. This proves the exhaustive alternative. In particular the signed coefficients cannot be chosen just slightly outside a convex combination to evade the erase threshold and collect additional linearizations.

If $F$ lies in a single strict set, then $`M+N-|F|`$ is at least the cost charged by ordinary strict deletion there, even before repairs. At that probe the original copy receives the unchanged price. Its own strict count is exactly its old count there, and the prefix can add at most $N$ strict gates. This comparison concerns the stated charging rule. Additional local simplifications would need their own analysis.

## 6. Frozen repair and the internal escape

With the entire input erased, every physical signal in the homogeneous suffix is identically zero, even when the assigned coefficients at its gates are negative. For any downstream repair using the raw input, prefix and suffix values, simply replace all suffix taps by zero. The prefix on $u$ and the repair together constitute one graph for $`h_n`$ valid on the whole child domain. This proves (1) even with arbitrary new wiring in the repair. At a record for $`f(m)=m^A`$ with $A$ fixed or for the near-cubic test, and starting from $`M=G(m)`$, it yields

```math
 R\gt M\frac{f(m-k)}{f(m)}-N=(1-o(1))M
 \quad\text{as a lower bound}.
```

Indeed $`N=O(m^2)=o(M)`$ and $`k=O(\log m)`$. If the unchanged suffix is still charged, the total is at least $`G(n)+M-|F_{\rm old}|`$. Dropping the dead suffix entirely still leaves (1). The prefix is small relative to the whole minimum but can exceed the required record loss, so its deletion cannot count as new progress against the original graph.

**Internal repair defeats the construction.** Before the suffix one can replace the cap by $H$ on the child. This restores its full input at no comparison cost. Equivalently bypass the entire prefix. The mixed suffix by itself still owes its own corrections. Restoring the original all-tied computation on $`(u,0)`$ instead costs $M$ and returns the exact child, and any one ordinary derivative is also available with its own strict saving. Thus no conclusion about unrestricted repair or exact minima follows. The result rules out a universal **inexpensive final-only correction** for the displayed combination procedure on supplied graphs, including comparison with a genuinely minimum starting graph.

The prescribed-points statement can use the opening adverse points of the old graph but does not imply they are generic after the change. The spanning-list construction supplies an actual open family of valid generic tests after redesign. Neither construction prevents choosing different centers, using local identities first or changing the architecture. There is no implication for pairs of lifts.

## Verification

[Erase.lean](Erase.lean) proves coordinate safety, collapse with a nonpositive cap, the ordinary hit identity and threshold, the negative-mass bound and the signed threshold. Lean 4.19.0 uses `propext`, `Classical.choice` and `Quot.sound`. [erase.py](erase.py) evaluates the full spanning-list prefix with rational arithmetic. It checks 343 signed weight vectors including 333 above the guaranteed erasure threshold. It checks this construction and a simpler ordinary-sublist variant on the same 192 combined executions and 96 parent inputs. There were 19 genuine price changes in the signed construction and 32 in the simpler one. In the simpler variant the cap is $`3H-2W-\epsilon D`$ and the constant is small enough for the finite checks. The full signed argument above uses $Z$ and the nonnegative final hinge in $E$ to handle unbounded coefficients. The centering, all-price equivalence, physical wiring and comparison to the minimum are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-minority
python3 -B "$d/erase.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Erase.lean")
node graph/github_math.cjs "$d/erase.md"
```
