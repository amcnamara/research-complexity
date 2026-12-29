# A common set from bounded degree on donor cubes

**Candidate for reuse.** The degree here is the real multilinear degree of the **integer of actual NOT inputs** on a cube with two choices per task. It is unrelated to the degree of the size cap. Even for nonlinear and signed interactions, bounded degree on a positive probability of these cubes suffices to choose one installation of $\Omega(P/\ell)$ hard tasks and one assignment of minimizing ties working in every restoration order. This assumption does not bound gate fan-in to a producer cone, or the number of input sites affecting a task.

## Statement and sampling law

Use [the fixed experiment](middle.md#experiment) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix one circuit with $p$ and $M=2^k$ as there. Take $m=\Theta(P/\ell)$ direct permission tasks in the [common installation](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means). Increase the fixed constant in their order so each requires positive size greater than $P^{14}$ on coherent rows against the original table failures. The three lower premises with fixed alphabet give this as in [the direct price](../l3-product/product.md#the-map-and-constants). One can equally start with any valid product having those prices and at most $2^P$ donors per task. At a different fixed cap degree $a$ use $P^{a+6}$ in this step.

Use independent donors $z_i$ from [the hard laws](../l3-order-mixing/orders.md) at `d0db4d7815a63e1f604eef7afdae2467c6cf6895`. In each task every positive circuit of size at most $P^8$ rejecting all table failures accepts mass less than $P^{-4}$. Indeed repeatedly discard the fraction accepted by such a circuit if it is at least $P^{-4}$ of the remaining donors. If none remained the OR of $O(P^5)$ circuits would solve the original task. Take the uniform law on the surviving donors.

For $S\subseteq[m]$ write $p_z(S)$ for the word at donors on $S$ and top elsewhere. Define the loss

```math
                       l_z(S)=p_z(\varnothing)-p_z(S).
```

It is increasing in $S$ and takes integer values from zero to $M-1$. The only property needed for monotonicity is that at the first changed NOT all earlier outputs agree and all raw wires change in the same direction.

Suppose with probability at least a fixed $\beta\gt0$ over the independent laws the degree of $l_z$ is at most $d\ge1$. No restriction is made on the functions of the donor identities themselves. Then there is a single subinstallation with

```math
          n\ge \beta m\, 2^{-O(d)},\qquad
          \text{common exceptions}\ \le\ O(1+d+\log_2(1/\beta)) .             \qquad (1)
```

Here the endpoint constant in $M=O(m)$ is fixed. For growing $d$ the estimates apply in particular through $d=O(\log_2\ell)$, with no change to the original comparison degree or task constant. If the hypothesis holds for fixed $d$ and fixed $\beta$, only boundedly many exceptions are needed. A circuit escaping every large installation must therefore have degree tending to infinity in probability on every such sequence of hard donor cubes.

## A thinning test without a degree assumption

Draw a set $R$ of candidate tasks independently of the donors. For $i\in R$ let

```math
 h_{i,a}(S)=p_z(S)-p_{z[i\gets a]}(S\cup\{i\}),
 \qquad S\subseteq R\setminus\{i\}.
```

For a donor $a$, this function uses the other reference donors and does not use $z_i$. Group the donors giving a **constant** response by the value of that constant. Ignore the remaining donors. There are at most $M$ groups, by monotonicity and the integer range. Condition on $R$ and all donors except $z_i$. The chance that $z_i$ lies in one of these groups of mass below $P^{-4}$ is at most $MP^{-4}$. No conditioning on the degree event is permitted in this estimate.

It follows that there is a single installation with at least

```math
        \mathbb E_{z,R}\#\{i\in R:h_{i,z_i}\ \text{is constant}\}
                             -mMP^{-4}                                  \qquad (2)
```

fresh tasks with the following exact property. Fix one outcome giving at least that many constant responses in groups of mass at least $P^{-4}$. Keep those tasks and freeze every other task to **top**. In a kept task the successes are top and just the donors in its selected constant group. All original failures remain. The law guarantees positive price above $P^8$ even on that group alone. All required signs remain in the original residual.

On each order use the **same** distinguished donor $z_i$ at task $i$. Inductively the earlier settings are the reference donors on a subset of $R$. Every donor in this step's selected group gives exactly the same label there. The positive guard forces a strict decrease, so all of these donors minimize, and the distinguished choice in particular minimizes. Thus if the constants are $c_i$, the trajectory is

```math
                        p_z(\varnothing)-\sum_{i\in S}c_i .               \qquad (3)
```

This is a valid fixed policy for ties, even though other histories using nondistinguished ties may differ. Reaching another minimizer on one history need not authorize an arbitrary substitution throughout (3). For instance a loss of the number of moved tasks plus one if both of two moved donors have label one gives equal one-step losses against reference labels zero, but a different loss when the two labels are both changed.

The argument for (2) also works if tasks outside $R$ are independently predetermined as top or reference donor, with discarded members of $R$ set to top. In that case use the corresponding exterior throughout, independent of $z_i$ for $i\in R$. Thus any escaping circuit must have $o(m)$ expected constant responses for **every** such independent restriction scheme. This restriction of its actual word is necessary even without a degree hypothesis.

## Why bounded degree passes the test

Fix one $z$ satisfying the degree event. On the whole cube let $h_i$ be the corresponding derivative $h_{i,z_i}$. These are nonnegative integer polynomials of degree at most $d-1$. With uniform independent subset bits let $\mu_i=\mathbb E h_i$. If $Q(t)$ is the expected loss when each index is included with probability $t$, then

```math
                       \sum_i\mu_i=Q'(1/2)\le 2^{O(d)} M .
```

Indeed $Q$ is the multilinear polynomial on the diagonal. Differentiate once in each input and add. On $[0,1]$ its values lie in $[0,M]$. Interpolation at $j/d$ for $0\le j\le d$ bounds the sum of absolute derivatives of the Lagrange basis there by $`d\,d^d 2^d/d!`$, since the derivative of each numerator product is bounded by $d$. At least half the indices therefore have $\mu_i\le 2^{O(d)}M/m$.

For completeness take any nonnegative integer function $h$ of degree at most $e$ on a uniform Boolean cube. Expand on independent signs in the monomials of distinct signs. The coefficients in the original zero-one multilinear representation are integers by inclusion-exclusion. Substituting the affine halves for the sign representation shows its nonzero sign coefficients have magnitude at least $2^{-e}$. Also

```math
             \|h\|_4\le 3^{e/2}\|h\|_2,\qquad
             \|h\|_2\le 3^e\|h\|_1 .
```

For the first inequality write $h=u+xv$ in the last sign $x$. The fourth moment is at most $`\|u\|_4^4+6\|u\|_4^2\|v\|_4^2+\|v\|_4^4`$ by Cauchy. Its square root is at most $`\|u\|_4^2+3\|v\|_4^2`$. Induct on the number of variables using degrees $e,e-1$ and orthogonality, with constants immediate. The second inequality follows by interpolating the first with $`\|h\|_2\le\|h\|_1^{1/3}\|h\|_4^{2/3}`$. These are the usual fourth-moment bounds. Orthogonality now gives at most $36^e(\mathbb E h)^2$ nonzero coefficients. Thus at most $e36^e(\mathbb E h)^2$ input bits affect $h$. The dependence conclusion includes constant functions.

Apply this to the preceding half of the $h_i$. Each depends on at most $J=2^{O(d)}$ other task bits, using $M=O(m)$. Use a common upper bound $J$ fixed before drawing any donors. Choose $R$ by independently keeping each task with probability $1/(2(J+1))$. For each of the good indices, the chance of inclusion and avoidance of all its dependencies is at least $1/(4(J+1))$ by a union bound conditional on inclusion. On this event its derivative is constant over the required subsets. Average first for this $z$, then use the degree probability. The expectation in (2) is at least $\beta m/(8(J+1))$. The subtracted error is negligible in the stated range.

## Uniform witnesses and limits

One may now use [the middle third](middle.md#fit-light-tasks-inside-a-heavy-change) directly on the additive loss along the distinguished policy, or proceed as follows. The constants are positive and sum to at most $M$. Keep at least half the tasks with $c_i\le2M/n$ and set the rest to top. All relative orders still obey (3). The jump is bounded by $2M/n$, and the span is at least $n/2$. In [the complete-block test](../l3-common-contacts/move.md#a-sufficient-condition-with-sharp-local-density), omit $\lceil\log_2(2M/n)\rceil$ final digits and $\lceil\log_2(16M/n)\rceil$ initial ones. Every intervening coarse bucket in a common aligned block is visited on every order. Pair words in that block differing only by changing $(0,1)$ to $(1,0)$ in the two tested positions. These are witnesses in the original word, with all earlier gains accounted. The same block supplies $\Omega(n^2/M)$ disjoint comparisons per pair when at least two digits remain.

This gives the bound in (1) of

```math
                    O(1+d+\log_2(1/\beta))
```

common exceptions for the indicated retained fraction. The uniform policy holds on every subinstallation of this new one with unused tasks at top. No unbounded gain in the unrestricted lower bound follows. A growing degree may allow instead the kinds of order-sensitive controls in [the direct obstruction](diffuse.md).

[Fibre.lean](Fibre.lean) checks group membership, reference tie optimality, accumulation, thinning arithmetic and the fourth-moment coefficient estimate. [fibre.py](fibre.py) checks 3,584 marginal spectra, 65,376 responses, 3,776 tied choices and 721 orders with signed quadratic and cubic terms. It separately tests failure under simultaneous tie changes. The law, conditioning, spectral proof, scaling and installation are hand arguments.
