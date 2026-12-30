# What can the free negative term hide?

**Adverse comparison for the budget.** Allow the integer tags of the abstract prepared sets to vary independently by one. There are then polytopes in dimension $D$ for which the following coexist.

* The old projection has an ordinary $O(D)$ lift.
* One fixed positive polytope with $O(D\log D)$ inequalities works in a global identity for **every** member of the family, changing only the negative term. This order is necessary even locally.
* For some members, charging both terms costs exponentially many inequalities even for local scalar approximation. The same lower bound holds for fully paid signed binary maxima.

The exponent is $\Omega(\sqrt D)$ on the square array and $\Omega(D)$ on a single long diagonal in its own coordinates. This comparison is nonexplicit. It does **not** assign arbitrary tags to the actual wired aggregate. It tests what follows just from integrality, a small range, the sorted prefix response and the old shadow.

## An abstract family on partial matchings

Use either all the disjoint position lists of the $p$ by $p$ array or just its length-$`p`$ anti-diagonal. Here $`d=p^2`$ or $d=p$ respectively. All the subsets of a single list are partial matchings. Let $Y$ be their joint hull, including empty. It has a linear lift with nonnegative masses summing to one, one per list, and each position between zero and its list mass. Normalize each positive mass and use that the cube is the hull of its binary points.

Take $m=1100p$, $B=2+(p+2)d$, $C=B+1$ and $\Lambda=B+p+1$. Use the construction of [the convex outer set](outer.md) as the **target** $`T_f`$, replacing its low box by

```math
J_Y=Y\times[-C,-B]\times[0,m].
```

The support of $Y$ on array price $-z$ is the largest list sum of the positive parts of $`-z_e`$. Thus this replacement uses $O(d)$ additional gates and still dominates the triples for $\gamma\le0$. Over each allowed $S$ keep exactly the three points from that construction. On nonempty subsets of the designated length-$`p`$ list choose

```math
u_S=4|S|+f(S),\qquad f(S)\in\{0,1\}
```

independently. Use $`4|S|`$ elsewhere. This is a rational family with $D=d+2$ by the prism, and polynomially bounded integer coordinates after multiplying the height coordinate by $2m$.

The old projection keeps $(M,g-\Lambda u)$. Its image is exactly

```math
\mathrm{conv}\left((Y\times[-C-\Lambda m,-B])\cup\{(0,0)\}\right).
```

The prism fills the whole product. Every extra point over a nonempty set of size $k$ has old height at most $k(p+1)/2-4k\Lambda\le-B$, and at least $-C-\Lambda m$. Over empty the high-tag point is in that interval as well. This proves the old bound by homogenizing the product lift with one additional mass. Appending just $u$ recovers the displayed target up to shear.

The global identity of [the outer proof](outer.md) supplies the same positive polytope $R$ for all $f$ by taking the common scale over the finite family. Indeed its normal fan proof uses the full interval of integer shifts. The negative $`Q_f`$ satisfies $`T_f+Q_f=R`$. At each rank price with $\gamma=1,\mu=0$ the winning arrays are precisely all prefixes, including empty. The count of distinct faces is $`B_p`$ in the square case and $p!$ for one list. Thus the [zero-set argument](array.md) gives the matching lower order for **any** redesign. The counts of these rank faces alone do not see the following obstruction to paying both terms.

## Reading all independent choices at fixed prices

There are $`N=2^p-1`$ nonempty subsets of the designated list. For each $S$ choose a rank array $\rho$ with that prefix, independently of $f$. Use the test

```math
z_e=\begin{cases}\rho_e-1/8&e\in S,\\ \rho_e+1/8&e\notin S,\end{cases}
\qquad \gamma=1,\qquad \mu=1/(16m).
```

At $\mu=0$, $S$ has score $`|S|/8`$ and every other prepared subset loses by at least $1/8$. Its rank score was nonpositive and it differs in at least one membership. The change in relative score is at most $1/16$. The extra points of the triples cannot win against their own actual points unless identical, by the strict cutoff. The low prism loses. Consequently

```math
h_{T_f}(w_S)=|S|/8+(4|S|+f(S))/(16m).
```

These are probes **inside** the simultaneous quarter boxes with the switch price independent. Absolute error strictly below $1/(32m)$ suffices to read the bit by comparison to the midpoint. The probes, thresholds and dimension are common to all $`2^N`$ choices.

## Counting both terms with arbitrary real coefficients

Suppose two polytopes in the displayed coordinates have real lifts of at most $b$ inequalities each and their support difference meets this error on the $N$ probes. No containment, identity outside the probes or restrictions on their negative optimizer are used here. We bound how many different bit strings these descriptions can realize.

In each lift pass to its affine hull, quotient the common kernel of its inequality rows and absorb the affine map into the projection. Kernel directions project to zero by boundedness of the image. There are now at most $b$ variables and the polyhedron is pointed. Pad to $b$ variables with nonnegative dummy coordinates projecting to zero, and to $2b$ inequalities with tautologies. This preserves pointedness. Include $b\ge1$ and both projections and offsets. At most $K=O((b+1)(b+D))$ real parameters specify both lifts.

Each lift has at most $`\binom{2b}b`$ row bases to consider. The signs of determinants tell which are nonsingular. For each such basis, Cramer's rule and the signs of constraint residuals with denominators cleared determine feasibility. A bounded-above objective on a nonempty pointed polyhedron attains its maximum at a vertex. To see this, the optimizing face has no line and therefore has a vertex, which is a vertex of the polyhedron. Thus it suffices to compare the difference of two feasible basis values with the specified threshold, for every pair of bases. The answer is positive exactly when there exists a feasible first basis beating the threshold against **every** feasible second basis. Singular and infeasible bases are excluded by the same sign record. Degeneracy and free equations do not increase the count.

Over all probes the list contains at most $`L=N\,2^{O(b)}`$ polynomials of degree $O(b+1)$ in those common parameters. Indeed each basis numerator and denominator has degree at most $b$ before applying the projection. One projection, residual or product of two denominators keeps degree linear. Keep signs of the denominators or multiply once more to clear them positively. By [Goldberg and Jerrum, Corollary 2.1, p. 137](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/GJ-ML95.pdf#page=7), including **zero** signs and padding the polynomial list past $K$ if needed, the base-two logarithm of the number of bit strings obtained is

```math
O\!\left((b+1)(b+D)(p+b)\right).
```

For $`b=\lfloor c\,2^{p/3}\rfloor`$ with a sufficiently small absolute $c\gt0$, this is below $N/2$ for all large $p$ since $`D\le p^2+2`$. Almost all choices therefore require $`\Omega(2^{p/3})`$ inequalities in the larger term. This is a counting statement about the family. It gives no lower bound on the actual wired tag table.

The same count applies to a finite signed affine graph of $b$ physical binary maxima with arbitrary reuse. Collapse the affine gates into two input forms per maximum and one output form, using the original prices and earlier maxima. These forms use $O((b+1)(b+D))$ common real coefficients including constants. For each probe and each of $`2^b`$ branch choices, substitute through the graph. The comparisons for this branch and its output threshold have degree at most $b+1$ in the coefficients by induction. The weak-valid branches cover every input and return the same output on ties. The same sign bound applies, and even the union of these two classes misses almost all bit strings. There is no free final subtraction in this lower bound.


### Consequence for the common numerical slack sum

For the same hard members, even restricting to these $N$ exact rows, **every** $Q$ of polynomial extension complexity leaves exponential all-column nonnegative rank. Indeed suppose the common factorization on these rows has width $r$, with nonnegative row vectors $`v_S`$. Use variables $y$ in the displayed space, $`l\in\mathbb R^r_{\ge0}`$, and the equations

```math
h_{T_f}(w_S)+h_Q(w_S)-w_S\cdot y=v_S^\top l
\quad(S\ne\varnothing).
```

This lift contains every $y=X+q$ by the common column vectors, and the nonnegative right side enforces the correct support upper bounds. Cut the displayed coordinates by a large box containing the sum. The projected polytope now has a lift with $r+2D$ inequalities and gives the correct difference on all the probes. Hence

```math
\max\{r+2D,\mathrm{xc}(Q)\}=\Omega(2^{p/3})
```

as a lower bound for any factorization. This application of the [sandwich method](https://arxiv.org/pdf/1204.0957#page=7) uses the same lifted point across the probes. In contrast, with no charge for $`Q_f`$, the common positive polytope gives an $O(D\log D)$ factorization for **all** prices. Even a cheap box $Q$ can give width one on just the selected columns $`q_X=-X`$, as in [the array comparison](array.md). Thus paying for the negative description and keeping all columns are separate restrictions.

## What is inherited

[Black, Hertrich, Kober and Loho, Section 3 and Theorem 3.1](https://arxiv.org/pdf/2610.15909v1#page=8) count binary polytopes of bounded virtual complexity by a semialgebraic argument using Hrubeš. We count threshold responses of two real lifts at fixed probes by explicit determinants and the classical polynomial sign bound. The resource distinction here is the coexistence of one cheap global positive term and a large **paid pair** even on local probes. No priority claim is made. The tables can require exponentially many input bits to specify. This counting argument supplies neither a short explicit family nor a lower bound for the full mixed or correlation problem.
