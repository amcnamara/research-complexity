# Matching the exponent with separately budgeted rows

DECIDE · [Finite obstruction](cover.md) · [Two-label tests](pairs.md) · [Checks and sources](checks.md) · candidate

**Result.** Fix $`0\lt\gamma\lt1/2`$ and $`0\lt\sigma\lt1-\gamma`$. For $`W=\Theta(N)`$, $`E=\Theta(N^{1-\gamma})`$ and $`m=\Theta(N^\sigma)`$, the largest support bound $d$ recoverable from fixed disjunctions with $E$ arbitrary edits per collection satisfies

```math
 d=\Theta(L\sqrt m)=\Theta(N^{\gamma+\sigma/2}),\qquad
 L=\left\lfloor\frac{W}{2E+1}\right\rfloor . \qquad (5)
```

This holds for both the exact and intermediate conventions of [the finite proof](cover.md#what-the-decoder-knows). Under the latter it holds even for arbitrary monotone Boolean rows. When $`m=O(N^\sigma)`$ is just an upper budget, (5) gives the optimal exponent over layouts allowed to use that many collections. It does not promise the same power of $N$ for every smaller choice of $m$. The CLOCK application below has additional hypotheses.

## Finite construction at specified budgets

Use the [two polynomial families](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#two-uses-of-polynomial-evaluations) with the following choice of constants. Take primes $`Q,q`$ with

```math
 Q^2\le m,\qquad q^2\le W,\qquad q\le L/4.
```

Let $`D_o,D_i\ge1`$ be integers with $`Q^{D_o}\ge N`$, $`q^{D_i}\ge N`$. Index labels by the integers from zero through $`N-1`$. In each field use the digits of the label in that field's base as polynomial coefficients, starting at degree zero. Distinct labels yield distinct polynomials, with fewer than $`D_o`$ or $`D_i`$ agreements, respectively, by the root bound. We use the weak bounds $`D_o,D_i`$.

* For each point and value in the outer field use a collection for the group of labels having that value at that point. There are $`Q^2`$ collections. An item belongs to $Q$ of them. Two items belong together to at most $`D_o`$.
* Within each group take a row for each point and value in the inner field. Pool exactly the group members giving that value there. Repeat the entire matrix $`R=\lfloor W/q^2\rfloor`$ times in this collection. Ignore unused positions. Each member has $`w=qR`$ incident rows. A pair shares at most $`D_iR`$.

For any label $i$ and set $B$ of other labels of size at most $d$, some containing group meets $B$ in at most $`d D_o/Q`$ members by averaging over those $Q$ collections. There the number of incident rows also meeting $B$ is at most $`dD_oD_iR/Q`$. Therefore the choice

```math
 d=\left\lfloor\frac{q Q}{4D_iD_o}\right\rfloor \qquad (6)
```

leaves at least $`3w/4`$ incident rows avoiding $B$. Since $`R\ge W/(2q^2)`$, we have $`w\ge W/(2q)\ge 2(2E+1)`$. This gives strictly more than $`2E`$ uncovered rows in one collection, as required by [equation (2)](cover.md#when-higher-positive-certificates-cannot-help). The rule (3) works with no knowledge of the good collection. Moreover it **never misses a present label even if the support exceeds the bound**, since all rows through that label are then forced one before edits. Only exclusion of absent labels needs (6). This property will allow the intersection in [the second construction](pairs.md).

For all sufficiently large parameters in (5), take the first primes above $`\lfloor\sqrt m/2\rfloor`$ and $`\lfloor L/8\rfloor`$, respectively. Bertrand's theorem puts $`\sqrt m/2\lt Q\le\sqrt m`$ and $`L/8\lt q\le L/4`$. In particular $`q^2=o(W)`$. The digit counts can be fixed integers strictly above $`2/\sigma`$ and $`1/\gamma`$. Thus (6) has order $`L\sqrt m`$. Together with [equation (4)](cover.md#range-and-boundaries) this proves (5). No asymptotic leading constant is claimed.

## Application with literal CLOCK charges

This is a conditional consequence of the [earlier batch theorem](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#assumption-and-conclusion). The proof of (5) is finite and independent of that theorem. For the machine application take fixed rational exponents and use the following exact assumptions.

* For a valid [CLOCK description](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) $v$, let $`p_v^\zeta(r)`$ count the fraction of binary words of length $r$ on which some legal path accepts through the inclusive deadline $`D_\zeta(r)=2^{\lfloor(1+\zeta)\log_2(r+1)\rfloor}`$. Include time zero. Count each word once.
* Assume [the per-table procedure](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) on separated $`1^\ell,v`$ in common deterministic time $`2^{O(\ell+1)}`$. For every sufficiently large dyadic $W$ and each valid $v$ with $`|v|\le\eta\log_2 W`$, at most $`A W^{1-\gamma}`$ lengths in $`[W,2W)`$ have a wrong promised bit for $`p_v^\eta(\ell)`$. Require zero up to $`1/3`$ and one from $`2/3`$ inclusive, allowing arbitrary replies in the middle. The coefficient and onset are common across eligible tables. The mistake locations may be different.
* Let $`N=2^n`$ and use one source $e$ on lengths in $`[N,2N)`$. For some fixed $`1/2\le\theta\lt2/3`$ suppose at most $`N^{\gamma+\sigma/2}`$ lengths have $`p_e^\xi(r)\gt\theta`$. Take

```math
 0\lt\xi\lt\eta,\qquad k=|e|\le\beta n,\qquad
 \beta\gt0,\qquad C(\beta+\sigma)\lt\eta . \qquad (7)
```

Here $C$ is the absolute constant of the [literal description bound](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#literal-bits). Under these assumptions a single deterministic procedure in common time $`2^{O(N)}`$ recovers all bits at once, requiring zero at fractions at most $`\theta`$ and one at fractions at least $`2/3`$ at the target deadline. This covers every fixed source once it is eligible, with eventual recovery when the promise is eventual. The stronger uniform statement covers every eligible source on each sufficiently large qualifying block.

**Accounting.** Set $`a=\sigma/2`$ and $`b=\gamma`$ in the batch theorem. Their sum is strictly below one. That proof uses larger constant factors in the field sizes than (6) to allow coefficient one in the sparsity bound. It uses $`O(N^\sigma)`$ outer groups. One literal table per group stores the source and two outer coordinates costing together $`k+\sigma n+O_{\rm fixed}(1)`$ unframed bits. The addressed loader and unary row syntax raise this to at most $`C(k+\sigma n)+O_{\rm fixed}(1)`$ actual bits. Equation (7) ensures eligibility. The inner coordinates, repetitions and candidate lengths are derived from the unary input, without storing a matrix.

Take $`W=c_0N`$ for a fixed power of two $`c_0`$ satisfying the [packing and noise bounds](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#decoding-against-edits). In the notation there $`d_b=\lceil1/b\rceil`$. It suffices to take $`c_0\ge\max(4,(32d_b)^2)`$ and $`c_0^\gamma\ge256d_b A`$. For the exact exponent this use of a coefficient bound is existential if $A$ is unknown. The majority decoder needs neither $A$ nor a list of corruptions at run time. With any fixed $`0\lt b\lt\gamma`$ no coefficient bound is needed to obtain exponent $`b+\sigma/2`$.

The [walk](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md) shares $`4N`$ seed bits across all candidate lengths. For each seed a branch guesses one member of the pool and certifies enough successful samples for that member. A pool avoiding all possible labels has fraction at most $`1/12`$. A pool containing a mandatory label has fraction at least $`11/12`$. The remaining replies can be treated as arbitrary. Thus the interval guarantee is sufficient. Under the [interpreter estimate](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length) all branches use $`O(N^{1+\xi}(\log N)^{O(1)})=o(N^{1+\eta})`$ steps. This charges input reading, prime generation, variable prefixes, and the exact histories through $`D_\xi(r)`$. The premise still tests at $`D_\eta(\ell)`$. For fixed exponents and parameters all onsets can be taken common. There are $`O(N^{1+\sigma})`$ calls at lengths $`O(N)`$ and polynomial overhead for listing and decoding. Hence the claimed common exponential bound.

This does not show that every abstract collection can be implemented by a short table. For example, even counting all binary strings of allowed description length gives only $`O(N^\eta)`$ distinct tables at that shell. Repeated calls to the same table at the same length supply the same bit. The sufficient width in (7) need not be necessary. Also the finite adverse supports need not arise from one short source. Neither a lower bound on the algorithm in the premise nor an unrestricted spectrum decision follows.
