# Prices at growing budgets

Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Keep the [same physical circuit, family and residual](merge.md#common-experiment) and the [two revised targets](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#remaining-work-in-lift3-dec28). All exponents below are fixed independently of the saving. The tests can depend on the implementation, the declared checks and the hypothesized budgets, on this one predetermined host.

## How many stages fit?

For the basic results $`n=\Theta(v^{1/4})`$ and $`D\le P^{1/16}`$ already allow $`q\le\lfloor\ell/16\rfloor`$ varying NOTs with arbitrary dependence. A change in the routing estimate permits more. Fix positive constants $`\eta,\xi,\beta`$ with

```math
 \beta+2\eta+2\xi\lt1.
 \qquad (6)
```

Take $`D\le P^\beta`$, $M=4(D+1)$, $`n=4\lfloor v^\eta/4\rfloor`$ and paths with more than $`J=\lceil v^\xi\rceil`$ internal rows. The original region sizes are $`O(\ell)`$, so any such choice retains the reviewed residual. Use $`\xi=1/8`$ to retain also the earlier full class of optional extra checks. With smaller $`\xi`$, use the corresponding local rejection bound $J$ and the [specified large sets](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#statement) of size at least $J$.

Route $2M$ candidate copies of the entire parity and private-pin construction simultaneously by the [segment construction](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/placement.md#why-the-whole-graph-fits). There are $O(MT n J)$ segments and each nonincident pair meets with probability $`O(\log^2 v/v)`$. The expected count of such meetings divided by $M$ is

```math
 O\left(M T^2 n^2 J^2 \log^2 v/v\right)=o(1).
```

Thus with probability tending to one fewer than $M/2$ pairs meet. Discard every copy involved in any meeting of nonincident segments, even within a copy. At least $M$ complete copies survive. Keep $M$, trim incident ends as in the segment proof and retain every edge, including the long pins, of each chosen copy. The [prescribed-set estimate](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#avoiding-the-prescribed-sets) applies before deletion because $`MT n J\log^2 v/v`$ tends to zero polynomially. Removing copies only frees more rows. Padding still fits since the number of used rows is $o(v)$. No information bits, proofs or histories have yet been chosen.

Use $`m=\lfloor n^\mu/64\rfloor`$ for any fixed $`1/2\lt\mu\le3/4`$ in the [counting proof](merge.md#count-and-iterate). Replace $1/20$ by $`\rho=\eta(\mu-1/2)/2\gt0`$ since $`m/(k\sqrt n)\ge P^\rho`$ eventually for every polylogarithmic $k$. Take $`k=\lceil(\lambda+b+20)/\rho\rceil`$ throughout the coverage condition and iteration. The same union over $M$ copies and $D$ steps costs less than $`P^3`$. The conclusion and the [read extraction](extraction.md) are unchanged up to constants depending on the exponents. For [treewidth](width.md) use $m$ also in the bag partition, requiring in addition

```math
 \beta\lt\eta(1-\mu).
 \qquad (7)
```

This ensures $n/(16m)$ dominates $6kD$. In particular, at $`\xi=1/8`$ the producer and read results permit any fixed $`\beta\lt3/4`$, by choosing $`\eta`$ sufficiently small. The width results permit any fixed $`\beta\lt3/20`$, by taking $`\mu`$ sufficiently close to $1/2$ from above and $`\beta/(1-\mu)\lt\eta\lt(3/4-\beta)/2`$. With the reviewed regions alone one may take any fixed $`\beta\lt1`$ and $`\beta\lt1/5`$, respectively, by first choosing a small enough positive $`\xi`$. These choices change the test dimensions and constants. They do not change the gate exponent.

## Consequences for one implementation

Let $u$ physical NOT outputs be determined by weight on both promised signs in the central range. Choose a most frequent configuration on the $8v+1$ weights. Its $g+1$ weights satisfy

```math
 g+1\ge(8v+1)2^{-u}.
```

They need not be contiguous. With the permitted substitutions, let $q$ physical NOT outputs cover all remaining signed calculations needed by the continuation and these outputs. Pay for all other internal calculations too. Let $N$ be the total physical NOT count, so $`N\ge u+q`$. It suffices to consider $`N\le\lceil\ell\rceil`$ for either saving. Use a bound $H$ on word changes and $D=H+1$ within the chosen range. Assume the common $`P^{-b}`$ coverage in the corresponding theorem on this most frequent configuration, with $`a\ge1`$, $`b\ge0`$ fixed. Use the following factor $F$.

| Sufficient hypothesis | $F$ |
|---|---|
| At most $`P^\lambda`$ records of producer names and root color, with the two color conditions | $`1+\lambda`$ |
| At most $B$ directed crossing names in a qualifying proof | $1+B$ |
| Fixed alphabet of $B$ such producers | $`1+B/\ell`$ |
| [Ordinary reads and earlier-port condition](extraction.md#read-condition), with the indicated stopping choices | $`R+p+w/\ell`$ |
| [Width of successful proof graphs](width.md#graph-condition-and-consequence) at most $w$ | $1+w$ |
| That width bound with a polynomial list of bags | $`1+w/\ell`$ |

Here all the parameters in $F$ are at most polylogarithmic, with (2) required in the reads row. The range and architecture of the commitments to fixed alphabets or lists are important. Arbitrary input-dependent choices of producer names use the larger price in the table. From $g+1=O(F(H+1))$,

```math
 N\ge\ell-\log_2 F+q-\log_2(H+1)-O(1).
 \qquad (8)
```

For $`q\le\lfloor\beta\ell\rfloor`$ with the corresponding placement, even $`H=2^q-1`$ fits. Therefore $`N\ge\ell-\log_2 F-O(1)`$ with arbitrary dependence among those $q$ NOTs. Any stronger bound on the actual chain length helps directly. For example parallel NOTs have $`H\le q`$, so all $`q\le\lceil\ell\rceil`$ fit with $D=q+1$. More generally one can use the [path bound](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/prices.md#bounds-on-actual-changes) when smaller. No count of hypothetical switch settings is required.

The reads row has an additional scale constraint. If each earlier extra port has at most $t$ occurrences outside stopped proofs, a sufficient condition is

```math
 6k D t\le \lfloor n^{1/(512R)}\rfloor/256 .
```

Thus at constant $R,p,t$ and $`w=O(\ell)`$ this simple per-port guarantee works for every $`q\le\lfloor\beta\ell\rfloor`$ with $`\beta\lt\eta/(512R)`$ and (6). For larger fractions of $`\ell`$ the reads result requires the aggregate bound in its own right, for example through shared stopped producers. The width results have no such read requirement. At growing $R$, use (2) and the displayed inequality directly when relying on per-port bounds. They need not follow from just the other read counts.

## Scales and scope

The constants in (8) can depend on the fixed degree, coverage exponent, test exponents and any fixed catalogue exponent. The estimates hold at every sufficiently large order meeting their hypotheses, even along a subsequence.

* At bounded $F$ we get $`\ell-O(1)`$, excluding every growing saving at each fixed degree. This includes bounded width on the chosen successful proofs and logarithmic width with a polynomial bag list.
* For $`F=O(\ell^\theta)`$ with $`0\le\theta\le1/2`$ the bound is at least $`\ell-\theta L-O(1)`$. In particular $`F=O(\sqrt\ell)`$ reaches the halfway lower target. Even $`F=O(\ell/L)`$ gives $`\ell-L+\log_2 L-O(1)`$, a smaller unbounded improvement within its class.
* A proposed saving $S$ with $`N\le\ell-S+O(1)`$ requires $`F=\Omega(2^S)`$ whenever the corresponding tests apply. At the midpoint this is $`\Omega(\sqrt\ell)`$ and at the upper endpoint $`\Omega(\ell)`$. For a fixed bag list this requires widths on the scales $`\ell^{3/2}`$ and $`\ell^2`$ respectively if the list hypothesis persists. For the reads row the endpoint may already be outside (2). In that case the simultaneous hypotheses fail. One cannot infer an $`\Omega(\ell)`$ ordinary read lower bound without checking the other requirements and the range.

For any of these necessary tests, failure of coverage says that outside a fraction less than $`P^{-b}`$ there is **some** eligible history where no proof meets the tested conditions, with the record list fixed when relevant. This statement does not give a single common expensive history.

## The literal cap

At $`P^8`$ the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) uses $`O(P^{7/2})`$ gates and $`k_0=\ell-L+O(1)`$ NOTs. A correct raw residual decision $G$ gives $`F_-\lor(F_+\land G)`$ on the full closures because the pair already decides every required input outside the disagreement. Conversely any full separator is a residual decision at the same cost. For $`N\le\lceil\ell\rceil`$ and $`s\le P^8`$ for $G$, put $`h=\max(N,k_0)`$ and $`d=\lceil\log_2(h+1)\rceil`$. Under the [reviewed joint implementation hypotheses](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md), all gates including the two final ones cost at most

```math
 (2d+3)(s-N)+O(P^{7/2}),\qquad h+3\ \text{NOTs at most}.
```

Thus $`s=o(P^8/L)`$ suffices for this upper conversion. The lower tests apply to the actual specified circuit, including after redesign only if its own proofs qualify. With the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) and the [reviewed full construction](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md), retain $`\ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17`$ without the new restrictions. No unrestricted improvement on any subsequence or other degree follows here.
