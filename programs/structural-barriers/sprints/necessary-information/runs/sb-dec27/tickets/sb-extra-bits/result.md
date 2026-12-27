# How many extra bits can one hidden-label reader cost?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** The optimized gap is bounded by an absolute constant throughout $t\ge K$ and $h\ge K^{3/2}$. A single binary matrix per axis suffices there, with arbitrary alphabet remainders. The general boundedness question remains open. There is a quantitative obstruction to extending the construction by changing tags and splitting colors while retaining the same count of supplier labels.

## Statement and witness

The supplier receives an arbitrary word in $[h]^t$ and sends one of $M=2^p$ labels before learning the requested axis. Only the observer receives this label. The observer also has the axis and an arbitrary binary table on $h$ indices. The reader gets the report, axis and the selected word entry. It must return the table bit at that index. Positive integers $h,t$, nonnegative integer $p$, public deterministic maps, fixed binary lengths, exact answers and free local work are assumed. There are no runtime coins or side channels.

Minimize the largest side of a covering family of at most $M$ boxes to obtain $K$. Independently minimize the common report length to obtain $Q$. The supplier can send the first covering box. An axis needs one array of reader responses realizing every bit pattern on every side in that axis. A matching row number suffices. A successful redesign must use the **same boxes across all axes**, though each axis may use its own array under the same row numbers.

The [integer lift](lift.md) gives

```math
0\le Q-K\le 16+K/t+32K^3/h^2 .
```

The essential step is to spend a factor of two in the label count just once for a whole word. Split the index alphabet into components with different numbers of ternary places. For each choice of components concatenate all their places before applying [Barnes and Jaffe](https://arxiv.org/pdf/2608.16883v1#page=3). Round the symbol counts by a signed recursion that keeps every side within its width. Reserve enough rank separately in each component to form one binary matrix. The selected index identifies the component to the reader. No component identifier travels in the report.

| Comparison | Conclusion |
|---|---|
| All $t\ge K$, $h\ge K^{3/2}$ | At most 49 extra bits. No hypothesis on the minimizing boxes. |
| [Aligned widths](aligned.md) | Write $\alpha=h/K$, $\beta=\alpha/2^{1/t}$ and $\nu=\log_{3/2}3$. For $\beta\ge6$ and $2^{\lfloor\log_{3/2}(\beta/6)\rfloor}$ dividing $K$, the gap is $O(1+K/t+K/\alpha^\nu)$. |
| [Exact control](lift.md#finite-control-and-verification) | At $h=9,t=4,p=6$, a 51-box cover and one four-bit decoder attain $K=Q=4$. Every product of disjoint blocks of width four takes at least 81 labels. |
| [Limit of the label estimate](stability.md) | On a growing family with $K=Q=k$, a product estimate for ternary colors forces width at least $k+\Omega(k/\alpha^{2\nu})$. Even allowing arbitrary depth, tag choices and copies of each color cannot remove the loss within this estimate. With one side per color the lower bound improves to $k+\Omega(k/\alpha^\nu)$ and matches the aligned upper bound on the specified subsequence. |

## Which earlier bounds improve?

* **Keeping any optimal boxes.** For each axis take $3(p+1)$ independent random binary matrices of height $K$. A given side of size at most $K$ gets independent columns in any one matrix with probability at least $\prod_{j=1}^K(1-2^{-j})\ge1/4$, by bounding the product from $j=2$ below by one minus the sum of the deficits. Since $2^p(3/4)^{3(p+1)}\lt1$, some list works for all sides in this axis. Union the row spaces and reuse the row numbers on every axis. This proves $Q-K\le\lceil\log_2(3(p+1))\rceil$. It leaves the list growing with $p$.
* **Disjoint blocks.** Put $B=M^{1/t}$ and $b=\lfloor B\rfloor$. A product of balanced partitions into $b$ blocks per axis costs $\lceil h/b\rceil$ bits by the within-block position. Even choosing different partitions per axis cannot improve this product cost, since some axis has at most $b$ blocks. Volume gives $b\ge\lfloor h/K\rfloor$, hence the gap is at most $\lceil K/\lfloor h/K\rfloor\rceil$ by this method.
* **Freely chosen cyclic intervals.** For integer $K\le w\le h$, [the translate bound](prior.md#closest-primary-statements) and cyclic bases give $Q\le w$ whenever $(h/w)^t(1+t\ln w)\le M$. At $t$ comparable with $K$ the logarithm of the multiplier can still cost order $\log K$ bits.


## A growing comparison within one bit

For every odd $d\ge9$ set

```math
n=2^d,\quad \ell=9n/8,\quad t=k=\ell^2,\quad
\alpha=\ell+1/3,\quad h=k\alpha,\quad p=\lceil k\log_2\alpha\rceil .
```

Then

```math
k\le K\le Q\le k+1,\qquad
\text{best disjoint product width}=k+\ell/3.
```

Indeed $\alpha\le B\lt\alpha 2^{1/k}\le\alpha(1+1/k)$, so $K\ge h/B\gt k-1$ and $\lfloor B\rfloor=\ell$. The disjoint product formula follows.

For the redesign take $R=\alpha-2/(3n)$. Since $n$ is two modulo three, $nR$ is integral. Also $k(\alpha-R)/\alpha=(3/4)\ell/(\ell+1/3)\gt\ln 2$. Hence $2R^k\le\alpha^k\le M$. Use the [parity expansion](lift.md#choosing-depths-for-every-alphabet-size) with this numerator and denominator $n$. The positive depths contribute at most $3((3/2)^d-1)\le\ell/4$. There are at least $3\ell/4$ components of depth zero because $R\ge\ell$.

Since $n$ divides $k$, use the [tensor matrices](aligned.md) of height $k$ at all positive depths. Enlarge each depth-zero component from $k$ to $k+1$. This covers the entire shortfall $h-kR=3\ell/4$. Delete any surplus and read using one matrix of height $k+1$. Thus this growing regime allows a constant list while every disjoint product loses order $\sqrt K$ bits. Whether that last bit is ever required here is open.

For $d=9$ the [integer replay](budget.py) gives $t=331776$, $h=191213568$ and $p=3042638$. There are 532 depth-zero components and one each at depths two, four, six and eight. After deleting 100 symbols the construction uses at most 331777 report bits. Disjoint blocks need 331968. The replay checks budget inequalities exactly without enumerating the large cover.

## Decision

The [stability argument](stability.md#a-stability-lemma) shows why extra flexibility in the ternary multiplicities can still fail. Almost integral loads on a sparse tag set force nearby dyadic weights with a small common denominator, irrespective of the number of ternary places. At ratios near an integer plus one third this forces a quantitative loss in the estimate. The [cyclic controls](stability.md#an-unrestricted-control-and-a-growing-penalty-for-the-estimate) attain equality at the same budgets when $t=k^2$. This rules out using the restriction as evidence that the optimized gap diverges.

**Stop at the accounting barrier.** A discriminating next target is $t=k$, $h=k(\ell+1/3)$ for fixed positive $\ell$, $k$ a multiple of three and $p=\lceil k\log_2(h/k)\rceil$. A bounded density cover by *decodable* boxes of width $k+O(1)$ within this budget would give a constant gap there. One possibility to test is counting the actual surviving centers jointly after the tag choices. The product of mean color counts loses information about that selection. A negative answer for a particular construction would still need a converse for every redesign and an upper bound on $K$ at the same budget. No general computation or class implication follows.

## Evidence

The [source comparison](prior.md) distinguishes the existing covering results from these deductions. Parent results [sb-array](../sb-array/result.md) and [sb-joint](../sb-joint/result.md) are used at `d90cc64144c4ea9a51d0bd438ac9a0e28eda116b`. These arguments leave the prescribed residue examples aside.

* `cf30042fbf6a4c25ff396e3159db5bb828ada921` · [proof](lift.md), [integer recursion](Rounding.lean), [finite replay](lift.py).
* `e191ab1dd1ebb8205c5c6435796378d36e4db97f` · [aligned comparison](aligned.md), [stability and scope](stability.md), [minimum Lee weight](Lee.lean), [finite replay](stability.py).

The Lean files verify the indicated recursion and divisibility steps. The full theorems are hand deductions awaiting independent review. The printed axioms are `propext` and `Quot.sound`, plus `Classical.choice` except for the width lemma. The finite checks enumerate the small example, integer identities and residual controls. They do not optimize the general case. From this ticket directory, with Lean 4.19.0 and built sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
python3 -B lift.py
python3 -B stability.py
python3 -B budget.py
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for src in "$ticket"/*.lean; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$src" || exit 1
done
```
