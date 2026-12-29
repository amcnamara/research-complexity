# A fixed coefficient ring and a full primary subgroup behave differently

**For each prime $p$, no positive multiple of $60$ universally preserves the $p$-primary torsion subgroup.** This is true even restricting to connected five-covers with finite integral first homology before and after the move, and even demanding only abstract isomorphism. One can force a discrepancy in the order by a single change of exactly the proposed size. In this statement the starting exponent may depend on that size. For the fixed-input obstruction over the integers see [the supplied tuple](slot.md).

On the other hand, for every fixed $`r\ge2`$, arbitrary independent changes by multiples of $60r$ preserve first homology modulo $r$ in common upper edge coordinates. In a $60r$ half-twist block the entering labels and their product have orders dividing $30$ on the sheets, so each $30r$-th power contributes a multiple of $r$ to the chain of every lift. Both signs work. By [the transport formula](../framed-period/period.md#the-two-physical-strands) this keeps the arc and path vectors modulo $r$. The writhe changes by a multiple of $60r$, so the preferred correction agrees as well. Contract a common spanning tree for the identical top tuple. The lifted relation matrices then agree entrywise modulo $r$, proving the assertion.

A useful input-dependent consequence holds when the starting integral group is finite. If its $p$-primary subgroup has exponent dividing $`p^e`$, the period $`60p^{e+1}`$ preserves that entire subgroup. The old reduction modulo $`p^{e+1}`$ has no cyclic factor of the full modulus. The same must hold after the change. By the structure theorem this excludes a new free generator and any larger $p$-power factor, and the reduction already sees all the smaller factors. The exponent bound cannot be dropped uniformly.

## Two exact formulas for the earlier diagrams

Use the notation and actual diagrams of [the binary test](../ring-period/obstruction.md) and [the odd test](../ring-period/comparison.md#a-separate-comparison-with-coefficient-lifting) at `f43b7c758c35b268fc197567d34049784a906350`. Here $k$ ranges over all integers. In each family the top tuple is fixed, all actions are matched by the $60$ dictionary, and the indicated label is transitive. Both diagrams have six strands with upper port one down.

* In $J=(-1,2,1,-3,4,3)^5$ with upper tuple $`(21435,42513,15432)`$, use exponent $`-1+60k`$ at letter 16. The writhe is $`10-60k`$. The crossing circle acts by $42513$, so it has two length-two lifts and one singleton.
* Put $`C=(2,3,4,5,3,4)`$ and $`V=(2,3,4,4,-3,-2)`$. Use $`V\,1^{60k}\,V^{-1} C\,(-1)\,2^{30}\,1^4\,2^5\,C^{-1}`$ with tuple $`(21435,21543,34125)`$. Exponents denote signed repetitions of the indexed crossing. The writhe is $`38-60k`$. The varied circle has trivial action and zero linking. The earlier move is $`k=0`$ to $`k=-4`$.

The orders are the absolute values of the following signed determinants, respectively.

```math
g_2(k)=1344(28-1065k),\qquad
g_{3,5}(k)=20160(171+21434k-57600k^2).
```

Neither vanishes at an integer. The first linear factor has no integer root, and the second factor is odd. These expressions also give unbounded integral growth along every arithmetic progression in each diagram. The first example has nontrivial crossing-circle monodromy, and both differ from the local connected-sum argument.

**Certificate.** Arrange the three bottom products and the preferred surgery word in that order, with all five starts each, and contract the tree as in [the integral walk](walk.py). The omitted one-based columns are $`1,3,6,8`$ and $`1,3,8,11`$ respectively. The $`20\times11`$ matrix is affine in $k$. Indeed in the [polynomiality argument](printer.md#a-short-exclusion-independent-of-the-degree-calculation) there is only one moving slot. All remaining word operations act linearly on edge vectors since the intermediate endpoint permutations are fixed outside that slot. The linear writhe change acts on the constant initial meridian.

Retain rows $`1,2,3,4,5,6,9,10,16,18,20`$ in the first example and $`1,2,3,4,5,6,7,8,16,18,20`$ in the second. [primary.py](primary.py) supplies nine signed row sums for each matrix, each involving one distinct omitted row with coefficient one and otherwise only retained rows. All vanish at $k=0,1$ and hence identically. The square determinants therefore present the full groups. Their degrees are at most eleven. The script checks their displayed values at the twelve integers $0$ through $11$ by exact elimination. Additional tests use the signed move to $-4$ and compare unreduced integral coefficients against [the earlier letter-by-letter implementation](../ring-period/witness.py).

## Why every proposed step fails on a primary subgroup

For $p=2$ use $`f(k)=28-1065k`$, which has a simple root modulo two. For $p=3,5$ use $`f(k)=171+21434k-57600k^2`$, which reduces to $2k$ modulo three and $1+4k$ modulo five. For $`p\ge7`$ use $`f(k)=1+60k`$ from (1) of [the local insertion](slot.md). This too has a simple root modulo $p$. In each case the torsion order is a positive constant times $`\lvert f(k)\rvert^a`$ with $`a=1,1,2`$ in the three cases.

Write the proposed step as $60s$ with $s$ a positive integer, and $`h=v_p(s)`$. Choose $k$ with $`p^{h+1}\mid f(k)`$. This is possible by lifting the simple root one power at a time. Changing a root modulo $`p^j`$ by $`bp^j`$ adds $`bp^j f'(k)`$ modulo $`p^{j+1}`$ for $`j\ge1`$, and the derivative is a unit. All three polynomials have quadratic coefficient divisible by the relevant $p$, including zero for the linear cases. Thus the integer $`(f(k+s)-f(k))/s`$ is a unit modulo $p$. This holds also when $h=0$. Consequently $`v_p(f(k+s))=h`$ and the two primary orders differ. One may lift the starting root arbitrarily far to make the ratio unbounded at a **fixed** step by varying the initial diagram.

In particular, choose the step divisible by $1800$ to retain the [prior simultaneous fields and degree-one Bocksteins](../ring-period/comparison.md), while the full primary order can still vary at any one of two, three or five. At three and five the same second family even allows both initial divisibilities simultaneously by the Chinese remainder theorem.

## Replay

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/integral-slots"
rev=f43b7c758c35b268fc197567d34049784a906350
git diff --exit-code "$rev" -- "$t/ring-period/operations.py" "$t/ring-period/witness.py" "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py"
PYTHONPATH="$t/one-filling:$t/planted-orbit:$t/ring-period" python3 -B "$d/primary.py"
```

These are Python integer certificates and a mathematical reduction. No formal or independent verdict on the two determinant calculations is claimed.
