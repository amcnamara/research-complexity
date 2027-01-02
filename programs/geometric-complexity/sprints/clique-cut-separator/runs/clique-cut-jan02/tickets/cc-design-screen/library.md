# What a fixed library has to reproduce

[Screened branch](branch.md) · [replay](branch.py) · author candidate on [pin](../../../../../../OBLIGATIONS.md)

Take two markers, $m=r-2$ one-copy pairs and the remaining $r+2$ fillers in the layout of [the branch](branch.md). Fix $`3\le t\le m`$ and any $t$-subset $A$ of the variables. Add to $`2048\,k^2 C`$ one size $r$ mask made of all the positive literals from $A$ and fillers. This is a genuine array. Its unnormalized loss on choices is

```math
                  Q_A(x)=g\left(\sum_{i\in A}x_i\right).             \qquad (1)
```

All arrays have the same mass. Recomputing $L$ from that mass changes the scale by the reciprocal of the center mass, hence $`D\le 2\binom r2`$. The [margin](branch.md#a-margin-around-a-simultaneous-face) passes. All choice cuts, of cardinality $m+2$, have mean strictly between one and two. The center has masks with both hit counts and its multiplier dominates the possible change. The derivative test fixes every outside variable for free. On each active variable it sees both $-1$ and $t-2$, so no active variable is fixed. This gives arbitrarily many surviving variables on genuine inputs. The conclusions below concern the comparison **on the indicated surviving domain**, before any further substitution. A different screen can pay to remove it.

## Exact obstruction, even with dropped reveals

Take a dictionary of $`D_0`$ fixed nonnegative quadratic functions of the choices. This includes arbitrary fixed certified pair states, since incidence of each label on choices is affine. Allow an input-dependent nonnegative weight on any number of uses, arbitrary sharing, and an independent choice of up to $`a\le t-2`$ missed labels per use. On a cut containing any such label the contribution is discarded. Otherwise the contribution is the weighted function. Require only that their sum be at most (1) on survivors. Extra nonnegative terms are allowed.

Suppose for each $A$ the following hold.

* Some listed terms together make a **positive** contribution at the surviving origin. This excludes a vacuous zero bound there. No fixed positive fraction is needed.
* On each fiber fixing just the active bits to a single or double hit pattern, keep more than $`1-2^{-a}/4`$ of the outside assignments. Alternatively keep more than three quarters after every allowable conditioning of up to $a$ outside bits to zero.

Then

```math
                 D_0\sum_{j=0}^a \binom mj 2^j\ \ge\ \binom mt .      \qquad (2)
```

In particular, for $`t=\lfloor m/2\rfloor`$ and $a=o(m)$ the dictionary is exponential. A fixed number of simultaneous costs per term, very small real weights and arbitrary private choices of which histories to use make no difference to (2).

**Proof.** Select one positive contributor at zero. Missing its labels fixes some set $J$ of at most $a$ variables to zero, since markers cannot be missed there and fillers have no effect. Write $`B=A\setminus J`$ and $q$ for the profile on this subcube, including its positive scale. Every one- and two-hit fiber on $B$ has more than three quarters of its remaining outside points at zero for $q$. This follows from nonnegativity and the asserted survival after restriction, losing at most a factor $`2^a`$ in the missing fraction. By the degree-two support argument in [the branch](branch.md#a-strict-one-sided-comparison), the entire restricted fiber vanishes.

For any fixed outside assignment let $c$ be the constant in the active bits. The singleton readings force every linear coefficient to be $-c$. The doubletons force every pair coefficient to be $c$. Since $`|B|\ge2`$, such a pair coefficient exists and is independent of the outside assignment by total degree two. Hence

```math
                    q=c\,g\left(\sum_{i\in B}x_i\right),\qquad c\gt0 .
```

The profile and $J$ determine $B$ by comparing the free singleton values with the origin. At most $`2^{|J|}`$ completions within $J$ remain. Count choices of $J$ to obtain (2). In particular, any library limited to terms depending on fewer than $t-a$ variables fails even if its labels are selected adaptively. At $a=0$ the original residual equality test fails for any such width cap. Its zero-charge substitutions cannot help on $A$. Under the first survival assumption the same proof works with a surviving zero-hit assignment other than zero after complementing the outside bits, at the additional counting cost of recording their pinned polarities.

## Positive readings instead of zeros

Here is a quantitative version for at most **one** miss. Keep at least $1-1/64$ of each of the same fibers. Allow the loss on these fibers to be anywhere in $`[0,\eta]`$. Suppose a sum of dictionary terms contributes at least $`\gamma\gt0`$ at the surviving origin in the same units. Set

```math
            N_0=4(m+1)^5,\qquad K_0=8(m+1)^2 .
```

If $`8 K_0 N_0\eta\lt\gamma`$ then (2) still holds with $a=1$. The estimates do not use a lower bound on any particular child's weight.

For each possible $J$ (empty or one index), and each compatible single and double pattern, the remaining outside cube has missing fraction at most $1/32$. Choose a surviving assignment and, for each pair of outside variables, a whole surviving square parallel to that pair. A random square has expected missing count at most $4/32$. Choose one whole surviving edge per variable the same way. Across all these choices there are at most $`N_0`$ test occurrences. For each contributor at zero, sum its weighted values at the chosen tests for **its own** $J$. The sum over contributors is at most $`N_0\eta`$ by domination. Thus some contributor of value $c\gt0$ at zero has each of its test values at most $`cN_0\eta/\gamma`$.

On each fiber, absolute values at those tests bounded by $u$ give pair coefficients of magnitude at most $4u$ by second differences. First differences then bound the linear coefficients by $(2+4m)u$ and one value bounds the constant by $`K_0u`$. In particular the chosen weighted profile at outside zero on each fiber is within $c/8$ of zero. On a free outside variable $j$ evaluate its first difference with the other outside bits zero. At active patterns $`e_i,e_l,e_i+e_l`$ for distinct $i,l\in B$, this difference is small too. To see this, also use the same coefficient estimate with origin **translated to the outside singleton** at $j$. Such translation preserves the chosen squares and edges up to their orientation. The difference therefore has magnitude at most $c/8$ at these three patterns since both values lie in $[0,c/8]$ by nonnegativity. The difference is affine in the active bits, so at the origin it has magnitude at most $3c/8$. Thus free singleton values below $c/2$ again detect exactly $B$. This proves the same counting bound.

These hypotheses admit strictly positive genuine arrays with ample precision. In the units of (1), add $`2^{-m^2}`$ times the uniform size $r$ mask law. Every cut then has positive loss since a disjoint or a contained mask exists. Use $`\eta=r^2 2^{-m^2}`$ and for example $`\gamma=2^{-m}`$ for sufficiently large $m$. The center test and the covariance window on choices persist by the same margins. Clearing with $`2^{m^2}\binom{3r}r`$ uses $`O(r^2)`$ bits, easily fitting [the grid](../../../../MODEL.md#the-registered-test). The issue is already present at integer coordinates and common mass after clearing, with arbitrary encodings. The comparison assumptions are homogeneous with the same rescaling of $`\eta,\gamma`$.

## Boundary of the statement

The checks in `branch.py` test 35 supports at $m=7,t=4$ (even using multiplier 2048) and 60 rational ranks for $`4\le m\le8`$ with no omission or one specified omission. Rows use only outside choices of weight at most two. The kernel dimension is one throughout. These are finite controls for the algebra. The proof is by coefficient determination, without a rank hypothesis or a search over cuts.

An adaptive circuit **can** read the support in (1) from the singleton coefficients and check that exact form. A more selective screen can discard the origin or many tie fibers. An arbitrary nonnegative remainder could pay the entire origin itself. None of those is lower bounded here. In particular the conclusion is about fixed profiles and bounded dependence, separate from the [coupling obstruction](../cc-marginal-coupling/coupling.md) at `40d790857fd93590e367000b2fee15cab73212bc`, which allows private lifts with a common affine witness. There is no lower bound on general lifts from (2).
