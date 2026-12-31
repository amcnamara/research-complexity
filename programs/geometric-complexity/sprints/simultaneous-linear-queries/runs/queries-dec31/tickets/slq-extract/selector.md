# How many choices of translated pairs suffice?

**Author test of nonlinear query selection.** There is a *single* full cubic dictionary with dense entries and exact common cost $`O(u^2/\log u)`$ with both properties below. Its starting point is the sharper [CONSTRUCT signed address composition](../slq-address/proof.md) at `84a8bc0ff1f7e18ee6de67e9da1d918967d9bace`. The conclusions concern [the proposed use of translated full lists](mixing.md).

1. On every large Boolean cube even granting $`h=\Theta(\log u)`$ prescribed translated calls leaves the rank cost in (25) for a common basis. For a choice **among** pairs of calls, any selector restoring affine sections of width $`O(\log u)`$ with global dimension $`\Omega(u^2)`$ and no additional readings needs at least $`\log_2 h-O(1)`$ bits of Shannon entropy. This holds also with a fixed number of extra anchor lists per candidate pair.
2. On the binary cube one can choose among $`16h`$ pairs by an arbitrary function of the query, at most $`\log_2 h+4`$ bits of entropy. Reading just the winning pair supplies actual affine sections that **decode** all outputs by summation and a fixed basis change. Each value is a difference of two selected readings.

Thus selecting a pair separately at each input can overcome the simultaneous estimate even in a design where that estimate holds on **every** large affine cube. The price in selector bits is descriptive. Selection itself costs no readings.

## Resources and the arbitrary starting policy

Use $`n=u^2`$, $`K=u^4`$ and $`\ell=\log_2 u`$. Begin with any full scheme at common cost $s$ and storage $L$ as in [the recoding](mixing.md), with arbitrary nonlinear old addresses. We will use the same $`h,q,c`$ as there, degree one, and $`e=n/\ell^2`$. The prescription about the low digit below exposes the old decoder on a full binary cube for **any** such scheme. For the claimed actual affine choices specialize the starting scheme as follows.

* In the signed construction use half the final bundle length, rounded down. The constant final address alphabet gives a bundle length of order $`\ell`$. Halving costs at most a constant factor in the number of bundles and reduces the table multiplier to at most $`\sqrt u`$. This part uses the composition and estimates (2)–(6) of CONSTRUCT, including the sum over all stages. In particular no affinity of the composed addresses is assumed.
* On binary input instead use blocks $I$ of $`\lfloor\ell/2\rfloor`$ rows. For each output $j$ read one form $`z_I e_j^\top`$ per block evaluated at the binary query $z$, extended by zero outside the block. Include even the zero form. This is the [RECURSE block principle after (19)](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. Again the multiplier is at most $`\sqrt u`$.

Consequently we may take $`s\le Cn/\ell`$ and $`L=O(n\sqrt u/\ell)`$. Set $`h=\lfloor\ell/(32 C)\rfloor`$, increasing $C$ if necessary. Then $`4hs/n\le1/4`$, $`q=\lceil h\ell^{10}\rceil`$ and $`c=h^3 q`$ is polynomial in $`\ell`$. The resulting storage $`c(L+u)+1`$ is less than $`u^3`$ eventually. The charge for one slot is still at most $`4s+u+1`$ and a pair costs at most twice this, including every output and offset. Small sizes can use the paid coordinates. For arbitrary original schemes under (24) we instead have the same polynomial intermediate implication as in [the resource test](mixing.md#resource-tests-and-limits), with no need for the binary override.

## Two changes to the recoding

First choose shifts $b$ uniform from the box of side $`K^3`$ in place of $`K^4`$. Require the same margin $`2K`$ inside that box. The failure probability over variants is at most $`4cuK/K^3=o(1)`$ even for $`c\le u^3`$. Write

```math
            y=Pa+b=z_0+2(z_1+Kz_2+K^2z_3),
            \qquad z_0\in\{0,1\}^u .
```

Use the ordinary low bit then three digits in $`\{0,\ldots,K-1\}`$ componentwise. This works for odd and even $K$. The proof of (27) needs only this common linear recombination. Conditional on interior $y$ the signed permutations are still uniform and independent, before restricting the shifts to be good. Thus (28) and the singleton version hold as before. Fix successful variants.

Second, begin with the independent uniform variant assignments to slots used there. We will overwrite some of them. Use the first variant, with $`(P x)_i=\epsilon_i x_{\pi(i)}`$, $`\epsilon_i\in\{-1,1\}`$. Put $`t_i=(1-\epsilon_i)/2`$. Choose a binary vector $v$ such that $`Pv+b\equiv t\pmod2`$, possible since $P$ is a signed permutation. Take $`M=16h`$ distinct binary vectors $`w_j`$ and put $`p_j=v+4w_j`$. Use the following injective affine pairs on the full binary cube, always requesting slot one.

```math
                 a^-_j(x)=p_j+2x,\qquad a^+_j(x)=p_j+3x.            \qquad (35)
```

Their coordinates are at most eight, inside the grid. Subtracting $v$ and taking componentwise quotient and remainder by four recovers $`w_j`$ and $x$, so the sets of points for different $`(x,j)`$ are disjoint. The two members of a pair agree only at the zero input.

For each $x$ independently choose one index $`J(x)`$ uniformly in $`\{1,\ldots,M\}`$ and assign **both** those requests to the first variant. Fix the choices once a successful realization has been found. The difference of the two queries is $x$ and their low digits at this variant are respectively $t$ and $`t+Px`$. The latter lies in the binary cube by the definition of $t$. Thus in particular each winning pair gives the transformed old lists at both of those digits, even for arbitrary supplied old addresses.

For the binary override take the difference of the corresponding two transformed readings for each block and output. The common dense offset cancels. With $`(Px)_I`$ again extended by zeros, the difference is the form

```math
                      P^{-1}(Px)_I e_j^\top Q,                      \qquad (36)
```

where $Q$ here is the signed output matrix of variant one and $j$ now indexes the output. This is linear in $x$. Summing over the blocks gives $`x e_j^\top Q`$. All the outputs are available by invertibility of $Q$, and taking the coordinate inputs gives joint dimension $n$. Each section has width at most the block length and cell cost at most two. In particular these are useful readings even if one insists on **using the sections themselves** in the answer.

## Why the simultaneous lower estimate survives

For any fixed tuple of at most $h$ calls at a fixed input, the probability that it sees any overwrite is at most $`h/M=1/16`$. Each slot belongs to at most one candidate pair in (35) over **all** inputs and each such pair is selected with probability $`1/M`$. The residual $`r(Y_x\mid S+Z_x)`$ is always between zero and $`b_x=r(Y_x\mid S)`$. Thus its expected decrease from the overwrite is at most $`b_x/16`$. In the common-basis proof before (25) the lower coefficient before this change is at least $`(1-4hs/n)/2\ge3/8`$ using the conditional bound on distinct labels. For separate bases the coefficient is at least $`1-4hs/n`$. This leaves at least $`1/4`$ in both cases, with the same additive errors.

For the final concentration step a change of one new independent index $`J(x)`$ affects only its block of at most $`2M`$ slot locations. In the notation of [the uniformity proof](mixing.md#one-policy-for-every-cube-and-every-family) its influence on normalized mean residual is at most the sum of $`p_a`$ over that block. These blocks are disjoint, so their summed squared influences are at most $`2M\sum_a p_a^2`$. The original independent variables cost at most $`\sum_a p_a^2`$ as before. This extra polynomial factor leaves the negative log failure probability superpolynomial. The same rank patterns suffice. Consequently one realization satisfies (25) and its separate-basis version, simultaneously with (35)–(36).

## A more precise bound for each fixed pair

A candidate is a pair of calls allowed in [the statement of (25)](mixing.md#statement). In particular the pair can use any two injective affine maps from the test cube and fixed slots. Either use a common invertible basis or use separate bases with distinct query and slot pairs at each test input. We may allow a candidate-specific fixed anchor space $S$ of rank at most $`C_0n/\ell`$. For a polynomial family with pointwise span $`Y_x`$ and $`b_x=r(Y_x\mid S)`$, the preceding argument for two calls gives, uniformly over candidates and families,

```math
       \mathbb E_x r(Y_x\mid S+Z_x)
       \ge (1-O(1/\ell))\,\mathbb E_x b_x-O(n/\ell^2).             \qquad (37)
```

Here use the actual two calls in the trace bound, giving $`8s/n=O(1/\ell)`$. The collision probability for distinct pairs is at most $`1/c`$ and the overwrite probability at most $`2/M`$. The anchor error is at most $`(8s/n)\dim S`$. For separate bases the extra term is $`O(s^2/n)`$. The bounded differences error remains $e$ and we include these tests in the same finite union bound. All constants are uniform for fixed $`C_0`$. Only degree one will be needed.

## Nonlinear choices among candidates

Let an arbitrary rule pick one candidate $`J(x)`$ at each input. This rule is now any deterministic function given the whole design, with any finite set of candidates. Assume a family of affine sections with individual width at most $`A\ell`$ and global span dimension at least $`\eta n`$, for constants $`A,\eta\gt0`$. At every input let $`Y_x`$ be their joint span. Suppose $`Y_x`$ lies in the chosen candidate's span including its anchor, plus any new space of mean additional rank $`\rho=o(n/\ell)`$ modulo that span. In particular $`\mathbb E\dim Y_x\le C_1 n/\ell`$ for a constant $`C_1`$, since each pair has at most $`2(4s+u+1)`$ readings.

Choose constants and an integer

```math
     0\lt\lambda\lt\eta/(4C_1),\qquad
     g=\left\lfloor\frac{\eta n}{2 A\ell}\right\rfloor.
```

Greedily choose $g$ of these sections, requiring each to add at least $`\lambda\ell`$ dimensions to the span of all previous ranges. If the procedure stops early, the previous ranges span at most $`\eta n/2`$ dimensions and the remaining functions modulo that span have width at most $`\lambda\ell`$. The [mean charge (22)](cost.md) in that quotient bounds their global dimension by $`2\lambda C_1 n`$, a contradiction. Write $`Y^0_x`$ for the span of the $g$ chosen values.

For any one fixed candidate, projecting modulo its anchor $S$ decreases the sum of these incremental widths by at most $`\dim S`$ by telescoping. Individual decreases are nonnegative by inclusion of the conditioning spaces. Thus at most $`2\dim S/(\lambda\ell)=O(g/\ell)`$ chosen sections now have incremental width below $`\lambda\ell/2`$. Each other section escapes the earlier ranges modulo $S$ with probability at least $`1-2^{1-\lambda\ell/2}`$. Indeed its affine image has dimension at least $`\lambda\ell/2-1`$ and the zero fiber satisfies the pivot bound. Simultaneous escapes are linearly independent. It follows from (37) that for **each** candidate $j$, writing $`B_{j,x}`$ for its entire granted space,

```math
           \mathbb E_x\big[g-r(Y^0_x\mid B_{j,x})\big]
                      =O(g/\ell).                                  \qquad (38)
```

For any set of $k$ candidate indices, on the event that the selected index belongs to the set the selected residual is at most the actual extra rank. Sum (38) over these indices and use nonnegativity. This gives

```math
           \Pr[J(x)\text{ belongs to the set}]
                    \le O(k/\ell)+\rho/g.                           \qquad (39)
```

With no additional rank every single atom is $`O(1/h)`$, so the Shannon entropy is at least $`\log_2 h-O(1)`$. Even with the indicated little-oh augmentation take $`k=\lfloor h/\log_2 h\rfloor`$ most frequent indices. They carry $`o(1)`$ mass and every remaining probability is at most $`1/k`$, giving entropy at least $`(1-o(1))\log_2 h`$. This is matched in leading order by (35).

**Boundary of the test.** The selector in (35) can exploit the supplied policy. A single predetermined translation cannot specify that function. Conversely, in an unrestricted redesign a new dictionary can simply store the binary block tables untransformed and pay the full additional order $`n/\ell`$. The constructed contrast prices the savings from translated calls. It does not yield a lower bound of that order for the original problem. All existence, entropy and asymptotic arguments here are hand proofs.

**Finite checks.** Run `python3 -B pairs.py` in this directory. With one fixed shift per size, [the script](pairs.py) checks the translated pairs on all signed row permutations and all binary offsets and words in sides three and four, respectively $3072$ and $98304$ cases. It checks collisions, the four-digit reconstruction, the base low word and the inverse row transform of two block differences. These sizes test the identities for odd and even radices, independently of the large-size choice of $M$. No finite example establishes (37)–(39).
