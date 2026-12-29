# Arbitrary mixing through fixed table observations

GEOMETRY · 29 December 2026 UTC · [Permutation estimate](permutations.md) · [Read test](thinning.md#precise-statement)

A field mixing every group can still have a restricted dependence on the **table and reports** after the names are known. Here is a superlinear wire lower bound with no charge per group and no bound on the number of auxiliary positions beyond their actual uses.

Fix a balanced high assignment, put $`p=b^2`$, $`w=\log_2 p`$, $`n=b/2`$, and let the low names be given by two independent permutations per group as in the test. For brevity call the collection of these permutations $`\sigma`$. Let $`v=(X,Y)`$ be the $p$ table pins followed by the $p$ public reports. For each $`\sigma`$ the linear subspace $`U_\sigma`$ of true words consists of all $`(X,X[\sigma])`$ with the indicated high names understood. There is one report per row. Each used entry occurs twice.

## Result and order of choices

Let $d$ bound the depth of the circuit including an acceptance gate, with signed wires and unbounded AND and OR. Put $`\tau=1/(64\cdot 4^d)`$. Consider the following class of possible **successful histories**.

* Before seeing $`\sigma`$, prescribe a menu of at most $`2^{p/w^{32}}`$ entries. In each entry prescribe at most $`p^\tau`$ arbitrary binary linear forms on $v$ **per supplied bit**. These lists can differ at every position. A form can use every group and any subset of the table and both sets of reports. Also prescribe a common space of at most $`p/w^{32}`$ dimensions of linear forms on $v$. Entries can use different common spaces. All choices can depend on the high assignment and length.
* After seeing $`\sigma`$, choose one entry, arbitrary values of its common forms consistent with at least one true word, and any Boolean function per bit of that bit's own observations. The functions can use all the names as parameters. The bit may also use the common values.
* On **every** true word with those common values, these functions must supply an accepting history. No promise is made by this entry on other words. The circuit must be sound for every claimed history, even on malformed inputs.

**Claim.** With at most $`p^{1+\tau}`$ physical ports, the probability over $`\sigma`$ that such choices exist is at most $`\exp(-\Omega(p/w^8))`$. In particular, for complete coverage even this weak requirement of one large affine slice per name list forces more than $`p^{1+\tau}`$ ports. No uniformity assumption is used. The lower bound holds even if circuit wiring is specially chosen for the high assignment. It remains fixed before $`\sigma`$.

The observation lists describe the successful witness. Their parities and final Boolean functions need no circuit implementation in this argument. Every port of any actual verifier and of a physical decoder it uses is charged. There is no auxiliary position for a relation unless such a bit actually occurs. In particular a dense linear basis of all the public pins, arbitrary masks depending on the names, nonlinear functions of small bundles of fixed parity measurements, and a long global list of linear measurements shared by all fields are covered. The result includes the group-sum subclass and also applies to functions of these observations which need not split across groups.

For example, suppose that at each fixed choice the field vector on true data has the form

```math
 F(\sigma)+A X+B Y .
```

The two binary matrices can be dense, of arbitrary rank, and unrelated across choices, with rows selected before the low permutations. The offset can vary with the names. One observation per field suffices. This even allows masks using all the reported values as if they were already checked. A menu of polylogarithmically many **bits** of choice can depend freely on names. If a selector also depends on the table via a prescribed short list of common observations, fix any attainable values yielding a single choice, including that list in the entry. The result does **not** assume that a selector chosen arbitrarily from the full sample can always be fixed on such an affine slice. Arbitrary functions inside one group, including routing choices that change which data positions are observed, also need not have fixed short lists.

## Finding a common slice for the large gates

Fix the high assignment, the entry, the low names, the common values and the functions. The value of every physical input on the recipe is a function of a fixed list of at most $`p^\tau`$ linear forms on $v$. Public table and report pins use their own coordinate. Control and name inputs are fixed. Outside the slice answer all auxiliary positions by the same functions with the same parameters. This produces legitimate **claimed** histories that need not be correct.

Mark the acceptance gate. At each level $`i=1,\ldots,d`$ by longest gate path mark every gate with more than $`p^{t_i}`$ inputs, where $`t_i=4^i\tau`$. For each incoming port of a mark, trace backwards until reaching earlier marks or terminals. Let $`R_j`$ be the span of the observation lists on the terminals seen from this port. Include one zero space. Retain each space separately, even if some are repeated. The list is fixed by the menu entry before the low names and the functions are chosen.

Each port cone at level $i$ has at most $`p^{\sum_{1\le l\lt i}t_l}`$ terminals counting paths, since all intermediate gates are unmarked. Thus

```math
 \dim R_j\le p^{\tau+\sum_{1\le l\lt i}t_l},
 \qquad \tau+\sum_{1\le l\lt i}t_l
       =\frac{4^i-1}{3}\tau .
```

The dimension is below $`n^{1/8}`$ for large $p$, and there are at most $`p^{1+\tau}+1`$ spaces. The total dimension is below $`p n^{1/8}`$. Fan-out may be arbitrary. Port occurrences at shared gates are included in the budget, and the cone estimate needs only a bound on fan-in.

Begin with the nonempty affine slice promised in the entry. Process the marks in topological order, maintaining a nonempty affine slice of **true** words. If any port can be controlling somewhere on the current slice, choose one such word and port. A controlling port has signed value one at an OR or zero at an AND. Fix every form in its $`R_j`$ to the value at that word. This preserves nonemptiness and makes the gate's value fixed on the smaller slice because earlier marked values are fixed. If no port can be controlling, the gate already has fixed value. All these statements persist on further restrictions. In particular the last mark accepts.

Let $C$ be the original common space plus the spans of all chosen port observations. At level $i$ there are at most $`p^{1+\tau-t_i}+1`$ marks. Hence the extra dimension is at most

```math
 \sum_{i=1}^{d}(p^{1+\tau-t_i}+1)p^{(4^i-1)\tau/3}
 =O_d(p^{1-2\tau}) .
```

The log number of possible lists of selected ports or omissions is $`O_d(w p^{1-3\tau})`$. Thus $`\dim C\le p/w^{30}`$ and there are at most $`2^{p/w^{30}}`$ possibilities for the pair of the entry and the port choices. Neither the values of the forms nor the functions have to be enumerated. The initial menu and the port choices determine all the spaces.

## Why all report relations must be visible

Put $`K=U_\sigma^\perp`$. The final true slice has the form $`v_0+(K+C)^\perp`$. Write

```math
 L=\sum_j((C+R_j)\cap K).
```

If $`L\ne K`$, then $`K\cap(C+L)=L`$ because $`K\cap C`$ is included via the zero space. By finite-dimensional duality choose $`u\in(C+L)^\perp`$ outside $`K^\perp`$. The word $`v_0+u`$ makes at least one incorrect report and has all the specified common and chosen port values.

For each individual $j$, the vector $u$ annihilates $`R_j\cap(K+C)`$. Indeed if $`r=k+c`$ lies in this intersection with $`k\in K`$ and $`c\in C`$, then $`k\in(C+R_j)\cap K`$. The identity for orthogonal complements of intersections gives

```math
 u\in R_j^\perp+(K+C)^\perp .
```

Consequently the observations of this port on the false word agree with some member of the final true slice. The matching member can differ by port. Because the functions are fixed, the physical terminal values in each cone agree as well.

Inducting over the marks, the chosen controlling port, if any, still fires. Its observations were included in $C$. Otherwise each individual port is noncontrolling because it agrees on its cone with a true word on the slice, and all earlier marks have their common values. This proves acceptance of the incorrect report. Such a claim is forbidden even if the new supplied vector is far from every successful sample. Thus necessarily $`L=K`$.

Apply [the permutation bound (1)](permutations.md#statement) to the prescribed spaces and union over the entry and port choices. The loss $`2^{p/w^{30}}`$ leaves the claimed exponential bound. Every permutation is tested with both occurrences of each used address on the same table, and the soundness contradiction uses the very same list of names.

[Visible.lean](Visible.lean) proves the local lifting, the induction and the necessary inclusion for binary forms on a finite space. It uses additive functionals as assignments, with the zero functional denoting the base point. An acceptance OR with a single input puts the accepting value in the controlling state. Its gate and port hypotheses are furnished by the slice argument. [visible.py](visible.py) tests the dimension identity against direct enumeration, keeps the two copies paired with a common table and checks rank charges after successive projections.

## Scope of the obstruction

This restriction is independent of a small number of active groups. Even the parity of all table bits and a different arbitrary subset of the reports per field can use many groups. Conversely a single group can choose a table bit by a name-dependent permutation requiring many distinct fixed observations across name choices. The [sparse record bound](thinning.md) allows such arbitrary operations within a short list of groups. The present result allows dense dependence with fixed measurement lists. Neither contains the other in this sense.

No step grants a free implementation of the labelling circuit, the coordinate layout or a projection. The proof applies to any of those representations only through the [complete read verifier](../bit-short-fields/layout.md#applying-the-read-bound-to-a-face) and the stated requirement on its **supplied** positions. Nothing prevents a representation in the full question from using high-rank name-dependent measurements inside many groups or from changing its selector across every large affine slice.
