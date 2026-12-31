# Repair only the inputs reaching comparisons and the scalar

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author conditional deletion rule**
[Preceding handback](../ir-minority/result.md) at `8be8fb880225435466488cd68ab1913381ec0090` · [Brief](../../../../SPRINT.md)

## 1. The child to be built

Use one homogeneous graph for $`h_m`$ on every real price, allowing signed linear maps, arbitrary depth, skips and shared wires. As in the brief, a bounded uniform absolute error disappears with the biases on scaling to infinity. Write $M$ for the number of physical binary maxima in the starting graph. If an equivalent representation of size $P$ is used first, charge $`P-M`$ in full. Local identities can be used before counting, with the resulting functions and counts recomputed.

Use the [spanning list](../ir-minority/mixture.md#3-finding-a-large-deletion-budget-in-the-adverse-family) of weighted square faces on $`p=\lfloor n/2\rfloor`$ labels, $`k=\lceil2\log_2(m+1)\rceil`$, $`n=m-k`$. The base execution on the retained singles and pairs and each directional execution all give $`h_n(u)`$ for every $u$. At a strict comparison the directional graph takes its winner's derivative, at a tie it compares the derivatives. Choose one sublist $J$ beforehand. Use coefficient one on its members and $`1-|J|`$ on the base. All identities below are on the **entire** child space. There is no selection of a graph at execution time.

Write $`H(v)=\max(v,0)`$. In the common triangular form let $`\bar x,\bar g`$ be the respective affine combinations of comparison outputs in hinge form and input gaps, so

```math
 \bar g=B u+A\bar x,\qquad h_n=b u+c\bar x .
```

Here $A$ is strictly lower triangular. Write $`t_i,s_i`$ for the numbers of selected probes strict and strictly positive at $i$, with slots oriented in advance. The proposed operation on the **current** gap $v$ is $`s_iv+(1-t_i)H(v)`$. Put $`S=\mathrm{diag}(s_i)`$, $`\Gamma=\mathrm{diag}(1-t_i)`$, and $`Q=\#\{i:t_i=1\}`$. The old coverage proof gives a sublist with $`Q=\Omega(m^2/\log m)`$ before repair. It uses at least $`p^2/2`$ physical labels in the union, dyadic grouping by multiplicity and independent sampling at one rate solely to prove existence. This argument applies before any optional changes of the executions that alter the strict sets.

The previous [erasure graph](../ir-minority/erase.md#6-frozen-repair-and-the-internal-escape) is the first test. At its first old comparison bypass the cap, replacing every incoming price by its original child value including zero auxiliary coordinates. The mixed centering is zero, and clipping each signed coordinate at the available infinity norm also gives this input. Thus the first gap is exactly the old raw gap for free. This proves nothing about the second gap. Two consecutive comparisons can already break the inference, as shown in Section 4. In that construction of erasure the parent perturbation vanishes near the probes and the original copy sees the original centers. After bypass, take the original copy as the graph for the test below. Alternatively one whole old derivative always works with its own strict saving. Count the removed prefix against its full added cost.

## 2. Sum the errors before requesting any signals

Put $`T=(I-AS)^{-1}`$, $`N=TA`$, $`C=c(I+SN)`$, $`z=\bar x-S\bar g`$. These are finite triangular substitutions. In particular $N$ is strictly lower triangular. Then

```math
 \bar g=TBu+N z,\qquad h_n=(b+cSTB)u+C z .                     \qquad (1)
```

Choose a subset $K$ of the $`P-Q`$ remaining positions. One can omit any positions at will. At $`i\in K`$ propose a hinge $`v_i=H(a_i)`$ with $`a_i=\bar g_i+\tau_i`$, and set $`v_i=0`$ elsewhere. These proposals are functions used to prove identities. They have no free implementation. Initially try $`\tau_i=0`$. For the same hinge value a different input $y$ works exactly when it equals $`a_i`$ on its positive region and is nonpositive everywhere else. Other hinge values are permitted too, by changing the proposal and recomputing the following demands.

```math
 E=z-\Gamma v,\qquad r_i=(N E)_i+\tau_i\quad(i\in K),\qquad
 r_* = C E .                                                     \qquad (2)
```

To see which quantities are needed, substitute into (1).

```math
 a_i=(TBu)_i+(N\Gamma v)_i+r_i,\qquad
 h_n=(b+cSTB)u+C\Gamma v+r_* .                                   \qquad (3)
```

Thus only the indicated rows of a signed sum, and the scalar, have to be recovered if using (3). The potentially large errors at omitted slots need never be supplied separately. All paths through those linear operations, including negative coefficients and multiple uses, have been summed. Changing a proposed hinge can change later demands and the scalar. Equation (3) propagates that change without freezing any old branch choices.

A particularly simple sufficient test is to present one interleaved list of helper hinges with inputs in the span of the raw prices, earlier helpers and earlier constructed $`v_i`$. Before each $i$ give $`r_i`$ in that span, and similarly for $`r_*`$ at the end. Then (3) computes the proposed gap, and taking its positive part computes the proposed value, by induction. This is more permissive than paying for the error vector. A common helper used at many places is charged once. The next test also allows changes of order, replacement gaps and dispensing with some or all of the proposed values.

## 3. An explicit rule with a cost for getting stuck

Work in the real vector space of functions of $u$. Let $L$ be the span of the available input coordinates, initially the raw child prices. For extra common preprocessing charge its comparisons once, say $b_0$, and include their outputs in $L$. Only use (1) with the common input actually supplied. If the common input is a map of $u$, replace the linear terms in $u$ in (1)–(3) by their values on that map and prove all the scalar identities there.

Set

```math
 V=L+\mathrm{span}\{v_i:i\in K\},\qquad
 W=V+\mathrm{span}\big(\{r_i:i\in K\}\cup\{r_*\}\big),\qquad
 d=\dim(V/L),\quad \rho=\dim(W/V).
```

The last span includes the scalar demand. In particular $`h_n\in W`$ by (3). Work with exact functional identities. A finite library of candidate gaps suffices. Include the proposed gaps, and the actual gaps of one or more of the probe executions and the base. Include at least one complete exact execution. Additional candidates can be arbitrary fixed functions, for example linear combinations that produce an intended reading up to a known linear term. A candidate can be used only when its input is available.

1. Start with $`U=L`$. Stop immediately if $`h_n\in U`$ and use its linear expression there. An equivalent test is to express the right side of (3) in $U$.
2. First take any gap $`a\in U`$ among the candidates with $`H(a)\in (W+U)\setminus U`$. Form this hinge once, add its output to the span $U$ and repeat.
3. When no such extension exists and the scalar is still absent, take **one** available candidate with $`H(a)\notin W+U`$, enlarge $U$ as before and return to step 1. Count this step in $e$.

There is always a possible move if needed. Walk along a complete included execution to its first hinge whose value is outside $U$. Its input is in $U$, since the earlier hinge outputs and all linear operations are available. If all values were in $U$, so would be the scalar. Each move increases dimension and there are finitely many candidates. This rule requires no oracle gates in the child. The certificate consists of fixed linear expressions and actual positive parts. The span decisions can be verified by equalities on common polyhedral cones of linearity, including boundaries by continuity. No efficient search for a good certificate is presumed.

At termination let $`\ell=\dim(W/(U\cap W))`$. Only step 3 increases $`\dim((W+U)/W)`$, by exactly one. The number of comparisons built after the common preprocessing is therefore **exactly**

```math
 \dim(U/L)=d+\rho-\ell+e .                                      \qquad (4)
```

In particular every step 2 still costs a comparison. They fit into the stated dimension budget. No ordering or independence of the original hinge signals is assumed. If all demands are spanned but cannot yet be built, step 3 pays for leaving that span. Conversely any realizable space containing $L$ can be produced at its dimension over $L$ by deleting dependent outputs in generation order. The proof uses available earlier signals and substitutes at every consumer. It would fail for an arbitrary spanning set without a generation order.

This gives a deletion of at least

```math
 Q+(P-Q-d)+\ell-\rho-e-b_0-(P-M).                              \qquad (5)
```

The term $`P-Q-d`$ includes discarded positions and linear dependencies. Omit it or $`\ell`$ for a weaker sufficient bound. A useful restricted test takes $`W=V+\mathrm{span}\{h_n\}`$ directly. This has $`\rho\le1`$ and avoids demanding **any** internal readings. The same proof applies, but it can make step 3 more frequent. In both tests (4) counts a single child, including helpers interleaved anywhere. At a true minimum every parent hinge is independent of all earlier ones modulo raw coordinates, since any dependence could be substituted throughout at no cost. This observation makes no such assertion on the child or about the ability to generate $W$.

## 4. The first changed branch

With two disjoint nonnegative controls $A_0,B_0$ the following implements $H$ identically.

```math
 H\big(H(v+A_0)-A_0+B_0\big)-B_0=H(v).
```

If $`B_0=0`$ the inner subtraction gives $`\max(v,-A_0)`$. If $`A_0=0`$ the outer input is nonnegative. At two centers where $`v=0`$ and just one control is positive, the first and second comparisons respectively are strict positive, each tied at the other center. With zero child controls each derivative computes $H$. In the combined graph **both** comparisons take their linear slots, producing $v$. For $`v\lt0`$ the restored raw input has therefore failed to restore the needed reading. Using the local identity first leaves one ordinary comparison, which is tied at both centers. This is the relevant price of the local rewrite.

## Verification

[internal_check.py](internal_check.py) checks (1)–(3) on 300 arbitrary integer triangular graphs at five inputs each, including 1,094 negative hinge multipliers and 418 voluntary omissions across the graphs. In this part the affine combination of the scalars is tested even when the scalars are different. It also checks (4) on all eight tap choices for three comparisons implementing $`h_2`$, on the grid $`\{-1,0,1\}^3`$, with zero to two additions outside the chosen space. These finite vector checks do not certify equality on the whole domain.

[Internal.lean](Internal.lean) proves the exact dimension cost for any sequence built from available gaps and the necessary and sufficient input test for keeping a hinge value. Lean 4.19.0 with `--trust=0 -DwarningAsError=true` reports `propext`, `Classical.choice` and `Quot.sound`. The matrix identities, choice of library, termination argument, application to graphs and record comparison are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-internal
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Internal.lean")
python3 -B "$d/internal_check.py"
node graph/github_math.cjs "$d/internal.md"
```
