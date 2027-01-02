# When an aligned one-sided bound recovers the exact conditional equations

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [Lean](Probe.lean) · [integer checks](probes.py)

After the [guard screen](guarded.md), suppose the comparison reveals a member in the first position. It can skip labels, split mass among several children, discard all hit terms and use inexact moments. The two surviving families below still force **every** [conditional equation](../../../../MODEL.md#conditioning-and-a-terminal-cut-test) after pooling, if the total weight is one. Most calibrating probes can have strictly positive loss. The theorem allows deletions, and quantifies the effects of noise and lost weight. [Physical reveals](physical.md) treats a different choice of root and permits an arbitrary physical label at each edge.

## Why average over the whole layer first

Write $`F_s(S)=1-h(S)+z(E(S))`$ with $`\sum h=s`$, row sums $`(s-1)h_i`$ and $`\sum z=\binom s2`$, on $k$ labels. The mean over all $l$-sets is

```math
         1-\frac{ls}k+\binom s2\frac{\binom l2}{\binom k2}.         \qquad (1)
```

This follows by the two inclusion probabilities. Reinsert a compulsory revealed label in any normalized size $s-1$ child missing that label. Its full loss has the same average. With total weight one, domination of the full average on a whole layer forces equality pointwise on that layer. But dropping every hit term decreases the right-hand mean by

```math
                   \binom{s-1}2 \frac{\binom l3}{\binom k3},
```

since each remaining pair then counts only with the reveal. This is positive already at $l=3$. And equality of full-layer means says nothing by itself about a comparison required only on survivors. The next result uses two explicit subfamilies of those survivors.

## Setting and conclusion

The source has $`s\ge3`$ groups of $`n\ge8`$ options each, $`4\mid n`$, with $k=sn$ labels, one choice per group. These are intermediate coordinates. The [physical construction below](#embedding-and-what-a-screen-can-avoid) has the registered ambient ratio. The ideal source has nonnegative pairs, group singleton totals one, zero internal pairs and $`z(x,G)=h_x`$ for $x$ outside group $G$. A genuine choice law suffices. Write $`\mu_i=h_i/s`$.

Use the nested cuts of [equation (7)](guarded.md#the-position-screen). The first position takes all labels except $A$, all later positions take the same $T$, and $`A\cap T=\varnothing`$. The ideal loss is

```math
                R(A,T)=\frac{h(A)-z(A,T)+(s-2)z(E(T))}s.           \qquad (2)
```

For each $i$ aggregate children of size $s-1$ at reveal $i$ with nonnegative weights. Write their weighted mass, singleton vector and pair array as $`w_i,y^i,Z^i`$. Require just the degree equations, nonnegativity and normalization with this mass, including

```math
 \sum_x y^i_x=(s-1)w_i,\qquad
 \sum_{u\ne x} Z^i_{xu}=(s-2)y^i_x .
```

Allow mass even at $i$. Require no relation to $h,z$ in advance. A valid certificate would also prove the child signs it uses. The obstruction needs only

```math
              \sum_{i\in A}\big(w_i-y^i(T)+Z^i(E(T))\big)
                      \le R(A,T)+\eta                              \qquad (3)
```

on the specified surviving probes, for $`\eta\ge0`$. This includes domination by a perturbed parent whose readings there are at most ideal plus $`\eta`$. A larger nonnegative payment can be discarded. The weights and arrays must be common to these probes. Dependence on the input, real precision, other histories and how the children are certified are unrestricted. If the tail state lives on later physical positions, it suffices that on the synchronized tail it projects to such a child. Repeated labels contributing internal diagonal terms would require a separate argument.

Fix $`\alpha=1/8192`$. Permit at most this missing fraction in **each** indicated uniform sample space.

1. For each $i$ and group $G$, take $`A=\{i\}`$ and half of $`G\setminus\{i\}`$ for $T$. Use both rounded sizes separately.
2. For each two distinct groups $G,H$, take $`T=U\cup V`$ with independent uniform three-quarter subsets of those groups and $`A=[k]\setminus T`$. This synchronizes all positions.

For $`\eta=0`$, total $`W=\sum_i w_i\ge1`$ forces $W=1$ and

```math
          w_i=\mu_i,\qquad y^i_j=z_{ij}/s,\qquad
          \sum_i Z^i_{xy}=\frac{s-2}{s}z_{xy} .                    \qquad (4)
```

Here $`z_{ii}=0`$. In particular **no positive reveal can be omitted**. These are pooled statements. They need neither a prescribed individual child nor a symmetric joint triple law. For noise and arbitrary total put $`\delta=(1-W)_++2k\eta`$. Then $`W\le1+2k\eta`$, $`\sum_i|w_i-\mu_i|\le2\delta`$, each singleton error is at most $`3(s+4)\delta`$ and each aggregate pair error at most $`2000s^2k^2(s+4)\delta`$.

## First tests recover the weights and first moments

Write $`d_i=w_i-\mu_i`$, $`a_{ij}=y^i_j-z_{ij}/s`$. The first tests give

```math
          d_i-a_i(T)+Z^i(E(T))\le\eta .
```

Choose a surviving complementary pair per group. Both survive except on at most $`2\alpha`$ of each half layer. Sum over both sides of all groups and use $`\sum_{j\ne i}a_{ij}=(s-1)d_i-y^i_i`$. Then

```math
          C_i=2s\eta-(s+1)d_i
             =y^i_i+\sum_{\mathrm{sides}}(Z^i(E(T))+
                         \mathrm{unspent}(T))\ge0,                 \qquad (5)
```

where unspent is the nonnegative slack in the displayed half inequality. [Lean](Probe.lean) checks this balance and the fixed-total inference in `calibration` and `fixedWeights`. In particular $`d_i\le2\eta`$, $`\sum |d_i|\le(1-W)_++4k\eta`$ and $`\sum C_i\le(s+1)\delta`$.

Every pair of remaining labels within a group fits in one such good side. Indeed the probability to include both at a rounded half is at least $1/8$ for sizes at least seven. Any good side can be completed with other groups independently. Thus each internal entry of $`Z^i`$ away from $i$ is at most $`C_i`$, and entries incident to $i$ total at most $`(s-2)C_i`$. On either good side $`|a_i(T)|\le B_i=|d_i|+\eta+C_i`$. To compare two labels in $`G\setminus\{i\}`$ swap one for the other in a uniform half containing the first and excluding the second. Each orientation has unconditional probability at least $1/4$. A union bound gives a swap good on both sides with both complements good. Thus their coefficients differ by at most $`2B_i`$. Averaging on one good half now gives $`|a_{ij}|\le3B_i`$, also true at $i$ by (5). Put $`B=\sum_i B_i\le(s+4)\delta`$.

## Synchronized tests recover the second moments

Set $`D_{xy}=\sum_i Z^i_{xy}-(s-2)z_{xy}/s`$. Its total over distinct unordered pairs is $`\binom{s-1}2(W-1)`$. For synchronization the ideal constant and linear parts of the missed sum give

```math
          1-\frac{h(T)}s-\frac{(s-1)h(T)-2z(E(T))}s
          = F_s(T)-\frac{s-2}s z(E(T)).                             \qquad (6)
```

[Lean](Probe.lean) checks the cancellation in `synchronous`. The errors in these parts cost at most $(1+3k)B$. For $`i\in T`$ in group $G$, all pairs of $`Z^i`$ touching $G$ have total at most $`(s-2)y^i(G)\le3sk B_i`$ since $z(i,G)=0$. Pairs inside the other group contribute at most $`k^2 C_i`$. Thus every dropped hit together costs at most $`4k^2 B`$. By (3) and nonnegativity of within-group defects,

```math
           D(U,V)\le \eta+(1+3k+4k^2)B\le L,\qquad
           L=10 k^2 B .                                            \qquad (7)
```

The within-group defects summed over all groups are at most $`(k^2+s)B`$. The absolute total defect on all pairs is at most $`s^2 B`$ by the definition of $B$. Hence the sum of cross-group totals is at least $-L$.

Partition each of $G,H$ randomly into four equal parts. Take as $U,V$ the complements of one part each. All sixteen readings satisfy (7) except with probability at most $`16\alpha`$. Their sum is $9D(G,H)$, each pair being counted nine times. Consequently each group total is at most $2L$, and at least $`-(1+s^2)L`$ by the previous paragraph. In every successful partition, each rectangle then has magnitude at most $`20s^2L`$, by subtracting the other fifteen from the sum. The marginal of one such rectangle is uniform before conditioning. The bound thus holds outside at most $`16\alpha`$ of the rectangles.

**Fixed-size recovery.** If a linear subset sum on uniform three-quarter subsets is bounded in magnitude by $u$ except on at most $1/16$ of them, each entry has magnitude at most $3u$. The two swap orientations each have probability at least $3/16$, so their conditional bad fractions sum to less than one. Use one good swap and the average on any good set as above. The same holds for quarter subsets. For a rectangle sum with bad fraction at most $`16\alpha=1/512`$, all but at most $1/32$ of first subsets have conditional bad fraction at most $1/16$. Apply the linear statement on the second side and then on the first to get entry bounds $9u$. Thus each cross error is at most $`180s^2L`$ and the within errors satisfy the claimed bound too. This proves (4) and its stable version.
## Embedding and what a screen can avoid

**Every original genuine row occurs.** Start at $s$ slots on $3s$ source labels, with the usual signed entries, zero and cell checks. Let $H$ be twice the sum of the old entries $Y$ and $`D_a`$ the old incident sums. For positive mass form $s$ groups of $n=12s$ options. Each group is a position of a uniformly ordered old mask, with four copies of each possible old label, choosing one copy uniformly and independently there. Use

```math
          h_{(p,a,l)}=\frac{D_a}{4H},\qquad
          z_{(p,a,l),(q,b,j)}=\frac{Y_{ab}}{16H}
               \quad(p\ne q,\ a\ne b),
```

and zero for the remaining pairs. This ideal source satisfies the required identities, including at unused labels. Every old cut is read by taking all options carrying its labels across all groups. Genuine inputs have the indicated law. The four copies are for convenient divisible sizes.

Use the position block again on these $k=sn$ options, together with the [guard background](guarded.md). The construction and proof at `ce8221338a1d92ef7e607efcc7454cfd1d1d7380` work verbatim with $k$ labels and $s$ slots in that background. In particular it still uses $s$ dummies, $`d=\binom k2`$ registers and $b=s+d$ occupied events in the full pattern. At $R=3d+2s+1$ physical slots the spare label count is $`2d+5s+1-k-sk\ge0`$. The guard proof uses only the count $b$, the two-label tables and the degree equations. No input moments beyond the old pairs are queried. This is a polynomially enlarged family of actual registered roots. For the precise unmodified smaller layout the [raw screen](guarded.md) applies directly. The recovery claim here uses the additional inner groups.

Clear the inner pairs by $16H$. Their integer entries have at most the old unsigned width $w$. For the outer guard use the cited clearing with twice the inner edge sum, costing $`2w+O(\log s)`$ bits per field. This fits the registered width at $`R=\Theta(s^4)`$ for sufficiently large $s$. All label maps, independent products and physical entries take polynomial generation time by the [guard count](guarded.md#paying-for-survivors-when-classes-are-few), including integer output padding and bit arithmetic. For example $`O((k^4R^2+k^4)(w_R+\log R)^2)`$ gates suffice for the forward map including checks at the old input, by the same enumeration. The old synchronized cuts preserve all old losses exactly after normalization. Negative entries and illegal cells take the prior rejection, and zero can be accepted directly. A free corner can map to either side. This is a promise test, with no claim that a new representation must encode its old preimage.

**Projection of the forced equations.** For a reveal option of positive mass, its whole group disappears by (4). Every other group has singleton sum one there, by the group cross identity. Its internal pairs vanish by (4) and nonnegativity. The same holds between any copies of a repeated old label. Unite each old label's options in the remaining groups and sum pair entries between the unions. Sum the reveal weights over all options of one old label, and pool their projected children. Their mass becomes the old singleton divided by $s$. Their weighted singletons are the old pairs divided by $s$ and the overall weighted pairs are $(s-2)/s$ times the old pairs, by direct summation of (4). No repeated option contributes an internal diagonal. Any full child safety available before projection passes to old cuts by taking all copies. Thus a first-position lower rule on this surviving domain recovers the full **one-step** equations on arbitrary genuine old data. This does not bound their common representation size or guarantee further expansions.

**Survival in a narrow window.** Conditional on the fixed group, a uniform fixed-size fraction of its labels has expected selected mass that fraction times the group total. Its variance is at most the sum of squared label means by negative pair covariance for sampling without replacement. The maximum label mean is at most $1/(4s)$ on genuine inputs. For a first test the mean of the physical cut is $`1-\mu_i+(s-1)h(T)/s`$. For a synchronized test it is $h(T)$. Both concentrate at $3/2$ with bias $O(1/s)$ and variance $O(1/s)$ uniformly per family, including after excluding $i$. The fraction outside $(7/5,8/5)$ therefore tends to zero by Chebyshev. For all sufficiently large sizes even this window keeps the required fractions. The covariance window alone is weaker. This uses physical **mean**, distinct from cardinality.

**The limits are real.** The first probes are themselves easy to remove on the displayed layout. If $T$ is in one group then (2) is nonnegative for every $A$ by $`z(x,G)=h_x`$ off that group, nonnegativity, and the absence of internal pairs. The second probes lie in two groups and their loss is the joint mass of the two omitted subsets by the same identities. Checking the group identities costs only polynomial work. These two analytic rules can drop every probe used above without testing the individual subsets. They do not handle the arbitrary old synchronized cuts. A survival statement for a global fraction of all cuts would miss this issue. Also, without the total-weight requirement one can discard any part of the true missed contributions. For example keep a single atom of one true reveal and delete all the other terms. This gives a valid, generally inexact, nonzero bound wherever that atom misses and has positive loss. The weight deficit in the estimate cannot simply be suppressed.

**Checks.** Run `python3 -B probes.py`. The average in (1) and the dropped-hit calculation agree with hypergeometric sums on 405 full layers including both endpoints. A four-group law with eight options per group gives 8,960 complementary half tests of which 8,944 have positive loss, and 4,704 synchronized three-quarter tests. All match the true missed sum, including a strict decrease on dropping a reveal at a positive half. The two rectangle counting conventions give 2,048 checked readings. These are checks of the formulas and the fixture, separate from the general proof. The survival and swap arguments are deductions here. Compare the swap operation in [Vorob’ev, Mogilnykh and Valyuzhenich, Lemma 1](https://arxiv.org/pdf/1706.03987#page=4) for Johnson eigenfunctions and the general basis in [Filmus, Theorem 3.1](https://arxiv.org/pdf/1406.0142#page=6). Here direct two-variable differences suffice for noisy rectangular sums on growing slices.
