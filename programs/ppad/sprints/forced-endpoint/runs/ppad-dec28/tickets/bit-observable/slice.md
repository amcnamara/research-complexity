# Which independent bits survive a fixed successor?

For a fixed successor $S$, vary one Boolean parameter per predecessor record, independently. The forced colour on any fully promised product is a **one-variable decision list**. Conversely every such list occurs at locality two with one independent printed table bit per test, a fixed successor, and just a single path. Thus the obstruction to XOR for two such predecessor bits is exact. Two successor bits instead can give XOR with fixed $P$.

More generally, even if all predecessor names and tables may vary with holes in the promise, each fixed successor admits a polynomial-size circuit on its slice. The number of possible ends of the source path is at most

```math
R-1,\qquad R=\sum_{j=0}^{\min(K,m)}\binom mj.
```

The [constant-colour example](positions.md) shows that the order of this bound cannot be improved at fixed locality, even if the cheapest completion uses no gates. All statements concern the [mutual-edge and source convention](../../../../../../CONTROL.md). None of the slice bounds pays for hardwiring a different circuit for each possible successor.

## Upper bounds from the first failure

For fixed $S$ let $`v_0=s`$ and $`v_{i+1}=S(v_i)`$, ignoring $P$. For each valid source instance, write $t$ for the first index such that $`P(v_{t+1})\ne v_t`$. It exists. The preceding edges form a path which cannot repeat, since each vertex has at most one predecessor and the source has none. Also $`t\ge1`$ by validity. Thus $`v_t`$ is an endpoint other than the source. On the promise its first bit is the required answer, regardless of other components.

**One record per test.** For each possible word in each predecessor record take its earliest failed equality in this sequence, if any. Associate the colour of the corresponding $`v_t`$ to that test. Sort tests by time, breaking ties arbitrarily since simultaneous failures give the same colour. The first equality of a printed record to its tested word supplies the answer, with an arbitrary default. This is a decision list on record values. Each record-word pair appears at most once. Invalid, mixed and missing inputs require no answers. No promise test is used.

In the [ordered format](stronger.md#printed-bits), with $B$ bits per record, there are at most $`m2^B`$ tests and a circuit of at most $`m(B+4\cdot 2^B)`$ gates on this slice. For each record generate bit complements once, then all prefix indicators with fewer than $`2^{B+1}`$ AND gates. Fold the list backwards using OR with the indicator for a one output and AND with its complement for a zero output. This is polynomial for fixed $K$. The list is nonuniform, with no estimate for selecting it from the printed $S$. A union of any polynomial number of such slices at a length is still easy by testing the successor words and combining the corresponding circuits.

This is compatible with the [one-way result for unary maps](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md). A message about the predecessor there must work for all successors. The entire list here can change when the successor does.

**Two groups.** If the records split into two groups depending separately on independent choices $x$ and $y$, the earliest failure anywhere on a nonempty promised rectangle gives a constant row or a constant column. Indeed the failure is in one group, so it persists over the opposite coordinate. A still earlier failure anywhere would contradict minimality. This also applies on every subrectangle and excludes both XOR and its complement. [Slice.lean](Slice.lean) proves this assertion from the success of both groups before the first failure and their joint failure test at it.

**One bit per record.** With a single independent variable per varying record, each test becomes constant or a literal. One may also allow several records to depend on the same variable. Delete false tests, truncate at a true test and simplify later occurrences of a variable by its known value after its first test fails. This gives an ordered list with distinct variables. With $`d\ge1`$ essential variables its cost is exactly $`d-1`$ binary AND/OR gates with free edge signs. Remove inessential final tests, use the last literal directly and fold the others as above. Every remaining variable matters because all previous tests can be made to fail, and the suffix can differ from the current output. Connectivity supplies the lower bound.

This is the familiar nested form on essential variables, as in [Servedio, Section 2.4, Definition 2 and the following equivalence](https://www1.cs.columbia.edu/~rocco/Public/colt99.pdf#page=3). See also [*Decision lists and related Boolean functions*](https://doi.org/10.1016/S0304-3975%2801%2900003-2) on partial Boolean functions. The latter was checked at abstract level. The [search scope](comparison.md#comparisons-and-scope) applies. An additional query for this DOI found two incoming S2AG matches and no indexed references. I found no direct comparison deriving this exact product statement for the endpoint bit. Priority remains open.

## Rank bound for the number of possible failures

Let $`t_1\lt\cdots\lt t_r`$ be the possible first failures among all valid sources for this $S$, and choose a predecessor $`P^i`$ witnessing each. Assume $`r\ge1`$. Lift a vertex $y$ to the vector $`\phi(y)`$ of its square-free monomials through degree $K$ over $`\mathbb F_2`$, including the constant. Each predecessor record is linear on this vector. Indeed, expand a truth table by its satisfying assignments as products of at most $K$ signed literals, using $`1+y_j`$ for a negation. Repeated factors reduce using $`y_j^2=y_j`$.

The following $`r+1`$ vectors are linearly independent.

```math
\phi(s),\quad \phi(v_1),\quad
\phi(v_{t_1+1}),\ldots,\phi(v_{t_{r-1}+1}).
```

The first two are independent by the constant and a coordinate distinguishing $`v_1`$ from $s$. For $`i\lt r`$, the linear map $`P^i-P^r`$ on features annihilates both initial vectors by source validity and every earlier listed feature by success on those edges. It is nonzero on $`\phi(v_{t_i+1})`$. This proves independence by taking the last nonzero coefficient of a dependence. The dimension is $R$, proving the claim. [Slice.lean](Slice.lean) formalizes this linear argument. For its initial two alternatives, add to the reference a fixed nonzero vector multiplied by the constant feature and then by the distinguishing coordinate, respectively. Those two auxiliary maps need only be linear.

## Converse with every test a raw printed bit

A list has $n$ tests in order. Test $i$ stops with colour $`b_i`$ if $`x_i=a_i`$ and the default colour is $`b_{n+1}`$. Choose increasing positive times $`t_1,\ldots,t_{n+1}`$ by taking each next time as early as possible with parity $`b_i`$. Put $`L=t_{n+1}\le2(n+1)`$. Positions without a test are unconditional.

Use three blocks $`U_j,Z_j,W_j`$ for $`1\le j\le L`$ and one extra coordinate $`H_i`$ per test with $`a_i=1`$. Put $`Z_L`$ first as the colour. Let $`U_0=1`$, $`Z_0=0`$ denote constants, and out-of-range positive indices of $U$ be zero. Use the following successor everywhere.

```math
S_{U_j}=U_{j-1},\qquad S_{Z_j}=\neg Z_{j-1},\qquad
S_{W_j}=\neg U_j,\qquad S_{H_i}=H_i .
```

Let $`d_j=1`$ except at $`j=t_i`$ with $`a_i=0`$, where $`d_j=x_i`$. The predecessor is

```math
\begin{aligned}
P_{U_j}&=d_j\,U_j U_{j+1},\qquad
P_{Z_j}=Z_j\oplus W_j,\\[0pt]
P_{W_j}&=U_2\land\neg U_{j+2},\qquad
P_{H_i}=x_i\, U_{t_i+1}\land\neg H_i .
\end{aligned}
```

The $`x_i`$ are constants of the printed tables, each appearing in exactly one entry of exactly one record, namely the 11 entry on the first type of test or the 10 entry on the second. The other arguments are vertex bits. Thus locality is at most two and the product is a subcube of printed descriptions. There are at most $`7n+6`$ coordinates, with length $`O((n+1)\log(n+2))`$ including names. Padding to a power of two with constant zeros is harmless.

For $`0\le t\le L`$ define $`v_t`$ by

```math
U_j=[j\le t],\quad Z_j=\min(t,j)\bmod 2,\quad
W_j=[1\le t\le j],\quad H_i=0 .
```

Here $`v_0=s`$, $`P(s)=s`$ and $`S(v_t)=v_{t+1}`$ for $`t\lt L`$. To check **all** components impose $`P(S(v))=v`$.

* The last $U$ bit is zero. For $`j\lt L`$, $`U_j=d_j U_{j-1}U_j`$. Thus $U$ is a prefix of $t$ ones with $`t\lt L`$, with no triggered zero test up to and including $t$.
* The equation for $`H_i`$ is $`H_i=x_i U_{t_i}\land\neg H_i`$. It forces zero and forbids a triggered one test up to and including $t$.
* The $Z$ equations give $`Z_j=Z_{j-1}\oplus U_j`$, fixing the displayed parity uniquely. The $W$ equations read $`[1\le t\le j]`$ from the prefix after one successor step. This includes $L=1$.

Consequently the tails are exactly $`v_0,\ldots,v_{T-1}`$ for the first triggered time $T$ or the default time $L$ if none triggers. There is just one path, whose last vertex has the requested colour. In particular, every other component is isolated and all products are promised.

## Swapping the maps changes the answer

For an explicit obstruction to reversing this argument take $`(c,t,u,v,w)`$, two independent parameters $x,y$ and

```math
\begin{aligned}
S&=(t,\neg t,tx,ty,t\land\neg w),\\[0pt]
P&=(0,c,0,0,[u=v]\land w).
\end{aligned}
```

Each parameter occupies one printed successor truth bit. The fixed predecessor uses locality three. There is always a source edge to $`(0,1,0,0,0)`$. A tail requires $`c=u=v=0`$ and $`w=[tx=ty]\land t\land\neg w`$. Thus the only other possible tail is that blue head, and it has an edge to a red vertex exactly when $`x\ne y`$. This realizes XOR with no other edges.

## Replay and limits

Use the [replay setup](comparison.md#replay) with `Slice.lean`. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `independent`, `rank_bound` and `slice`. The passage from a graph to the first failure predicates and linear maps, the decision list construction and the full circuit costs are hand proofs.

Run `python3 -B "$here/lists.py"`. The [test](lists.py) reads printed locality-two maps and checks all mutual tails and their heads using packed vertex sets. It checks all input bits, signs and outputs for zero through two tests, and for three tests when $`L\le5`$. The graph counts are 2, 16, 128 and 320. The [other checks](sensitivity.py) verify the four XOR cases with three zero padding coordinates.

A route to superpolynomial cost by restricting to a fixed successor therefore fails, even allowing arbitrary dependencies between the printed predecessor records inside the promise. Any harder restriction must force the circuit to deal with many successors. The proof gives no bound on the cost of choosing a suitable list **as a function of the successor**.
