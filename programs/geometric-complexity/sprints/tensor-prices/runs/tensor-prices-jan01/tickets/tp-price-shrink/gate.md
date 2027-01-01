# A single monotone LP test on the lift supports

**PRICE · structural consequence.** Fix the [same two lists](supports.md#relation-to-monotone-separation) of marked row indicators $`x_F`$ and complements $`y_z`$ of the open-winner column indicators in $p$ slots. Require a single *max-right* gate, in the sense of [de Oliveira Oliveira and Pudlák, CCC 2017, Definitions 1 and 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.3/LIPIcs.CCC.2017.3.pdf#page=4),

```math
           G(x)=\max\{c^\top w:Aw\le b+Ux,\ w\ge0\},\qquad U\ge0 .
```

Require defined values strictly positive at every $`x_F`$ and nonpositive at every $`y_z`$. Use only those inputs. Let $g$ be minimum size, counting rows **plus columns** of $A$. Allow arbitrary real coefficients. For the cone and subspace price $`\lambda`$ of [the simultaneous change](supports.md#a-separation-problem-with-one-shared-cone),

```math
              \lambda\le g+2p+1,\qquad g\le 5\lambda+2 .              \qquad (1)
```

In the second bound the gate can even have value one and zero on the respective lists, with a finite optimum everywhere on the Boolean cube. These constants are for the two prescribed lists from any fixed factorization of the admissible facet table. This is another description of the prior [monotone separation comparison](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=19), with all signs, input caps and equality costs made explicit for (3) of the support proof.

**Gate to cone.** Rescale the objective so that accepted values are at least one, using finiteness. Use the target $`(b,1,\mathbf1)`$, with the final block of length $p$. Slot $i$ supplies the span of $`(-U_{\cdot i},0,e_i)`$. Use cone generators

* the columns $`(A_{\cdot j},c_j,0)`$,
* positive coordinate vectors in the first and last blocks,
* the negative coordinate vector in the middle block.

For any input mask $x$, membership in this cone plus the permitted subspaces amounts to $`Aw\le b+U\alpha`$, $`w\ge0`$, $`c^\top w\ge1`$, where $`\alpha_i=0`$ off the mask and $`\alpha_i\le1`$ on it. Indeed the last block pays the differences $`1-\alpha_i`$. Negative coefficients cause no problem since $`\alpha\le x`$ and $`U\ge0`$. Conversely one can take $`\alpha=x`$. The cone uses $g+p+1$ generators, plus $p$ charged dimensions. Empty accepting lists are trivial.

**Cone to gate.** Write $`L_i`$ in a basis, with $d$ basis elements in total. Use $s$ generators for $C$, so $`d+s=\lambda`$. Work in the span of all these vectors, of dimension at most $`\lambda`$, which contains the target $a$ when an accept is present. Maximize $`0\le\theta\le1`$. Require $`\theta a`$ to equal the sum of a nonnegative combination of cone generators and a linear combination of the basis elements. Split every basis coefficient into two nonnegative variables whose sum is at most $`M x_i`$ for its slot. Choose one finite $M$ retaining a representation of $a$ at each accept. At a reject any positive optimum would give a forbidden representation by division. Zero always works. The $`1+s+2d`$ variables and at most $`1+2\lambda+d`$ rows (each equality uses two) prove (1). With no accepts just use a constant zero gate.

Consequently, by [the full physical accounting](supports.md#back-to-physical-mixtures),

```math
     \min_P(p+g)\le 6(B+2)+2,\qquad B\le4\min_P(p+g)+1 .
```

Indeed $`p+g\le6p+5\rho(P)+2`$ and $`2p+\lambda\le4p+g+1`$. All quantifiers are over the original admissible redesigns. No arbitrary Boolean input family has been embedded in them.

## A stress test for the generator cost

The generator count in the cone pays the nonnegative rank of a single $W$ in (1) of [the support proof](supports.md). To see what weaker payments lose, write $M$ here for the sum of the $p$ old rectangle indicators. Use each such indicator multiplied by $L$ as $`D_i`$, and $W=LM-J$ on marked rows. There are at most $`N=2^p`$ distinct columns of $M$. Assume marked rows exist, so $`M\ge J`$.

Take one $`L\ge N+1`$. The signed ranks cost at most $p$. The ordinary rank of $W$ is at most $p+1$ and its support is full. Even the **exact weighted** price is at most $p+1$. Pay $`(L-1)M`$ by its $p$ terms, and group $M-J$ by equal columns. Each such piece has rank at most one and multiplying it by $L$ still gives a matrix dominated by $W$. The remaining weight is at most $N/L$.

For comparison only, even counting terms after taking arbitrarily many copies of this same $W$ has a ceiling. Use the [general finite identity in SHIFT, (1)](../tp-shift/blocks.md#one-expensive-factor-per-product) at `acc3b3a261df53036730376d4d1a72ae3dd82b04` with inputs $M,J$, block length $p$, shift $1/L$, and nonnegative rank of $M-J$ at most $N$. Its hypothesis $`p/L\le1`$ holds. Scalar multiplication does not affect nonnegative rank, so

```math
 \mathrm{rank}_+(W^{\otimes p})\le
 (p+1)^p+pN(p+1)^{p-1}\le [2(p+1)]^p .
```

The last step uses $`1+2^p p/(p+1)\le2^p`$. By submultiplicativity the asymptotic count is at most $2(p+1)$. This comparison uses only the finite matrix identity. The problem here concerns **one copy** and no such saving is assumed in (1). In particular on the [admissible polynomial opponent](opponent.md) those weaker costs can all be small simultaneously. The exact common cone or gate cost is still to be decided.
