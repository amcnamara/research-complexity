# Only a bounded number of varying columns can force extra rows

**Candidate structural result for the decoder obligation.** Fix the number of edges $m$. Even when every edge has unbounded size, the exact array optimum is determined by subfamilies whose edges differ on at most $B(m)$ columns. The columns common to those edges still have to be paid for. This applies before taking logarithms, with arbitrary nonlinear arrays. The bound below is large. Its use is to control the dependence on the index alphabet size, independently of a choice of supplier partition.

## Statement

Let $\mathcal E$ be a nonempty family of at most $m$ subsets of a finite column set $X$. With a common alphabet of size $v\ge2$, write $N(\mathcal E)$ for the fewest rows realizing every pattern on every edge. Repetitions are allowed. An empty edge requires one row. For nonempty $J\subseteq\mathcal E$ let $A_J$ be the intersection, $U_J$ the union, and $`J^-=\{E\setminus A_J:E\in J\}`$. Then

```math
N(\mathcal E)=
\max_{\substack{\varnothing\ne J\subseteq\mathcal E\\[0pt]
|U_J\setminus A_J|\le B(m)}}
v^{|A_J|} N(J^-).
\qquad (1)
```

In particular with $v=2^b$ and width $k$, the individual price $bk$ is achievable for this family exactly when every displayed residual optimum fits $`2^{b(k-|A_J|)}`$ rows. Applying this to every coordinate of **one** width-optimal cover is enough for equality in the [optimized problem](square.md). To prove a strict gap one needs such an obstruction in at least one coordinate of **every** width-optimal cover.

Here is one explicit choice. Start at $D_0=1$ and set

```math
a=\lceil\log_2(8m)\rceil,\quad L(D)=mD+a,\quad
D_{i+1}=(2m+2)L(D_i)+m+3,\quad
B(m)=2mL(D_{m(m+1)/2}).
```

## Necessity and choice of scale

For each fixed assignment on $A_J$, the rows with that assignment have to cover $J^-$. Counting all assignments proves the lower bound in (1). Let $`N_*`$ be its right side and $`k=\lfloor\log_v N_*\rfloor`$. Singleton families ensure $`|E|\le k`$ for every edge. Also $`k\le |X|`$ since full tables suffice.

Among the $m(m+1)/2+1$ consecutive scale intervals $`(D_i,D_{i+1}]`$ starting at $i=0$, choose one containing none of the at most $m(m+1)/2$ values

```math
\delta(E,F)=k-|E\cap F|
```

including the diagonals. Call its endpoints $D,R$ and set $L=L(D)$. If $k\le L$, the union of all edges has size at most $mL$, so the entire family qualifies in (1). Enumerate all core patterns independently of a minimum residual array to get the upper bound. Henceforth let $d=k-L\gt0$.

Call an edge active if $\delta(E,E)\le D$. Every inactive edge has size less than $k-R$. On active edges the relation $\delta(E,F)\le D$ is an equivalence. Indeed $`|F\setminus E|`$ and $`|F\setminus G|`$ are each bounded by the respective distances, and

```math
|E\cap G|\ge |E\cap F| - |F\setminus G|,
\qquad \delta(E,G)\le\delta(E,F)+\delta(F,G).
```

Two steps thus cost at most $2D\le R$, so the empty interval forces their cost down to $D$. For each class $J$, comparison with a single member gives

```math
|A_J|\ge k-mD,\qquad |U_J|\le k+mD,\qquad
|U_J\setminus A_J|\le 2mD\le B(m).
```

For different classes $J,J'$ choose one edge in each. Each has size at least $k-D$ and their intersection has size less than $k-R$. Therefore $`|U_J\cup U_{J'}|\gt k+R-2D`$.

## Simultaneous shifts

First use a prime alphabet $\mathbb F_\ell$. Take a matrix with $d$ independent uniformly sampled rows of length $`|X|`$ over this field. View its row combinations as a map $C$ from $d$ symbols to words. The following three properties hold simultaneously for some choice.

1. On each $A_J$ the map is injective. Failure on one core has probability at most $`\ell^{d-|A_J|}\le2^{-a}`$ by testing nonzero row combinations.
2. On each inactive edge $E$ the map is onto. Failure has probability at most $`\ell^{|E|-d}\le2^{-a}`$ by testing nonzero linear functionals on $E$, as $R\ge L+a$.
3. Let $W_J$ consist of vectors supported on $U_J$ orthogonal to all sampled rows. The sum of the $W_J$ is direct.

For the third assertion, a failure gives a relation of minimum support among distinct classes, a sum of $s\ge2$ nonzero vectors, one from each, equal to zero. These vectors have rank $s-1$. Any dependence on a proper subset could be rescaled into a shorter relation. For a fixed set $I$ of $s$ classes, the number of possible tuples summing to zero, before sampling and ignoring the rank condition, is

```math
\ell^{\sum_{J\in I}|U_J|-|\bigcup_{J\in I}U_J|}.
```

Indeed addition of unrestricted supported vectors surjects onto the union. For each tuple of rank $s-1$ the probability of orthogonality to the sampled rows is $\ell^{-d(s-1)}$. The resulting exponent is strictly below

```math
s mD+(s-1)L+2D-R\le(2m+1)L-R\le-m-3.
```

Here we used just two different classes to bound the union from below. Summing over at most $2^m$ choices of $I$ costs at most $1/8$. The first two failures together cost at most $2m2^{-a}\le1/4$, proving existence.

Write $C_J$ for the image of the map restricted to the columns $U_J$. The map

```math
\mathbb F_\ell^X\longrightarrow
\prod_J \mathbb F_\ell^{U_J}/C_J
\qquad (2)
```

is onto. A functional killing its image corresponds to one vector in each $W_J$ whose sum vanishes. Directness makes this functional zero. For arbitrary $v$, identify the alphabet with a product of prime fields, one factor for each prime counted with multiplicity. Choose a good map independently for each factor and take their product. Injectivity, surjectivity and the simultaneous lifting property (2) all persist. This is a construction of a deterministic array. Randomness is only used to prove existence.

## Combining arbitrary residual arrays

Use $`P=\lfloor N_*/v^d\rfloor`$ slots, each contributing $v^d$ rows. There is at least one slot. For each active class $J$, choose representatives for the cosets of the shifts on $A_J$. There are $`v^{|A_J|-d}`$ by injectivity. List all pairs of a representative and a row of a minimum array on $J^-$, forming words on $U_J$. Their count is

```math
v^{|A_J|-d}N(J^-)\le P.
```

This is exactly where an integer floor is valid. Pad this list to $P$ for each class separately. At slot $i$ lift the tuple of prescribed words modulo their respective shifts to **one** global word by (2). Include this word plus each possible shift $C(z)$ in the array.

To hit a target on $E\in J$, first choose a representative and a shift matching its core values. Subtract that shift on $E\setminus A_J$ and choose a residual row covering the difference. Their pair occurs in a slot. Its global word agrees with the desired local word up to a shift, which can be absorbed into the freely chosen $z$. Inactive edges are covered in every slot by surjectivity. This uses at most $`Pv^d\le N_*`$ rows, finishing (1). No assumption of equal multiplicities or linearity of a residual array was made.

## Adverse test for the lifting hypothesis

[glue.py](glue.py) uses three classes. Each has two private core bits and all pairs on four leaves. Two leaves in each class are shared, one with each neighbor around a triangle. Each isolated residual needs five binary rows. Four rows would force balanced columns, of which only three types exist up to complement, while the five rows with column supports $`\{0,j\}`$ for $j=1,2,3,4$ suffice. Hence the common array needs at least $4\cdot5=20$ rows by fixing a core.

Two-bit shifts use basis columns on each core and zero on private leaves. Assign the three distinct nonzero binary columns to the shared leaves. At every class the two incident shared bits can be set independently. Lift by shifting each prescribed local word to zero on both, then combine and apply all four global shifts. The replay checks exactly 20 rows and every pattern on all 18 edges. This gives five bits against four on an individual edge. It tests array composition with the edges fixed. The supplier could still choose a different partition.

With all three shared columns identical and nonzero, each neighboring pair of local words can still be reconciled. The three disagreements must now sum to zero, so only four of eight combinations lift. The replay checks all three two-coordinate projections of these disagreement patterns are full. This explains why pairwise checks would leave a gap in (2). It does not disprove existence of another shift map.

[Glue.lean](Glue.lean), `ArrayGlue.glue`, proves the assembly for arbitrary additive shifts and arbitrary residual rows given (2), core representatives, slot surjections, containment and inactive coverage. It returns one array indexed by slots times shifts. It does not establish the probabilistic lemma, dimensions, existence of local arrays or minimization. Use `python3 -B glue.py` and the [pinned Lean command](square.md#attribution-and-replay) with `Glue.lean` in place of `Square.lean`. The axiom report is `propext`, `Classical.choice` and `Quot.sound`. The example tests the lift directly at small size, independently of the very large sufficient separation scale. The hand theorem awaits independent verification.
