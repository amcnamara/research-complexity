# What every cheap sequence would need to span

**RECURSE · author reduction and necessary condition.** Full redesign can change every wire between two restrictions. It cannot avoid the following common question about subspaces of real matrices. Equation (19) reduces the required growth to a lower bound for this question. Equations (20)–(22) show what a counterexample has to do even if one allows arbitrary cancellations within moderately large groups. There is no general estimate here that raises the reviewed rate.

Use [the two-step proof](path.md) at `6644d776ce6a4e392acd92a97d43d1fca6f5bef7`, in particular (11)–(12) applied afresh at the current size. Counts are of individual physical binary maxima in the homogeneous all-price graph, or separately of inequalities across a pair of arbitrary lifts. All other assumptions are as in [the sprint](../../../../SPRINT.md).

## A bound that survives a complete reset

For $`u\ge1`$ write $`E_a=\{az^\top:z\in\mathbb R^u\}`$ for $`a\in\{-1,1\}^u`$. Let $`t(u,L)`$ be the smallest $s$ such that there are $L$ fixed real $`u\times u`$ matrices and, for every sign vector $a$, some list of at most $s$ of them whose span contains $`E_a`$. Allow zero padding. We use $`L\ge u^2`$. The simultaneous span condition is equivalent to recovering all entries of $`W^\top a`$ by linear combinations of the same selected inner products with an arbitrary real matrix $W$. The list can depend on $a$, but is fixed across the output coordinates and the matrix $W$. This is a lower-bound test. It makes no assumption on the cost of finding a list.

Fix the starting size $n$, take $`u=\lfloor n/5\rfloor`$ and $`\ell=\lceil\log_2(2u+1)\rceil`$. At every current length at least $`n/2`$ there is room, for large $n$, for two banks of $u$ labels and one register of length $`\ell`$. In (12) use the discrepancy

```math
                    u+a\cdot x-U .                                            \qquad (18)
```

Omit the constant from the price. The coded integer is in $`[0,2u]`$. Every retained word still has exactly one winning extension for all perturbations $`\|z\|_1\lt1`$. The mixed block of the varying part remains $`az^\top`$.

On the **current** representation with $N$ positions take a fixed left inverse of the price embedding, followed by projection to the mixed block. It exists by the injectivity proved in [the register rule](register.md) at `1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265`. The images of the two columns per gate or the one column per inequality give at most $`2N`$ matrices. By (11), with no initial quotient needed, every sign vector has a realizing list, one matrix per newly deleted position at a single patch. Consequently if $`N\le H(n)`$ with $`H=G`$ or separately $`H=V`$, some sign deletes at least $`t(u,2H(n))`$ positions. Recompute the list of available matrices after each step, including any complete replacement of equal or lower cost. Fresh choices still pay the same universal lower bound. Along **one** path from a minimum,

```math
 \boxed{\displaystyle H(n)\ \ge\space
 \left\lfloor\frac{n}{2\ell}\right\rfloor\,t\big(\lfloor n/5\rfloor,2H(n)\big).}     \qquad (19)
```

All child graphs or pairs are the actual derivatives or exposed restrictions above. The proof uses $`\lfloor n/(2\ell)\rfloor`$ successive steps of cost $`\ell`$ labels each. There are no repairs. If a replacement increases cost, subtract the increase and recheck the upper bound on available matrices. There is no sum across competing children. For a two-step record test use just **one** of these sign steps after any cheap first choice.

In particular, a sequence with $`H(n)=O(n^2\log n)`$ would give $`t(u,C u^2\log(2u))=O(u\log^2(2u))`$ along a sequence for some fixed $C$, rounding the second argument up. Conversely $`t(u,u^4)=\Omega(u^2/\log(2u))`$ would imply the near-cubic goal directly. If $`2H(n)\gt u^4`$ there is nothing to prove, otherwise use monotonicity in the number of available matrices.

The reduction alone cannot reach cubic. In the relaxed matrix problem split the vector into blocks of $`g=\lfloor(\log_2 u)/2\rfloor`$ coordinates for large $u$. In each column include all sign vectors supported on each block, with zeros elsewhere. The list for a sign uses one per block per column. Thus $`O(u^{5/2})`$ available matrices suffice for $`O(u^2/\log u)`$ selected ones. In particular costs $`H(n)=C n^3/\log^2(2n)`$ with sufficiently large constant $C$ are consistent with (19). This is solely a control on the span requirement, with no circuit, lift or sign-feasibility claim.

## Testing cancellation on the selected list

Here is a stronger structural prediction that would suffice for near cubic. It ignores all conditioning *inside* groups. Work with any fixed dictionary of length $L$ spanning all the required sign spaces. Let $`1\le g\le L`$ be a group-size allowance. Choose **any** orthogonal projection $P$ of rank at least $`u^2/2`$ in the Frobenius inner product on matrices, before the sign query. One can thus discard a large fixed space of interference. Write $`P_a`$ for the orthogonal projector onto $`E_a`$.

Take any selected list spanning $`E_a`$ and partition its indices into groups $J$ of at most $g$ members, after seeing the sign. Let $`R_J`$ be orthogonal projection onto the span of the **projected** matrices in group $J$. Set $`T=\sum_J R_J`$. For $`\lambda\gt0`$, let $`b_\lambda`$ count the eigenvalues of $T$ strictly between zero and $`\lambda`$, including multiplicity. All normalizations, linearly dependent entries and cancellations within a group have disappeared.

For at least a quarter of the sign vectors, **every** such list with length $s$, and **every** such partition, obey

```math
 \lambda(u/4-b_\lambda)
       \ \le\ \mathrm{tr}(P_a T)
       \ \le\ \frac{s R}{u},\qquad R=2\ln\big(24 u g (L+1)^g\big).                \qquad (20)
```

In particular one partition on such a sign with $`b_\lambda\le u/8`$ gives $`s\ge\lambda u^2/(8R)`$. With polynomial $L$, bounded $g$ and constant $`\lambda\gt0`$, this has exactly the near-cubic saving $`\Omega(u^2/\log u)`$ in one register. A sufficient hypothesis is availability of such a list and partition for *more* than three quarters of signs, with list size bounded by the actual number of positions deleted on the respective patch. The hypothesis does not require a fixed partition or nonnegative coefficients.

### Proof of (20)

For every possible group of at most $g$ indices, choose an orthonormal basis of its projected span in advance. At most $`g(L+1)^g`$ unit matrices occur. For one fixed column vector $v$ of such a matrix and uniform independent signs,

```math
 \Pr\big[|a^\top v|\gt\sqrt R\|v\|_2\big]\le 2e^{-R/2}.
```

For nonzero $v$ this follows from multiplying the moment bounds $`\cosh(t v_i)\le\exp(t^2 v_i^2/2)`$, then using $`t=\sqrt R/\|v\|_2`$ on either tail. The zero case is trivial. A union bound over all basis matrices and their $u$ columns gives failure probability at most $`1/12`$. On success every basis matrix $B$ has

```math
      \|P_a B\|_F^2=\|a^\top B\|_2^2/u\le R/u .
```

Summing over the selected bases uses at most $s$ terms, proving the upper bound even for arbitrary choices made after the sign.

Since $`\mathbb E P_a=\mathrm{Id}/u`$, the expected trace $`\mathrm{tr}(P_aP)`$ is at least $`u/2`$. The trace is at most $u$, so it reaches $`u/4`$ with probability at least $`1/3`$. Intersect with the preceding success event. Write $S$ for the range of $T$, the sum of its projected group spaces, and $`P_S`$ for its projector. We have $`P E_a\subseteq S\subseteq\mathrm{im}(P)`$, hence $`P_S P_a=P P_a`$. In an orthonormal eigenbasis of $T$ on $S$, the squared $`P_a`$ projections sum to $`\mathrm{tr}(P_a P_S)\ge u/4`$. At most $`b_\lambda`$ of this mass can belong to positive eigenvalues below $`\lambda`$. Multiplying the remainder by $`\lambda`$ gives the lower bound. This includes arbitrary exact dependencies, since the zero eigenspace lies outside $S$.

### What the obstruction requires at the current baseline

If $`s\le s_0`$ on every sign, at least a quarter of signs require

```math
          b_\lambda\ \ge\ u/8,\qquad \lambda=8s_0 R/u^2 .                       \qquad (21)
```

Indeed substitute in (20), with $`s_0\ge u`$. This holds for every *fixed* projection $P$ as above. The hard signs can change with $P$. At a counting-scale sequence, (19) first gives some dictionary with $`s_0=O(u\log^2(2u))`$, $`L=O(u^2\log(2u))`$. Even with $`g=\lfloor\sqrt u\rfloor`$, one must then have $`\Omega(u)`$ positive eigenvalues at most

```math
                      O\big(\log^3(2u)/\sqrt u\big)                            \qquad (22)
```

on every partition of every such short list on the indicated signs. For a condition on the **actual graph**, take cubic strict records along the same counting-scale sequence as in [the path analysis](path.md#consequences-at-records). After an affordable first restriction with $`O(\log m)`$ labels, every subsequent sign step loses at most $`O(m\log^2 m)`$ by (2) if the preceding cost has not increased. Thus (21)–(22) apply to the actual selected lists for any fixed mixed readout on that child. This uses no correspondence of gates between graphs.

## Scope and adverse tests

* For the block example after (19), the selected matrices have disjoint support and become orthonormal on normalization. With $`P=\mathrm{Id}`$ and singleton groups, there are no small positive eigenvalues. Thus the power of the logarithm in the stable polynomial-size estimate cannot generally be improved.
* In the other direction, take the coordinate basis in dimension $`d=u^2`$, retain its first vector $`e_1`$ and replace each other basis vector by $`e_1+\epsilon e_i`$ for $`\epsilon\gt0`$. In singleton groups the sum of normalized projectors has norm at most $`\epsilon^2`$ **on compression to** $`e_1^\perp`$, by orthogonality of the tails. At most one eigenvalue can exceed that threshold. Projecting away $`e_1`$ first repairs this example. Such concentration is compatible with the signed basis relay (17), using mixed prices for this basis and a left inverse reading the positive half of each relay pair. The raw price embedding at the reset is the pair of opposite coefficient readings and zeros on the old gates. The old slots have zero decoded column and both columns at a positive relay decode to the same basis matrix. This is an example about a supplied decoding. It leaves other left inverses available.
* The relaxed span test ignores causal order, strict signs, tightness and nonnegative multipliers. For example in an arbitrary lift pair adjoin valid support bounds in both lifts for each member of any such dictionary, embedded on the mixed block. Also adjoin both bounds for each of the $u$ fixed price vectors contributing the $`(u-U)(z\cdot y)`$ part of the variation in (18). At cost $`2(L+u)`$ added rows, every required variation lies in the span of at most $`2(s+u)`$ of the added rows, by adding the two normals per price. There is no reason why those rows should be tight on the required face. Dropping the added rows restores the budget. A dictionary is not a two-lift witness.

The projection trace estimate takes inspiration from [the fixed-space estimates for two banks](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/size.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e`. Here the object being charged is the number of strict positions after restriction. Orthonormalization inside a group eliminates its internal scaling. The remaining hypothesis concerns interaction *between* the projected groups. All statements here are hand deductions. No lower bound for the unrestricted dictionary problem beyond what is proved above is assumed.
