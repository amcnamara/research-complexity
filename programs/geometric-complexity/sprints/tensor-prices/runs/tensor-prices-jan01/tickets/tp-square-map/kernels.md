# One vector passes each exterior test and fails their simultaneous extension

SQUARE · [Boolean transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

**Result.** For an explicit family of positive monotone Boolean sources there is one cheap compatible vector with the following properties.

* At each factor cut its whole joint row space passes the observed exterior length equations. Its dimension can be made arbitrarily large on **each** side of every such cut.
* After **any one real linear output map** preserving the observed lengths, simultaneous norm composition on arbitrary synthetic inputs has dimension at most two on all but one block of **every** product partition. A single paid projection actually gives dimension two on every block.
* In a simpler family, replace two by one and allow every partition of the bits, even after pins. There the ceiling of one also holds with independent left and right inputs to the polarized identity.

No agreement between an observed and a synthetic input is assumed in the impossibility proofs. The first two statements concern one redesigned solution of the source. The simpler family uses a different source. All three are unconditional. The comparison with the external field price is separate.

## Order of operations

Use the [original edge conventions](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing). An exact real vector $z$ on one tree satisfies $`\|z(x)\|^2=f(x)`$. Pick any matrix $M$ with $`\|Mz(x)\|^2=f(x)`$ for every word, and keep this one map across all cuts. Put $`v=Mz`$. Its Gram $`M^\top M`$ is positive semidefinite. No isometry assumption is made. For $m$ initial outputs, $p$ mapped outputs and a shared DAG with $A$ amplitude edges, dense readout adds at most $`O(pm+p)`$ edges. Even compiling the designated squares separately and paying the sum costs $`O(p(A+pm+p+1)^2+p)`$. Sharing can reduce that cost. A map with many outputs still has Gram rank at most $m$ and can be refactored through at most $m$ coordinates without changing any joint inner product. The negative results allow every finite $p$.

Now partition the bits into $s$ blocks. Let $`E_i`$ be the real vector space with basis the words of block $i$. Extend the table $v$ multilinearly to $`\Phi:\prod_i E_i\to\mathbb R^p`$. The joint rows at $i$ are the vectors with coordinate indices consisting of all other words and the output index. Quotienting $`E_i`$ by the kernel of the joint row matrix gives exactly their span. Any such relation kills $`\Phi`$ for every choice of the other inputs by multilinearity. Thus every linear substitution into the **postmap** row span has a linear lift to $`E_i`$ giving the same output.

Allow arbitrary linear substitutions $`L_i:\mathbb R^{q_i}\to E_i`$ and ask only for the identity

```math
 \|\Phi(L_1 y_1,\ldots,L_s y_s)\|^2
     =c\prod_i\|y_i\|^2,\qquad c\gt0 .
 \qquad (1)
```

This allows arbitrary positive definite local metrics by a change of basis. In particular it allows the usual joint row norms with $`c=(\sum_x f(x))^{1-s}`$ for a product table. A fixed synthetic vector or a pinned word can be treated as a one-dimensional input. We do not require any $`L_i`$ to contain observed rows. We will also bound the polarization with two separate local maps per site and bilinear pairings of ranks $`q_i`$.

### Why test two cuts?

In [the earlier projection](https://github.com/amcnamara/research-complexity/blob/4b53cc4cbac92bb7dfb66882789361bf9322734c/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square/mixed.md#escape-by-changing-the-output-map), one output map restores an entire block span by keeping its reference coordinates. The companion exterior drops to one direction. On a grid of unit vectors $`e_i\otimes e_j`$, one can similarly project to either label. Keeping both gives composition on both full spaces by the tensor product, paying $`q^2`$ output coordinates for two alphabets of size $q$. This is a positive control. The following examples show a different outcome even where **the identity map itself** passes every individual cut test.

## A vanishing criterion for simultaneous substitutions

Let $I$ be a set of tested blocks. On each give a baseline linear map $`B_i:E_i\to\mathbb R^{d_i}`$. Suppose the multilinear output before the map vanishes whenever inputs at any two distinct sites of $I$ lie in their respective kernels, independently of all other inputs. This is preserved by every linear output map. A sufficient condition is that each term factors through the baseline at all but at most one of the tested sites. The exceptional site may differ between terms.

If $`q_i\gt d_i`$, the composition $`B_i L_i`$ kills a nonzero local input. Two such sites would yield a zero in (1) on a tuple of nonzero vectors. Consequently **at most one** site in $I$ can have $`q_i\gt d_i`$. The kernel condition is needed on the free word spaces. We never assume $`B_i`$ descends through the row quotient.

For a stronger test, complexify and polarize the squared length without conjugation by averaging the two copies over the $`2^s`$ choices of swapping the two slots at each site. Restrict the slots by independent linear maps and ask for the product of nonzero bilinear forms of ranks $`q_i`$. Pass to nondegenerately paired subspaces of those dimensions. Then

```math
 \#\{i\in I:q_i\gt d_i\}
 +\#\{i\in I:q_i\gt 2d_i\}\ \le\ 2 .
 \qquad (2)
```

Indeed for $`q_i\gt d_i`$ choose a left vector killing its baseline and pair it nontrivially on the right. For $`q_i\gt2d_i`$ both sides can kill their baselines since the two kernels have dimensions summing to more than $`q_i`$. In the other slots just choose nonzero pairings. With three or more killed inputs, every orientation puts two of them on the same copy, necessarily at different sites. That copy vanishes, contradicting the nonzero product. This argument also permits different output linear maps on the two copies in each orientation. It needs no real compactness.

This is a direct restriction test on zero sets. Compare [Kopparty, Moshkovitz and Zuiddam, geometric rank](https://arxiv.org/pdf/2002.09472#page=3). The datum used here is a specified product of kernels with separate codimensions, uniform over the exterior inputs. No equality between geometric rank and composition dimension is assumed.

## Sharp obstruction on every bit cut

On $n$ bits put $`p(x)=2^{|x|}`$, $`\sigma_j(x)=1-2x_j`$ and $`\sigma_0=1`$. The source and actual amplitudes are

```math
 f=p^2,\qquad
 z_j(x)=p(x)\sigma_j(x)/\sqrt{n+1},\qquad 0\le j\le n .
 \qquad (3)
```

Each channel is a unary product, so **any** common tree works, with $`O(n^2)`$ amplitude edges and $`O(n^3)`$ even using an independent quadratic bound per square. Every partition is a product partition. For a proper block $A$ of size $k$, the entire joint row span has dimension $`k+1`$ by independence of the constant and the $k$ local signs after rescaling the rows by $`1/p_A`$. For row coefficients $`\lambda_a`$ the squared length at exterior $b$ is

```math
 \frac{p_{\bar A}(b)^2}{n+1}
 \left((n+1-k)\left(\sum_a\lambda_a p_A(a)\right)^2+
 \sum_{j\in A}\left(\sum_a\lambda_a p_A(a)\sigma_j(a)\right)^2\right).
```

Hence **every** combination passes the prescribed exterior ratio on every cut. However each term of (3) uses only the baseline $`B_i(e_a)=p_i(a)`$ off the block containing its sign. The vanishing criterion rules out (1) with even two planes.

Here the mixed test is equally obstructed. Write $`K=M^\top M`$. Observed lengths imply $`\sigma^\top K\sigma=n+1`$ on the cube. Every distinct unordered off-diagonal pair gives its own nonconstant Walsh character of weight one or two, so $K$ is diagonal. After polarization each remaining term factors through the baseline on **both** copies at every site except possibly its own sign site. Choose one killed left input at each of two sites with pairing ranks at least two. In each term at least one of those sites is a baseline site, so that term vanishes for every orientation. This proves the mixed claim. Pinning any bits after the map just specializes the same diagonal expansion. Even if a map is chosen after pinning, the fixed signs can be combined into the constant coefficient before the same calculation.

## Two directions attainable, three impossible

Use $t$ disjoint groups of $k\ge3$ bits. In each group choose distinct primes $`p_{ij}`$ and a positive scalar $`\lambda_i`$, for example one. Set

```math
 G_i(x_i)=\sqrt{\lambda_i}\prod_{j=1}^k p_{ij}^{x_{ij}},
 \qquad P_i=1+\mathrm i G_i,\qquad
 P=\prod_i P_i,\qquad f=\prod_i(1+G_i^2).
 \qquad (4)
```

This is a positive monotone source of linear size on a grouped tree. No product partition can split a group. Fix every bit except two in that group. Up to positive scaling the two-bit matrix is $`1+c\,a^u b^v`$ for bits $u,v$, with $`c\gt0`$ and $`a,b\gt1`$. Its determinant $`c(a-1)(b-1)`$ is nonzero. This also works on the surviving bits after pins.

With $`n=tk`$, take as the real outputs the real and imaginary coordinates of each of

```math
 \frac{P(x)\sigma_j(x)}{\sqrt{n+1}},\qquad 0\le j\le n .
 \qquad (5)
```

The squared lengths sum to $f$. The complex notation encodes two real numbers. The actual gates use the real two-coordinate multiplication law on disjoint scopes. Each sign is attached within its own factor by scaling the two unary products there. Thus each channel costs $`O(n)`$ edges on a common grouped tree, and $`O(n^3)`$ covers all explicit squares and final links. Signs, real coefficients and sharing are allowed. A designer need only supply one permitted tree. All negative claims below concern all product partitions, irrespective of tree edges.

For a union $A$ of groups the exterior norm formula for (3) holds with $`p_A,p_{\bar A}`$ replaced by $`P_A,P_{\bar A}`$ and squares by absolute squares. This follows from multiplicativity of complex modulus and separation of the sign channels. Thus all joint rows extend **one block at a time**. The rank for a single group is exactly $`2(k+1)`$. Indeed the exterior evaluations determine the complex moments against $`P_i`$ and $`P_i\sigma_j`$ since the exterior multiplier never vanishes and both real coordinates are present. Their real and imaginary parts are the functions

```math
 1,\ \sigma_j,\ G_i,\ G_i\sigma_j\qquad(1\le j\le k)
```

with the two unindexed functions taken once. To verify independence, write $`G_i`$ as a nonzero scalar times $`\prod_j(1+r_j \sigma_j)`$ with $`0\lt |r_j|\lt1`$. Suppose multiplying $`b_0+\sum_j b_j\sigma_j`$ by $`G_i`$ gives a function of sign degree at most one. For every subset $S$ of size at least two the coefficient, divided by that of $`G_i`$, vanishes. It equals

```math
 b_0+\sum_j b_j r_j+\sum_{j\in S} b_j(r_j^{-1}-r_j).
```

Compare a triple and the pair omitting any prescribed member to obtain $`b_j=0`$ for all $j$, then $`b_0=0`$. A larger union has at least the same rank by fixing its other words. In particular no low individual rank explains the obstruction.

In every product partition let $`B_i`$ now be the two real coordinates of the product of the $P$ factors on block $i$, extended linearly from its words. Every term of (5) factors through these coordinates except possibly on its own sign block. Thus no two blocks can have $`q_i\ge3`$ in (1), **even after an arbitrary linear output map**. By (2) no three can have ranks at least three even in the independent mixed test.

Conversely project once to the two coordinates for index zero and restore the scalar $`\sqrt{n+1}`$. This costs two rescalings and at most $`O(n^2)`$ edges with explicit squares. The output is $P$ on all words. The two-dimensional maps span the plane in every nonempty group union because the positive value of its $G$ varies when varying one bit of one factor. After identifying a block row with its local complex value, its squared row norm is the squared modulus times the sum of squared exterior moduli. Multiplying these normalizations gives $`(\sum_x f(x))^{s-1}`$. Complex multiplication therefore attains (1) on two dimensions simultaneously with the original row normalization on the projected vector. The common upper bound of two is sharp.

The effect survives hard scalar roots. By [the earlier signed-root calculation](https://github.com/amcnamara/research-complexity/blob/0669c5d9937e94db635d4e95c3d74c44fa842342/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/tilt.md#scalar-roots-behave-differently), for all but finitely many choices of each $`\lambda_i`$ every signed scalar root of its factor has full rank across every internal split. The argument uses distinct subset products, which also holds for squared primes. Fixing the other groups and taking a balanced tree edge on the remaining group forces exponential size in $k$ for any scalar root. This optional generic strengthening is separate from the explicit example $`\lambda_i=1`$.

### Crossings and the field price

For an arbitrary partition that even splits factors, use as baseline at each site the product of the two-dimensional choices $`1,G`$ from each touched factor, restricted to that site's bits. More precisely, expand each complex factor into its two terms, distributing the unary products to the participating sites. The site has at most $`2^{a_i}`$ real baseline features if $`a_i`$ groups meet it. Factors wholly inside a site can all be combined into one complex scalar before this expansion. In particular if only **one** group carries a tilt and every other bit contributes a positive scalar unary product, the dimension bound of two holds across **every bit partition**. In (4) with many groups the constant bound concerns product partitions. Arbitrary crossings need their own price.

If (1) held on equal dimensions $q$ across $s$ sites, its polarization would give the equality wires on $`2s`$ slots as a sum of $`2^s`$ orientations of the actual output Gram. Each orientation has rank at most the output span dimension across its own cut crossing all $s$ pairs. This holds also for the independent mixed test using dual bases. Under [G379](../../../../SOURCES.md#euclidean-prices), EXTERNAL-PREPRINT of 24 November 2026, for $`2s\le(\log_2 q)^{1/3}`$ in the large-alphabet range the rank allowance must reach $`q^{\sqrt{s}/2}`$. The example (5) prevents the input to this argument unconditionally. One may take $`k=2^h`$ and $`t=\lfloor h^{1/3}/2\rfloor`$. Every one-block test admits at least $k$ directions while the same vector defeats all proposed common maps for simultaneous dimension $k$.

## Verification

[Lean](Kernels.lean) checks kernel existence, the two-site obstruction given vanishing on the two kernels, the three-slot orientation step and the norm law for a complex join. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Integer replay](kernels.py) checks 240 double differences in (3). For three groups of three bits in (5) it verifies 512 lengths, 4,096 individual exterior pairings and 288 simultaneous zeros. Ranks eight and six are witnessed modulo 1009 for the local features and a kernel basis. The universal statements, compiler costs and the mixed dimension argument are hand proofs. No independent verification or priority claim.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map
python3 -B "$ticket/kernels.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Kernels.lean")
node graph/github_math.cjs "$ticket/kernels.md"
```
