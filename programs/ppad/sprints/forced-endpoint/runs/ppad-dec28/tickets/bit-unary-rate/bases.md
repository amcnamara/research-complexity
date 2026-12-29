# Overlapping affine tests have the disjoint worst-case order

**Candidate sharpening of [the pivot cut](overlap.md).** Take a consistent affine system of equations over the binary field, each on at most $`d\ge2`$ bits. Write $s$ for the smallest number of arbitrary literal products giving its indicator modulo two and $M$ for minimum absolute real literal mass. No error or helpers are allowed. After dropping zero columns let $n$ be the number of columns, $r$ the rank and $`u=n-r`$. Then

```math
 \log_2 M\le u\le \frac{8(d-1)}{\log_2 d}\log_2 s .
```

The upper bound on $u$ also holds for any supplied parity list. For $`u=0`$ the indicator is a single product. A width-one system has this property automatically. An inconsistent system always costs zero.

## Testing many bases

Assume $`u\ge1`$. As in the cut argument, take a basis $B$ of columns and let $Y$ denote the remaining $u$ column positions. Put $`k=\mathrm{rank}(Y)\ge1`$. The binary rank of the table across this partition is $`2^k`$, so $`k\le\log_2 s`$. Every set of columns in $Y$ of rank $j$ has size at most $`(d-1)j`$. Indeed take $j$ original rows spanning the restricted rows. Each uses at least one position of $B$ and together they cover the given set of columns. This uses the original width before row operations. The bound includes all repetitions of each column.

Let $`D=\min(d-1,u)`$ and $`a=\lfloor u/D\rfloor`$. The same rank bound holds with $D$ replacing $`d-1`$. After selecting $j$ independent columns from $Y$, at most $`Dj`$ positions of $Y$ lie in their span. Select $a$ independent columns successively. The number of unordered choices is at least

```math
 \frac{\prod_{j=0}^{a-1}(u-Dj)}{a!}\ge D^a .
```

Each choice extends to a basis on $Y$. A basis contains at most $`\binom{k}{a}`$ such choices. If $b$ counts the bases on $Y$, we have $`D^a\le b\binom{k}{a}`$.

Choose a **fixed** subset $`P\subseteq B`$ of size $`r-k`$ whose columns give a basis modulo the span of $Y$. This is possible because $B$ spans the full column space. Adjoining $P$ completes every basis on $Y$ to a basis of all columns. For each completed basis leave its bits free, with the other bits fixed arbitrarily. There are $`b2^u`$ tests and the target has odd sum on every test. Each assignment of the fixed bits leaves exactly one solution on the basis because the system is consistent.

A product can have odd sum only if it specifies every free bit and matches the assigned bits it specifies. Suppose it mentions $v$ positions of $Y$. For $`v\lt k`$ it covers no test. Otherwise there are at most $`\binom{v}{k}`$ choices of the basis on $Y$ that can contribute. For each, the product must match at least $`v-k`$ fixed bits. Thus the total number of tests it covers is at most

```math
 \binom{v}{k} 2^{u-(v-k)}\le 2^k 2^u .
```

Charging one product per odd test gives $`b\le 2^k s`$. In conjunction with the lower count,

```math
 a\log_2 D\le \log_2 s+2k,\qquad
 a\log_2(D+1)\le\log_2 s+3k\le4\log_2 s.
```

Now $`u\le 2aD`$ and $`D/\log_2(D+1)`$ is increasing for positive $D$ by concavity of the logarithm. This gives the stated estimate on $u$. The point sum gives the real upper bound. This argument compares literal dictionaries, even though a single affine indicator of the very same equations is available in the larger dictionary.

## Any affine colour class on a fully promised unary image

In fact, after the [initial colour pins](halving.md#application-to-entire-unary-literal-images), suppose **either** answer class on each branch is affine, allowing a separate choice on each branch. In particular this holds if the original answer or its complement is a single affine indicator on the print. Taking a literal pullback and pinning both preserve affineness. The local tables themselves can be nonlinear as functions of the data.

Let $A$ be the affine class on a nonconstant branch. Ignore free bits on which membership does not depend. Equivalently delete all zero columns from any defining system for $A$. Each remaining single-bit flip takes every member outside $A$. This property persists at the unpinned coordinates of every nonempty further slice. Take $`d=6w`$ as in the clause comparison. Every further slice of the indicator of $A$ has a parity list with at most $`s+1`$ products by pinning and possibly complementing the original answer.

* If $A$ has a description by a conjunction of width at most $d$, it has a system of affine checks of that width. For any point outside $A$, its restriction to a failed clause lies outside the projection of $A$ there. The latter is an affine space. A linear functional vanishing on its direction space separates the point's projection from it, by extending a basis. The resulting affine equation is supported within the clause. Intersect such equations to obtain exactly $A$.
* If $`A=C\land\neg D`$ in the notation of the halving argument, pick a point in $A$ and fix a failed clause of $D$ to its failing pattern. This uses at most $d$ bits. On that nonempty slice, the affine class equals $C$ and the preceding argument applies. The slice has at least a $`2^{-d}`$ fraction of the members of $A$ because every nonempty fibre of an affine projection has the same size. No remaining bit is irrelevant on that slice, by the flip property.
* If $`A=\neg(C\land\neg D)`$ and $C$ can fail, pin a failed clause of $C$ to get a whole subcube contained in $A$. Each active bit must be pinned by the flip property. Otherwise $C$ is always true and $A$ equals $D$.

Consequently the number of members on active bits is at most

```math
 2^{d+8(d-1)\log_2(s+1)/\log_2 d}.
```

Use these points as products, complementing at cost at most one extra term and summing under at most $`2^{3w}`$ branch masks. If vertex width is polynomial in $s$, the resulting exact real price satisfies

```math
 \log_2(1+M)=O\!\left(\frac{\log^2(s+2)}{\log\log(s+3)}\right).
```

The [disjoint address sequence](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/blocks.md#growth) attains this order. Thus beating it requires more than one affine test on at least one branch, even allowing a complemented answer. This does not bound literal cost for arbitrary unions of affine classes.

## Finite checks

Run `python3 -B basis_check.py` here. [The script](basis_check.py) takes multisets of nonzero columns of heights one through three with lengths up to nine, eight and six respectively. For positive nullity it checks the rank bound on every subset of $Y$, the independent-set lower estimate on the base count, completion by the same pivot subset, and the product count for each relevant mask. It covers 1,825 matrices, 12,277 choices of pivot set, 14,955 extensions and 104,050 masks with at least $k$ positions. The proofs and the affine branch generalization are by hand.
