# Separate preprocessing still leaves exponentially many choices

RED · Extension of [the two observations](squares.md) · [Lean](Transfer.lean) · [Checks](separate.py)

**Question.** Could a new shared lift simply print all missing features of the summand? Give the transfer even more. Before selecting a joint affine formula, supply arbitrary, possibly nonlinear features of the vertex alone and of the summand point alone. There is no limit on either length. This can include a selected preimage in any shared domain, as long as the same choice serves all vertices at that point.

For either direction on $m=4n$ layers, any list of $L$ whole-vector affine formulas acting on those inputs and the source lift still satisfies

```math
L^2\,3^n\ge 4^n
```

under total absolute output error strictly below $1/2$. Guards can see both inputs. This counts joint formulas even through intermediate representations as in [the model](squares.md#what-is-priced). It does not allow an unpriced joint feature depending on both arguments. In particular, we do not charge an affine function of a **separate** feature as though it were affine in the original parameter.

## Two independently varying arguments

Use row bits $`x_i`$ and column bits $`y_i`$ in group $i$. Write $d=0$ for $U$ to $V$, and $d=1$ for $V$ to $U$. In the order $(b,u,v,w,s,t)$ take outer and inner letters

```math
o_i=(1,0,0,0,y_i,d y_i),\qquad j_i=(x_i,0,d,0,1-d,0).
```

The four letters are $`o_i,j_i,j_i,o_i`$. All source switches vanish. Destination switches are $`y_i,x_i,x_i,y_i`$. Hence the signed middle state must be $`(-1)^{x_i+y_i}`$. Each source arc coordinate is constant, a row function or a column function. The same additive decomposition holds after the affine matching conversion. The vertex $`p_x`$ depends only on $x$ and the box endpoint $`a_y`$ only on $y$.

Use the earlier [unit-gap direction](squares.md#one-fixed-column-in-each-direction), replacing the final negative coefficient by $2t-1$ to handle variable $t$. All four bits $b,v,s,t$ are forced up to total mass $`\epsilon`$ of erroneous paths. Every successful formula $c$ must therefore have

```math
(-1)^{x_i+y_i}\big(A_{c,i}(x)+B_{c,i}(y)\big)>0
```

for all $i$. The two functions come from applying the signed state reading to the affine formula, splitting its inputs by side. All row and column features are already included.

## Collision count

Choose one successful color $c$ at each pair $(x,y)$. If the same color serves the four corners of two rows and two columns, no coordinate can change on both sides. Otherwise in that coordinate the signs alternate, contradicting equality of diagonal sums.

Let $`N=2^n`$ and $`d_{yc}`$ count rows of color $c$ in column $y$. By Cauchy,

```math
N^4=\left(\sum_{y,c}d_{yc}\right)^2\le NL\sum_{y,c}d_{yc}^2.
```

The sum of squares counts ordered row pairs with a column and a common color. Encode such a record by the color, the first row, and one of three symbols per position. Store the column bit where the two rows agree, and a marker where they differ. This recovers both rows. On differing positions the column is forced by the two rows and color, by the four-corner test. Thus there are at most $`L6^n`$ records. Cancellation gives the stated bound.

**Finite obstruction to reusing the earlier capacity.** The two-pair sign problem permits ten entries with the new features. Order words by integers $0,1,2,3$, with the low bit first. The four row outputs $(0,0),(-2,0),(0,-2),(-2,2)$ and four column outputs $(1,1),(-1,1),(1,-1),(3,-1)$ give both exact products on ten cells by addition. Every eleven-cell set violates the four-corner test. The earlier capacity of nine assumed raw affine inputs. The ten-entry example is for the necessary sign readings only.


## What survives adding the same summand

Append the same lifted compact polytope $Q$ to both receiving graphs by direct product. The new pair is $A+Q$ and $(P+A)+Q$. All original maximizing labels combine freely with every maximizing $Q$ label for each signed direction, since scores add. Both exact circuits copy the extra factor. Include its own inequality and encoding costs once per product, and a wire per copied coordinate. The following bounds even permit distributing the final output differently between the two factors.

* **A menu of extra points.** For each column $y$, suppose $T$ lifted points of $Q$ suffice to include a maximizer of each of the $N$ test directions as the row varies. Use the appropriate point on input. The score on the added factor cannot improve, so an error at most $`\epsilon`$ on the **sum** still forces the destination signs. Refine the color by the chosen menu index. At fixed index the extra input, including any feature of the enlarged summand point, depends only on $y$. Hence $`(LT)^2 3^n\ge4^n`$. Taking a lift of every vertex always works. For any polytope supported in the two segment axes per layer, all those prices depend only on $y$, so $T=1$ at any size. A box here needs just $4m$ inequalities. For general $Q$ the menu bound may be vacuous.
* **Separate added blocks.** If $Q$ itself is presented as a product across the inner and outer layers, choose its support points separately on those two sets. Source features then split by side and $T=1$ in the counting argument, provided extra preprocessing continues to split. This includes an added copy of $P$ in the product of block simplices. In fact $`p_x`$ itself maximizes the test direction on $P$. A feature depending jointly on $`p_x+a_y`$ would violate this split.
* **Retaining the original observation.** If the original projected component must itself be recovered within the error bound, fix any added input point throughout. Now $T=1$ regardless of $Q$. In particular exact preservation of each individual maximizing label at the zero objective includes the tested inputs. This is stronger than merely preserving the summed projection.

For $Q=P$ the distinction is decisive. For the enlarged summand $A+P$ choose the entire destination flow polytope as a common domain. Send its point unchanged to the first destination factor and put the translated vertex into the second copy of $P$. The result is exactly the desired translation with linear common inequality cost. This **exchanges which copy realizes the vertex**. It neither converts a supplied source point without joint information nor preserves original labels separately. Even a common lift serving both destinations is cheap here, by using the synchronized network as the domain.

## Prior result for the sign comparison

[Ambainis, Theorem 1, p. 4](https://arxiv.org/pdf/2608.16439v1#page=4) reports the classical winning probability in $n$ independent CHSH questions with all answers required correct is at most $`((1+\sqrt5)/4)^n`$. The inputs are independent uniform bit strings and the two binary answers in each coordinate must sum modulo two to $`x_i y_i`$. The known two-question value $10/16$ is also noted on p. 2. This is an external preprint comparison (`arXiv:2608.16439v1`, 17 August 2026, unreviewed here). Only the following refinement uses its upper bound.

At a successful entry, $A+B$ differs from $`1-2x_i-2y_i+4x_i y_i`$ by at most $`2\epsilon`$. Put $`u=(A+2x_i-1)/4`$ and $`v=(B+2y_i)/4`$. For a shared uniform shift $r$ on $[0,1)$, use the parities of $`\lfloor u+r\rfloor`$ and $`\lceil v-r\rceil`$. Their unrounded sum is within $`\epsilon/2`$ of $`x_i y_i`$. The integer sum equals $`x_i y_i`$ with probability at least $`1-\epsilon/2`$, since the fractional part of $u+r$ is uniform. Use independent shifts across coordinates. For any one color the two answer functions are local, even off that color's cells. Average over the shifts and apply the cited bound for each fixed shift. Summing over colors gives the **conditional** improvement at small error

```math
L\ge\left(\frac{4(1-\epsilon/2)}{1+\sqrt5}\right)^n.
```

At zero error no random shifts are needed. The four-corner proof stays exponential up to $1/2$ and depends on none of these external claims. No optimal rate for actual transfers is inferred.

## Verification

[Transfer.lean](Transfer.lean) proves the strict-sign count from separate real functions, including the four-corner contradiction, injection and Cauchy step. It does not assume a limit on feature dimensions. It leaves the flow reduction, factor observations and optional prior comparison to the hand arguments. Lean 4.19.0 reported only standard axioms. Replay from the repository root with the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Transfer.lean")
python3 -B "$d/separate.py"
```

[The finite check](separate.py) covers 2,048 signed loss and product-factor tests, representative collision codes through five positions and the two small capacities. This is author verification only.
