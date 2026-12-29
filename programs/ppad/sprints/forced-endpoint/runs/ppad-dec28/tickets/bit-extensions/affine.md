# A lower bound on the dimension of shared parity tests

**PROOF · mass · candidate.** Use the [same original CNF and two proof rules](projection.md). Evaluate the auxiliary definitions on consistent assignments. Suppose the helper literals in terms labelled by original violations then test affine functions of the lifted inputs over $`\mathbb F_2`$. Let $r$ be the rank of **all** their linear parts together. The definitions themselves may use nonlinear gates. Charged error terms are unrestricted. There is no bound on the width of a term or the number of helper tests in it.

For $`n\ge2^{24}`$ put

```math
d=\lfloor\sqrt n/32\rfloor,\qquad k=\lfloor d/8\rfloor,\qquad
t=\left\lfloor k/(2r+1)\right\rfloor.
```

Under either rule the mass $A$ on original sources alone satisfies

```math
A\ \ge\ 2^t/64. \qquad (6)
```

In particular polynomial mass needs $`r=\Omega(\sqrt n/\log n)`$. For $`O(\log n)`$ exposed parity bits this gives $`2^{\Omega(\sqrt n/\log n)}`$ mass. The earlier [hardwiring bound](projection.md) is stronger at very small $r$. The [charged XOR construction](parity.md) shows why rank must be measured across terms. It reads at most one helper on each original term and uses many different directions. All charged terms disappear under consistent evaluation, so it suffices to prove (6) for ordinary refined violations further restricted by affine tests in a common space of directions.

## Low moments before lifting

The only chain-specific input we need is a normalized signed functional $`\mu`$ on the raw wires and activities with the following bounds on products of at most $k$ tests on distinct raw sites. Each test is a literal or the sign $`1-2z_i`$.

```math
|\mu(f)|\le32,\qquad
|\mu(f)|\le64\cdot2^{-250d}
\quad\text{if the literal factors include a complete raw violation}. \qquad (7)
```

The second estimate includes products with extra signs. The [review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb` allows exponential growth of sign moments with test count. To obtain (7) we trade degree for a constant bound. Here are the changes, including their dependence on the layer index.

Use [the routed measure, equations (2)–(4)](https://github.com/amcnamara/research-complexity/blob/53d980c6d62e991edf32a5d1515cb1360507409f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md) at `53d980c6d62e991edf32a5d1515cb1360507409f` with the harmonic cutoff replaced everywhere by $d$. Keep the same network, activity populations $`n+2^{-i}`$, product of truncated routing kernels, fictitious first population and fixed routes. No-observation normalization still holds exactly, since all positive harmonic levels average to zero. Routed switch failures vanish. The [slice estimate (6)–(8)](https://github.com/amcnamara/research-complexity/blob/225ec90248080657951072f4737a76a0d2d15358/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md) at `225ec90248080657951072f4737a76a0d2d15358` gives the following at equal integer weights $`z\le M/4`$. Write $`\eta=2^{-250d}`$. The observed link contribution $`G_d`$ has magnitude at most $`1+\eta`$, or at most $`\eta`$ for a forced final mismatch. Indeed at most $k$ tests occur in any one link, so all omitted levels satisfy the tail hypothesis. Tests on target activities belong to the link producing their compared wires. The estimates allow mixed signs and literals.

For main link $i$ use the transfer polynomial
$`E_{z-n,z/2}[(B(z)G_d(z))^2]`$ with $`B(z)=(z)_{\underline d}(M-z)_{\underline d}`$, where underlining means falling product. Its degree is at most $`h=10d`$ by (4) there. Use the **exact square nodes** $`z_j=2n-2j^2`$ for $`0\le j\le h`$. These are even, in $`[3n/2,2n]`$ since $`2h^2\le200n/1024`$, and at most $`M/4`$. The supported pairs of words at each node have the same weight. The desired point $`2n+2^{1-i}`$ corresponds to $`-u_i`$ for $`u_i=2^{-i}`$ in the square coordinate. Its central Lagrange weight and the other absolute ratios satisfy

```math
\ell_0=\prod_{j=1}^h(1+u_i/j^2)\le e^{2u_i},
\qquad
\frac{|\ell_j|}{\ell_0}
=\frac{u_i}{j^2+u_i}\frac{2(h!)^2}{(h-j)!(h+j)!}
\le\frac{2u_i}{j^2}.
```

Factor the differences of squares to get the equality. Thus the sum of absolute weights is at most $`e^{2u_i}(1+4u_i)\le e^{6u_i}`$. Each denominator pair increases up to the desired point below $`M/2`$. Interpolate the square, divide by $`B^2`$ and take square roots. This costs $`e^{3u_i}`$ in the link seminorm. Crucially, their **product** is at most $`e^3`$ over all main links.

At the terminal keep the kernel parameter at $n$. The review's atom variation bound $`8n2^{-n}`$ and $`\alpha_j(n)\ge64^{-j}`$ for $`j\le d`$ still apply. Replace the old off-slice estimate, which used a different ratio of $n$ to the cutoff, by

```math
|G_d|\le(d+1)(64M)^d\le 2^{d(11+\log_2 n)}\le2^{n/8}.
```

Here $`M\lt16n`$ and $`11+\log_2 n\le4\sqrt n`$. The change in the squared seminorm is at most $`8n2^{-3n/4}\le\eta^2`$. The terminal norm is at most $`1+2\eta`$, or $`2\eta`$ for a mismatch. As in the review, Cauchy on odd and even links in the tensor product of the activity forms bounds the joint test by the product of link norms. Within each class the incident layers are disjoint, with degree $`d+k\le n-1`$ in each layer before squaring. This argument uses positivity only in that degree range. Since $`n\lt1024(d+1)^2`$ and $`d\ge128`$, we have $`e^3(1+2\eta)^{n+1}\lt32`$. A forced mismatch contributes an additional factor at most $`2\eta`$. This proves (7).

## Place the cutoff after seeing the common space

Let $U$ be the space of dimension $r$ on the lifted bits. For a character index $u$, let $`s(u)`$ be the set of raw sites where at least one of the two lifted bits is used. Build a set of sites $J$, initially empty. While some $`u\in U`$ touches between one and $2t$ sites outside $J$, add all its sites to $J$. The number of words supported wholly inside $J$ at least doubles each time, since translation by this $u$ gives a disjoint copy inside the enlarged set. We obtain

```math
|J|\le2tr,\qquad
\forall u\in U,\quad s(u)\subseteq J
\quad\text{or}\quad |s(u)\setminus J|\gt2t. \qquad (8)
```

Define a signed law on the raw cube by keeping a character moment of $`\mu`$ exactly when its index touches at most $t$ sites outside $J$, setting every other moment to zero. Finite Walsh inversion gives a normalized signed law. Every retained index has at most $`2tr+t\le k`$ sites, so all moments have magnitude at most 32. Lift each raw bit independently to a uniform pair conditional on its XOR. Denote the resulting functional by $`\nu`$. It is fixed once $U$ is fixed.

Let $C$ be any lifted cube refining an original violation. Let $a$ count the sites outside $J$ touched by $C$, counting even a single fixed bit. For $`u\in U`$ test $`C\chi_u`$, where $`\chi_u(x)=(-1)^{u\cdot x}`$.

* If $`a\gt t`$, condition on the raw bits. At an untouched pair the conditional character is zero, one or a raw sign. At a pair with one fixed bit, the factor is one half times a signed constant or a signed raw sign. At a completely fixed pair the factor is one half times a signed raw literal. Each touched site therefore saves a factor two. The product of the remaining literals and signs has absolute Fourier coefficient sum at most one by multiplication. Using the retained moment bound gives $`|\nu(C\chi_u)|\le32\cdot2^{-a}`$.
* If $`a\le t`$ and $`u`$ touches more than $2t$ sites outside $J$, expand $C$ in lifted characters. Every resulting index still touches more than $t$ external sites. A singleton character on a pair averages to zero, and otherwise the raw cutoff kills that index. The value is zero.
* In the remaining case (8) puts $u$ entirely in $J$. After conditioning, all moments needed by the product are unchanged. It involves at most $`|J|+a\le k`$ sites. The complete pairs of the original forbidden pattern still supply a raw violation, even if their signs change the overall coefficient. Equation (7) bounds the absolute value by $`64\eta`$.

A conjunction of affine helper tests expands into characters in $U$ with absolute coefficient sum at most one, by multiplying the factors $`(1\pm\chi_u)/2`$. Consequently every original term has price at most $`64\cdot 2^{-t}`$. Apply the normalized functional to the identity after consistent evaluation. This proves (6) with real coefficients and either polarity at any width.

The support of the functional may depend on the entire common space. The proof does not assume that a basis vector or a circuit gate is itself tested. Replacing each direction by a different one at every use defeats a bound in terms of per-term rank alone.

## Checks and limitations

[Absorb.lean](Absorb.lean) proves the doubling and the existence in (8) from group size and support inclusions. Apply it to the additive group of characters in $U$ with block support and parameter $2t$. Replay with [the pinned commands](projection.md#formal-coverage) replacing `Hardwiring.lean` by `Absorb.lean`. Both axiom reports are `propext`, `Classical.choice` and `Quot.sound`. Neither the signed analytic estimates nor their application to the CNF have been formalized here.

Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensions/affine.py`. [The finite check](affine.py) verifies interpolation through degrees 10, 20 and 80 at three displacements. On five lifted pairs it tests both complete preimages of one raw violation, all further refinements and four characters, including one using half a pair. For $`t=1`$ all 18 narrow cubes have value zero against every character. The largest magnitude scaled by $`2^a`$ on the other 13104 cubes is $`1/4`$. Omitting $J$ while keeping the same cutoff gives $`1/4`$ on a narrow test that should vanish in this example. This toy signed law tests the truncation argument only.

The obstruction concerns original terms refined by affine tests. It gives no price for arbitrary nonlinear helper outputs, terms whose only source is a union of violations, or Boolean separators of the endpoint promise.
