# A linear lower bound from the wiring alone

**CIRCUIT · candidate.** Fix locality $K=2$. At an infinite sequence of printed lengths $N$, every Boolean completion of the forced endpoint bit needs at least $`(1-o(1))N`$ genuinely binary gates, even with **all** two-input functions allowed. Counting only AND and OR in a De Morgan circuit, the bound is $`(3/2-o(1))N`$. Fan-out, constants and negations are free in both counts. The coefficients refer to the fixed-width format below. The two bounds use different subcubes of the same promise. Both have just one other endpoint and paths of length at most two.

The [additive gate count](stronger.md) improves both coefficients by charging for fixed inputs. These are linear bounds. The restrictions themselves have linear-size circuits. The proof measures what any implementation must do with individual **printed bits**, without charging for finding, recognizing or counting endpoints. It gives no lower bound beyond linear size on the full problem.

## A subcube with two independent names per flag

Use the [source and mutual edges](../../../../../../CONTROL.md) at revision `42aa24a52fe90123a9fdf7eb7d71019900045588`. Take $`m=2^w`$, $`q=2^r`$, $`1\le r\lt w`$, $`p=m-q-2\ge 1`$. Number the coordinates from zero. The first two bits are colour $c$ and tag $t$. The data bits $`z_i`$ are at addresses $`q+i`$ for $`0\le i\lt q`$. The remaining $p$ bits are flags $`u_j`$. Choose any **fixed** binary table $d$ of length $q$. The independent $r$-bit numbers $`a_j,b_j`$ index this table starting at zero.

```math
\begin{aligned}
 S(c,t,z,u)&=(t,\neg t,d,(z_{a_j}\land\neg u_j)_j),\\[0pt]
 P(c,t,z,u)&=(0,c,c\,d,(z_{b_j}\land u_j)_j).
\end{aligned}
```

Here $`c\,d`$ is bitwise gating by $c$. Each flag output uses just the named data bit and its own input flag. In particular neither tag is an extra input to those truth tables.

Write $s$ for zero, $`A=(0,1,d,0)`$ and $`B=(1,0,d,(d_{a_j})_j)`$. Then $`P(s)=s`$, $`S(s)=A\ne s`$, $`P(A)=s`$ and $`S(A)=B`$. To find **all** possible edge tails, equate $`P(S(x))`$ with $x$. This forces $`c=0`$, $`z=t\,d`$ and

```math
u_j=d_{b_j}\land z_{a_j}\land\neg u_j.
```

Each equation has the unique solution zero when the first two factors have product zero, and no solution otherwise. At $t=0$ the only tail is $s$. At $t=1$ the only possible tail is $A$, and it exists exactly when

```math
F_d(a,b)=\bigwedge_{j=1}^p(\neg d_{a_j}\lor\neg d_{b_j})=1. \qquad (1)
```

Thus the only mutual graph away from isolated vertices is $`s\to A`$ or $`s\to A\to B`$. Its forced bit is $`F_d`$. The construction imposes no consistency promise on the names. Reuse of a data coordinate is allowed.

**Printed length.** For definiteness use $w$ ones, a zero and $`m-1`$ in $w$ bits, then all $S$ records followed by all $P$ records. Each record has two arity bits, two ordered $w$-bit zero-based names and four table bits in lexicographic order, padding unused slots and trailing entries by zeros. Put the data name before the flag name. The high $`w-r`$ bits of each variable name are fixed because the data addresses form an aligned block. The low $r$ bits are independent. All other bits of a description are constant on this subcube, including every truth table.

```math
N=2w+1+2m(2w+6),\qquad n=2pr.
```

Here $n$ counts free printed bits. For example take $`w=r+1+\lfloor\log_2(r+1)\rfloor`$ as $r$ grows. Then $`q/m\to0`$, $`p/m\to1`$ and $`n/N\to1/2`$. Any fixed change of record convention needs its own bit accounting. Sorting the two names keeps the order fixed for each flag since no flag is in the data interval.

## Restrict any separator and eliminate physical gates

Hardwire the constant coordinates in any circuit for any completion. This adds no gates and leaves a circuit computing (1) on the whole $n$-cube. In both arguments, discard dead gates and simplify constant or unary operations for free. A first remaining gate takes two distinct raw variables, possibly negated. Charging a gate only once includes all its uses.

**Parity table.** Set $`d_i`$ to the parity of the $r$-bit index. Every bit is essential. To expose a particular bit set its partner block to odd parity and satisfy the other clauses. Full binary cost is exactly $`n-1`$ on this subcube. The output cone must connect $n$ inputs, which requires at least $`n-1`$ binary merges by counting edges in the underlying connected graph. Chaining XORs and combining the blocks attains it.

The exact De Morgan cost on the subcube is

```math
3(2p)(r-1)+(2p-1)=3n-4p-1. \qquad (2)
```

More generally take a binary AND/OR tree with $k$ leaves, each the parity or complemented parity of a disjoint nonempty block of length $`l_i`$. The exact cost is $`3\sum_i(l_i-1)+k-1`$. The upper bound uses $`(x\lor y)\land\neg(x\land y)`$ for XOR. For the lower bound induct on the number of variables, starting with a literal.

* If a singleton block has a parent, set the literal to the identity of the parent operation and splice in its sibling. This drops the proposed bound by one. At least one gate using the essential literal disappears.
* Otherwise all blocks have at least two variables. Take a minimum circuit and a first gate $`G(x,y)`$. Both settings of $y$ leave $x$ essential. For the same block this follows from parity. For distinct blocks the other bits of the block of $y$ can still force its value either way. Set the off-path siblings to identities. As some setting of $y$ makes $G$ constant, $x$ must also feed a different gate $H$.
* The circuit output cannot be $G$ up to sign, since fixing $x$ to control $G$ leaves $y$ essential. There is a consumer of $G$ distinct from $H$. Indeed, if $H$ alone consumed $G$, it would combine a literal of $x$ with a signed copy of $G$. Under one value of $x$ this is constant and under the other it is a constant or a literal of $y$. One gate or fewer implements this pair of restrictions, contradicting minimality.
* Fix $x$ to control $G$. Then $G$, the distinct consumer and $H$ all simplify away. The affected block loses one variable and may change polarity. The bound drops by three, proving the induction.

**Residue table.** For $`r\ge4`$ set $`d_i=1`$ exactly when the number of ones of $i$ is zero modulo three. Even over all binary gates the restricted cost is at least

```math
4p(r-3)=2n-12p. \qquad (3)
```

Allow a separate residue and either polarity for each leaf of the same kind of read-once AND/OR tree. Keep only blocks of length at least four. The potential is $`2\sum_i(l_i-3)`$. When a block falls to length three its contribution is zero. Set it to an identity for its parent, deleting that leaf and its parent, or stop if it was the sole leaf. Both truth values are attainable.

For any two live variables the four settings induce at least three distinct residual functions. Within one block at least two other bits remain, so all three possible residual residues give distinct functions, visible by neutralizing siblings. Across blocks, neutralize off-path siblings to reduce to the two leaves joined by their least common ancestor. Each leaf has two distinct nonconstant residuals on its own remaining variables. Under AND the true sets are four distinct nonempty Cartesian products, as can be seen by taking projections. Under OR use the false sets.

Consequently the two inputs of a first gate cannot both be used only by that gate. This would give at most two residuals. Fix a multiply used one to zero. At least two distinct binary gates simplify to constants or unary functions. The potential drops by two, including any deletion at length three. Induction proves (3). A two-bit state tracking the count modulo three with constant cost per bit gives a linear upper bound on this restriction.

Dividing (2) and (3) by the full $N$ gives the stated coefficients. A shared predicate or an arbitrary choice on mixed instances cannot change a single entry of either subcube. The first obstacle to a superpolynomial result by this route is a restriction or a joint constraint with superpolynomial cost in $N$. The two restrictions above even admit a linear joint implementation by selecting between them on a fixed distinguishing table bit for $`r\ge4`$.

## Prior work and verification

The elimination steps adapt [Schnorr, Computing 13 (1974), pp. 155–171](https://doi.org/10.1007/BF02246615). I checked the single-parity argument in [Theorem 8 of the study of optimal XOR circuits](https://mcsp.work/opt-xor-shape.pdf#page=10) and the single-block statements [for parity](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/GateElimination.html) and [for three pair restrictions](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/FullBinaryGateElimination.html). The original paper was identified bibliographically. I did not check its full German text or build the external formalization. The block arguments and the two independent names in the endpoint construction are derived here. There is no priority claim.

Run from the repository root.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/Wiring.lean"
python3 -B "$here/wiring.py"
node graph/github_math.cjs "$here/wiring.md"
```

[Wiring.lean](Wiring.lean) checks source validity, all tails and heads, and the unique other endpoint with colour (1) for arbitrary index types. Lean 4.19.0 printed `propext` and `Quot.sound` for `source`, `tails` and `heads`, plus `Classical.choice` for `forced`. [wiring.py](wiring.py) rebuilds and reads the records for $m=8$, all tables and all name tuples at $r=1,2$. It checks every mutual edge, the independent bit positions, endpoint colours and the finite residue cases. The blue/red totals were 606/418 and 1,880/2,216. The printed-length generalization and gate elimination proofs are by hand.
