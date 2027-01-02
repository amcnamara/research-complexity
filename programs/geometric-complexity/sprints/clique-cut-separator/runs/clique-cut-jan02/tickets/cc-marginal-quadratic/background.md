# Recovering several background weights with no missing edge

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · restricted candidate. This extends the earlier low-rank branch to high-rank inputs. Even a uniform background on **all** masks can coexist with a residual having positive weight on **every** edge. Subtracting the minimum pair entry can then turn a genuine example into a strict loser.

## A sufficient condition on the background arrays

On the [signed grid](../../../../MODEL.md) write $k=3r$, $`d=\binom k2`$, $`W=dJ`$, $`H=2^W-1`$, $`N=2dW`$. Write $L(Y)$ for the matrix with off-diagonal entries $`Y_{ij}`$ and diagonal entries $`\sum_{j\ne i}Y_{ij}/(r-1)`$. For a genuine array it is the unnormalized second moment of the label indicators. Fix a rank cap $h$.

Let $`U_1,\ldots,U_b`$ be fixed rational genuine arrays. Suppose that for each $j$ there are fixed rational matrices $`A_j,B_j`$ of size $`m_j\times k`$ with $`m_j\gt 2h`$, and a fixed invertible rational matrix $C$ of order $b$, satisfying

```math
                    A_j L(U_i) B_j^\top = C_{ji} I_{m_j}.          \qquad (1)
```

The resulting separator is sound on every corner. It accepts every encoding of

```math
       Y=\sum_{i=1}^b w_i U_i + R,\qquad w_i\ge0,\quad R\text{ genuine},
                   \qquad \mathrm{rank}\,L(R)\le h .              \qquad (2)
```

The weights and the law of $R$ need not be supplied or discrete. For polynomially many given backgrounds and polynomial-bit data for (1), the physical price is polynomial for $`h=O(\log k)`$ and quasipolynomial for polylogarithmic $h$. Only the [ordinary edge squares](fold.md) are shared. This is a statement on a restricted set of required corners. It does not require solving any decision problem for the availability of background arrays.

For a single known background with nonsingular second moment use its inverse on the left and the identity on the right. Here is a family with many weights. Take the constant array $U$ with all edges one, realized by the uniform law after scaling. Write $`a=(k-r)/(r-1)`$, so $`L(U)=a I+\mathbf1\mathbf1^\top`$. Fix $r-1$ pad labels $P$ and disjoint groups $G$ outside $P$. For each group take the background with unit mass on each $`P\cup\{i\}`$ for $`i\in G`$. Require $P$ and every group to have size at least $2h+2$. In each such set choose a reference label $c$. For the other labels take left rows $`e_i-e_c`$ and right rows $`e_i`$. The observed scalar on $P$ is $a$ times the uniform weight. On each $G$ it is this scalar plus the weight for $G$. This is (1) for up to $`1+\lfloor(2r+1)/(2h+2)\rfloor`$ independent weights. All layouts can be fixed in increasing order.

## Finding a repeated diagonal value

Each observed matrix in (1) applied to $Y$ is of the form $`D=sI+T`$ with $`s=(Cw)_j`$ and $`\mathrm{rank}\, T\le h`$. The residual can be nonsymmetric. Keep a common index set for rows and columns, initially all $`m=m_j`$ indices.

Choose the first nonzero off-diagonal entry $`D_{ij}`$ in a fixed order. Delete indices $i,j$ from both sides and on the surviving indices replace

```math
                    D_{uv}\ \longleftarrow D_{uv}-D_{uj}D_{iv}/D_{ij}.                       \qquad (3)
```

All three entries in the correction see only $T$. Thus $sI$ survives unchanged. Pivot row $i$ against column $j$ in $T$ alone. Eliminating that column and deleting the pivot row and column lowers rank by one, and restricting also away from row $j$ and column $i$ cannot increase rank. Equivalently in a factorization, subtracting the multiple of row $i$ makes each remaining row factor orthogonal to the old column factor at $j$. Eliminate one coordinate where that factor was nonzero.

Stop when off-diagonal entries vanish. After $t$ pivots at most $h-t$ diagonal entries differ from $s$, since this is now a diagonal error matrix. Of the $m-2t$ entries left a strict majority therefore equal $s$. Applying the inverse of $C$ to the recovered scalars gives all the weights in (2) by rational operations on the input and the fixed data. Reject this branch on more than $h$ pivots, missing majority, negative recovered weights or excess residual rank after applying $`C^{-1}`$ and subtracting the resulting backgrounds. Require a final genuine decomposition as below even if all these checks pass.

**Sharpness for these measurements alone.** At $m=2h$ take $r=m+1$, disjoint sets of row labels $`u_i`$ and column labels $`v_i`$, a reference $c$ and $r-2$ fresh pads. Use left rows $`e_{u_i}-e_c`$ and right rows $`e_{v_i}`$. A plus mask uses the pads, $`u_i,v_i`$. A minus mask uses $`c,v_i`$ and all row labels except $`u_i`$. Their measured matrices are the positive and negative diagonal units at $i$. Use all plus masks at unit weight as the one background. The first $h$ plus masks alone have the same measured matrix as this background plus the last $h$ minus masks. Both residuals have rank at most $h$. The full arrays differ. This collision concerns only that rectangular measurement.

## The private test and its physical price

The rank step after subtraction is inherited from [the count argument](../cc-rational/counts.md#group-counts-of-the-hidden-mask) at `aabdb159be0572738c121f945943f4ce277dc39d` and [the singleton version](../cc-rational-ordered/rounds.md#getting-the-starting-supports) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74`. Use the linear span in place of the centered affine span. In a genuine residual, each positive mask indicator lies in the column space of $L(R)$, since every null direction has zero sum of weighted squares. On the column space choose independent coordinate rows. The binary choices on those rows give at most $`2^h`$ candidates. Keep the binary vectors of weight $r$. Rank zero needs no masks.

Use one central private block after the [forced readout](fold.md#one-copy-of-the-supplied-lift), with the decoded nonnegative integer fields as input. Generate these candidates and their pair indicators by forced gates. Pad the list to length $`K=2^h`$ with invalid zero slots. Let $`f_l`$ be the validity bits. For membership in the final cone use private real weights $`0\le v_l\le H f_l`$ and $`z_i\ge0`$. Require

```math
                 Y_e=\sum_i z_i (U_i)_e + \sum_l v_l p_{le},        \qquad (4)
```

where $`p_{le}`$ is the computed candidate edge bit. The weights $`z_i`$ may be chosen afresh. Equation (4) gives a genuine representation unconditionally. Under (2) use the original weights, since (3) recovers the required residual and a mask weight is bounded by any one of its pair readings in $Y$. Zero presents no exception. Each product in (4) costs [four inequalities](switch.md#physical-count). With $g$ two-input AND gates, using free NOT and affine equations, including all success flags in the computation and forcing success, the price is at most

```math
                      6N+4g+b+(2+4d)K.                            \qquad (5)
```

This includes the signed input cube and excludes every forbidden point even for arbitrary shared vectors.

For precision let $B$ be the total bit length of the given rational data. The matrices in (1) have order at most $k$ since each row of $C$ has a nonzero entry. Clearing the input and fixed denominators in each observed matrix takes $`O(W+B+\log k)`$ bits per entry. At every stage of (3) each entry is a ratio of a bordered minor to the pivot minor on disjoint row and column lists, with the common scale restored. This follows by eliminating the pivot rows in the bordered determinant in the order chosen. These minors take $`O(k(W+B+\log k))`$ bits by expansion. Thus reduced fractions, products at one step and equality tests all have polynomial bit cost, including on failing branches. The fixed inverse and residual step use another polynomial number of bits by the same determinant bound. Recompute the column basis and the candidate coordinates with minors of the cleared residual. Pad each loop to its bound, use exact digit arithmetic and comparisons, and route chosen entries with bit selectors. Integer divisions with reduction use long division and Euclidean remainders, with at most two remainders per bit of decrease. There are polynomially many operations in $k,b$ before candidate generation and a polynomial number per slot after it. Thus $g$, the description length and generation time are polynomial in $`k,W,B,2^h`$ for given data, including all constants in (4). The explicit pad and group data take polynomial time to generate. No general generator for suitable backgrounds is assumed.

## A full-support family where minimum subtraction fails

Let $`n=3^l`$ with $`l\ge2`$, $r=2n$, $k=6n$. Partition the labels into six groups of $n$ each. Use the 15 masks consisting of two whole groups, each with mass $`L_0=16\cdot 2^h`$, where $`h=15+3l`$. Also use one mask for each trit position and value, selecting across all groups the labels having that value in their within-group index. Give the $h$ listed masks, in order, additional weights $`1,2,4,\ldots,2^{h-1}`$ (successive powers of two). This residual has moment rank at most $h$ and every pair reading at least $`L_0`$. Add the uniform array times any positive integer that fits with the residual, for instance $`2^{257}+1`$. The one-background construction works since $`k-1\gt 2h`$.

The singleton readings are all distinct. Each label has the same base singleton weight plus a binary record identifying its group and each trit. Thus transposition classes are singletons. The positive uniform contribution makes the covariance have null space exactly the constant vectors by exchanging two labels. The covariance graph is connected since separate components would each have a constant sum. The small connected-rank cap of [the earlier grouped test](../cc-rational/counts.md) fails before subtraction.

After subtracting the minimum edge weight, the uniform part and at least $`L_0`$ more have been removed. Ignoring the small binary weights and any further subtraction, the remaining array has value $`4L_0`$ inside groups and zero between groups. Its mass is $`M=12(n-1)L_0/(2n-1)`$. A set with one label from each group has singleton sum $2M$ and no internal edges. Its unnormalized loss is $-M$. The small weights contribute at most $`10(2^h-1)`$ because such a set has size six. Any further uniform subtraction cannot increase the loss. It stays negative. Thus even an exact test of genuineness on that minimum-subtracted array would fail. This comparison targets those two branches only.

## Evidence and attribution

[background.py](background.py) checks both equal-pair parity laws with a positive uniform component, 144 scalar readings with 187 pivots on the pad construction, the collision through $h=5$, and the strict minimum-subtraction failure at $k=54,162$ (9 and 11 pivots). [Background.lean](Background.lean) checks orthogonality, factor deletion, shift preservation and the majority inequality. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The matrix assembly, bit bounds and general proof are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-quadratic
python3 -B "$D/background.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Background.lean")
```

For recovery of missing diagonal products from disjoint full-rank row sets compare [Anderson and Rubin, 1956, Theorem 5.1 and proof](https://digicoll.lib.berkeley.edu/record/112877/files/math_s3_v5_article-08.pdf#page=8). A scalar shift with equal trailing eigenvalues in the symmetric covariance model appears in [Tipping and Bishop, 1999, Appendix A, p. 619](https://www.cs.columbia.edu/~blei/seminar/2020-representation/readings/TippingBishop1999.pdf#page=9). Here (3) uses a common scalar, tolerates early stopping and works on nonsymmetric measurements without computing eigenvalues. The application to (2), exact price and adverse family are author deductions. I checked the [local coverage](fold.md#checks-and-attribution) for both titles or identifiers and the shared index for rank and background subtraction. S2AG returned 84 and 1,068 citation links respectively, no outgoing references, and I inspected only samples. Independent review and priority are open.
