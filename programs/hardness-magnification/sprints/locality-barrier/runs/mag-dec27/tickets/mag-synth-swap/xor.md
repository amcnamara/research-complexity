# What a masked XOR actually costs

Use the [paid basis and square threshold](majority.md) and let $`X(D)=(a\oplus b)\land D`$ for a nonconstant payload $D$ independent of $`a,b`$. Write $`K=C(D)`$. This is a second adverse test, with both extreme rows zero. All costs refer to minimum gate counts unless a particular implementation is specified.

## A saved gate and the remaining possibility

We have

```math
 K+3\le C(X(D))\le K+5 .
```

For the lower bound, force a direct reader of $a$ to a constant and propagate. The output still depends on $b$ and on the payload, so a successor also disappears. The remaining function is either $`b\land D`$ or $`\neg b\land D`$. Each costs at least $`K+1`$ by fixing $b$ to recover $D$. For the upper bound use $`a\lor b`$, $`a\land b`$, the negation of the latter and two conjunctions.

Suppose now that $D$ has a raw input $y$ with $`D|_{y=1}=0`$. This permits a less expensive implementation on **any** minimum circuit for $D$,

```math
 X(D)=(a\lor b)\land D(y\gets y\lor(a\land b)),
 \qquad K+3\le C(X(D))\le K+4 .\qquad (1)
```

The substituted wire is computed once. It forces zero on $`11`$ and leaves $D$ unchanged on the mixed rows. Thus the five-gate price cannot in general be used as an equality, even at arbitrarily high payload costs.

There is a strong constraint at the low end of (1). If $`C(X(D))=K+3`$, then in **every** optimum for the masked function, each of $`a,b`$ has a single direct reader. Both readers are AND gates or both are OR gates. They have distinct single successors of the opposite type.

* Each separate fixing can delete at most two gates. The [last-reader argument](majority.md#exact-price-of-the-majority-selector) gives a single AND or OR reader for each bit. A shared reader cannot distinguish a mixed value from one of the equal values.
* A forcing setting eliminates all successors of that reader as well. So it has exactly one successor. This successor cannot itself be forced constant by that setting, since the result is nonconstant and a third gate would disappear. Hence it has opposite type. Neither selector reader can feed the other directly as its sole successor, since forcing the latter would eliminate all dependence on the former selector.
* A common successor would require two readers of the same type. Then the other input of each reader is independent of both selectors by acyclicity and the single successors. At any point of $`D=1`$ they must both pass their selector through. Dependence through their common successor alone could then only observe AND or OR, insufficient to give XOR.
* If the reader types differ, forcing both readers chooses a mixed row. The two readers and their two distinct successors disappear, leaving $D$ with at most $`K-1`$ gates. This contradiction proves the constraint.

This analysis does not exclude the two same-type cases. In either one, fixing a mixed row removes the two readers and the successor of the forced reader. The surviving $K$ gates must already be optimal for $D$. In particular every NOT gate of this implementation survives that reduction.

## Two calibrations on a common path

Use $`D=D_{j,A}(v,x,y)`$ as in [the shared construction](majority.md#common-backgrounds-and-exact-costs), with an extra kill bit $y$ independent of the two reserved scratch inputs there. Rename the old accumulator so it is distinct from $y$. Take

```math
 D(0,x,y)=1_A(x)\land\neg y,\qquad D(1,x,y)=J_j(x)\land\neg y ,
```

where $A$ is a nonempty set of $`O(n)`$ protected points. Neither the path substitutions nor the endpoint count change. Use $`y=0`$ to see the hard endpoint. The same substitutions apply to a minimum circuit for $`X(D)`$ itself at cost at most one per step. At the endpoint fix $`10`$ as well. Thus the same path crosses **both** of the target prices below, possibly at different stages. At either crossing $v$ is essential since otherwise the sparse slice alone would give cost $`o(s)`$ even after masking.

Use fresh $`u,t,z`$ and define

```math
 R=D(u\land t,x,y),\qquad Q=t\lor z,\qquad P=R\land Q .
```

By [the two restrictions](majority.md#a-payload-with-an-exposed-nearby-value), $`C(P)=K+3`$. Applying the **same proof to the full masked function** in place of $D$ gives

```math
 C(X(R))=C(X(D))+1,\qquad C(X(P))=C(X(D))+3 .\qquad (2)
```

Indeed $`t=1`$ recovers $`X(D)`$ from $`X(R)`$. Both settings of $z$ in $`X(P)`$ give functions of cost $`C(X(D))+1`$ and $z$ is essential. Its forcing setting loses at least two gates. No optimality of a particular XOR circuit is assumed.

The supervisor's proposed unequal arm has the following two implementations.

```math
 \begin{aligned}
 H &= R\land\neg(a\land b)\land(b\lor(a\land Q)) \\[0pt]
   &= R(y\gets y\lor(a\land b))\land(b\lor(a\land Q)) \\[0pt]
   &= X(R)\land(Q\lor b).
 \end{aligned}
```

The second line costs at most $`K+7`$, including the two gates forming $`u\land t`$ and $Q$, the two for the substituted input, two in the unequal arm and the final AND. The third line costs at most $`C(X(P))+1`$ by (2). Relative to $`X(P)`$ only the first ends $`01`$ with $`t=z=y=0`$ and $`x\in A`$ change from zero to one. The two values of $u$ give two edits per marker. The variation with $A$ in the base tables is paired, with the same support conditions as [for majority](majority.md#what-leaks-at-the-threshold) and $`y=0`$.

| Exact target on the common path | Base price $`C(X(P))`$ | Edited price $`C(H)`$ |
|---|---|---|
| $`K=s-7`$ | $`s-1`$ or $s$ | at most $s$ |
| $`C(X(D))=s-3`$ | $s$ | at most $`s+1`$, and at most $s$ if $`C(X(D))=K+4`$ |

The first line gives genuine positive pairs at distance at most one **gate** from saturation of the base, including two-entry changes. The second line prices the residual question at exact saturation. When $`C(X(D))=K+3`$ it gives no verdict on the edited label. An exposed four-gate implementation at a genuinely four-gate surcharge suffices to defeat the rigidity claim there. Treating the surcharge as an equality without a lower bound could charge a redundant gate.

These controls concern background additions with $u$ free. They do not settle an arbitrary fixed density or restrict all marker tests to one address parity class. The [one-class example](orbit.md) uses different extreme rows. The [global rewiring test](rewiring.md) explains why directly importing that permutation into this mask would fail.
