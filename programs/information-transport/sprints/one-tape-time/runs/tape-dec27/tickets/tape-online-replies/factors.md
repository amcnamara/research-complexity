# Signed mass of an intersection of reply constraints

ONLINE · Candidate hand argument · [Checked finite inequalities](Factors.lean)

## Input and cuts

For $n$ independent uniform pairs $`(x_i,z_i)`$, indexed from zero, the single target bit is

```math
F=z^{\mathsf T} A x,\qquad
A_{it}={\bf1}\{i-t=2^j\text{ for some integer }j\ge0\}
\qquad (1)
```

over the binary field. The kernel follows [Clifford, Jalsenius and Sach, §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). We use the [signed matrix and rank argument](../tape-online-mask/rank.md) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. Both bits of a pair stay on the same side. Split the positions into $S$ and $T$. With $`u=(z_S,x_S)`$ and $`v=(x_T,z_T)`$,

```math
F=f(u)+h(v)+u^{\mathsf T} M v,\qquad
M=\begin{pmatrix}A[S,T]&0\\[0pt]0&A[T,S]^{\mathsf T}\end{pmatrix}.
```

Write $r$ for the binary rank of $M$, also the rank of $`D A+A D`$ for the diagonal indicator $D$ of $S$. Write $m,l$ for the numbers of possible $u,v$. The real matrix $`H_{uv}=(-1)^{u^{\mathsf T} M v}`$ has squared operator norm $`R=ml\,2^{-r}`$. Indeed, two rows have dot product $l$ if their labels $`M^{\mathsf T}u`$ agree and zero otherwise by character cancellation. Each label occurs $`m2^{-r}`$ times. This is the rectangular character argument of [Beame, Saks, Sun and Vee, Lemma 6.1](https://homes.cs.washington.edu/~beame/papers/randomts.pdf#page=26). In particular for arbitrary real scalar weights $a,b$,

```math
(a^{\mathsf T} H b)^2\le R\lVert a\rVert_2^2\lVert b\rVert_2^2 .
\qquad (2)
```

## Charging true answers

Say a real matrix $C$ has price at most $G$ if $`C_{xy}=\langle a_x,b_y\rangle`$ with $`\max_x\lVert a_x\rVert_2\max_y\lVert b_y\rVert_2\le G`$. Finite-dimensional vectors suffice by taking the span. The optimal price is the factorization norm $`\gamma_2(C)`$, in the convention of [Lee, Shraibman and Špalek, §2](https://www.cs.columbia.edu/~tl2383/dpt.pdf). Pullback by arbitrary separate maps of the two arguments preserves the bound even with many repeated rows or columns. Setting whole rows or columns to zero also preserves it.

For each index $i$ take one fixed partition of the positions of a word, one fixed reply and the indicator $`C_i`$ that the word gives that reply. Supply the positions on the two sides by **functions** $`\phi_i(u),\psi_i(v)`$ of their respective inputs. They can depend on a fixed record and can reuse bits or depend on earlier answers in that record. Suppose the set $E$ has indicator

```math
{\bf1}_E(u,v)={\bf1}_{U}(u){\bf1}_{V}(v)
\prod_{i=1}^s C_i(\phi_i(u),\psi_i(v)).
\qquad (3)
```

If the prices are at most $`G_i`$, then with the original uniform law,

```math
\left|\mathbb E\,{\bf1}_E(-1)^F\right|
\le 2^{-r/2}\sqrt{\frac{|U|}{m}\frac{|V|}{l}}\prod_{i=1}^s G_i .
\qquad (4)
```

In particular the right side bounds the mass of $E$ if its verdict is constant and correct. In general the square root involves the **whole product** of the projections when these are used for $U,V$. Replacing their product by the mass of $E$ would require another proof.

**Proof.** Choose factors for each pulled-back indicator. Tensor the row vectors, and independently the column vectors, at each input. Tensor inner products multiply, as do norms. Use scalar $1$ for no constraints. Multiply the resulting vectors by $`{\bf1}_U(-1)^f`$ and $`{\bf1}_V(-1)^h`$ respectively, calling them $`X_u,Y_v`$. Apply (2) in each vector coordinate, sum absolute values, and use Cauchy–Schwarz over the coordinates. This gives

```math
\left(\sum_{u,v} H_{uv}\langle X_u,Y_v\rangle\right)^2
\le R\left(\sum_u\lVert X_u\rVert_2^2\right)
       \left(\sum_v\lVert Y_v\rVert_2^2\right)
\le R |U| |V| \prod_i G_i^2 .
```

Divide by $`(ml)^2`$ and take square roots. This is the elementary spectral estimate for factorized tests, a special case of factorization norm duality. No representation of the fragments by independent random variables is needed. In particular, identical repeated constraints cost at most the product bound and can even be collapsed if identical as functions on $`U\times V`$. Equality only on the original inputs would be insufficient.

A subset of (3) need not have small signed correlation. We will need the reverse inclusion for adaptive histories, even for a deterministic exact decision. Once proved, (4) can be summed over disjoint records with different splits, using the original uniform mass for each.

## Rank estimates used below

Let $`p=\lfloor\log_2 n\rfloor`$, $`k=2^{p-1}`$, $`t=\lceil n/64\rceil`$. Two facts suffice.

* If at least $t$ of the first $k$ positions lie on each side, then $`r\ge r_*=n/(256\sqrt p)`$.
* If $`S\subseteq[0,k)`$, then $`r\ge |S|`$. Indeed the block on rows $`k+S`$ and columns $S$ is unit upper triangular since every lag strictly between $k$ and $`2k`$ is absent. Thus one may leave the exterior prefix positions with the entire suffix.

For the first fact take the leading $`b=2^p`$ square of $`DA+AD`$, with side fraction $u$ and rank $a$. The induction from [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9), adapted to rank in [the earlier proof](../tape-online-mask/rank.md#two-ways-to-get-rank), gives $`2(u(1-u))^2\le p(a/b)^2`$. Here are the details. The singleton case has zero left side. Child ranks sum to at most $a$ by block triangularity. For child fractions $`u_0,u_1`$, the symmetric difference of the two side sets in half-relative coordinates has size at most $a$, by restricting the opposite-half block to those diagonal positions. Hence $`d=(u_0-u_1)^2/4\le(a/b)^2`$. The average $s$ of the child variances is $`u(1-u)-d`$ and is at most $`\sqrt{(p-1)/2}\,a/b`$ by induction. Use $`2(s+d)^2\le2s^2+d`$ since $`s+d\le1/4`$. Now $`u(1-u)\ge1/128`$ and $`b\gt n/2`$, proving the claim.

## Formal coverage

[Factors.lean](Factors.lean) checks the coordinate identities for a pair of tensor factors and the first inequality in the last display assuming (2) for all real weights. The [earlier scalar lemma](../tape-online-mask/Spectral.lean) proves that premise from nonnegative row Gram entries with row sums bounded by $R$. The files are independent. The character calculation, rank, iterative construction of (3), normalization and machine argument are hand proofs. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, all three printed axiom lists here contain only `propext`, `Classical.choice` and `Quot.sound`. From the repository root with the adjacent Mathlib checkout built, use

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/Factors.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```
