# When every shortest sign decoder hides the linear directions

**ESCAPE · Author counterexample for [signed reuse](../../../../../../OBLIGATIONS.md).** One cubic dictionary has a unique shortest decoder on every sign word. Even after an arbitrary change of basis of its response functions, getting constant fractional singleton energy costs order $`u^2`$ activations. The decoder itself costs order $`u^2/\log u`$. Exactly $u$ extra readings first permit a different answer formula. A factor below $`3/2`$ in access suffices to recover large singleton energy with the **same store**.

## The proposed charge

For a vector function $f$ on uniform signs write $`p(f)=\Pr[f\ne0]`$ and use the mean square Euclidean norm. Write $`P_1`$ for singleton Fourier projection. For a finite list $F$ put

```math
 e(f)=\frac{\|P_1 f\|_2^2}{\|f\|_2^2},\qquad e(0)=0,\qquad
 E(F)=\sum_{f\in F}e(f),\qquad S(F)=\sum_{f\in F}p(f).
```

The expression for the quotient applies to nonzero functions. The [sprint test](../../../../TRANSFER.md) concerns the dimension $`\Delta`$ of the linear functions in the column span $V$. A tempting intermediate step is to find at most $`u^3`$ directions in $V$, with activity comparable to that of the decoder, having $`E(F)\ge c\Delta`$ for an absolute $`c\gt0`$. Allow full knowledge of $V$, dense coefficients, redundancy and arbitrary conditioning. This step would suffice since $`e(f)\le 2p(f)\ln(2e/p(f))`$ for positive activity. Indeed for a unit linear test $`Z^\top x`$ of unit mean square norm, apply Cauchy–Schwarz on the support. Integrate the bound $`\min(p(f),2e^{-t/2})`$ for the restricted squared tail of each unit scalar form, weighting by squared column lengths of $Z$. The tail follows by multiplying the bounds $`\cosh z\le e^{z^2/2}`$. Sum over $F$ by concavity.

On the sprint's indicator blocks of size $k$, one pattern and unit output have $`p=2^{-k}`$ and $`e=k2^{-k}`$. Hence $`E=u^2`$ across all blocks, including a short final block. Each fixed invertible mixing of the columns preserves the option to recover this basis. The following obstruction survives optimizing the basis.

## Force the addresses

Take integer $`q\ge2`$, $`n=2^q`$ and a simple $q$-regular bipartite graph with $n$ vertices per side, for example the cyclic shifts by $`0,\ldots,q-1`$. Use

```math
 u=1+2n+nq,\qquad M=u^2,\qquad
 x=(h,(r_i),(c_j),(X_{ij})_{ij\text{ an edge}})\in\{-1,1\}^u .
```

The scales below work with arbitrarily larger $M$. Change row coordinates invertibly by $`P x=(h,(\alpha_i),(\beta_j),(X_{ij}))`$ with $`\alpha_i=M r_i+h`$, $`\beta_j=M c_j`$. Use the following groups of row vectors, written as columns in the changed coordinates. Each item has $u$ labels. A label for $d$ stores $`\langle (P^{-1}d)y^\top,W\rangle`$, with $`y=(1,z,\ldots,z^{u-1})^\top`$ at a distinct positive integer $z$ across **all** labels. Any $u$ such output vectors form a basis by Vandermonde.

* Use one item $`e_h`$.
* In row group $i$ use $`e_{r_i}+\sum_{j\sim i}a_{ij}e_{ij}`$ for every incident sign pattern $a$.
* In column group $j$ use $`e_{c_j}-\sum_{i\sim j}b_{ji}e_{ij}`$ for every incident sign pattern $b$.

The store length $`L=u(1+2n2^q)`$ is at most $`u^3`$. Testing the output against arbitrary $w$ requires representing $`(Px)w^\top`$ linearly in $w$. At the private coordinate of each group the required map is a nonzero scalar times the identity. This forces $u$ labels per group on the **common** list. Read the item in each group given by

```math
 a^*_{ij}=hX_{ij},\qquad b^*_{ji}=c_j r_i h X_{ij},\qquad
 \alpha_i a^*_{ij}-\beta_j b^*_{ji}=X_{ij}.
```

Expand each private demand in that item's basis. The displayed identity verifies the edge coordinates as well. This is exact for every real $W$, with no other accesses. It achieves the minimum $`t=(2n+1)u=\Theta(u^2/\log u)`$ on every word. Thus the vector coefficients of the decoder span every $`x\mapsto W^\top x`$, giving $`\Delta=u^2`$ after cancellation of all nonsingleton levels.

### Exact threshold to change the decoder

Drop labels with zero coefficient vector. Fix an edge and classify the two endpoint groups' labels by whether their sign on that edge agrees with the prescribed one. Set $`a=\alpha_i a^*_{ij}`$ and $`b=\beta_j b^*_{ji}`$. Both are nonzero, with $`a-b=X_{ij}\ne0`$. In each group multiply all output contributions by its prescribed sign. The two totals are $`aI,bI`$. In the actual edge equation every wrong contribution changes sign, so subtracting the prescribed equation gives **equal** wrong maps $T$ at the two endpoints. The correct maps are $`aI-T,bI-T`$.

Let $`w_1,w_2`$ count wrong labels and $`g_1,g_2`$ correct ones. The image of $T$ lies in the intersection of the two wrong spans. Their sum has dimension $`\min(u,w_1+w_2)`$. Consequently

```math
 \mathrm{rank}(T)\le w_1+w_2-\min(u,w_1+w_2),\qquad
 g_1+g_2\ge 2u-\mathrm{rank}(T).
```

For the second inequality, the two kernels of the correct maps are disjoint eigenspaces in the image of $T$. Below $`3u`$ labels on the two groups this forces $`w_1+w_2\lt u`$ and $`T=0`$. Linear independence now makes each wrong coefficient zero. With total cost below $`t+u`$ this applies on every edge. Only the prescribed items remain, and each basis expansion is unique.

Conversely switch one row to the all-positive pattern on $`M r_i w`$ and its prescribed pattern on $`h w`$. On its edges let the corresponding column signs be $`b_{ji}=c_j r_i`$. The two large terms cancel and $`h a^*_{ij}=X_{ij}`$ remains. Choose a different fixed pattern and multiply those column signs by it if the two items coincide. This gives a genuine change at $`t+u`$. Switching **all** rows using the positive pattern and merging coincidences costs at most $`t+nu\lt3t/2`$. For each row item whose pattern differs from all positive, its $u$ decoder vectors are fixed nonzero vectors times $`h\mathbf1_{\{hX_i=a\}}`$. Each has $`e=(q+1)2^{-q}`$ by direct correlation with $h$ and the $q$ incident signs. These items alone yield $`E\ge nu(q+1)(1-2^{-q})=(1-o(1))u^2`$.

## Why even dense changes fail on the forced decoder

For **every** list $F$ of at most $`u^3`$ vectors from its span,

```math
                  E(F)\le 9S(F)+6u^3/M^2 .                       \qquad (1)
```

In fact we can mix output coordinates across labels by arbitrary fixed linear maps. Put $`s_{ij}=hX_{ij}`$ and $`t_{ij}=r_i s_{ij}`$, writing $`t_i,t^j`$ for the two neighborhoods in this array. The signs $`h,r,c,(t_{ij})`$ are independent. Absorb all basis vectors and mixing into arbitrary vector functions $`\phi_i,\psi_j`$ and a constant vector $l$. A resulting function has the form

```math
 \begin{aligned}
 f &= A+h B,\qquad B=l+\sum_i\phi_i(s_i),\\[0pt]
 A &=M\left(\sum_i r_i\phi_i(r_i t_i)+\sum_j c_j\psi_j(c_j t^j)\right).
 \end{aligned}
```

The split is orthogonal by the independent $h$. Each summand of $A$ is affine in its one vertex sign given the edge array. The singleton part on the original $r,c$ is the linear part of $`\mathbb E_t A`$. The part on $`h,X`$ is $`hB_0`$, where $`B_0`$ keeps degrees zero and one of $B$ in $s$. Indeed $`h s_{ij}=X_{ij}`$ and every larger product gives a nonsingleton. Averaging either the sum or difference over the two values of $h$ gives $`\|A\|_1,\|B\|_1\le\|f\|_1`$, with the first norm the mean Euclidean length.

Every degree at least two term of $`\phi_i`$ in $B$ has a corresponding term in $`A/M`$ with the same coefficient, multiplied by a sign character on at least two edges in row $i$ and possibly $`r_i`$. No other vertex can contain those edges because the graph is simple. Orthogonality gives

```math
              \|B-B_0\|_2\le \|A\|_2/M\le \|f\|_2/M .             \qquad (2)
```

For any affine vector function $Z$ of independent signs, $`\|Z\|_2\le\sqrt3\,\|Z\|_1`$. To see this, homogenize with a fresh sign, preserving the norm distribution. Expanding each scalar fourth moment gives at most three times the squared second moment. Cauchy–Schwarz on pairs of coordinates gives $`\mathbb E\|Z\|^4\le3(\mathbb E\|Z\|^2)^2`$, then interpolate between first and fourth moments. Apply this estimate to $`\mathbb E_t A`$ and $`B_0`$. By (2),

```math
 \begin{aligned}
 \|P_1 f\|_2^2
 &\le 3\|f\|_1^2+3(\|f\|_1+\|f\|_2/M)^2\\[0pt]
 &\le (9p(f)+6/M^2)\|f\|_2^2 .
 \end{aligned}
```

Summing proves (1), including after choosing the cheapest basis of this response space. In particular any fixed fractional energy requires order $`u^2`$ activity, attainable by the linear coordinate functions. No lower bound on unrestricted access follows. The switch above leaves the old response space, and a new store can always use the sprint's blocks.

## Checks and comparisons

[Anchors.lean](Anchors.lean) proves the two shifted rank estimate and the threshold from the joint span dimension and image inclusions. It leaves the dictionary, the edge identity, zero coefficient removal, the escape and (1) to the argument above. Lean 4.19.0 with warnings as errors and zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [anchors.py](anchors.py) uses exact arithmetic. It tests all local two-output choices of four through six labels for all sixteen local sign inputs. The first different lists use six. On the smaller complete two-by-two graph it checks all 512 words, moment inversion, mixed responses and the modified row formula. These finite checks do not establish the growing estimates.

The source comparison uses published main `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The earlier [forced graph](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/forced.md) uses private coordinates to force choices and prices overlaps. The [covariance test](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/covariance.md) prices a frame and identifies the option of retaining target trace only. Here unit normalizations require no spectral floor, the obstruction concerns the whole target, and the exact change threshold is for signs. [Gottlieb and Neylon, Theorem 4, preprint p. 6](https://arxiv.org/pdf/1008.1498v1#page=6) uses nonsingular minors to price entries after basis change. It does not price vector activation against singleton energy. Priority is open. No external theorem is needed for this construction.

Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-escape
python3 -B "$d/anchors.py"
node graph/github_math.cjs "$d/anchors.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Anchors.lean")
```
