# Sharp tuple length after adding one summand

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · [the tuple test](../../../../TRANSFER.md#6-coordinated-recovery) · author argument, 1 January 2027.

A short tuple can be supplied entirely by **losing vertices of the added body**, even on rows with full support and with the zero word throughout. This gives the sharp price of creating the test by adding a summand to the [body blocking shorter tuples](tuple.md), including the leading constant in the test length at polynomial budgets. The optimizer in the old body need never change.

## What is optimized

Keep the [direct model](../../../../../objective-mixtures/MODEL.md), with $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. For a polytope $Q$ let $`\tau_m(Q)`$ be the minimum positive integer number of tests in (2) on $m$ positions. The designer chooses the body before the test maps. For each test the row depends only on $A$, and the column consisting of a word and an actual vertex depends only on $B$. Different tests may leave different single hits undetected.

Fix the polynomial-size $H$ of [the earlier argument](tuple.md) at `27815582f29028e04a66c9dc9cb876ceb2a97056`. This can also include any fixed polynomial-cost summands such as the logarithmic rank and deletion bodies. Write $`p\ge\mathrm{xc}(H)`$ for a polynomial lift bound. For integers $`m,t\ge1`$ put $`\ell=\lceil m/t\rceil`$ and $`h=1+\ell+\binom\ell2`$. If $`h\le d-1`$, then

```math
 (3/2)^{m/t}-d
 \ \le\ \min_{R:\,\tau_m(H+R)\le t}\mathrm{xc}(H+R)
 \ \le\ p+2h+128(\ell+1)^4(3/2)^\ell .                              \qquad (1)
```

The lower bound charges the **best lift of the sum**, even if it shares work or forgets the decomposition. Indeed its winning rows at one vertex still have nested sets of vanishing word forms. Section 1 of the earlier argument gives a cover of size $`d+\mathrm{xc}(H+R)`$ and hence (1) from below. In particular $`\mathrm{xc}(R)\ge (3/2)^{m/t}-d-p`$ by the product lift. The upper bound works starting at **any** nonempty real polytope in place of $H$, without nesting and with its own lift bound $p$.

## A table inside a cube

On $`A,B\subseteq[\ell]`$ put $`G_{AB}=g(|A\cap B|)`$, where $`g(j)=(j-1)(j-2)/2`$. By the [checked quadratic table](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition/review.md) at `b92deb64da72a62a6992701a229eddcb60643f7e`, take one exact nonnegative factorization $`G=UV`$ of width $`b\le128(\ell+1)^4(3/2)^\ell`$. The reviewed proof uses the binary labels and dual averages of [KERNEL](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/parity.md) at `32d15d47c9e6560e82a11c73e607f47bb947c6ce`. No new partition estimate is needed.

Use $h$ coordinates indexed by the empty set, singletons and pairs. Let $`(z_B)_I=\mathbf1_{I\subseteq B}`$ and $`E_{AI}=(-1)^{|I|}\mathbf1_{I\subseteq A}`$. Then $`E_A z_B=G_{AB}`$ by $`g(j)=1-j+\binom j2`$. Take

```math
 P=\{z\in[0,1]^h:\ \exists y\in\mathbb R^b_{\ge0},\ Ez=Uy\}.         \qquad (2)
```

The cost is at most $2h+b$. Every point satisfies $`Ez\ge0`$. The zero vector belongs. Every $`z_B`$ belongs by using the corresponding column of $V$ and is a vertex because it is a cube vertex. These two facts serve different purposes. The zero vector certifies the support value, and the binary vertices give legally indexed columns. All other vertices remain present. There can be many free equations, and no assumption on bounded lift fibers is necessary. This is a version of the nonnegative-factorization construction for nested polyhedra with additional box constraints to keep all specified points extreme.

## Realizing every entry by true prices

As in [the pair convention](tuple.md#1-one-color-for-a-whole-row) use the positive reading $`w^\top q`$ of a pair-space point by negating its physical pair slots. The affine hull of the price vectors is $`\sum_j w_j=c=\binom r2`$, by their linear span and constant sum. Choose a price $`w_*`$ from a strictly positive law avoiding every nonidentical tie of old vertex readings. This is possible since the laws contain a relative open set and there are only finitely many comparisons. Even a general ambient vertex reading is linear in pairs on the price domain by the mass and singleton identities. Let $F$ be the old maximizing face at this law. Every vertex in $F$ has the identical reading on the entire domain. All old losers stay out in a sufficiently small neighborhood.

Index the $h$ coordinates by $`1,\ldots,h`$ and reserve pair coordinate $d$. In pair coordinates use the following vectors, where $`\mathbf1`$ is the all-ones vector.

```math
 D_i=e_i-e_d,\qquad L_i=e_i-\frac{(w_*)_i}{c}\mathbf1,\qquad
 w_*^\top L_i=0,\qquad D_j^\top L_i=\mathbf1_{i=j}.
```

Choose **one** $`\alpha\gt0`$ small enough that

```math
 w_A=w_*+\alpha\sum_i E_{Ai}D_i
```

all come from strictly positive mask laws and remain in the same old region. Indeed fix a signed coefficient list of sum zero realizing each $`D_i`$ as a combination of pure pair vectors. Adding the corresponding small multiples to the positive law works simultaneously for the finite list. Define $R$ as the physical image of $P$ by the pair convention applied to

```math
 q(z)=-\alpha^{-1}\sum_i z_i L_i .
```

It follows that $`w_A^\top q(z)=-E_A z\le0`$ with equality at zero. The deficit at $`q(z_B)`$ is exactly $`G_{AB}`$. At the central price every point of $R$ ties.

**Extremality after addition.** Fix one old vertex $`u\in F`$. For each $B$ there is a physical objective exposing $`u+q(z_B)`$ uniquely on the sum, with embedding understood. First perturb $`w_*`$ by a sufficiently small positive multiple of $`\sum_i(1-2(z_B)_i)D_i`$, again choosing an actual positive law. On $P$ this maximizes a positive multiple of $`\sum_i(2(z_B)_i-1)z_i`$, which exposes that binary point uniquely on the entire cube. The old maximizing face stays $F$. If necessary add a still smaller perturbation by an ambient functional exposing $u$. It keeps all strict gaps by finiteness and selects $u$ within $F$. This last perturbation proves vertex status only. The actual rows remain exactly $`w_A`$, fixed without seeing $B$.

Pair that vertex with the zero word. The old deficit and the word loss are both zero at every chosen row. Thus the actual entry of the full table is exactly $`G_{AB}`$. In particular $`\mathrm{xc}(H+R)\ge(3/2)^\ell`$ on this construction already from its negative deficits, by the [Kaibel–Weltge count](https://arxiv.org/pdf/1307.3543v6#page=3) and support duality. Even scaling the new summand by any positive factor preserves vertex status and this support pattern, multiplying every selected entry by the same factor. The same lower bound holds for $`\mathrm{xc}(R)`$. More generally every losing entry on the sum still equals the old entry plus the new deficit under a fixed decomposition of its vertex into vertices of the summands. Such a decomposition follows by exposing the vertex. Hence given any exact width for the old table, the new table costs at most that width plus $2h+b$ by one extra block of lift slacks. This last statement needs an old exact dictionary and gives none for $H$ by itself.

## Reuse and leading constant

Partition $m$ positions into at most $t$ blocks of size at most $`\ell`$. On each block use the row of its local $A$ and the column of its local $B$, padding with zeros. Use the same body, scale and table in every block. Every disjoint pair returns one in every test. For a single hit only its own block returns zero, with all other tests returning one. Multiple hits have no prescribed output. Thus (1) holds. In particular the witnesses do not require a common test vanishing on all single hits, a restriction that would lose this rate.

Fix any $`K\gt2`$ with $`p=o(n^K)`$. Take natural logarithms and, for large $n$, let

```math
 \ell_n=\left\lfloor\frac{K\log n-6\log\log n}{\log(3/2)}\right\rfloor .
```

Apply (2) with that block size **once per size**, independently of $m$. This gives $`Q_n=H+R_n`$ of cost $`a\le n^K`$ since $`\ell_n=O_K(\log n)`$ and $`2h+b=o(n^K)`$. For every $`m\ge1`$,

```math
 \frac{m\log(3/2)}{\log(n^K+d)}
 \ \le\ \tau_m(Q_n)\ \le\ \lceil m/\ell_n\rceil .                     \qquad (3)
```

For $`m/\log n\to\infty`$ this pins down $`\tau_m(Q_n)=(\log(3/2)/K+o(1))m/\log n`$. Further, the same leading constant is the **minimum** among all sums retaining $H$ at this budget. This neither proves a matching upper bound on an arbitrary unchanged $Q$ nor asserts that every polynomial lift budget can afford $H$. It determines the sharp order and constant inside the family giving the counterexample to universal recovery. In particular $`m=\Theta(n)`$ still requires asymptotically more than $`O(\sqrt n)`$ tests.

## Comparison

[ESCAPE](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd` also blocks all shorter tuples. Its Section 3 uses the same rational approximation and finite offset ideas, and its provenance notes the rank coloring. [CONTACT](../tp-contact/flags.md) at `15d813443fb857d240d6baa1d1089a1da7453595` also supplies shared contacts by flags. These overlapping arguments are not independent reviews. The numerical argument in [the first note](tuple.md#4-keeping-every-column) uses domination and one-sided excess with the same supporting multipliers. [The crossed-pair bound](../../reports/2027-01-01-crosses.md) at `ede76f4268813d9b0cf5b63644746eae2ad8d3f7` removes the entry maximum in the leakage test. The additional result here is (1)–(3), using precisely the price of the missing columns to attain the threshold. This does not improve the unrestricted exact lower bound for the minimum of lift cost plus joint width. Priority and independent review are open.

**Exact fixture.** Run `python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple/threshold.py` from the root. The [fixture](threshold.py) uses all 84 triples with positive weights, a three-position table and an old segment with a second unpriced direction. It uses distinct reserve coordinates per direction for the same duality identities. It checks the exposing signs on all 128 binary candidates, 53 surviving binary points with the identity factorization on the left, 256 endpoint pairs and 65,536 logical pairs across three blocks. A different block uniquely detects each of the three groups of single hits. This checks the maps and finite arithmetic. The lift, asymptotic estimates, use of the sharper factorization and treatment of all fractional points are by hand.
