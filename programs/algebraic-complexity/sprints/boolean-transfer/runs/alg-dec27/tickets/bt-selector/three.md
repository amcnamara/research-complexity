# Three branches still cost the joint rank minus one

This extension is separate from the [two-evaluation proof and the prescribed highest layer](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.md).

## Statement

Take three fixed settings of the selector inputs, for example $00,01,10$. At setting $i$ let the required output on **every** data vector $x$ be $`f_i(A_i x+c_i)`$, with $`A_i`$ onto and $`f_i`$ of odd weight on its own space. The circuit can do anything at other settings, including $11$. In the binary AND model with all affine operations, constants and reuse free, the gate count $g$ satisfies

```math
 g\ \ge\ D-1,\qquad
 D=\dim(R_0+R_1+R_2),\qquad R_i=\mathrm{row}(A_i).
 \qquad (5)
```

The rows may overlap. For three disjoint blocks of positive lengths $`n_i`$ this is $`\sum_i n_i-1`$. This bound is sharp as a guarantee. For instance take products $`P_i`$ of the data bits in the respective blocks. Use $`\sum_i(n_i-1)`$ gates and two further gates for $`P_0+s(P_0+P_1)+t(P_0+P_2)`$, indexing by $00,10,01$. The value at $11$ is chosen by that construction. The lower bound applies to every completion. It need not be the exact minimum for every choice of the three functions or for a prescribed fourth value.

The obstruction reported for [products of three translates](pair.md#consequence-for-a-prescribed-highest-layer) is real. Here the extra information used is oddness on each projected data image. Even under that hypothesis a single affine restriction for every AND, as in the supervisor's original two-branch proof, can stall. The repair is to **retain and pay for gates depending only on variables common to all three branches**.

## A state for the proof

Specialize the selectors in the same circuit at the three promised settings. Treat all computations in topological order. We maintain the following description, using only bits.

* Data coordinates split as $`(z,v)\in Z\oplus V`$. Write $`c=\dim Z`$. Branch $i$ is a function of $z$ and a list of independent linear measurements of $v$ with span $`W_i\subseteq V^*`$. It accepts an odd number of points on that product of coordinate spaces, counting projected points without multiplicity. We always arrange $`W_0\cap W_1\cap W_2=0`$. The current joint rank is
```math
 d=c+\dim(W_0+W_1+W_2).
 \qquad (6)
```
* Of the original gates processed so far, $k$ have been kept. In **each** branch there is a circuit of $k$ gates on $z$ only. Let $`H_i`$ be the linear span of its available wires including one and the coordinates of $z$. We permit different affine combinations in each branch. A processed wire, including any input, is represented in branch $i$ by
```math
 u(v)+h_i(z),\qquad u\in V^*,\quad h_i\in H_i ,
 \qquad (7)
```
  where the slope $u$ is identical in all three branches. Thus the ports of the next AND, and eventually the output, also have this form. The later unprocessed gates still use their original connections.

At initialization take the intersection of all three row spaces as the coordinates of $z$ and complete a basis of the data dual. Decomposing each row space in this basis gives the claimed $`W_i`$. The offsets and changes of basis are bijections on the individual image coordinates, so the odd weights are preserved. We start with $k=0$ and $d=D$.

The split can be renewed whenever the residual intersection grows. Choose a basis of the new intersection among the remaining data forms, realize it as additional coordinates of $z$ and complete by other data forms. Here choosing a basis means taking linear combinations if necessary. Each branch contains that same subspace. Re-expressing its projected input in these coordinates is invertible on the projection, and (6) stays unchanged. The old circuits on the smaller $Z$ still work, with the added bits free. The common slopes in (7) on the new residual coordinates stay identical.

## An allowed cut

Take $`u\ne0`$ and a wire form $`L_i=u(v)+h_i(z)`$ as in (7). We can fix it to a bit $`b_i`$ in branch $i$, keeping the same residual vector space in all branches. Choose $e$ with $`u(e)=1`$ and substitute

```math
 v=v'+e\big(b_i+h_i(z)\big),\qquad v'\in\ker u .
 \qquad (8)
```

This substitution can be nonlinear in $z$. It is an operation on the three separate computations in the proof. It requires no interpolation by a single affine map of the original inputs. Every wire (7) keeps its common residual slope restricted to $`\ker u`$. The offset changes by a **constant multiple** of $`b_i+h_i`$, so it stays in $`H_i`$ with no gate. The stored gates do not change.

Use as new measurements a basis of the restrictions of $`W_i`$ to $`\ker u`$. For each fixed $z$, these measurements parametrize exactly the old image points satisfying the cut, in the following sense.

* If $`u\notin W_i`$, the image is unchanged. Each old point has preimages on both sides of the cut. The new independent measurements give a bijection to that old image for each $z$.
* If $`u\in W_i`$, one dimension is lost in that branch. At fixed $z$ the old image coordinates now range over the side prescribed by $`b_i+h_i(z)`$. Again the new measurements parametrize this smaller image bijectively.

Indeed the new image map is an offset depending only on $z$ plus the original measurement map on $`\ker u`$. Factoring the latter through a basis of its rows gives exactly the stated bijections. The joint dimension in (6) falls by at most one, because the restriction map on all rows has kernel spanned by $u$.

In the first case either bit is allowed. In the second, sum $`L_i`$ over the odd set of accepted projected inputs, now including their $z$ coordinates. The bit obtained is the unique $`b_i`$ preserving oddness. This works for any offset function of $z$. It only uses the parity of the two parts of an odd set. For two such forms and their sum the preferred bits add whenever both slopes are in the same branch space.

## Eliminate or keep one gate

Let $`A_i,B_i`$ here denote the two current ports, with residual slopes $a,b$. Use their rank on $V$, after moving the full common intersection into $Z$.

**Rank zero.** Both ports are in $`H_i`$. Append their AND to each stored circuit and increase $k$ by one. No dimension is lost.

**Rank one.** Choose a port with nonzero slope. Fix it by (8) to an allowed bit, independently for each branch. The other port now has zero residual slope, so the product is a branch-specific constant times a member of $`H_i`$. It is available for free in that branch. Keeping identical coefficients on stored wires would have been an unnecessary restriction.

**Rank two.** For each of $`a,b,a+b`$ consider the branches whose $`W_i`$ contains it. No direction belongs to all three. For a constant choice to fail, at least two branches must give conflicting preferred values. If all three directions fail, each belongs to exactly two spaces, giving six incidences. Each space meets the plane in zero, one or three nonzero directions. Hence the counts must be $3,3,0$. In the two full spaces the preferred values are linear on the plane of port combinations. They agree on a nonzero direction because their difference is a functional on a plane. This contradicts failure.

Thus fix one of $`A_i,B_i,A_i+B_i`$ to **the same** allowed constant in all branches. The gate becomes a common constant times the other port or, in the sum case, $`(1+b_*)A_i`$ with $`b_*`$ the chosen bit. After (8) this has form (7), including agreement of residual slopes. Discard the gate and renew the split as described above.

**Accounting at the end.** The output still has form (7). Its residual slope belongs to every $`W_i`$ because the function factors through the corresponding measurements. Their intersection is zero. The output is therefore independent of $v$. If any $`W_i`$ were nonzero, the accepted projected points of that branch would occur with even multiplicity over the residual coordinates, contrary to the invariant. Thus $d=c$ at the end. Each final branch has odd weight on $c$ coordinates and is computed by its own $k$ stored ANDs with an affine output. In particular $`c\le k+1`$. One proof starts at the affine output in input and gate placeholders and replaces each placeholder backwards by a product of two affine forms. Multilinearity in the replaced bit before each replacement bounds each degree increase by one. The full monomial coefficient is the parity of the truth table.

Exactly $g-k$ steps discarded a gate, each at dimension cost at most one. Hence $`D\le(g-k)+c\le g+1`$. This charges each original gate once, even with fan-out. The bookkeeping used three separate restricted circuits to lower-bound the cost of **one** common original circuit.

## Where the original step fails

Here is a reachable obstruction starting with three disjoint odd branches. At the three addresses $`(s,t)=(0,0),(1,0),(0,1)`$, select a triple of bits $`(x_i,y_i,z_i)`$ with $i=s+2t$. Write $X,Y,Z'$ for the selected bits. The required function is

```math
 (1+X+t)(1+Y+s)Z'.
```

Each projected branch accepts the unique point $`(t,s,1)`$. Compute $X,Y$ first by two gates per selection as in the sharpness example. Use the following expansion, valid at the three addresses because $st=0$.

```math
 \big(XY+(1+t)Y+(1+s)X+1+s+t\big)Z' .
```

Take $XY$ as the fifth gate. This expanded implementation is used to test the elimination rule. It costs ten gates, whereas the factored one costs eight. In the first four gates impose $`x_0=x_1=x_2`$ and $`y_0=y_1=y_2`$ by setting the respective differences in the selection gates to zero. All these restrictions preserve each projected image. The two common bits are now $x,y$, with three separate $`z_i`$ remaining.

No single affine data equation retaining odd images at all three addresses makes the fifth gate $xy$ jointly affine. If it involves a $z$ coordinate, both $x,y$ remain free on a fixed branch and the product remains quadratic. Otherwise it fixes one of $`x,y,x+y`$. Its bit must match the values on the three projected points. For each possible form these bits vary with the address. Yet on the cut the slope of $xy$ along the remaining line is that bit for the first two forms, and its complement for the sum form. An affine replacement on data and selectors requires the same slope at all three addresses. The contradiction holds even for arbitrary right sides on the three addresses. This is an obstruction to that step after legal choices, without ruling out better choices earlier.

In the proof of (5), $x,y$ have already moved into $Z$ and this gate is kept. The two correction products there can be kept too. For the factored implementation just the one gate on $x,y$ suffices at this stage. The subsequent two cuts tying the three $`z_i`$ promote one more coordinate, and the final multiplication is kept. The count for the factored implementation is six cuts and two kept gates, as required.

## Boundary at four branches

The rank-two argument uses the number three. For four spaces with zero full intersection, three can contain a plane and vote at the three points above, while the fourth misses that plane. No nonzero combination has a common bit. One can include a separate private coordinate in each branch, using point indicators, so dropping any branch loses joint rank. Thus the specific elimination rule cannot continue unchanged. This is no counterexample to the numerical lower bound for four branches.

The [test script](three.py) lists all eleven possible voting patterns of a branch on a plane, including the pattern with no constraint. Requiring zero full intersection gives 811 ordered triples, all successful, and 11,265 ordered quadruples, of which 912 fail. Of the failing quadruples 96 have one full plane, 720 have two and 96 have three. It checks all 1,536 promised inputs in the reachable example and all 248 candidate cuts, including the 179 preserving the projected points. In 3,840 seeded transitions it checks the residual wires, the projected truth tables and the joint dimension directly. These include 1,805 cuts with nonlinear offsets and 593 with a growing common intersection.

[Three.lean](Three.lean) checks the preferred-value identity for arbitrary bit functions on an odd set and the three-space plane argument. At Lean 4.19.0 and the [same mathlib and settings as the pair proof](pair.md#checks), `ThreeBranches.preferred` and `ThreeBranches.plane` both report `propext`, `Classical.choice` and `Quot.sound`. The invariant, substitutions, terminal accounting and applications are hand arguments.
