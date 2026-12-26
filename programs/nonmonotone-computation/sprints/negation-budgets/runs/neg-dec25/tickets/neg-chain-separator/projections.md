# Arbitrary positive projections of every gate still need polynomial depth

The [three projected signals](controls.md#when-rewiring-raw-inputs-suffices) recover the answer for the direct encoding. The following family protects against this repair.

**Theorem.** For all sufficiently large $`N=4^j`$ a nonuniform source with a single shared NOT on the fixed alternating guard $`C_j`$, all ports essential to the increasing output and $`O(N)`$ paid gates has a positive answer of size $`O(N)`$. Allow a positive assembly to take any gate $g$ of the guard or either actual frozen circuit, or its positive dual, as a signal on **arbitrary positive projections** of the input. Each of the $N$ arguments may be a constant or any raw input bit. Different signals can use different projections, with repetitions, permutations and deletions allowed. Include all raw bits and constants too.

All four [depth and formula bounds](depth.md) hold in this enlarged model with $`p=\lfloor n^{1/126}/2\rfloor=\Theta(N^{1/7560})`$ and $`n=4^{\lfloor j/60\rfloor}`$. In particular the additional unbounded fan-in AND/OR depth at polynomial size is $`\Theta(p)`$. This allows polynomial size of any fixed degree, sharing across gates, unrestricted selection after seeing the source, and even distributions with fixed pointwise advantage. Inputs to a projected gate are chosen once by the wiring. Supplying outputs of other gates directly to that gate is a further change of model, tested below.

## Source and price

Take the [simultaneous address functions](addresses.md). Use $D$ for full occupancy of the $n$ address pairs and $C$ for any double occupancy there. On $`D=1,C=0`$ these pairs encode $c$. Compute the two rails of the mask bits $`X(c),Y(c)`$ and the column bits $`s(c)`$ from those pairs by the positive formulas in the lemma. Use the same expressions for $`U,L,z,a,b',A,B`$ and the same $H$ as in [the source](source.md#positive-implementation) and [pyramid application](depth.md#the-parameter-supplied-by-raz-and-mckenzie). In particular the **input** to the guard is still the original set of independent ports. None of the computed masks enters the guard.

On invalid addresses either $`U=1`$ or $`L=0`$, making the two copies agree by (1). Else the address functions have the stated values. Identities (1) and (2) hold everywhere. To split the NOT between two decisive consumers use one of the $n$ raw address pairs. At either setting of its encoded bit there are tests of both types since $H$ is nonconstant and every index supplies an ordered interval. The earlier essential-port tests apply using a double occupancy for $`C=1`$.

In addition to the linear guard and outer reductions, the new cost is $`O(n^{54})`$ binary gates for the address formulas, $`O(nq\log q)`$ for lookups with $`q=n^8`$, and $`O(n+h)`$ for validity, masks, modified inputs and copies, with $`h\le 3n`$. Each total is $`O(N)`$. The positive redesign uses the unmodified lookup values. For the upper bound on **additional** depth the assembly can take those actual lookup outputs and $`L,U`$ directly, and apply $H$ and the outer gates. Alternatively the address formulas can be balanced to $`O(\log N)`$ binary depth. Each projected signal can be evaluated for the cost of at most one fresh positive source copy, including dualization by swapping gate types. The [binary accounting](source.md#binary-costs) still applies.

## A small formula must recover the same hard function

Suppose a positive assembly formula has $`T\le n^{p/2}`$ leaves. Larger formulas already meet the claimed lower bound. By the [lemma](addresses.md#what-will-hold-simultaneously), fix one index $c$ good for all the at most $T$ selected prescriptions. The discarded fraction is at most $`Tn^{-p}\lt1`$. A prescription on a partial set of arguments can be completed by constants elsewhere.

We establish (4) in [the transfer](transfer.md#replacing-a-signal) for each projected signal with a positive **formula** of size $`N^{O(1)}2^{O(p)}`$. In ordinary mode work with the two ordered images and variables $`\xi=x`$. In complemented mode work inside the dual, using the complemented images in reverse order and variables $`\xi=\mathbf1-x`$. In either mode each projected raw input at a given endpoint is constant or a variable $`\xi_i`$. A positive intermediate formula $`I(\xi)`$ between the inner values turns into $`1-I(\mathbf1-x)`$ between the original dual values, a positive formula of the same size.

All gates outside or below the two hard copies are easy to handle, except for the constant number of outer gates fed by them. A projected gate of $`C_j`$ is itself a formula with at most $N$ leaves. The address functions are polynomial-size formulas and the masks, lookups, modified inputs and validation tests compose only a constant number of polynomial-size formula computations. This also covers their partial gates, with copies for each use. Evaluate these signals at the lower endpoint. For the outer gates apply the actual positive connectives to the interpolating formulas of their children.

Consider an arbitrary gate $K$ inside a hard copy. Subscript 0 or 1 now indicates evaluation on the lower or upper **projected** word in the chosen mode. In (1) use

```math
I_A=U_1\lor(L_0\land W(w_0)\land J_K),\qquad
I_B=U_1\lor\big(L_0\land(W(w_1)\lor J_K)\big).
```

Here $`J_K`$ will be positive in $`\xi`$. If $`U_1=1`$ both choices are one and the upper endpoints pass. If $`L_0=0`$ the lower endpoint is $`U_0`$ and the proposed value is $`U_1`$, sufficient in either copy. Otherwise the two words have $`U_1=0,L_0=1`$. By order their new address pairs are fully occupied below and have no doubles above, so both encode the same $`c'`$.

* For $`c'=c`$, the lower guard must be zero. Otherwise the upper ports are contained in $`Y(c)`$ by $`U_1=0`$, contradicting property 2. The upper guard must be one, since the lower ports contain $`X(c)`$ by $`L_0=1`$. Thus the first formula uses zero and the second uses one, between their respective endpoint values regardless of $`J_K`$.
* For $`c'\ne c`$ it suffices that $`J_K=K(z_0)`$, since $`K(z_0)\le K(z_1)`$ and the guard is increasing. The new index can depend on $`\xi`$, so using a separate formula for just one fixed index would not suffice.

To build $`J_K`$, list the changed indices possible in the latter case as $`\xi`$ varies. The lower address rails read fewer than $p$ distinct varying positions by property 1. Hence there are at most $`2^p`$ possible indices. For each, test its required lower rails by a positive conjunction. With this index fixed, evaluate the lower row lookups by selecting the specified projected table entries. These are positive literals or constants. By property 3 they involve fewer than $p$ distinct varying positions, so the resulting $K$ has a positive DNF of size $`O((p+1)2^p)`$. Conjoin this DNF with the address test and OR over the list. Exactly the intended term is active in the required case. No negative tests of address validity or of the case split enter the formula.

This proves the required size bound. Substitution into the assembly produces a formula for $H$ of size $`T N^{O(1)}2^{O(p)}`$. The binary depth bound of Raz and McKenzie and positive balancing now give $`\log(2T)=\Omega(p\log N)`$ exactly as in [the first application](depth.md#why-the-bounds-transfer). The same unfolding, threshold simulation and amplification arguments give all the stated consequences. The construction uses a single fixed choice of address functions for every separator and every depth.

## A second layer of gate evaluations repairs this example

A positive projection cannot itself supply a computed mask bit. If allowed to use such bits as inputs, take **one** new evaluation of the actual gate $`H(b')`$ with $w$ supplied by the computed one rails of $`X(c)`$, leaving the other arguments in place. Call its output $Z$. Use $`\Phi(U\lor(L\land Z))`$. In the only relevant case $`U=0,L=1`$ the address is valid, $`X(c)\subseteq Y(c)`$ and $`W(X(c))=0`$. The new evaluation therefore returns $`H(z)`$. In every other case the outer tests already decide. This costs at most the two frozen copies, one extra copy of the positive subcircuit, and seven binary gates. It gives a linear-size positive implementation.

Thus the obstruction survives even unrestricted rewiring by raw coordinates at the input layer. It does not exclude a construction that feeds positive intermediate results to new copies of deep subcircuits.
