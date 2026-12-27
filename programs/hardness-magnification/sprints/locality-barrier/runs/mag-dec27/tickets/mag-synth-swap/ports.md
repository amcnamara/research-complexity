# The two-gate repair cannot use whole raw inputs

Suppose the aim is to spend exactly two more gates than the cost of the untouched row $`10`$. This is the least possible overhead when it differs from both extremes. It puts a strong restriction on **all** implementations under the bound. And if either selector acts on every use of a single raw input, there are too few possible rows $`01`$ even to supply the required positive family.

We use the [paid model](majority.md). Write $`F_{ij}(x)=F(i,j,x)`$, with selector inputs $`a,b`$. Let $C$ denote minimum size. The bits in $x$ are the $`n-2`$ remaining address bits. The argument permits arbitrary gate sharing and nonlinear operations downstream of the indicated readers within the stated basis.

## What equality forces

Suppose $`P=F_{10}`$ is nonconstant, $`P\ne F_{00}`$ and $`P\ne F_{11}`$. Any table $G$ agreeing off $`01`$ satisfies $`C(G)\ge C(P)+2`$. In any circuit with cost at most $`C(P)+2`$ and no unused gates, $`a,b`$ each have exactly one direct reader, of the forms

```math
 A=a\land H,\qquad D=b\lor K. \qquad (1)
```

After setting $`10`$ and bypassing those two gates, the remaining circuit is optimal for $P$.

Indeed $`a,b`$ are both essential by the two inequalities. A single common reader could only be AND or OR and would identify $`10`$ with one of $`00,11`$. Thus at least two distinct readers disappear upon fixing $`10`$, with no new gates needed since $P$ is nonconstant. If there are only two gates to spare, neither reader can become constant. Otherwise propagation must delete a further gate. To see this even if a reader feeds a reader, follow the forced constant. A successor reading a selector has its other input fixed too, so is itself constant and cannot be the output. Some successor outside the two readers must disappear. This rules out a shared reader, a NOT reader and any forcing orientation. Only (1) remains. Conversely inserting those gates into a minimum circuit for $P$ at any acyclic choice of wires and uses attains the price whenever the resulting table has the two required inequalities.

In particular a proposed positive family with $`C(P)\ge s-2`$ must have equality $`C(P)=s-2`$ on every such positive. A unilateral competitor at price at most $s$ would also have to be of form (1), possibly in a different optimum for $P$.

## A necessary gap between the mixed rows

Both readers in (1) become constant on $`01`$. If $`F_{01}`$ is nonconstant and differs from **both** extremes, then

```math
 C(F_{01})\le C(F)-4=C(P)-2.
```

Indeed each reader has a successor outside the two readers. If the only successor of $A$ were $D$, setting $`b=1`$ would erase all dependence on $a$ and give $`F_{01}=F_{11}`$. If the only successor of $D$ were $A$, then $`a=0`$ would give $`F_{01}=F_{00}`$. Neither reader is the output since it is constant on $`01`$. Two distinct outside successors both disappear by propagation. If there is only one outside successor in total, it takes both constant inputs and forces its own successor to disappear as well, since the restricted output is nonconstant. This proves the gap.

Consequently **equal** mixed rows with $P$ different from the extremes require at least $`C(P)+3`$ gates even with arbitrary internal uses. The next exclusion also applies to **unequal** mixed rows, where the price gap alone may give no contradiction.

## An input substitution determines the missing row

If $H$ is a raw context input $`x_i`$ used only through $A$, or $K$ is a raw context input $`x_i`$ used only through $D$, respectively, we obtain

```math
 F_{01}(x)=F_{11}(x_{i\gets 0})
 \quad\text{or}\quad
 F_{01}(x)=F_{00}(x_{i\gets 1}).\qquad (2)
```

Here the hypothesis is on the circuit **for $F$**. In the first case both evaluations force $`A=0`$, agree on $b$ and on all other context inputs, and have no further use of either $a$ or $`x_i`$. The second case forces $`D=1`$. This works even when one selector gate is upstream of the other. In a chain replacing one raw input first by one selector gate and then by the other, the first gate meets the hypothesis.

A more general sufficient condition for the same test is that in the row $`11`$ a fixed change of context forces $A$ to zero while preserving the other inputs to the circuit downstream of $A$. The corresponding statement from $`00`$ uses $`D=1`$. Such a change of context can be an arbitrary map if it belongs to a sufficiently small collection as quantified below.

## Even supports already require many rows

Assume the [pool scale and parity requirements](https://github.com/amcnamara/research-complexity/blob/ab8f267c84d8c46ecd346661878a7f9a7fd8f512/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md#a-large-pool-of-twins) supplied to the inner step. Write $`N=2^n`$ and $`B=\Theta(n^4\log n)`$. There are $`M=\Omega(N/n^{41/20})`$ distinct contexts and $`m=O(N/B)`$ first parts. Each context gives a labeled edge between the two first parts of its paired addresses, possibly a loop. Even sets of edges preserve the first parity record. All logarithms below are binary.

For any fixed positive integer $`k\le500`$, the number of even sets of at most $`2kn`$ edges is at least

```math
 2^{(39k/20-o(1))n\log n} .\qquad (3)
```

Keep one edge per distinct nonloop pair to form a simple graph. If there are fewer than $`M/2`$ such edges, the original multigraph has $`\Omega(M)`$ edge-disjoint cycles of length one or two. Indeed keep the loops and take disjoint pairs from each parallel class, at least half its excess over one. Choosing any $`kn`$ such cycles gives distinct even unions, with log count $`\Omega(n^2)`$.

Otherwise prune the simple graph until its minimum degree is at least $`d=\lfloor M/(2m)\rfloor`$. The graph cannot vanish since fewer than $`dm`$ edges would then have been removed. From a fixed root count simple paths of length $`kn`$. At each step at least $`d-kn`$ choices remain, as previously visited vertices are forbidden. There are at most $`2^n`$ endpoints since first parts are nonempty and disjoint. Fix an endpoint with at least $`(d-kn)^{kn}/2^n`$ paths. Edge sets distinguish these paths since the starting endpoint is fixed. Take the symmetric difference with one fixed such path. The resulting sets are even, distinct and have size at most $`2kn`$. Using $`d=\Omega(n^{39/20}\log n)`$ proves (3).

## Consequence for the proposed repair

At each of polynomially many stages, take fixed background rows and toggle **exactly** both mixed entries at each selected context. The two original mixed rows need not equal one another. Each of $`01`$ and $`10`$ separately identifies the support at a fixed stage. The extreme rows never change there.

There are at most eight exceptional supports per stage where a mixed row equals an extreme or is constant. In (2) there are only $`2(n-2)`$ possible rows $`01`$ per stage, even allowing the choice between the two cases and the choice of coordinate to depend on the support. By (3) some even support has **no** stage of the exceptional kinds or of form (2). Thus the proposed tight two-gate repair cannot provide a witness using even one such whole input substitution for every required support.

More quantitatively, suppose one can reconstruct the first row on the pool from the common data of the stage and a message of at most $h$ bits, with up to $r$ arbitrary exceptional positions. There are at most $`2^{h+1}(r+1)M^r`$ possible restrictions of that row per stage. At polynomially many stages this requires, for coverage of all the supports in (3),

```math
 h+r\log M\ \ge\ (39k/20-o(1))n\log n . \qquad (4)
```

One may take $`r\le M`$, so the factor $`r+1`$ costs at most $`O(n)`$ bits. For example, even with $`k=1`$ the recovery cannot consist of reading one of the extreme rows after an arbitrary substitution of a raw context bit or constant for each context input, with $`o(\log n)`$ exceptions. Such a map costs only $`1+(n-2)\lceil\log n\rceil`$ bits including the choice of row. With $`k=500`$, even a support-dependent map with $`cn`$ paid gates, $`n-2`$ outputs and $`o(\log n)`$ exceptions fails for fixed $`0\le c\lt487`$. Gate types, two predecessors per gate and output designations cost at most $`(2c+1+o(1))n\log n`$ bits. This is a count of possible changes of context, separate from the price of the circuit for the positive table.

**Limit.** A reader in (1) can intercept only some uses of a signal, and the other uses may still see the original value. An internal gate can depend on many context variables whose values are also needed elsewhere. Neither the recovery in (2) nor a message satisfying the excluded bound follows from (1) alone. A remaining route would need such internal uses or a larger overhead, together with a proof that no competing optimum can change just the first entries. No restriction on general decision protocols follows from (4).
