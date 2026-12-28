# Why one visible crossing on the subdivided matching can fail

[Doubling construction](proof.md) · [finite comparison](check.py)

Here is the initial matching test with actual leaves. It separates detecting a crossing from controlling other components. It also works against **any** fixed Presburger test accepting unbounded examples of the indicated low-density kind.

Take two coordinate steps $e,f$ on the square lattice. At index $z$ put

```math
 B_z-S_z-W_z,\qquad B_z W_{z+e},\qquad B_z W_{z+f}.
```

A mark adds one leaf at $`S_z`$. Work on a rectangular torus of side lengths $`a,b\gt8`$, or on a quotient having no nonzero period with both absolute coordinates at most eight. These are simple subcubic graphs. In the plane one matching edge per index has been subdivided. Each ordinary face now uses two subdivisions and has length eight.

## A local distinction

The subdivision sites are the vertices of degree two and the vertices with a leaf neighbour. At $`S_z`$ there are four other sites at distance three with indices $`z\pm e,z\pm f`$. Their marks are read by their leaf neighbours through distance four. Even the straight pairing can be recovered here, as an unordered pair of axes. The two positive directions pass through $`B_z`$, the two negative ones through $`W_z`$. Between the positive and negative directions, different axes are paired by the octagons through the root.

Indeed for directions $+e,-f$ at zero the far path is

```math
 W_e,\ B_{e-f},\ S_{e-f},\ W_{e-f},\ B_{-f}.
```

For clarity, an octagon going through $`B_0,S_0,W_0`$ must complete the two chosen side edges by a path of length four from a white to a black vertex. Such a path avoids leaves. It must contain one two-step subdivision crossing and two direct edges, since each base crossing interchanges black and white. The first and last edges cannot be subdivision crossings in a successful same-axis comparison. To go from $`W_e`$ to $`B_{-e}`$ both direct steps must subtract $e$, so the first direct step already returns to $`B_0`$ if taken first. In fact the two subtracting steps have to be first and last, since the three crossings alternate signs. This rules out $+e,-e$, and symmetry handles the other choices. All these tests use edges incident to distance at most three. The period hypothesis prevents wrap identifications in the observed ball, since a path of length four changes each coordinate by at most four. No absolute axis name or sign is supplied.

Mark exactly the two coordinate axes, one row and one column. Then the crossing is the unique marked site with all four neighbouring sites marked. Write $H(a,b)$ for this histogram, and $U(a,b)$ for no marks.

## An exact histogram tie

There are fixed vectors $A,B,C$ with

```math
 U(a,b)=ab A,\qquad H(a,b)=ab A+(a+b)B+C .
```

For the first formula take the sum of observations for the three roots at one unmarked index. In the second, aggregate the roots at each index including any leaf. A root sees only indices offset by at most four in each coordinate. Reading the true degrees at the boundary only needs the mark status at that same index. Each coordinate has nine exceptional positions with signed distance at most four from its cut, including zero. The contribution when neither coordinate is exceptional is $A$. For one exceptional coordinate it depends just on that signed position and the axis. The two lists agree by interchanging coordinates. The $81$ doubly exceptional positions also have fixed contributions. Summing proves the formulas with integer vectors, allowing differences of counts.

For $`t\gt8`$ and $`m-t\gt8`$ it follows that

```math
 H(m,m)=H(m-t,m+t)+U(t,t).
```

Thus a connected marked square and a marked rectangle with a separate unmarked component can agree **in every coordinate** including the unique crossing. They have the same order $`3m^2+2m-1`$. The replay checks $m=21,t=10$ by matching concrete rooted representatives including the retained edges and every degree.

## A bounded additive progression

More generally take any such quotients with $n$ indices and $k$ leaf marks in arbitrary positions. This includes skew quotients satisfying the period hypothesis. Their histograms have the form

```math
 h=nA+y^+-y^-,\qquad
 |y^+|_1+|y^-|_1\le c k
```

for an absolute constant $c$, because each added leaf changes only boundedly many rooted observations. The two error vectors are nonnegative. Fix a Presburger condition $Q$ and suppose arbitrarily large examples with $k=o(n)$ are accepted. Compute a finite union of linear sets for triples $`(n,y^+,y^-)`$ where the displayed histogram is nonnegative and satisfies $Q$. In any piece with no period increasing $n$ alone, $n$ is bounded by a constant times one plus the mass of the error vectors. Indeed each contributing period consumes at least one unit of that mass. Hence some accepted example lies in a piece with a period $(d,0,0)$ for $`d\gt0`$.

Append $d$ unmarked $9$ by $9$ tori to that actual graph. This adds $81d A$ to its histogram and can be repeated indefinitely, since this is $81$ uses of the period. Thus the accepted **orders** contain an infinite arithmetic progression. This applies to the two-axis examples and even to a bounded number of additional marked diagonals. It depends on the low density of changes to a pattern admitting uniform periodic copies. It leaves open what more densely placed binary leaves alone could enforce in this particular construction. The affirmative answer for unrestricted uncoloured graphs uses [different rows](proof.md#1-the-local-structure).
