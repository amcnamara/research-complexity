# The obstruction after applying the clipped grid last

Use the [same experiment and test](plateau.md) at `ba2a023f313e906ed6f7ff85bfdd636183110104` and [SPREAD's grid](../l3-spread/grid.md) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb`, including the special last leaf. This time require the next positive to beat a **negative maximum** as in (1). The unmodified weight term can itself produce cheaper strict decreases. The argument below controls the stronger requirement even if the witness can be **any** promised negative under the reached top.

## Make a common orientation certify an interval of labels

Take a correct source $C$ with $k$ NOTs, $`N=2^k\le2P`$. Use the exterior address edges as before, with another two bits for a mode and $k$ more for an index, all available since $`n\le P/32`$. All these addresses can be assigned freely. Detect by monotone gates the following.

* $A$ requires at least one port per exterior vertex. $E$ detects a double exterior list. $I$ detects a double internal list. Here double means at least two enabled tuples.
* On complete singleton exterior lists read the two mode bits and the index as dual rails. Require $A$ in each mode flag. Modes $01,10$ give flags $`J_1,J_2`$. Mode $00$ gives a flag $`J_3`$ only when the test $F$ accepts. Mode $11$ has no flag. The decoded internal mask for $F$ uses its own $n$ bits.

Use these first three actual NOT inputs in the indicated topological order,

```math
 O=E\lor((J_1\lor J_2)\land I),\qquad
 d_1=(\neg O)\land(J_2\lor J_3),\qquad
 d_2=(\neg O)\land(J_1\lor J_3).
```

When $O=0$ the mode flags are mutually exclusive, including when $A=0$. Let $`B_0=(\neg d_1)\land(\neg d_2)`$, $`J=(\neg O)\land(J_1\lor J_2)`$, $`J'=(\neg O)\land J_3`$. The suffix reuses the $k$ physical NOTs of $C$. Feed NOT $i$ the OR of its old producer gated by $`B_0`$ and the corresponding index bit gated by $J$. All ordinary source gates keep their connections to the old NOT outputs. At the end OR the old answer gated by $`B_0`$, $J'$ and the conjunction of $J$ with the following singleton test. Require every vertex nonempty and, at each edge, that some bit value occurs at both ends. This test is monotone and exact on singleton lists.

| Case | Actual word $p'$ | Required answer |
|---|---|---|
| $O=1$ | $`4N+p_C`$ | Old circuit |
| $O=0$ and no mode flag | $`p_C`$ | Old circuit |
| $O=0$ and $`J_i=1`$ for $i=1,2$ | $`iN+\text{index}`$ | Singleton test |
| $O=0$ and $`J_3=1`$ | $3N$ | Accept |

In the third row neither exterior nor interior can have a double list. A consistent nonempty assignment passes and gives a full coherent row. In the fourth row $F$ is sound. Otherwise $`B_0=1`$ and induction over the original order gives the old answer, even if both rails of many index digits are live. This proves correctness on both full closures. The circuit has one output. A separate returned address or a correct gap answer is unnecessary.

Every code in $[N,3N)$ supports **both signs at weight $v$**. Choose coherent singleton exterior tuples realizing its mode and index, with all crossings zero. Internally use all zeros for a positive. For a negative change the bit at just one end of one internal edge. A slope one on that edge with the mark at the changed end, and path offsets from the original charge, covers this conflict. No padding is needed. These inputs may differ across codes and signs.

## What clipping can and cannot remove

Choose any law, use (5), and form $z$ with the corresponding exterior in mode $00$. The initial top has a negative below it with $`p'\ge4N`$ and weight at least $P-n$, using any full original negative column and full exterior. In contrast $p'(z)=3N$ and $`|z|\le v+n`$. Every positive $`y\subseteq z`$ missing at most $d$ more ports also has $p'(y)=3N$. Every negative under $z$ has $`p'\lt N`$. Its exterior is a subset of the fixed singleton lists, so it cannot program a different mode. If complete it cannot pass $F$, and otherwise $A=0$.

For precision let $`1\le H_g\le 8N`$ and $`q_g(w)=\lfloor H_g w/P\rfloor`$. On attained promised cells $(p',w)$ in coordinate order, let $L$ be SPREAD's maximum path sum. A strict cell step charges the maximum of two nonnegative quantities.

1. Charge one for positive to negative with a strict increase of $p'$, zero otherwise.
2. Charge the increase in $`q_g`$ for positive to positive, zero otherwise.

The cells can support both signs. Put $`D_g=1+\max_{\rm negative} L`$, $`h=\lceil\log_2 D_g\rceil`$. Levels below $`D_g-1`$ keep their integers and **all** levels from there up use $`2^h-1`$. Denote the resulting actual word by $`p_g`$.

The first type of charge sums to at most the ending $p'$. The second sums to at most $`q_g(w)-q_g(v)`$ at ending weight $`w\ge v`$, since every positive has weight at least $v$. It vanishes below $v$. Thus for any negative $`x\subseteq z`$ and $`N\ge4`$,

```math
 L(x)\le N-1+\left\lceil H_g n/P\right\rceil
 \le N-1+\lceil N/4\rceil\lt 2N-1.
```

For $z$ and all the specified $y$, the chain of cells at weight $v$ gives $`L(y)\ge 2N-1`$. It can be followed by the cell of $y$ since $`|y|\ge v`$. Moreover from $z$ to the initial high negative there is a charged step. Hence the level of $z$ is strictly below the clip point. Levels under $z$ are not clipped. In the actual grid code,

```math
 p_g(z)\lt u_g(\mathbf{1}),\qquad
 p_g(y)\gt u_g(z)=\max_{x\subseteq z,\ x\ {\rm negative}} p_g(x).
                                                               \qquad (7)
```

For the first inequality we may even use the initial maximum on the original columns with full exterior. Thus one actual step reaches $z$, and every eligible next step costs (6), even with new exterior choices, clips, comparisons or ties. For a one-sided hard law the same guard as before ensures some eligible next step exists. The cell chain at weight $v$ was **only** for evaluating the grid map. Its words are not counted as a descending physical path.

## Gate and word budgets

Before the grid, use $k+3$ NOTs and $`u'\le u+O(P^6)`$ binary gates if the original has $u$. The between-NOT binary count $b'$ is at most the old one plus $O(k+1)$. The new tests and all index rails have no NOT ancestors. The new gates joining old producers to their NOTs and those computing the flag bits account for the possible increment. At a fixed source the grid uses [the physical bound (8)](../l3-spread/grid.md#statement), so including its $`h\le k+4`$ NOTs charge at most

```math
 u'+h b'+P(P+1)+(h+1)(16N+4(k+3))+128N\,2^h+h.              \qquad (8)
```

The grid removes the previous NOTs. It installs the ordered comparison flags with the last leaf testing acceptance above the largest negative level too. In particular the construction permits the joint constant-substitution test of SPREAD. Use $`H_g=8N`$ to include the full spread guarantee.

With the reviewed width-seven source this costs $`O(P^6\ell)\le P^8`$, with at most $`\lceil\ell\rceil-13`$ NOTs. For a hypothetical source with $N=o(P)$ the final word count is still $o(P)$. The same cap conclusion requires (8) to fit. For instance $`s\le P^8/(2(k+5))`$ suffices eventually. With only $`s\le P^8`$ the bound can be $`O(P^8\ell)`$, a change in the cap. No conclusion about all minimizing implementations follows.
