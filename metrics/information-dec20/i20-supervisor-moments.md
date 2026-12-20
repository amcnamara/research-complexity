# Testing the signed moment obstruction on two paths

**Independent supervisor calculation, 11:00 UTC review.** This checks the last polynomial obstruction in [the two-path lower bound](i20-rank-superlog.md) at `0e68a4d27`. It decides exactly when its normalized signed moment test can give the full deficit for a given pair of paths. The input here is the graph. The transfer from a simulator to approximate squares is a separate premise.

## A finite test with both outcomes

Use a connected multigraph with signs $`\tau_v`$ of product $-1$, sign variables $`z_e`$ on distinct edge copies and degree bound $D$ on the polynomials to be squared. Assume each vertex has at most $`2D`$ incident edges. Write $`\chi_A`$ for the product on an edge set $A$, $`b_v=\tau_v\chi_{\delta v}`$ for the signed star, and $`F=(\sum_v(1-b_v)/2-1)/n`$ for the target on $n$ vertices. We want a real functional with $`\Lambda(1)=1`$, positive on these squares, for which $`\Lambda(F)=-1/n`$.

Start a table containing the empty set with sign $+1$ and each star with its prescribed sign. Multiply any two recorded signs and assign their product to the symmetric difference whenever its size is at most $`2D`$. Continue until stable or until the same set receives both signs. **The desired functional exists exactly when the table stabilizes without conflict.**

This operation is [Schoenebeck's width rule, Definition 10](https://schoeneb.people.si.umich.edu/papers/Lasserre.pdf#page=7). [Lemma 13](https://schoeneb.people.si.umich.edu/papers/Lasserre.pdf#page=8) transfers the absence of a width refutation to Lasserre feasibility. Here we check the precise degree and the reverse direction for this scalar moment test. No priority claim is intended.

**Necessity.** Positivity makes $`M_{A,B}=\Lambda(\chi_{A\triangle B})`$ a Gram matrix of unit vectors for $`|A|,|B|\le D`$. Any set of size at most $`2D`$ is such a difference. Thus each star expectation has modulus at most one and attaining the full deficit forces all star signs.

For the induction take labels $X,Y$ with $`|X|,|Y|,|X\triangle Y|\le2D`$. The three masks $`0,X,Y`$ lie in a common radius-$D$ Hamming ball. From their bitwise median the three disjoint arms have lengths $a,b,c$ with all pair sums at most $`2D`$. If the longest arm has length $`a\gt D`$, move $`a-D`$ steps toward its endpoint. All distances are now at most $D$. Translate the three masks by the resulting center to index three unit vectors. Their first two prescribed inner products have modulus one, forcing the third to equal their product. This proves the propagation rule even if neither original label indexes a degree-$D$ row.

**Sufficiency.** Assign recorded signs to the corresponding characters and zero elsewhere. Nonzero Gram entries define an equivalence relation by closure, since the end masks of any two-step path are still within distance $`2D`$. In each class, multiplying two entries to a common representative gives the corresponding entry. Thus each block is a signed outer product. This proves positivity and the value on $F$.

## Consequence and falsification

For the expanding paths in the pin use $`D=2t`$. Each recorded cut has a shore of size below $`n/4`$ with the recorded vertex product. This holds initially. The symmetric difference of two such shores has size below $`n/2`$, and if its cut is eligible, expansion forces size below $`n/4`$ again. Connectivity makes this choice unique. Consequently there is no conflict.

For any sum $H$ of the indicated squares, let $L$ be the number of recorded labels. Summing only these Fourier coefficients, each bounded by the absolute mean error, gives

```math
\mathbb E |H-F|\ge\frac{1}{nL},\qquad
L\le\sum_{j=0}^{2D}\binom{n-1}{j}.
```

Indeed the crossing positions along the first spanning path already identify a cut up to complementary shores. This bound suffices against (6) in the pin. In contrast, for identical paths the prefix cuts have size two throughout. Multiplying stars in order yields a conflict at the empty set. The first path alone then gives an actual degree-two square representation despite internal stars of size four. Using the prefix signs from the pin, write a transition as the square of $`(1-B_{i-1})(1+B_i)/4`$ after multiplying the amplitude by one edge sign from each of the two crossing pairs. Each of the four expanded terms then uses at most two edges, and the square is unchanged. At the endpoints the indicator vanishes.

[Exact checks](i20-supervisor-moments.py) cover 65,536 radius instances. At degree two the table succeeds for 32 of 720, 862 of 5,040 and 14,508 of 40,320 second orders on six, seven and eight vertices. Shuffled examples on 16, 32 and 48 vertices give 17, 36 and 51 labels respectively. Every entry of the three moment matrices was checked against its signed class. All three doubled paths give a conflict. [Lean](i20-supervisor-moments.lean) checks the distance arithmetic and the unit-product implication from the three-vector determinant at trust zero. The graph and moment arguments are handwritten.
