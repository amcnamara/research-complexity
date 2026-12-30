# A full slack matrix inside the residual

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author result.** Keep the notation of [the mask obstruction](residual.md) at `ca2057a07f736ae5012ab3d0a5099e13fdf89b93`. Take $`k\ge3`$, $`r=m/k`$ and $`m\gt3`$. In the active body $`M_k`$ fix two positions per left block and three positions in **one** right block to zero. Call this face $N$. In the tables one can delete the fixed positions and restore them deterministically. Thus the left blocks now have size $`k-2`$, and the right blocks still have size $k$ except for one of size $`k-3`$. An empty block carries only the empty word. Equivalently one may drop it.

**For every** nonnegative factorization $`S=BC+DU`$ on all vertices, the rows of $U$ restricted to the vertices of $N$ generate its entire facet slack matrix by nonnegative combinations. In particular

```math
 R\ge\mathrm{xc}(N).                                                      \qquad (1)
```

This is a rank comparison with an ordinary minimum, with a loss of two left positions per block and three right positions in total. All remaining mixed positions, all labels and all fractional vertices of this smaller active body coexist in the comparison. No rows need to be appended to $U$. The size reduction matters. The conclusion does not identify $`\mathrm{xc}(N)`$ with $`\mathrm{xc}(M_k)`$.

## 1. An auxiliary face containing four special assignments per label

Call the positions free in $N$ ordinary bits. Name the two other bits in each left block $`a_0,a_1`$ and the three in the chosen right block $`z_0,z_1,w`$. Fix an orientation $`i\in\{0,1\}`$ and a pair $`y_0,y_1\in\{0,1\}`$. For each ordinary left bit $X$ write $`u=X\oplus i`$. All the following conditions are imposed successively by equations on the displayed expectations. Every expression uses only singles, constants and opposite products. Require zero expectation of each indicated nonnegative quantity. Nonnegativity after an earlier equality needs to hold only on the earlier face. Each step therefore selects a face of $`M_k`$ and includes $N$.

1. In each left block impose $`a_t=z_t`$ for $`t=0,1`$ through the mismatch $`a_t+z_t-2a_tz_t`$. Impose $`a_0z_1=0`$. In the chosen right block $`s=z_0+z_1`$ is now binary. The corresponding left bits are exclusive in every table by full marginal consistency.
2. Impose $`w(1-a_0-a_1)=0`$ across the chosen right block and one left block. Now $`w\le s`$. For each ordinary left literal require zero for the expression

```math
 u(z_0+z_1)+w-2uw .
```

It vanishes at $`s=0`$ and equals the mismatch of $u$ and $w$ at $`s=1`$. Thus in the chosen table for every left block, if $`z_t=1`$ and $`w=x`$, its ordinary left bits all equal $`x\oplus i`$.
3. In every opposite table impose $`a_t[Y\ne y_t]=0`$ for each ordinary right bit $Y$. For tag $t$, meaning $`a_t=1`$, all its ordinary right bits equal $`y_t`$.

Let $`P_{xt}`$ denote the special pair of whole bank words just specified with $`w=x`$, $`z_t=1`$, $`z_{1-t}=0`$ and the left copies. The resulting face is the convex hull of $N$ and those four atoms at each label.

**Verification on fractional tables.** Fix any label, working with mass before normalization. Write $`\lambda_{xt}`$ for the mass of $`w=x,z_t=1`$ in the chosen right marginal. The chosen table of each left block forces exactly that mass of the corresponding special left pattern. This is a statement about the full pattern, including the tag. There is at least one ordinary left bit per block, so $x$ is determined on a tagged pattern. In **every** other right block the entire right pattern for a tag is determined by step 3. Thus every pair table contains precisely the specified tagged masses and no other tagged entries. Removing them leaves nonnegative tables with identical remaining pattern marginals at all copies, since the same four word pairs were removed with the same masses. All flags and $w$ in the rest are zero. Normalizing a nonzero remainder gives a point of $N$ on that label. The converse follows from the equations. This is why tagging only on the left suffices here.

## 2. Extending any valid slack while killing its ordinary cell coefficients

Let $F$ be a valid nonnegative affine reading on $N$. By convention extend the same formula using only ordinary positions. At a binary atom of label $j$ it has the form

```math
 F_j(X,Y)=\alpha_j+\beta_j^\top X+\gamma_j^\top Y+X^\top W Y,
```

with the **same** $W$ at every label. Write $`c^j_{xt}=F_j(P_{xt})`$ and $`\delta=c^j_{11}-c^j_{10}-c^j_{01}+c^j_{00}`$. The latter is independent of $j$ because the singles cancel and the word choices are common. At this label subtract the reading

```math
 c^j_{00}z_0+c^j_{01}z_1+(c^j_{10}-c^j_{00})w+\delta a_1w .              \qquad (2)
```

Use any one left block in the last term. After summation these are visible selector-bank entries and a common mixed term. The correction equals the special value on each special atom and vanishes on $N$. Hence the corrected affine reading is nonnegative on the auxiliary face and zero on all its special atoms.

Add a sufficiently large nonnegative multiple of a slack exposing the auxiliary face. This extends the corrected reading to a tight valid slack on $`M_k`$ without changing any values on that face. Indeed the face is a face of a polytope, and there are finitely many vertices off it with strictly positive exposing slack. By the fixed factorization and LP duality the extended row has a nonnegative representation using $C$ and $U$.

First take $`i=0`$, $`y_t=t`$. At any label and any ordinary pair, all four choices of bit values occur at special zeros. Every coefficient of every ordinary pair cell is therefore zero. On $N$ any remaining cell reduces to zero, a single-label literal or the label mass. For instance, the cell $`a_0=z_1=0`$ gives the label mass and need not occur at any special zero. It is important to account for this possibility even when $F$ has minimum zero globally.

## 3. The same residual factors supply all the remaining rows

A private literal is a selector times the indicator of one specified ordinary bit value. It is visible and nonnegative on $N$. Repeat the extension of Section 2 **for this literal**, choosing the auxiliary face anew but keeping $N$, the original factorization and its vertex section fixed.

* For a left bit with desired value $l$ take $`i=l`$ and $`y_t=t`$. At the target label, any cell meeting $N$ that could contribute must require this bit to equal $l$. Otherwise there is a frozen binary atom in that cell with the literal zero. At $`x=0`$ both tags have the desired left value, the bit $w$ is zero and each $`z_t`$ is zero at one tag. Every ordinary right bit takes both values across the two tags. Thus even a cell requiring the desired bit and any compatible right bit is positive at a special zero.
* For a right bit with desired value $l$ take $`i=0`$ and $`y_0=y_1=l`$. Again the cell would have to require that value. Every ordinary left bit can take either value by choosing $x$, and either left anchor can be zero by choosing the other tag. Each such cell meets a special zero.

All cells meeting $N$ at other labels already meet a frozen zero of this literal. Thus the restricted $U$ alone generates each literal on all vertices of $N$. Complementary literals sum to the label mass. Substitute these nonnegative combinations into Section 2. This proves the assertion for all valid readings, hence (1). In particular, this argument uses a single collection of residual rows despite allowing different exposing slacks and different dual coefficients.

## 4. Consequences and verification

The upper target $`R\le q-4pd+o(pd)`$ would require $`q-\mathrm{xc}(N)\ge4pd-o(pd)`$. This is a necessary gap between two **ordinary** optima. For example if $`k\ge6`$ and $`r\ge2`$, $N$ also has a face with $`r-1`$ blocks of size $`k-2`$ on each side by freezing additional bits. Thus (1) includes an unbounded ordinary block family even along sequences with $`r`$ fixed above one. No Lipschitz estimate for the cost of restoring the deleted bits follows from the table description.

[Flags.lean](Flags.lean) verifies the gate, price correction, marginal subtraction and simultaneous conic substitution. The gate uses no axioms and the remaining statements use only `propext`, `Classical.choice` and `Quot.sound`. [flags.py](flags.py) checks all eight allowed local states, the five types of surviving cells in Section 2, both literal constructions, 20,000 price identities and 648 mixtures of tagged masses with fractional odd cycles at block size four. The face, visibility and ordinary rank deductions are hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-joint-residual
python3 -B "$d"/flags.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Flags.lean")
node graph/github_math.cjs "$d"/flags.md
```
