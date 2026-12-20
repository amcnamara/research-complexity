# A spectral obstruction for stationary binary sources

Coordinator application of [RANK’s separator argument](j20-rank-born-tv.md#a-row-of-invertible-choices-inside-arbitrary-singular-maps) at `2318330e2`. I read the block lemma before developing this test. Independent review and priority are open. The [matrix example](j20-bertini.md) works at a single cut. Here consistency across successive cuts is essential.

## Statement

[Glasser et al., Proposition 3, Table 3 and the end of section 4](https://arxiv.org/pdf/1907.03741#page=7) raise the exact and approximate comparisons. [Adhikary et al., Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) compare infinite uniform models. Here one stationary full-support mixing binary source of classical width two has whole-word TV at least $`1-\exp(-c_W N)`$ for all sufficiently large lengths $N$ against every fixed width $W$ complex Born train, with $`c_W>0`$. The tensors may vary by position and horizon. The order is chronological.

Use two strictly positive invertible real letter matrices $`A_0,A_1`$ of size $d$ with column-stochastic sum. Entry $(i,j)$ is the joint probability of the letter and new state $i$ from old state $j$. For a word $w$, write $`A_w`$ for the product in update order, last letter on the left, and $e$ for the all-ones column. The bound holds uniformly over starting distributions under these three sufficient conditions.

1. For some fixed $l$, the columns $`A_u p`$ for $`|u|=l`$ span the state space for every initial probability column $p$.
2. For some fixed $h$, the rows $`e^T A_v`$ for $`|v|=h`$ span its dual.
3. $`R=A_0 A_1^{-1}`$ has a simple negative real eigenvalue strictly larger in modulus than every other eigenvalue.

All three conditions persist under small stochastic perturbations. For the first use positivity of the continuous sum of squared maximal minors on the compact simplex.

## A rational example

```math
 A_0=\frac1{10}\begin{pmatrix}5&1\\[0pt]1&4\end{pmatrix},
 \qquad A_1=\frac1{10}\begin{pmatrix}1&3\\[0pt]3&2\end{pmatrix}.
```

Their sum has stationary law $`(1/2,1/2)^T`$ and second eigenvalue $1/5$. The one-letter rows $(6,5)/10$ and $(4,5)/10$ are independent. For $`p=(t,1-t)^T`$,

```math
 100\det(A_0p,A_1p)=-10+26t-2t^2.
```

If this is nonzero, applying the same invertible letter to both columns preserves the span. At the unique root in $[0,1]$, the normalized columns both equal $`(A_0+A_1)p`$. Its first coordinate $(4+2t)/10$ cannot be the same root, since the only fixed point $1/2$ is not a root. Hence $l=2$ suffices. Finally $R$ has trace $-8/7$ and determinant $-19/7$, giving a negative dominant eigenvalue.

## Finite block obstruction

Enlarge the single-amplitude model by permitting a complex terminal vector of dimension at most $W$ scored by squared norm. The initial vector is fixed, and each observed letter at each step applies one linear map, all dimensions at most $W$. No local flags are discarded between steps.

Fix $`K=W^2+1`$ and consider an exact representation on length $`L=l+2K^W-1+h`$. Leave the first $l$ and last $h$ letters free. Apply the rank selection of RANK to the middle. The minimum rank of an interval product over choices of its letters lies between one and $W$ by full support and cannot increase on enlarging an interval. An interval of length $`2K^j-1`$ for $j\ge1$ has $K$ successive children of length $`2K^{j-1}-1`$ separated by single letters. Descend to a child of strictly larger minimum rank whenever possible. There cannot be $W$ increases. Thus some parent and its children all have the same minimum rank $r$. Fix a minimizing word in each child and fix middle letters outside the parent arbitrarily.

At the exit of child $i$ its word product has image $`S_i`$ of dimension $r$. The two maps $`F_{i,b}:S_i\to S_{i+1}`$ across the separator and next child are isomorphisms. The product including both children has rank at least $r$ by containment in the parent and at most $r$ by its ends. Take the real span $`V_i`$ of the unnormalized prefix outer products $`zz^*`$ there, varying the free initial letters and earlier separators. Congruences by $`F_{i,b}`$ inject $`V_i`$ into $`V_{i+1}`$. Since there are $K$ spaces of positive nondecreasing dimension at most $`W^2`$, two consecutive dimensions agree. Call these spaces $V,V'$ and the two congruences $`T_b`$. They map onto $V'$. The map $`U=T_0T_1^{-1}`$ on $V'$ preserves positive semidefiniteness by invertible congruence.

### A classical quotient of the reachable span

At either chosen exit, hold later separators fixed and vary the last $h$ letters. The resulting classical completion rows span the dual by condition 2 and invertibility of the intervening classical matrices. Each train completion is a functional $`X\mapsto\mathrm{Tr}(B X B^*)`$ for its continuation map $B$. It is nonnegative on all positive semidefinite matrices.

Assign to each reachable outer product its unnormalized classical prefix column. This extends linearly. Any linear relation annihilates all train completion tests, so the same relation on the classical columns vanishes under a spanning set of rows by exactness. Those columns span by condition 1 and invertibility, even holding the intervening separators fixed. This gives surjections $`D:V\to\mathbb R^d`$ and $`D':V'\to\mathbb R^d`$. Each classical completion row composed with $D'$ is its train test on all of $V'$ by linearity.

Write $C$ for the invertible classical product in the next child. On reachable inputs and hence by span,

```math
 D'T_b=C A_b D,\qquad D'U=C R C^{-1}D'.
```

Indeed substitute $`T_1^{-1}`$ in both relations for $b=0,1$. No inverse is required to be physically realizable.

Let $`G=CRC^{-1}`$ with simple dominant negative eigenvalue $\lambda$ and real spectral projector $P$. By the two spanning properties some reachable outer product $X$ at the later exit and some classical completion row $a$ have $aPD'X\ne0$. But for all $j\ge0$,

```math
 0\le aD'U^j X=aG^jD'X=\lambda^j(aPD'X+o(1)).
```

The inequality holds because $`U^j X`$ is positive semidefinite. The asymptotic follows from the spectral gap, including for smaller Jordan blocks. Alternating signs give a contradiction.

## Uniform TV conclusion

In a proposed longer train, fix a prefix of positive probability. Marginalize the suffix after the next complete block by absorbing the square root of $`\sum_z B_z^* B_z`$ into its final update, where $`B_z`$ ranges over suffix continuations. Divide amplitudes by the square root of the prefix mass. The conditional block law is a terminal-vector law of width at most $W$. The true conditional law starts at a classical posterior.

Terminal-vector block laws form a compact set. Pad the terminal index to $W$ as a final extra site. On the amplitude unit sphere all prefix matrix ranks at most $W$ are closed conditions by minors and are sufficient by successive rank factorizations. Summing squared moduli over the final coordinate is continuous. True block laws form another compact set by continuity on the simplex. By disjointness their largest affinity $`\sum_w\sqrt{P(w)Q(w)}`$ is some $`\alpha_W<1`$.

Sum conditional affinities backwards over blocks using the uniform bound on every common history and a bound of one for the leftover segment. Whole-word overlap is at most affinity, hence at most $`\alpha_W^{\lfloor N/L\rfloor}`$. This proves the claim.

**Scope.** The necessary Born width diverges at every fixed error below one. No exponential growth in width follows. The obstruction does not apply to unrestricted quantum instruments. [RANK’s scheduled source](j20-rank-born-tv.md) separately tests permutations. The [finite controls](j20-ratio.py) verify rational identities and signs on the example. The general proof is handwritten.
