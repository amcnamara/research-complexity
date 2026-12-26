# One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a K`$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a K`$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed m`$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a $K$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a K`$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed $m$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a $K$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed m`$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A K`$-clique needs at least $`K'`$ vertices from the native copy and every such clique extends. Separate the designated vertices completely from this component and isolate the rest. The designated component is too small to pass.
2. **Direct selector check.** Adapt the [native matching stars](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) to the common witness description above. Make one independent part of $`A=\lfloor w/16\rfloor`$ selectors, and $m$ independent data parts. Part $s$ has a zero choice and $`B=\lfloor w/(16m)\rfloor`$ one choices indexed by a panel. Two one choices from different parts must have the same panel. From selector $i$ to a one choice $`(s,t)`$ use input $`x_{i,t,s}`$, or zero for an unused pair $`(i,t)`$. A zero choice is compatible with every selector and imposes no panel constraint. There is room since $`AB\ge w^2/(1024m)\gt 2l`$ eventually.

   Add one part per Boolean constraint with one vertex per satisfying local assignment, including an output-one constraint. Require agreement on shared wires, the bit at data part $s$ being its displayed zero or one. Use all otherwise permitted pairs across parts. With $p$ parts in the core and $U$ vertices, $`p=\mathrm{poly}(m)`$ and $`U\le w/8+\mathrm{poly}(m)`$. Add $`K-p`$ mutually adjacent fillers joined to the entire core. This leaves room for the designated component, since $`U+K-p\le5w/8+o(w)`$. Again isolate all surplus vertices and separate the designated component.

   A # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a $K$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a K`$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed $m$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a $K$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed $m$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A K`$-clique needs at least $`K'`$ vertices from the native copy and every such clique extends. Separate the designated vertices completely from this component and isolate the rest. The designated component is too small to pass.
2. **Direct selector check.** Adapt the [native matching stars](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) to the common witness description above. Make one independent part of $`A=\lfloor w/16\rfloor`$ selectors, and $m$ independent data parts. Part $s$ has a zero choice and $`B=\lfloor w/(16m)\rfloor`$ one choices indexed by a panel. Two one choices from different parts must have the same panel. From selector $i$ to a one choice $`(s,t)`$ use input $`x_{i,t,s}`$, or zero for an unused pair $`(i,t)`$. A zero choice is compatible with every selector and imposes no panel constraint. There is room since $`AB\ge w^2/(1024m)\gt 2l`$ eventually.

   Add one part per Boolean constraint with one vertex per satisfying local assignment, including an output-one constraint. Require agreement on shared wires, the bit at data part $s$ being its displayed zero or one. Use all otherwise permitted pairs across parts. With $p$ parts in the core and $U$ vertices, $`p=\mathrm{poly}(m)`$ and $`U\le w/8+\mathrm{poly}(m)`$. Add $`K-p`$ mutually adjacent fillers joined to the entire core. This leaves room for the designated component, since $`U+K-p\le5w/8+o(w)`$. Again isolate all surplus vertices and separate the designated component.

   A # One copy of the remaining K3 circuit suffices for the adverse score

**Residual decision on the previous example.** A change of data by wires and constants recovers an OR on $`D-1+\Omega(D)`$ bottom seeds after deleting two NOTs. There is one query, legal for every input. The previous [movement lower bound](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/movement.md) still requires linear worst-case movement here. Its construction used two physical copies. The graph in the new construction supplies the extra seeds inside a single copy.

## Face and cost model

Use the exact [K3 comparison](../../../../../../../negation-bounds.md) and [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). At every sufficiently large length $n$ take binary logs, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, $`D=2^{j-1}`$. Thus $`2Dm\le Q\lt4Dm`$. Keep the same seed $h$ at every occurrence. Its parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ are unchanged. It tests containment of the support of a polynomial of degree below $c$ on $`1,\ldots,k`$ with at least $`k/2`$ distinct values. Write $e$ for the positive of weight $k$ from the identity polynomial. The zero word is negative.

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

All arguments at each node are on disjoint data. Each of $`X,Y`$ has $D$ bottom seeds and $`D-1`$ fresh internal seeds. The root graph has exactly $Q$ unordered input edges. Set all $`n-(4D-2)m-Q`$ ignored inputs to zero throughout. Choose

```math
l=\lfloor D/8192\rfloor,\qquad r=D+l .
```

The **requested face** leaves $r$ different bottom blocks free in their native order. Set the other bottom blocks to zero, all internal blocks to $e$, and put a $K$-clique entirely outside a designated set of $`\lfloor w/5\rfloor`$ vertices, with no other edges. Every internal majority and the root now compute OR. Exactly $`rm`$ coordinates are free. The remaining $`(4D-2-r)m`$ tree bits and every edge are fixed.

Cut the first two NOT outputs in topological order. For any data $u$, their legal replacements are $`z=1-a(u)`$ and $`z'=1-b(u,z)`$, where $`a,b`$ are the original NOT inputs. The proposals must reach every consumer, even through the second input circuit. A query replaces all physical data consistently everywhere. A legal query returns $`F(u)`$ regardless of internal sharing, later NOTs or the behavior at illegal proposals. We use only a single legal query, even against the [wrapped completion](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md).

## The graph with spare vertices

For any $`1\le g\le 2l`$ we can assign $`gm`$ distinct edges outside the designated set to $g$ complete input blocks. On the entire cube the graph then returns their OR of $h$. All other edges are constants. Moreover, the edges **internal** to the designated set can be set arbitrarily without changing this assertion.

Here are two ways to check the capacity. Both use the same polynomial-size existential description of $h$. Witness the $c$ coefficients in binary, check their ranges and form the $k$ modular evaluations. The image indicators are ORs of equality checks. Check inclusion in a displayed m`$-bit set and the size condition on the image by a threshold table. All these are Boolean constraints of size polynomial in $m$ by ordinary binary arithmetic, hence polynomial in $`\log w`$. See the [seed verifier and clique parts](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Values in this constraint system are chosen by the clique. No verifier evaluates an input as an extra gate in the projected circuit.

1. **Using the published native projection.** Set $`v=\lfloor w/2\rfloor`$, $`K'=\lceil v/2\rceil`$. The [shared native construction, §§1–3](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md) gives at least $`\binom v2/(256m)`$ blocks. To apply its proof, the stated near-linear verifier hypothesis can be relaxed here. The only charge for the test circuit is **one** copy in step 4 and the conversion to parts. Adding $`\mathrm{poly}(m)=o(v)`$ vertices and parts still leaves total core size at most $`3v/8+o(v)`$ and $`o(v)`$ parts. The block length is below its $`v^{1-o(1)}`$ cutoff. Since $`\binom v2\ge Q/5`$ eventually, capacity exceeds $`2l`$. Zero surplus flags. Join $`K-K'`$ mutually adjacent anchors to all $v$ vertices. This uses $`v+K-K'=3w/4+O(1)`$ vertices. A $K$-clique needs at least $`K'`$ vertices from the native copy and every such clique extends. Separate the designated vertices completely from this component and isolate the rest. The designated component is too small to pass.
2. **Direct selector check.** Adapt the [native matching stars](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) to the common witness description above. Make one independent part of $`A=\lfloor w/16\rfloor`$ selectors, and $m$ independent data parts. Part $s$ has a zero choice and $`B=\lfloor w/(16m)\rfloor`$ one choices indexed by a panel. Two one choices from different parts must have the same panel. From selector $i$ to a one choice $`(s,t)`$ use input $`x_{i,t,s}`$, or zero for an unused pair $`(i,t)`$. A zero choice is compatible with every selector and imposes no panel constraint. There is room since $`AB\ge w^2/(1024m)\gt 2l`$ eventually.

   Add one part per Boolean constraint with one vertex per satisfying local assignment, including an output-one constraint. Require agreement on shared wires, the bit at data part $s$ being its displayed zero or one. Use all otherwise permitted pairs across parts. With $p$ parts in the core and $U$ vertices, $`p=\mathrm{poly}(m)`$ and $`U\le w/8+\mathrm{poly}(m)`$. Add $`K-p`$ mutually adjacent fillers joined to the entire core. This leaves room for the designated component, since $`U+K-p\le5w/8+o(w)`$. Again isolate all surplus vertices and separate the designated component.

   A K`$-clique saturates every part and all fillers. The verifier forces a positive display, so some data part displays one. They all use one panel. The single selector forces the displayed set below that block, which passes by monotonicity. Conversely any passing block supplies its selector, display, panel on the one choices, a consistent accepting witness and all fillers. Mixing panels would invalidate the reverse implication. A panel number on the zero choices is unnecessary.

In each realization the edge count is $`gm`$ free and $`Q-gm`$ fixed, including the chosen constants on the spare component. Shared vertices introduce no identifications between input coordinates. [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) treats increasing tests on polylogarithmic blocks given polynomial **ordinary circuits** in the block length. Here only a polynomial witness description is assumed.

## Escaping the score

The [adverse pair (4)](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/residual.md#the-adverse-pair) uses $`\lambda=\lceil m/4\rceil-2k`$, $`P=D\lambda`$ and the score $`\sigma(t)=\min(\lambda,\max(0,t-2k))`$ of a weight $t$. It sums this over every seed and the graph's designated internal edge count, obtaining $S$. Its legal input transcript is $`2a+b(u,1-a)=\lfloor S/P\rfloor`$.

Route $`f=D-1`$ free words to bottom positions in $X$ and $`g=l+1`$ words to the graph. These are the $r$ independent words of the face, each used once. Set the remaining bottom position of $X$ to zero, every internal block of $X$ to $e$, and every block of $Y$ to $e$. Use zero edges in the designated component. Then $Y$ passes, the live tree computes the OR of its $f$ seeds and the root takes its OR with the graph. The query has $`(4D-2-f)m`$ tree pins, $`Q-gm`$ graph pins and the original padding pins. Its fixed bits may differ from the face. Every nonzero score belongs to a live tree block. Hence

```math
0\le S\le (D-1)\lambda\lt P .
```

Supply $`(z,z')=(1,1)`$ everywhere. This returns the exact face answer with at most the original number of binary AND and OR gates and just $`q-2`$ NOT gates from an original $`q\ge2`$, before optional pruning. The two complemented signals, including their possible dependence, are handled by constants. The input substitution adds no gates. No agreement on an illegal address, monotonicity of a later gate or duplication of a suffix is used.

As a check, a graph score counting **all** edges but clipping the sum to one $`\lambda`$ also fails. Take $`f=D-2`$, $`g=l+2\le2l`$ eventually. The same pins on the unused words give $`S\le(f+1)\lambda\lt P`$. This variant charges a large graph only one block. Counting every edge without clipping needs a separate argument.

**Scope.** This is a counterexample to extending that specific obstruction to arbitrary data changes. It supplies neither an iteration for every cheap prefix nor a larger asymptotic K3 lower budget. The old obstruction on the original input still applies. No priority or independent verification is claimed.
