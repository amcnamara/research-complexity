# A grid criterion using only sign requests

**TRANSFER · author result.** The [mean-to-worst conversion](square.md) prices all rectangular spaces at the square sign scale. Its last step to the grid can lose a logarithm. The following refinement charges that loss only for the digits missing from the data space. It gives a necessary and sufficient test for the **grid** milestone. The estimate itself is open.

## Which dimensions to charge

Use the same real matrix space $`E\subseteq\mathbb R^{m\times j}`$, dimension $d$, bank of $L$ scalar linear forms and uniform mean common cost $s$ as in [the first result](square.md). Every sign request is exact for every matrix. Choose any $r$ disjoint ordered blocks of $b$ rows each, with $`r,b\ge1`$ and $`rb\le m`$. In block $i$ let row $t$ mean position $`0\le t\lt b`$. On the subspace where row $t$ in each block equals $`2^t`$ times its first row, project to the $r$ first rows. Leave unused rows unconstrained. Write $F$ for this projection and $`e=\dim F`$. For $`e\gt0`$ set

```math
 q=\max\{2,r,j,\lceil L/e\rceil\},\qquad
 f=\max\{1,(\log_2 q)/b\}.
```

For $`\gamma\ge0`$ let $`I_\gamma`$ be the following uniform bound over **all** such schemes and choices of rows, with a constant allowed to depend on $`\gamma`$ alone.

```math
                        e\le C_\gamma s\sqrt q\, f^\gamma . \qquad (5)
```

* $`I_0`$ is equivalent to $`S(u)=\Omega(u^{3/2})`$ on all sufficiently large square sides.
* $`I_1`$ is equivalent to $`T(u)=\Omega(u^{3/2})`$ on all sufficiently large square sides. So is $`I_\gamma`$ for any fixed $`\gamma\ge1`$. For sufficiency it already works to require (5) **only** when $`b=\lfloor\log_2 q\rfloor`$ and $`e=d`$.
* For $`b=1,r=m`$ one has $`e=d`$ and (5) addresses the whole space. The additional tests with $`b\gt1`$ distinguish a weaker logarithmic estimate on this special case from the grid criterion. Projecting arbitrary rows without imposing the multiples can count spurious directions.

Here is an equivalent version using just one additive loss in the available dimension. In (5) replace $q$ by $`q_d=\max\{2,r,j,\lceil L/d\rceil\}`$ and $f$ by $`f_d=\max\{1,(\log_2 q_d)/b\}`$. Require

```math
               d\le C s\sqrt{q_d}\, f_d^\gamma + 2(d-e). \qquad (6)
```

For $`e\le d/2`$ this costs nothing. Otherwise $`q\le 2q_d`$, $`f\le 2f_d`$ and $`d\lt 2e`$, so (5) implies (6). In reverse, restrict the original data to a linear section of the projection defining $F$. On this section the new dimension and surviving dimension are both $e$, the same lists still work, and (6) gives (5). The factor two on the defect can be replaced by any fixed constant greater than one with corresponding changes in constants.

## Pay for the alphabet already present

Put $`K=2^b`$, $`Y=\{0,\ldots,K-1\}`$ and $`c(x)=2x-(K-1)`$ on each digit. For $n$ let $`T_K(n)`$ use all requests in $`Y^n`$ with the same full real data and cubic cap. We prove

```math
              n\ge128q \quad\Longrightarrow\quad
                  T_K(n)\le 6144 n^2 s/e . \qquad (7)
```

**Get a centered digit query.** On the section just described, the contribution of one block to the sign answer is its first row times the sum of the $b$ signs weighted by $`2^t`$ at positions $`0\le t\lt b`$. The sum is uniform on the centered digits. Keep the same fill on all unused rows and negate the signs on the blocks. Half the difference removes the unused rows. Fix a fill by averaging, giving uniform mean cost at most $`2s`$ on centered digit requests with one bank of $L$ forms. This step uses no independence of the selected lists.

**Get full data.** Apply steps 1 and 2 of [the square proof at its first revision](https://github.com/amcnamara/research-complexity/blob/e38652111f42ba2a8229b6b4c452e8ddd9762020/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-transfer/square.md) with $F$ and $e$ in place of the original space and dimension. The uniform centered alphabet is invariant under negation and permutation, exactly what those steps need. With $`p=\lceil q^2/e\rceil`$ and $`k=\lceil 2q/7\rceil`$ this gives all real square data of side $k$, one bank of at most $pL$ forms and uniform mean cost at most $`M=4ps`$ on all centered words.

**Get cheap differences.** Let $A$ consist of the words $`x\in Y^k`$ costing at most $`2M`$ on $c(x)$. More than half the words qualify. For any target $`z\in Y^k`$ some $`x,y\in A`$ have $`x=z+y`$ modulo $K$, by intersecting $A$ and its translate. Over the integers this gives

```math
 z=\tfrac12(c(x)-c(y))+K w,\qquad
 w_i=\mathbf1_{\{z_i+y_i\ge K\}} .
```

**Pay for every wrap.** Draw $a$ uniformly from $`\{0,\ldots,K/2-1\}^k`$ and $v$ independently from $`\{0,1\}^k`$. Each of $`2a+v`$ and $`2a+1-v`$ is uniform on $`Y^k`$. Thus some fixed $a$ gives mean total cost at most $`2M`$ for this pair over $v$. For more than half the low words $v$ the pair costs at most $`4M`$. As in step 3 of the square proof, these words realize all patterns on some $`h=\lceil k/2\rceil`$ rows. Insert arbitrary $`h\times h`$ data on those rows and the first $h$ columns of the full matrix of side $k$, setting everything else to zero.

Extend the short target by zeros and choose $x,y$ as above. On the $h$ rows take one cheap low word equal to $w$ and one equal to all ones. For each such word form

```math
                  c(2a+v)-c(2a+1-v)=2(2v-1).
```

One quarter the sum of these two differences equals $w$ on the retained rows. The other entries multiply zeros. This recovers the target with at most $`2(2M)+2(4M)=12M`$ readings from the same bank. All six words are chosen from the target and design alone and work for all outputs. This is an integer identity, with no modular decoding of real measurements.

**Restore cubic storage.** Tiling as in step 4 uses at most $`128 n^2/e`$ copies of the initial bank, hence at most $`n^3`$ labels. The cost per tile was at most $`48ps`$, giving (7). Even for large $b$ no storage multiplier depending on the digit alphabet was used.

## Both implications

For necessity take $`n=128q`$ and write the original grid request in $`\lceil 4\log_2 n/b\rceil`$ digits in base $K$. Use (7) for each digit on one bank and take the union. Since the digit count is $O(f)$, the grid milestone would imply $`I_1`$. A sign request is a difference of two binary words in $`Y^n`$, so the sign milestone would imply $`I_0`$.

For sufficiency put $`b=\lfloor\log_2 u\rfloor`$ and $`r=j=u`$. Given any scheme on the original grid, make a matrix space of $u$ blocks of $b$ rows by repeating each row with weights $`2^t`$. Store the original dictionary applied to the first rows. A sign query asks for the original data at the difference of two complementary digit vectors from $`Y^u`$, both in the grid. Thus $`e=d=u^2`$, $`q=u`$, $`f\le2`$ and the mean is at most twice the original worst cost. Equation (5) for **any fixed** $`\gamma`$ yields the grid milestone. The sign implication at $`\gamma=0`$ follows by taking $`b=1`$ on the original full square sign scheme.

## What changed and what remains

The original mean-to-grid comparison of [CONSTRUCT, (12)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) tolerates a polynomial change in side for the matching logarithmic rate. Here the side is proportional to $q$. Equation (7) keeps the full supplied digit alphabet at once. The [earlier grid density argument (1)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/density.md) covers much smaller fractions on the original alphabet. Here a strict majority suffices at every power of two, using shattering to pay for the binary wrap vector.

[Digits.lean](Digits.lean) checks the modular intersection and six-word identity on retained rows given the majority and shattered family, with the prescribed high fill. Its integer identity places the factor four on the target. The digit ranges of the low-bit words for the chosen fill, availability of the two cheap families, tiling and the remaining reductions are hand arguments. Under Lean 4.19.0 at trust zero with warnings as errors, both declarations use only `propext`, `Classical.choice` and `Quot.sound`. Use the [same replay](formal.md#replay) with `Digits` in the loop.

This is an author argument. No bound on (5) is established at the required generality.
