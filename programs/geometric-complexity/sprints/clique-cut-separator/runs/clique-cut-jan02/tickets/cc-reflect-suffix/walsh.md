# Exponential variation for an arbitrary product list at every positive shift

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** On a second family of [actual grid strings](../../../../MODEL.md#the-registered-test), the common context now chooses one of exponentially many tests. No assignment of products to suffix blocks, low-activity bound or re-use of a given decomposition is assumed. A positive linear combination of the left factors must have exponential ordinary rank across the indicated split, for **every nonnegative completion**. The same holds separately on the right. Even arbitrary signed completions of low rank must return the exact negative diagonal value at almost every missing point.

These are bounds on values carried by the products. The number of products remains a separate resource.

## The two lists

Take $`m=\lfloor(2r-1)/5\rfloor\ge3`$, $`M=2^m`$. The context $c$ and word $z$ are both in $`\{0,1\}^m`$. Print the earlier [ring of conjunctions](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.md#the-restriction) at two bits per segment, with inputs $`c_i,z_i`$. Define

```math
 W_{cz}=(-1)^{\sum_i c_i z_i}.
```

The $`-1`$ entries are genuine, the $`+1`$ entries strictly forbidden. Both kinds are retained with their actual signs. The cited construction uses $`5m`$ variable labels, one pin and $r$ fillers. Each segment has a length-three path active on $`c_i=z_i=1`$, and a two-edge path available for each zero. At odd parity the alternating cycle identity gives a nonnegative clique decomposition. At even parity the two-color test has unnormalized loss $`-r(r-1)`$. The arguments work at any positive integer scales of the present edge bundles. The gap has no role on this section.

Make one change of scale for the controls. In the [literal printing rule](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.md#one-literal-per-bit), repeat each possible edge's unsigned block $`2m`$ times instead of twice. With $`b=\lceil\log_2(8r^3+1)\rceil`$, take the multiplier at edge $j$ numbered from zero to be

```math
 \sum_{h=0}^{2m-1} 2^{(1+2mj+h)b}.
```

The low block is unchanged. The $`7m`$ edges use $`(1+14m^2)b\le dJ`$ places by the registered bounds. Each bundle entry is at most $`4r^3`$, leaving at least one high zero per block. The low positive block dominates the subtracted constant coordinatewise, so there is no borrow into the other blocks on decoding. Every physical bit is a constant or a literal in one of the $`2m`$ inputs. The same is true of the ordinary binary places of the [packed integer](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md). Its complemented Gray digits still have this property. Within a bundle any two consecutive digits see at most the same literal. Between blocks the high zero separates them, and each translated edge field has a fixed leading one. For every input bit take its long-path edge and a nonzero entry in that bundle. The most significant nonzero digit in each copy gives a distinct display in either representation, up to complementation. Thus both lists are literal codes with at least $`2m`$ displays per variable, even for an arbitrary physical bit order. The labels and bit locations require polynomial work in $n$ per word.

## The bound and what is being completed

Use a shifted table of Hamming distances on the physical bits, squared distances on the physical fold, or squared distances of packed integers. Denote its unshifted part by $D$. In these statements the scale can be divided out of a packed excess and the raw fold may be divided by four. Take **any** representation by $u$ nonnegative products at a common admissible $`\epsilon\gt0`$. Restrict each left factor to genuine codewords, then complete its missing entries in the $M$-by-$M$ context versus word table. Let $`F_i`$ be the completed matrices and put

```math
 R=\max_{\lambda\in\mathbb R^u}\mathrm{rank}\left(\sum_i\lambda_i F_i\right),
 \qquad L=1+l+l^2 ,
```

where $l$ is the length of the representation in use. The maximum uses ordinary rank. If every completion is nonnegative, then

```math
 R+L\ \ge\ \sqrt{(M+1)/2}.                                      \qquad (4)
```

In fact there is a **strictly positive** coefficient vector achieving this bound. Consequently the sum of the individual minimum ranks over nonnegative completions is at least $`\sqrt{(M+1)/2}-L`$. At polynomial width some individual factor has minimum rank at least $`2^{m/2}/\mathrm{poly}(n)`$. The statement on the right uses $`\sqrt{(M-1)/2}`$ because the odd class is smaller. Nothing requires minimum rank on the two sides to occur at the same product.

There is a quantitative version for **arbitrary signed completions**. For each forbidden codeword $y$ retain its actual right coefficients $`b_i(y)`$. Except on at most $`M(R+L)^2`$ points $`(c,z)`$ of the full square, the completed readings satisfy, simultaneously for **all** forbidden codewords,

```math
 \sum_i F_i(c,z)b_i(y)=D((c,z),y)-\epsilon.                       \qquad (5)
```

Here $D$ uses the actual location of a printed word even where its role as a row would be unobserved. In particular the completed product sum on its own column must be $`-\epsilon`$ at every nonexceptional missing point. For $`R=\mathrm{poly}(n)`$ the exceptional fraction is exponentially small. The general bound permits exceptions even if larger than the whole square.

To prove both conclusions, take the differences between the two sides of (5) as functions on the square. Each vanishes on the entire odd class. A single linear combination with positive column weights has support precisely the union of all their supports. Avoid the finitely many proper hyperplanes of cancellation. If there are zero right functions on this section, their left coefficients can be made strictly positive by a sufficiently small perturbation after taking the rank bound. A nonzero minor persists under that change.

Any combination of the unshifted distance columns and constants has rank at most $L$ here. For Hamming use the bit functions. For packed locations use the constant and the digits and their products. For an arbitrary physical order, expand the fold as a sum of at most $l$ prefix sign products. Each product separates into a function of $c$ and one of $z$ because every physical bit is a literal or a constant. Squaring costs at most $`l^2`$ such functions. Thus the chosen difference has rank at most $`R+L`$. The support estimate proved below gives (5). Nonnegative completions make every missing point exceptional by its own column. There are $`M(M+1)/2`$ even points by summing the Walsh matrix. Applying the same estimate to the actual chosen combination, with the rank of its left part in place of $R$, proves (4). The argument with the signs reversed is identical.

**Lifts.** The proof applies to physical inequality slacks evaluated at any chosen preimages of the genuine words in a cube separator. For each forbidden word the affine Hamming reading has positive minimum on the projected polytope. Subtract this minimum and use the nonnegative supporting multipliers of the lift. Equations disappear on those preimages. The decrease can differ by column. The analogous argument applies to the planar lift with the corresponding tangent reading if that reading has strictly positive minimum. These statements allow unbounded fibers and all possible extra projected points consistent with those conditions.

## A support estimate on this split

Let $A$ be a real $M$-by-$M$ matrix of rank $h$ vanishing on either one of the two signs of $W$. Then

```math
 |\mathrm{supp}(A)|\le M h^2 .                                   \qquad (6)
```

There are no constraints on magnitudes or on signs of the nonzeros. Here is a self-contained argument.

Drop empty rows and suppose at least one remains. Give row $i$ weight $`w_i`$ equal to its number of nonzeros. Select a row set $I$ maximizing total weight divided by row rank, breaking ties in favor of smallest size. Write $`d_0`$ for its rank, $`B=\sum_{i\in I}w_i`$ and $`\rho=B/d_0`$. Set $`p_i=w_i/\rho`$. Then $`\sum p_i=d_0`$, and each proper nonempty subset $S$ satisfies $`\sum_{i\in S}p_i\lt\mathrm{rank}(S)`$.

**Balancing the rows.** Represent the restricted column space by a full-column-rank matrix $V$ of width $`d_0`$. There is a positive rescaling of its rows for which the orthogonal projection $P$ onto the resulting column space has diagonal $`p_i`$. For completeness, on $`\sum_i t_i=0`$ consider

```math
 \log\det\left(V^\top \mathrm{diag}(e^{t_i})V\right)-\sum_i p_i t_i .
```

In descending order of the $`t_i`$, greedily retain independent rows. On every prefix their count equals its rank. By summation by parts the excess of the selected $`t_i`$ sum over $`\sum_i p_i t_i`$ is at least a fixed positive constant times $`\max t_i-\min t_i`$. Indeed each strict prefix has strictly positive rank excess over its weight and there are finitely many subsets. The determinant expansion by squared minors contains the contribution of this basis with a positive coefficient bounded below over the finitely many bases. The display therefore tends to infinity in every unbounded direction, uniformly, so attains its minimum. For a single row the assertion is immediate. By the determinant derivative the gradient equals the projection diagonal minus $p$ for row scalings $`e^{t_i/2}`$. It sums to zero, and stationarity on the hyperplane makes it constant. Hence it vanishes.

**Trace count.** For each column $z$ put $`D_z=\mathrm{diag}(W_{iz}: i\in I)`$. A nonzero rescaled column of $A$ lies in the projection space and is supported on a single sign. It is therefore an eigenvector of $`P D_z P`$ with eigenvalue $1$ or $`-1`$. Let $q$ be the number of live columns in the restriction. The preceding observation, symmetry, $`P^2=P`$ and orthogonality of the Walsh rows give

```math
 q\le\sum_z\mathrm{tr}\big((P D_z P)^2\big)
   =\sum_{i,j\in I}P_{ij}^2\sum_z W_{iz}W_{jz}
   =M\sum_{i\in I}p_i^2.
```

On the other hand $`\sum w_i^2\le qB`$. Inserting $`p_i=w_i/\rho`$ and cancelling the nonzero squared-weight sum gives $`\rho^2\le M B`$, hence $`\rho\le M d_0`$. By maximality the total weight of all rows is at most $`h\rho\le M h^2`$. This proves (6).

## Scope, verification and prior methods

The [concurrent PARABOLA completion bound](https://github.com/amcnamara/research-complexity/blob/8e0e8a490df74adb630cbaf6ea7848e506cade30/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola/crossing.md) uses **arbitrary signed** completions on graph layers. Here (4) uses nonnegative completions on one arithmetic split. The conclusion for signed completions is (5). No bound on real rank on a fully prescribed rectangle is inferred from (4).

The support quantity is related to [de Wolf's nondeterministic rank definition, p. 4](https://arxiv.org/pdf/cs/0001014#page=4). The balancing method is related to [Forster's spectral sign argument](https://doi.org/10.1016/S0022-0000%2802%2900019-3) and the [constant-diagonal representation in Devriendt and Mulas, Theorem 4.7](https://arxiv.org/pdf/2306.15267#page=21). Here the target diagonal is proportional to row support and the trace counts columns supported on a single sign. We use no theorem about a representation by disjoint blocks, such as those considered by [Hambardzumyan et al., Section 6.4](https://arxiv.org/pdf/2602.23503#page=20). Ordinary real rank, signs and positivity on missing entries have different roles here.

I used the [same index snapshots](context.md#sources-and-verification) and searched for Walsh support, scaling, inner products, projection and completion. The preprint and DOI probes covered `cs/0001014`, `10.1137/S0097539702407345`, `2602.23503` and the arXiv DOI of the latter in addition to the matroid references in the context proof. The two identifiers for de Wolf had different coverage, and the local Forster journal DOI search missed. This leaves previous versions and priority unresolved. All arguments specific to the support estimate and this application are given above.

[Walsh.lean](Walsh.lean) verifies the sum after trace expansion, the squared norm bound from a fixed unit vector, the weighted-density conclusion and the two-half identity used in the control. All four Lean 4.19.0 declarations at trust zero report only `propext`, `Classical.choice` and `Quot.sound`. Row scaling, the general trace expansion, the rank and support application and the lifts are hand proofs. [walsh.py](walsh.py) checks 2,172 signed support examples including ten equalities, 316 projection traces and literal visibility on the eight-member clique instance using shortened fields. It also checks 34,656 half and count readings across two shifts in the control. The test imports the [earlier cycle helpers](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.py). No independent verdict.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/walsh.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walsh.lean")
```
