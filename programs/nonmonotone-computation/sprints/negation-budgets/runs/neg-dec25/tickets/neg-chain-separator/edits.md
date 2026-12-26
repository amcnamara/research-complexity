# How sensitive is the result to the supplied gates?

There is a short internal repair to both shared presentations. In a new copy computing $`H(a)`$ set the **output wire** of the shared $W$ to one where it enters the modified inputs, leaving the original $w$ in the interval tests. Equation (1) gives $`U\lor(L\land H(z))`$ immediately. The analogous pin to zero in $`H(b')`$ also works. This is a change inside the circuit. An input restriction would have to affect the raw occurrences in the interval tests as well. Factoring out the common masks syntactically also exposes the unmodified computation.

Here is a variant tolerating many such edits per selected gate. It retains the full positive projection model of [the stronger construction](projections.md).

## Paid private copies

For each of the $2n$ modified inputs, separately compute its entire positive subcircuit below the copy of $H$, starting from the raw coordinates. In particular each gets a private $W$, private address functions and validation, and a private lookup. Within one such subcircuit keep the ordinary DAG implementation. Outside them keep the actual alternating guard, its single NOT and the same outer gates and consumers. There are no gates shared between input subcircuits, only raw inputs. The bill for the private copies is $`O(n^{55})`$ because each costs $`O(n^{54})`$. Thus both the source and its positive redesign still use $`O(N)`$ gates. The output and both frozen functions are unchanged.

Allow a formula assembly with $T$ leaves. At each selected signal allow an arbitrary positive projection as before and the following additional choices.

* Up to $b$ **physical** internal gate outputs or individual incoming wires in this evaluation may be replaced by constants or positive formulas of at most $M$ leaves each on the raw inputs. A changed gate can feed all its ordinary consumers. The formulas may differ and may see raw inputs other than those in the original subcircuit.
* A raw coordinate still has a common image under the projection. Changing one individual use costs one edit. A simultaneous rewrite of many separate copies by a new formula costs one edit per affected copy at least. This counts modifications to the supplied gates, with no pre-merging of equivalent gates.
* The positive dual of a modified signal is also allowed. A positive formula has a positive dual of the same size, so one can complement the entire computation or dualize first and then edit.

The cost of evaluating one chosen signal is at most the positive source size plus $`bM`$ binary gates. Dead gates may be removed. This is in addition to the [assembly bill](source.md#binary-costs). Even granting all these evaluations for free, one has

```math
\log(2T)+b+\log(2+M)=\Omega(p\log N). \qquad (6)
```

In particular the [depth bounds](depth.md) persist for $`b=o(p\log N)`$ and polynomial $M$, also at fixed pointwise advantage with per-draw bounds. This includes a polynomially growing number of internal pins per chosen gate. The statement is about additional depth after receiving the modified signals. Arbitrary positive redesign remains linear in size.

## Interpolating the whole input vector

Suppose $`T\le n^{p/2}`$ and fix an index good for all the **unedited** projections as in [the projected argument](projections.md#a-small-formula-must-recover-the-same-hard-function). Use the same mode and variables $`\xi`$ there. Each gate of an access subcircuit has a positive formula of polynomial size before changes. This follows by expanding the address formulas, mask tests and lookups, a constant number of compositions of polynomial-size formulas. After the replacements this still costs at most $`(M+1)N^{O(1)}`$ leaves. At a replaced position stop the expansion and insert its formula.

Consider one of the two copies of $H$, possibly truncated at an arbitrary internal gate. Interpolate the modified inputs whose access subcircuits had **no** changes by the following vector, using the two unedited projected words. In the first copy use the first line, in the second use the second line.

```math
\begin{aligned}
v_i&=U_1\lor\big(L_0\land W(w_0)\land z_{i,0}\big),\\[0pt]
v_i&=U_1\lor\big(L_0\land(W(w_1)\lor z_{i,0})\big).
\end{aligned}
```

Each expression lies between the two actual input values by monotonicity. On the changed access subcircuits simply take the modified lower endpoint values. Treat any additional replacement inside $H$ as another input, again using its lower value. The surviving upper circuit is an increasing function $K$ of these inputs. The substituted computation is between the actual endpoint values. The issue is its formula cost.

As $`\xi`$ varies, the **unedited part of the interpolating vector** assumes at most $`2+2^{2p}`$ distinct values.

1. If $`U_1=1`$ or $`L_0=0`$ it is uniform. Otherwise both words have the same valid new index by order.
2. At an unchanged index the masks force $`W(w_0)=0,W(w_1)=1`$ by property 2 of [the address lemma](addresses.md#what-will-hold-simultaneously). Thus it is uniform in either copy.
3. The remaining possible indices number at most $`2^p`$ by property 1. For each such fixed index, when the vector is nonuniform it is the indicated part of $`z_0`$. The selected table arguments involve fewer than $p$ varying positions by property 3, so there are at most $`2^p`$ such vectors for that index.

There are at most $b$ other input values, since one edit can affect at most one private subcircuit or introduce one additional signal above those subcircuits. The full range therefore has size at most $`2^b(2+2^{2p})`$. For each vector in this range accepted by $K$, make a term requiring all the positions where that vector is one. On any attained vector the OR of these terms is exactly $K$ by monotonicity. This argument works regardless of the depth and sharing of $K$, even with any number of further constant pins inside $K$ itself.

Each signal entering the assembly therefore has a positive interpolating formula of size at most

```math
2^b(2+2^{2p})(n+b+1)(M+1)N^{O(1)}.
```

The formula uses the modified lower values for edits in the outer gates as well. As before these gates have constant size and the complemented mode is handled by duality. Combining the formulas and applying the same [pyramid depth bound](depth.md#the-parameter-supplied-by-raz-and-mckenzie) proves (6), since $`p+\log N=o(p\log N)`$ and $`\log(b+1)=O(b)`$.

This does not hide a lower bound against a factoring algorithm. If all the separate $W$ computations are first identified by function or by their identical syntax, the single internal repair above applies again. Also, supplying a newly computed mask to the **common raw ports** of a second evaluation still works, as in the [two-stage control](projections.md#a-second-layer-of-gate-evaluations-repairs-this-example).
