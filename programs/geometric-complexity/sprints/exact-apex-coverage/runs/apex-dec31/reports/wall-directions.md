# How many directions can the comparisons independent in value ignore?

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** On any selection of one open patch of each middle-layer apex wall in a single old linearity region, a polynomial-size exact continuation must gain at least

```math
                      \binom{k}{2}-O(\log^2 k)                         \qquad (1)
```

dimensions in the **values** of its wires modulo raw prices. This improves the local linear estimate in [boundary pairs (6)](boundary-pairs.md#a-local-bound-at-arbitrary-depth). The choices can change arbitrarily between patches. The estimate has no bound on depth, stage count, how many earlier comparisons feed each new comparison or how many different normals one comparison supplies.

For all labels, the stronger conclusion is about the raw directions of the selected comparisons. All but $`O(\log^2(t+2))`$ dimensions must occur among their input gaps, where $t$ counts only the comparisons dependent in value. This has content even when the number independent in value is very large. It does not improve the [general lower bound](strict.md) on total size.

## Patches and the common kernel

Use $`D=1+k(k+1)/2`$ and $`H_x=(1,-p(x))`$ with singleton bits and distinct pair products. One graph on all real prices has the raw coordinates and zero, arbitrary reuse and depth, with every physical binary addition and maximum charged once, including discarded and repeated uses. Require some nonpoint maximum face at all simple contacts $`H_x w=0`$ with all other gaps positive, excluding only proper within-wire equality cuts. No output is specified.

An initial graph is optional. Assume all its wires have the same fixed point slopes on all the chosen open patches. For example the [precision bank](../tickets/ac-build/repairs.md#one-region-for-the-whole-middle-layer) and any finite collection of two-coordinate subgraphs admit such a region for the labels of weight $`h=\lceil k/2\rceil`$. Use any further $g$ physical maxima and any additions.

On the selected patches in physical order select a comparison exactly when it increases rational column rank in the values modulo raw prices. Use any dense sample per open patch. Equality of functions on it extends by continuity. Express all input values via raw prices and earlier selected columns, obtaining a basis graph $B$ with $r$ comparisons as in [the ordered criterion](boundary-pairs.md). The other $`t=g-r`$ comparisons each give two slots. A slot is the chosen expression of that maximum minus the expression for one input. Both slots are nonnegative on the selected patches and at least one vanishes at every price there. The initial wires contribute just their fixed forms. No expressions are required to hold elsewhere.

Choose any consistent formal resolution of $B$ and let $E$ be the span of its $r$ input-gap rows in raw coordinates. Put $`V=E^\perp`$. For every $`v\in V`$, all basis wires translate by fixed increments under addition of $v$ at **any** price. Indeed at every maximum the two increments agree. The [translation argument](../tickets/ac-charge/suppliers.md) also applies to signed rational inputs. Consequently each slot has a fixed increment on $V$.

Let $`F(x)=H_x|_V`$, a vector in the dual of $V$. Then

```math
                 F(x)\text{ lies on one of at most }2t
                 \text{ fixed lines, or is zero}.                      \qquad (2)
```

To see this, restrict further to a generic open part of the chosen patch. If $B$ has a first bend there, its difference is proportional to $`H_x`$ with nonzero factor and annihilates $V$. Otherwise necessity in the ordered criterion gives a tight slot with nonzero slope on the patch. Indeed until the first such slope, dependent values have zero slope error relative to their expressions and the selected slopes agree with $B$. Thus the supplied graph could have no bend without such a slot. Its slope is a nonzero multiple of $`H_x`$, so its fixed increment on $V$ gives the line in (2) whenever $`F(x)\ne0`$. This step uses the actual contacts, even when several are available. The list contains no charge per price or per choice pattern.

## Quadratic vectors on few lines

Suppose a vector-valued multilinear polynomial of degree at most two on a Boolean cube takes values in the union of $p$ lines through zero and the origin. Put

```math
              L=1+\lceil\log_2(p+1)\rceil,\qquad B_p=1+4L(2L+1).
```

Its value span has dimension at most $`B_p`$. The order in the logarithm is sharp for this polynomial statement. For example the vector of all squarefree monomials of degrees zero through two on $a$ bits takes $`2^a`$ projectively distinct values spanning $`1+a(a+1)/2`$ dimensions.

**Pivots.** Use binary weights $`2^i`$ on variables and the sum of these weights on a monomial support. Evaluation on the Boolean cube is injective on multilinear polynomials by the triangular matrix of containment of subsets. Order the monomials by decreasing weight. Retain each coefficient vector outside the span of previously retained vectors. Their number is the dimension sought. For each retained support choose a scalar linear functional killing all heavier coefficients and nonzero on that coefficient. Its polynomial therefore has the indicated leading support.

**Incidences.** Fix a variable $i$. Subtract the value at bit zero from the value at bit one, with the other bits unchanged. The difference is affine in the remaining bits. Its linear part has as columns the coefficients of the pairs containing $i$. If its rank is $a$, varying just $a$ independent columns gives an injective affine copy of a binary $a$-cube. The differences all lie in at most $`(p+1)^2`$ spaces of dimension at most two, by taking the spans of two allowed lines, also allowing zero. Each such space meets the copy in at most four points. Its inverse image is affine of dimension at most two and projects injectively onto at most two coordinate axes. Thus $`2^a\le4(p+1)^2`$. The retained supports through $i$ number at most $`a+1\le2L+1`$, including a possible singleton.

**Disjoint supports.** Take a maximal disjoint collection of $m$ nonempty retained supports. Products of any $j$ distinct corresponding scalar polynomials are linearly independent as functions on the cube. Their leading supports after reducing repeated powers are the respective unions, all distinct. Indeed the weight of a union is at most the sum of the weights. The top choices attain equality by disjointness, and changing any choice strictly lowers that sum. The triangular argument applies again.

On the other hand, for $`j\ge1`$ a product is a homogeneous polynomial of degree $j$ in the vector value. On each line it is a constant times the $j$-th power of the line parameter, and it vanishes at zero. Hence $`\binom mj\le p`$ and $`2^m\le1+mp`$. This implies $`m\le2L`$. Otherwise $`2^{m-L}\ge2(m-L)\ge m`$ and $`2^m\ge m(p+1)\gt1+mp`$. At most $`2m`$ variables meet every nonempty retained support by maximality. The incidence bound and a possible constant give the claimed $`B_p`$.

In (2) the coordinates of $F$ have degree at most two. For all labels their span has dimension $`\dim V`$ since the empty, singleton and pair words already span the full price dual. Thus

```math
                 \dim E\ge D-B_{2t},\qquad r\ge\dim E .               \qquad (3)
```

This applies to any one patch per label with no initial graph. It also applies on any embedded cube on which the word coordinates are affine, with the left-hand deficiency measured in the span of those normals.

## Keeping almost the full middle-layer dimension

Here $`k\ge4`$, $`h=\lceil k/2\rceil`$, $`m=\lfloor k/2\rfloor`$ and $`N=\binom k2`$. Write $`b_x`$ for just the vector of pair products in $`\mathbb R^N`$. At weight $h$ the constant is the sum of all entries divided by $`\binom h2`$, and each bit is the sum of incident entries divided by $`h-1`$. Thus $`H_x=J b_x`$ for one injective linear map $J$.

Pair up $`2m`$ positions and in each pair choose exactly one bit. For odd $k$ keep the remaining bit on. On this $m$-cube, $F$ has degree at most two. For $U$ the span of its $`b_x`$ vectors, the map $`A:b\mapsto (Jb)|_V`$ therefore has rank at most $`B_{2t}`$ on $U$. We give the averaging detail that prevents losing a fixed fraction of the ambient dimension by using just one such cube.

Let $P$ be the average over all position permutations of the orthogonal projector onto $U$. Its entries at two pair indices depend only on intersection size. It acts by scalars on three mutually orthogonal spaces.

1. Constants on all pairs.
2. Vectors with entries $`c_i+c_j`$ for $`\sum_i c_i=0`$.
3. Vectors with all incident sums zero.

Indeed the matrix is a linear combination of identity, all ones and the Gram matrix of the unoriented vertex-edge incidence columns. On the vertex side the incidence product is $`(k-2)I+\mathbf1\mathbf1^\top`$, giving the three spaces and dimensions $`1,k-1,N-k`$.

Every scalar is at least $`1/8`$. To bound each, take the trace on that space **before** averaging and divide by its dimension. The trace is unchanged under permutation since the space is invariant.

* A single $`b_x`$ has squared cosine $`\binom h2/N\ge1/6`$ with the constant direction.
* For each paired $i,j$, average the difference of $`b_x`$ for the two choices over all choices in other pairs. Up to a common factor this gives the difference of the two incidence rows with weights one on paired neighbors and two on the possible leftover neighbor. It lies in $U$ and has cosine at least $`1/2`$ with the unweighted difference by the weight bounds. The $m$ unweighted differences are orthogonal, by the vertex-side product above. The second scalar is at least $`m/(4(k-1))\ge1/8`$.
* For each two groups take the alternating difference over their four choices. It has four nonzero entries, on the edges between those groups with alternating signs. These $`\binom m2`$ orthogonal vectors belong to $U$ and have zero incident sums. The third scalar is at least $`\binom m2/(N-k)\ge1/5`$.

Let $R$ project onto the row space of $A$. For each pairing, the trace of $R$ times the projector onto $U$ is at most the rank of $A$ on $U$. Indeed on $U$ the squared projection has eigenvalues in $`[0,1]`$ and kernel $`U\cap\ker A`$. Averaging now gives

```math
             \tfrac18\mathrm{rank}(A)\le\mathrm{tr}(RP)\le B_{2t}.
```

The image of $J$ has dimension $N$, and its intersection with $E$ is the image under $J$ of the kernel of $A$. We obtain $`r\ge\dim E\ge N-8B_{2t}`$, proving (1). In particular leaving a fixed positive fraction of these directions out of the basis requires $`2^{\Omega(k)}`$ dependent comparisons. The estimate allows a basis with large span. No superpolynomial bound for unrestricted coverage follows.

## Checks, comparison and limitations

Compared the [boundary pair result](boundary-pairs.md) at `cf27f53e7bed6f344096f1d4555bdf756d100ce0` with [BUILD's stage restriction](../tickets/ac-build/levels.md), [CHARGE's full projection](../tickets/ac-charge-pruning/counters.md) and [the earlier product argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/affine-fibers/bound.md) on `c63c0db70ac2c896ec94ceb1677568f07158b53d`. The stage restriction bounds a union of spaces after previous choices freeze. Here the fixed lines occur in the common kernel of an independent value basis before choices are fixed. The earlier product argument counts sums of leading exponents for matching polynomials. Here repeated powers collapse, so the disjoint supports and the separate incident bound matter. The degree-two and averaging arguments are supervisor candidates. No independent review or priority verdict.

[Lean](WallDirections.lean) checks the leading weight implication, triangular elimination step, matching and incidence arithmetic, a scalar trace implication and proportionality of two coordinates. Six Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The [exact tests](wall_directions.py) check 4,096 four-bit polynomial systems with and without lower terms and the three averaged projector eigenvalues for every size from four to ten. The projector test uses orthogonal sign characters of the pair choices and verifies that the resulting vectors span the tested cube rows. The polynomial argument, restriction to one patch, and general trace and cost deductions are written proofs.

All arguments retain exact generic contacts and arbitrarily small positive margins. The shift from [full boundary values](value-rank.md) to one patch per word is essential to the scope of (1). Accurate approximation cannot replace the missed patches. No cost is assumed for the residual intersection in exact subtraction. Shared predecessors, multiple available contacts, discarded wires and unrelated breaks are allowed. No class conclusion follows.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/wall_directions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/WallDirections.lean")
```
