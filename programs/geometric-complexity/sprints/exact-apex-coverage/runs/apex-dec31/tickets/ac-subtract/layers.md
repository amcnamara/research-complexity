# How much an exposed segment must lose at other prices

Two quantitative tests for [exact apex coverage](../../../../SPRINT.md) use **one paid graph**. Take $`n=4\lfloor k/4\rfloor`$ and $g$ physical maxima. On balanced rows and columns, every polynomial-size cover must satisfy the following for large $k$.

1. At almost every column, the aggregate's Jensen gap in support is at least $`\Omega((n/\log n)^2)`$ times its longest exposed segment in the required direction, in the price units below. The aggregate has at least a unit segment. The bound holds simultaneously for every physical maximum, with its own length.
2. At almost every marked pair, every eligible comparison on every coherent trace has large total contributions **of both signs** on some other marked row for the same column. This holds even after specifying $q$ earlier maxima to be neutralized. The lower bound in normalized units is $`\Omega((n/((q+1)\log n))^2)`$ for $`(q+1)\log n=o(n)`$.

The first test gives a quantitative sufficient route to a lower bound and admits a common padding obstruction. The second survives that padding. Neither gives a general size lower bound of exponential order. All statements below are author arguments pending independent review.

## 1. A bound in both directions between two interior layers

Set $`r=n/4`$. Rows $A$ and columns $X$ are subsets of $`[n]`$ of size $`2r`$. Use $`\mu_j`$ for the uniform law on pairs with $`|A\cap X|=j`$, with expectation $`\mathbb E_j`$. The marked law is $`\mu_r`$. For any integer $`1\le t\le n/8`$ put

```math
 m=\lfloor n/(8t)\rfloor,\qquad
 \eta_m=\exp(-m/256+O(\log m)),\qquad
 E_m=2(4m+1)\sqrt{\eta_m}.
```

Here $`\eta_m`$ denotes a valid error in the rectangle inequality of [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, (6)](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $`1/4`$, enlarged for bounded $m$ as necessary. We use also [the capped form, (10)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/balanced.md#a-rectangle-inequality-after-capping-only-one-side). For the uniform laws on pairs of $m$-sets of $`[4m-1]`$ conditioned to intersect in zero or one point, these inputs state

```math
 \begin{aligned}
 \tfrac34\Pr_0(S)-\Pr_1(S)&\le\eta_m &&(S\text{ a rectangle}),\\[0pt]
 \tfrac34\mathbb E_0\min(F,1)-\mathbb E_1 F&\le b E_m
             &&(F\text{ a sum of }b\text{ nonnegative products}).
 \end{aligned}                                                        \qquad (1)
```

Only (1) uses the small ground set. The second inequality needs no bound on entries. To recall the reduction, first handle a disjoint union of rectangles whose row sides are disjoint and whose column sides are disjoint. Keep each rectangle independently with probability $`\sqrt{\eta_m}`$ and use the product of the two retained unions. This contains a pair in the given union with probability $`\sqrt{\eta_m}`$, a pair outside with probability at most $`\eta_m`$. Thus the rectangle inequality for this union has error at most $`2\sqrt{\eta_m}`$ for large $m$. Each positive superlevel set of a product compares one value per row with one threshold per column, omitting zero columns. Order the two lists together with ties broken for the desired comparison. Group by the first differing bit of ranks. Each bit gives a disjoint union of the preceding kind indexed by the common prefix, using at most $`4m+1`$ bits. Add, integrate thresholds from zero to one, then sum over products. The sum of capped products lies between the capped sum and the uncapped sum. This proves the asserted reduction.

**Transfer.** Repeat each of the $`4m-1`$ coordinates $t$ times and add fixed sets to the two sides, each of size $`2r-mt`$ on the remaining positions, with common size $c$. Use one of the following two maps.

| Common size | Postprocessing | Disjoint input | One common input |
| --- | --- | --- | --- |
| $`r-t`$ | None | $`r-t`$ | $r$ |
| $r$ | Complement the entire column | $r$ | $`r-t`$ |

The last two columns give the resulting intersection size. Both maps fit since $`2mt\le r`$ and the fixed union has size $`4r-2mt-c\le4r-(4m-1)t`$. Before complementation the intersection is $`c+tj`$ at input layer $j$, and complementation replaces that value by $`2r-c-tj`$. Apply one uniform random permutation to both outputs. By transitivity each resulting pair law is exactly uniform on its layer. With the permutation fixed the two sides are mapped separately, preserving rectangles and nonnegative product decompositions.

Let $R$ be any product of rows and columns, and $U$ a sum of $b$ nonnegative products on it, extended by zero elsewhere. Require just $`U\ge t^2`$ on the part of $R$ with intersection $`r-t`$. Apply the second inequality of (1) to $`U/t^2`$ by the first map, the first inequality to $R$ by the second map, and average. This gives

```math
 \begin{aligned}
 \tfrac34\mu_{r-t}(R)-\mathbb E_r[U/t^2]&\le b E_m,\\[0pt]
 \tfrac34\mu_r(R)-\mu_{r-t}(R)&\le\eta_m,\\[0pt]
 \tfrac9{16}\mu_r(R)-\mathbb E_r[U/t^2]&\le b E_m+\tfrac34\eta_m .
 \end{aligned}                                                        \qquad (2)
```

In particular, if $U$ averages at most $`t^2/4`$ on the marked part of $R$, then

```math
                     \mu_r(R)\le 4(b E_m+\eta_m).                       \qquad (3)
```

The reverse comparison of masses in (2) matters. Bounding just the disjoint side of a one-way test would leave a product with very few disjoint pairs uncontrolled.

## 2. Directional width and the Jensen gap

Use [the square prices](endpoints.md#limiting-prices-without-any-fixed-margin) with $n$ free bits, the other bits fixed to zero, and $u$ zero on the free singles. For a common sufficiently small $`\tau\gt0`$, these satisfy

```math
        w_A=u+\tau v_A,\qquad w_A\cdot H_X=\tau(|A\cap X|-r)^2 .
```

One can take $`u=0`$ when $`n=k`$. More generally the same proof works on the signed faces there. In the rest of this section let $`\mathcal A`$ be any fixed set of balanced rows. For each column $X$ with a nonempty set $`\mathcal A_X`$ of rows in $`\mathcal A`$ marked for $X$, let $`z_X`$ be their mean price. For a nonempty polytope $M$ with a real lift of $b$ inequalities define

```math
 \begin{aligned}
 J_X(M)&=\mathbb E_{A\in\mathcal A_X} h_M(w_A)-h_M(z_X),\\[0pt]
 L_X(M)&=\max\{\lambda\ge0:
             p,p-\lambda H_X\in M^{z_X}\text{ for some }p\}.
 \end{aligned}                                                        \qquad (4)
```

All averages on finite sets are uniform. The exposed length exists by compactness. Except on a set of marked pairs with $`A\in\mathcal A`$ of **absolute** $`\mu_r`$-mass at most $`4(b E_m+\eta_m)`$,

```math
                     J_X(M)\ \ge\ \tfrac14\tau t^2 L_X(M).               \qquad (5)
```

In fact **any** segment $`p,p-\lambda H_X\in M`$ of positive length has mean upper endpoint slack at least $`\tau\lambda t^2/4`$ outside the same exceptional set, whether exposed or not.

For each column admitting a violation of this last statement choose one offending segment. Use $R$ equal to $`\mathcal A`$ times these columns. On $R$ take the support slack of the lower endpoint divided by $`\tau\lambda`$. This is a sum $U$ of $b$ nonnegative products by [the lift argument](endpoints.md#3-charging-the-rectangle-from-a-single-endpoint), choosing one preimage per column and one dual certificate per row. Its value is the normalized upper slack plus $`(|A\cap X|-r)^2`$. Thus it is at least $`t^2`$ on the other layer and averages less than $`t^2/4`$ on marked pairs, by conditioning on each column. Apply (3). For an exposed upper point the mean slack is exactly $`J_X(M)`$, giving (5). Zero length is harmless by convexity.

**Payment from the given wires.** For the full row set, bad columns have the same fraction among balanced columns as their marked pairs do under $`\mu_r`$. For a covering graph take $M$ successively to be each physical maximum polytope and the aggregate $P$, always with $`b=2g`$ by [the common load lift](flags.md#budget-and-identity). A union bound costs $`g+1`$ in the exceptional fraction. Each $`z_X`$ is in the closure of simple contacts of that word. Finitely many faces and generic coverage give an exposed segment parallel to $`H_X`$ on at least one physical maximum at $`z_X`$. Indeed on an approaching sequence retain a constant maximum and face along a subsequence. Its distinct lattice endpoints differ by at least one unit of height. Its sum with exposed points on the other maxima also gives $`L_X(P)\ge1`$. No uniqueness at the mean is needed. In particular with polynomial $g$, take $`t=\lfloor n/(C\log n)\rfloor`$ with $C$ sufficiently large. The exceptional fraction is then smaller than any prescribed inverse polynomial by choosing $C$ accordingly.

**Quantified sufficient route.** Suppose a fixed positive fraction of balanced columns admit some physical maximum or the aggregate with positive exposed length and

```math
                      J_X(M)\le B\tau L_X(M) .                          \qquad (6)
```

Then $`\log(2g)=\Omega(n/\sqrt{1+B})`$. Take $`t=\lfloor 2\sqrt B\rfloor+1`$. When $`n/t`$ is bounded the bound is immediate. Otherwise apply (5) and the union bound with $`m=\lfloor n/(8t)\rfloor`$. The exponential decay of $`E_m,\eta_m`$ proves the claim. Thus $`B=O(k^{2-2\delta})`$ for fixed $`0\lt\delta\le1`$ would imply $`g\ge2^{\Omega(k^\delta)}`$. One may allow polynomially many additional paid bodies of polynomial lift size in $`s+k`$, replacing $`\log(2g)`$ in this argument by $`\log(2+s+k)`$.

### Adverse test for a direct charge

Even all supplied wires together can be padded. Use the free-coordinate face described above, and set $`S=\max(2y_1,y_2)`$ on two free singles. For each $X$ and the full balanced row set, either single belongs to the uniform marked row with probability $`1/2`$. The event that the first is absent and the second present has probability at least $`1/4`$, by independence between the two halves or sampling without replacement within one half. At the mean $S$ is strict. On this event the second arm improves on the first by $`\tau(2r-1)`$. Thus its Jensen gap is at least $`\tau(2r-1)/4`$.

Add $`2^j S`$ to every input including zero, using it also as the common second component in the [paired representation](caps.md#physical-implementation). More explicitly represent $F$ by $`(F+a_F2^j S,a_F2^j S)`$ with $`a_F=1`$ at inputs. Add componentwise and represent a maximum of pairs $`(x,f),(y',g')`$ by $`(\max(x+g',y'+f),f+g')`$. The positive integers $`a_F`$ add at both operations. The cost is $`O(s+k^2+j)`$. The only additional comparison is horizontal. Away from its exceptional hyperplane the old comparisons are unchanged, and the generic coverage property is preserved in both directions by relative openness. At each column mean the new summands expose points. Every old length in (4) is therefore unchanged on its corresponding maximum and on the aggregate, while all their Jensen gaps grow without bound as $j$ increases. Even $`j=O(s+k)`$ suffices to exceed a polynomial ratio, since each original height is at most $`2^s`$ per wire. This refutes a direct universal subquadratic payment on the supplied bodies. Extracting or redesigning paid bodies with small ratios remains a separate question.

## 3. The two signs after removing arbitrary predecessors

Use the [physical comparison and net loads](signs.md#net-loads-on-physical-slots) on these balanced rows. Write $D$ for the oriented comparison, $`\lambda H_X`$ for its slope difference, $`\delta_\alpha`$ for the nonnegative slot slacks and $`\theta_\alpha`$ for the signed loads on a coherent trace. For every mark near which the comparison is eligible we have $`D(w_A)=0`$, and every slot chosen there is tight at $`w_A`$.

Prescribe any $q$ earlier physical maxima to remove, even after seeing the trace. Record the chosen slot of each of these maxima in a set $M'$ and let

```math
          \mathcal A=\{B:D(w_B)=0,\space
                        \delta_\alpha(w_B)=0\ \text{for all }\alpha\in M'\}.
```

Here $B$ ranges over balanced rows. This family includes $A$. On its product with any columns having the indicated comparison, orientation and recorded slots, retain one realizing trace per column. On this full product define

```math
 \begin{aligned}
 U(B,X)&=\sum_\alpha \max(-\theta_{\alpha X},0)
                         \delta_\alpha(w_B)/(\tau\lambda_X),\\[0pt]
 V(B,X)&=\sum_\alpha \max(\theta_{\alpha X},0)
                         \delta_\alpha(w_B)/(\tau\lambda_X).
 \end{aligned}
```

The recorded gates contribute zero to both sums. By [the signed identity](signs.md#net-loads-on-physical-slots), $`U-V=(|B\cap X|-r)^2`$ exactly. Hence $U$ meets (2) with $`b=2g`$. Choose one bad trace per column whenever the common mean of $U$ and $V$ on $`\mathcal A_X`$ is less than $`t^2/4`$. The product with these bad columns satisfies (3). Taking the union over orientations and sets of at most $q$ slots bounds the exceptional fraction of marked pairs by

```math
                8g(2g+1)^q(2g E_m+\eta_m).                              \qquad (7)
```

Consequently, outside this fraction, **every** eligible comparison at every sufficiently close generic contact for that mark, on **every** coherent trace and after **any** such removal, has a row $`B\in\mathcal A_X`$ with $`U(B,X)=V(B,X)\ge t^2/4`$. This row can depend on the removal. For polynomial $g$ take $`t=\lfloor n/(C(q+1)\log n)\rfloor`$ as long as $`(q+1)\log n=o(n)`$. This gives the second opening assertion, again with any fixed inverse-polynomial error by increasing $C$. Even if $q$ is a sufficiently small fixed multiple of $`n/\log n`$, one may use $`t=1`$. Taking the removed maxima to be those with the largest individual peak contributions for a given sign shows that more than $q$ earlier maxima of that sign must each contribute at least $`t^2/(4g)`$ somewhere on marked rows for $X$. Otherwise the remaining sum there would be strictly too small.

The padding in Section 2 cancels in the signed calculation. Indeed each represented comparison has the old gap identically, and its slots have the old slacks. On freezing an earlier comparison to either choice, the paired representation still returns the old chosen linear expression plus its predetermined multiple of $S$. At the oriented comparison those multiples cancel, leaving zero net coefficient on $S$. This argument concerns individual comparisons, including a last maximum with shared inputs and any number of other witnesses. It makes no bound on the number of irrelevant breaks. No positive minimum margin is imposed. [A uniformly small subtraction defect](caps.md#2-a-simultaneous-adverse-test) does not give the exact nonpoint faces or the trace identities at all the required contacts.

The first unpaid step for this test is to force either a low ratio after a paid redesign, or a small list of row sets on which the signed losses have small conditional mean. No polynomial upper bound on the required list follows from the gate count here.

## Dependencies and checks

Earlier project evidence uses `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The rectangle input is **EXTERNAL-PUBLISHED**, [Mathematics of Operations Research](https://doi.org/10.1287/moor.2014.0694), used in the [preprint version](https://arxiv.org/pdf/1204.0957v3#page=10). Compare [the one-way signed test](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/blocks.md) for a supplied lift and one fixed crossing per column. Here repetition and complementation transfer the two bounds to the interior intersection layers. This permits arbitrary groups of physical contacts, conditioning again on chosen tight slots, and a squared distance factor. Priority is open.

[Layers.lean](Layers.lean) checks the padding inequalities, layer indices, combination and bad-mass bounds, endpoint reduction, mean identity and erasure of tight terms. All seven reports use at most `propext`, `Classical.choice` and `Quot.sound`. The external estimate, cap argument, random relabeling, conditioning, polytope and circuit deductions and asymptotics are hand arguments.

[Finite replay](layers.py) checks 282,348 small layer transfers and their permutation orbit sizes, and 137,680 balanced hinge rows. It tests the two constructions only.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
python3 -B "$d/layers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Layers.lean")
node graph/github_math.cjs "$d/layers.md"
```
