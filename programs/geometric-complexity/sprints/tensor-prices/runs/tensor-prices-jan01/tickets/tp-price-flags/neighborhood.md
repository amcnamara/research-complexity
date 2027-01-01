# A polynomial decrease across the tilted layers

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · restricted author result.** The [individual interval obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/families.md) at `0194cabe63cb3be8bbdc5433afaab9014bcc70cc` forces a charge of $`\exp(\Omega(\sqrt r\log r))`$ for that scheme even near one tilted layer. The [leaf obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/leaves.md) at `56f4c7f207703ed085a98c4bd1f48ee0fdc670a1` applies even to separate arbitrary real lifts satisfying its three conditions. On the [specified flags body](wires.md#actual-coordinates), one polynomial-size cone pays **all marked rows** and every open winner over all permutations of those layers and their neighborhoods below. A quantitative condition extends to less symmetric laws. The required winner list here is still restricted.

## Test at one packed prefix

Use $Y$ for the decoded pair array of an initial block. Write $m$ for its sum divided by $`\binom r2`$ and $`P_i`$ for its incident sum at $i$ divided by $r-1$. Let $M$ have diagonal $P$ and off-diagonal entries $`Y_{ij}`$. Require $`m\gt0`$, $`Y\ge0`$ and $`mM-PP^\top\succeq0`$. Every nonzero genuine array passes by covariance. These conditions give the easy word signs. It remains to certify

```math
 F_V=m-\sum_{i\in V}P_i+\sum_{\{i,j\}\subseteq V}Y_{ij}\ge0
```

for **every** label set $V$. If $`T=\sum_{i\in V}P_i\ge2m`$, testing covariance on the indicator of $V$ gives $`2mF_V\ge(T-m)(T-2m)\ge0`$.

Fix any constant rational $`0\lt\beta\le1`$. Use the labels with $`P_i\ge\beta m`$ as the large set, and write $D$ for its complement. The remaining words have fewer than $`2/\beta`$ large labels. For each subset $U$ of the large set of size below this threshold, take

```math
 c=F_U,\qquad d_i=\left[P_i-\sum_{a\in U}Y_{ia}\right]_+
                      \quad(i\in D).
```

Require $`c\ge0`$ and $`d_i\le c`$. At genuine arrays these follow from the signs on $U$ and $`U\cup\{i\}`$. When $c=0$ this is sufficient. Otherwise require **at least one** of the following per $U$.

1. **Pair domination.** Every distinct $`i,j\in D`$ satisfies $`Y_{ij}\ge\min(d_i,d_j)`$.
2. **Small neighborhoods.** At each $`i\in D`$ let $`N_i`$ comprise $i$ and the $`j\ne i`$ in $D$ with $`4cY_{ij}\lt3d_i d_j`$. Require $`\sum_{j\in N_i}d_j\le c/2`$.
3. **Quadratic bound.** The matrix with diagonal $`d_i/2`$ and off-diagonal $`Y_{ij}`$, multiplied by $c$, dominates $`7dd^\top/8`$ in positive semidefinite order. Here $d$ in this outer product denotes the demand vector.

For $`V=U\cup E`$, $`E\subseteq D`$, put $`u=\sum_{i\in E}d_i`$. We need $`c-u+\sum_{\{i,j\}\subseteq E}Y_{ij}\ge0`$. The first test pays all demands except the largest by pairing every other label with a largest one. In the second test the ordered sum of products over pairs outside the neighborhoods is at least $`u^2-uc/2`$. Thus

```math
 c F_V\ge c^2-\frac{19}{16}cu+\frac38u^2
         =\frac{(12u-19c)^2+23c^2}{384}.
```

The third test evaluated on the indicator gives

```math
 c F_V\ge c^2-\frac54cu+\frac7{16}u^2
          =\frac{(7u-10c)^2+12c^2}{112}.
```

This proves every required sign on any accepted prefix, with no law assumed for soundness.

Use these tests on every initial block as in [the two-list payment](wires.md#from-bits-to-an-increasing-circuit). They use $`k^{O(1/\beta)}`$ Boolean gates per prefix. For example clear the fixed positive denominators and use ordinary integer comparisons and products. For a symmetric integer matrix $A$ the coefficients of $`\det(tI+A)`$ are all nonnegative exactly when $A$ is positive semidefinite, by the real eigenvalues and the absence of positive roots. The power traces up to its order and Newton's identities give the coefficients with polynomially many operations and polynomial bit lengths. Indeed the power with exponent $j$ has entries bounded by $`(k\max(1,\|A\|_{\max}))^j`$, and coefficients are sums of principal minors of the corresponding size. Integer divisions in the identities are exact. The bit lengths include all $d$ packed blocks. No auxiliary positive semidefinite lift is charged or assumed available. The tests are Boolean on the forced bits. In particular this is a single bounded circuit on the actual two support lists. Its cost, including the nonnegative excess and the outer body, is $`k^{O(1/\beta)}`$ by (1) and (2) of that proof.

## All initial blocks of the difficult layer

Set $`t=\lfloor\sqrt r\rfloor\ge100`$, $N=2r+t$, $`\sigma=t/N`$. Take an arbitrary common core of $r-t$ labels. Order the $N$ outsiders arbitrarily. Adjoin $t$ outsiders with probabilities on $t$-sets proportional to the sum of the chosen positions from $1$ through $N$. Let $`w_*`$ be the corresponding pair frequencies. Include all genuine normalized $w$ with

```math
                     \|w-w_*\|_{\max}\le \sigma^2/1000.               \qquad (1)
```

Use $`\beta=1/2`$. At any successful copy every live prefix belongs to $K$ and is nonzero. Indeed the first digit vector is nonzero at a largest coordinate, and the bounded-form sign property protects that coordinate from later blocks. The linear tests defining the facets of $K$ are among the protected signs.

Here is a bound uniform over those prefixes. If $A$ is the initial maximum coordinate and $q$ the first denominator, then $`(A/q)v_1`$ differs from $w$ by at most $`1/(4H_0)`$ per entry. Dropping the common leading power of $L$, the tail adds at most $`U/(L-1)\lt1/(4H_0)`$ at the same scale. Because $`\binom{k}{2}/\binom r2\le12`$, the mass before final normalization differs from one by at most $`6/H_0`$. Thus after normalizing a live prefix to mass one its distance from $w$ is at most $`14/H_0\lt\sigma^2/1000`$. The test is homogeneous. Use the normalized version in the rest of this proof.

If $h=1,2$ outsiders are fixed as included, the expected index sum under the uniform layer changes from $`t(N+1)/2`$ by

```math
                \frac{N-t}{N-h}\sum_{i\text{ fixed}}(i-(N+1)/2).
```

Hence under the tilt each such inclusion probability is between $`1-h/t`$ and $`1+h/t`$ times its uniform value. At $`w_*`$ the outside singleton readings are at most $`(1+1/t)\sigma`$ and at least $`(1-1/t)\sigma`$. Every outside pair has frequency at least $`(1-2/t)(1-1/t)\sigma^2`$. Other pairs are larger than this lower bound by core membership.

After the two perturbations the error in a singleton is at most $`8\sigma^2/1000`$ since $`(k-1)/(r-1)\le4`$. The large set is exactly the core. Every outside singleton is at most $`1.02\sigma`$, every pair is at least $`0.96\sigma^2`$ and the absence probability of any core label is at most $`0.008\sigma^2`$. With $U$ empty the only neighbor required at each position in test 2 is itself. The test passes since $`1.02\sigma\lt1/2`$. With $U$ nonempty, take any $`a\in U`$. Each demand is at most $`P_i-Y_{ia}\le 1-P_a`$ by genuineness. Test 1 therefore passes. This proves simultaneous acceptance on all live prefixes throughout (1), with the same circuit for every possible core and ordering.

There are no symmetry, support-size or atom-weight conditions on the perturbations in (1). Every vertex winning on a relatively open subset of this region has a strict exposure there. The union is the closure of the strictly covered prices by mixing toward an interior point of the region for the given core and order. Equality of the support extends to all of it. Thus the physical conversion retains all ties and all losing columns at these prices. In particular (1) includes the much smaller generic perturbations used against the earlier interval scheme. If that proof uses its own more accurate first block, its tilted row still lies in (1). The present body uses the grid parameters throughout.

## A direct adverse test

Partition the outsiders into two equal banks (choose even $t$) and choose all $t$ outsiders uniformly within a uniformly chosen bank. Test 2 fails at $U$ empty because cross-bank pairs vanish and the other bank has demand $t/2$. Test 1 fails too. Test 3 accepts for sufficiently large $t$ with $`t/N`$ small. Indeed the outside singles are $`\sigma`$, within-bank pairs $`b=\sigma(t-1)/(N/2-1)`$. On the within-bank zero-sum subspace the eigenvalue is $`\sigma/2-b\gt0`$. On the difference of bank means it is $`\sigma(t-1/2)\gt0`$, and on the constant direction it is $`\sigma(t/8-1/2)\gt0`$ after subtracting the demand outer product. With a nonempty $U$ every demand vanishes at the exact law.

To test all three conditions at once, take **four** disjoint sets of $t$ outsiders with the same core. Uniformly choose one and leave the other outsider positions unused. All active singles are $1/4$. At $U$ empty the zero cross pairs violate test 1, neighborhoods have demand at least $`3t/4`$ and a difference of two coordinates of one set gives a strictly negative quadratic test. The strict failures persist near this honest array, including on close normalized first blocks. This law is easy by low moment rank. It shows why the neighborhood argument alone cannot pay the whole list.
