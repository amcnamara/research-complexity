# A proposed exact test for the cost of convolution

**Opening claims for independent review.** Sections A–C are the proposed transfer. The cohomology calculation in D is a separate proposed strengthening and can be reviewed independently. These are working deductions. No lower bound, novelty determination or class conclusion follows from the translation alone.

## Model

For a nonempty compact polytope $`C\subseteq\mathbb R^D`$ let

```math
 V(C)=\min_{R=C+Q}\big(\mathrm{xc}(R)+\mathrm{xc}(Q)\big).
```

Here $Q,R$ are nonempty polytopes. Ordinary extension complexity counts inequalities in any polyhedron with the stated affine image. Allow arbitrary real coefficients, free affine equations and unbounded fibers. The displays are fixed before seeing the parameter. A separate uniform version charges generation time and the full binary encoding of rational descriptions.

A presentation consists of nonempty **bounded** lifts $A,B$ cut out by equations and together $m$ weak linear inequalities, with affine maps $U,W$ into $`\mathbb R^D`$. For $`d=\dim B`$ define

```math
 D_x=\{(a,b)\in A\times B:U(a)-W(b)=x\},\qquad
 F_x=D_x\cap(A\times\mathrm{relint}(B)).
```

The compactly supported Euler characteristic $`\chi_c`$ is additive over disjoint polyhedral pieces and gives $`(-1)^j`$ on a relatively open $j$-cell. Write $`I_C`$ for the closed indicator of $C$. Let $`M(C)`$ be the least $m$ for which

```math
 (-1)^d\chi_c(F_x)=I_C(x)\quad\text{for every real }x. \qquad (1)
```

Taking the relative interior is part of the convention, with no additional inequality charge. In equations or lower-dimensional presentations a row tight throughout $B$ is never made strict. The two lift maps can have kernels of any dimension.

## A. Exact cancellation

**Claim.** For every fixed presentation, (1) holds if and only if $`U(A)=C+W(B)`$.

Put $`R=U(A)`$, $`Q=W(B)`$ and $`q=\dim Q`$. Above a point of $R$ the first closed lift has a nonempty compact convex fiber of Euler characteristic one. Outside $R$ its fiber is empty. The second lift sends $`\mathrm{relint}(B)`$ onto $`\mathrm{relint}(Q)`$. To see surjectivity, start from one relative interior point and extend the segment in the image slightly beyond any other relative interior target. A convex combination with a preimage of the extended point gives the required lift. A linear surjection between the affine hulls is open, giving the other inclusion. Every nonempty fiber of this restriction is relatively open, bounded and convex in a translate of a kernel of dimension $`d-q`$. Its compactly supported Euler characteristic is $`(-1)^{d-q}`$.

Integrate over the two images and apply polyhedral Euler Fubini, or subdivide so the maps are trivial over open cells. With $`\star`$ denoting convolution under vector addition the signed answer is

```math
 I_R\star\big((-1)^q I_{-\mathrm{relint}(Q)}\big).
```

The parenthesized expression is the inverse of $`I_Q`$ by [Pukhlikov–Khovanskii, Theorem 2](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7). There is a short direct verification. At displacement $t$, compute the Euler characteristic of $`\{v\in\mathrm{relint}(Q):v+t\in Q\}`$. At zero this is $`(-1)^q`$. For $`t\ne0`$ the set is empty if $t$ is outside the direction space of $Q$. Otherwise slice by lines parallel to $t$, oriented by $t$. Each nonempty fiber is a half-open interval, as its lower endpoint is lost and its upper endpoint is retained. Their compactly supported Euler characteristics vanish. This gives the unit $`I_{\{0\}}`$ after normalization, including for a point.

Convolving (1) with $`I_Q`$ gives $`I_R=I_{C+Q}`$ since a nonempty closed decomposition fiber is compact convex. Reverse the calculation for sufficiency. The minus sign in the displayed definition of $D_x$ implements reflection. Replacing the open second factor by a closed one would compute the indicator of $`R+(-Q)`$ instead.

## B. Count the descriptions

**Claim.** $`V(C)\le M(C)\le V(C)+2`$. The transformations preserve polynomial-time generation for explicitly encoded rational families.

For the first inequality use A and keep the supplied descriptions. For the second take one lift with $r$ inequalities, free equations and bounded projection. Replace a point in the equation space by its vector of $r$ slacks. The image of the equation space is an affine space. Intersect it with the nonnegative orthant. Two preimages of the same slack differ by a lineality direction, which the projection must kill by boundedness of its nonempty image. The visible affine map thus factors through the slack vector. This step also covers free variables and redundant inequalities.

For each vertex of the visible polytope take one feasible slack preimage. A single cap on the sum of the nonnegative slacks can retain that finite selection. The resulting lift is bounded and has exactly the same image by convexity. Use at most one cap per side. For $`r=0`$ the bounded image is a point. No enumeration of vertices is needed for the rational version.

**Bit costs.** Obtain the affine slack equations and a factored affine map by rational elimination. Rational bases and solutions of the resulting linear systems can be given by ratios of minors, with polynomial bit length in the explicit input. Clear denominators in the slack equations and let $H$ be at least one and at least all absolute entries, including the right side. The polyhedron $`s\ge0,\ Es=f`$ is pointed. Each vertex of the visible image has an exposed preimage face, which contains a vertex of this polyhedron. At such a vertex the columns indexed by positive slacks are independent, since any dependence permits a small perturbation of both signs. Cramer's rule, using a nonsingular row minor on those columns, bounds each coordinate by $`r!H^r`$. Thus for $`r\ge1`$ use the explicit cap $`r\,r!H^r`$. Its **bit length** is polynomial. The dimension of $B$ and the always-tight rows can be found by rational linear programming and elimination. Conversely simply print both closed lifts. Real inequality cost alone supplies no bit guarantee.

## C. A common system of labeled intersections

Let $J$ index the second lift's inequalities after ignoring rows tight throughout $B$. For $`I\subseteq J`$, let $B_I$ be the face making the rows in $I$ tight, with $`B_\varnothing=B`$. Declare

```math
 T_I=U(A)+(-W(B_I)),\qquad
 N_x=\{I\ne\varnothing:x\in T_I\}.
```

An empty $B_I$ gives the empty domain. Each $T_I$ is convex. Regard $N_x$ as the list of nonempty simplices in a nerve, with Euler characteristic zero for an empty list.

**Claim.** For every presentation, even an incorrect one,

```math
 \chi_c(F_x)=I_{T_\varnothing}(x)-\chi(N_x),\qquad
 \chi(N_x)=\sum_{I\in N_x}(-1)^{\#I-1}. \qquad (2)
```

The closed fiber has Euler characteristic one if present. Its removed part is the union of the compact convex intersections with the marked rows. Their nonempty intersections are exactly the listed simplices. Inclusion–exclusion proves (2). It remains valid for duplicate constraints, a point $B$, empty fibers and nonsimple faces. Thus (2) with the sign in (1) is necessary and sufficient for the sum identity. When $`x\in C`$ and the identity holds, every nonempty face $B_I$ occurs since $`x+W(B)\subseteq R`$. The converse based only on these inside incidences is false.

**Cost warning.** An individual membership $`x\in T_I`$ is a feasibility check with the original rows and extra equations. Listing every $I$ can be exponential. The resource is one shared list of rows. A price-dependent list or an arbitrary collection of convex parameter domains changes the test.

## D. Separate proposal on the full cohomology

Fix a characteristic-zero field $k$ and assume $`R=C+Q`$. The proposed stronger identity is

```math
 H^j_c(F_x;k)\cong
 \begin{cases}
 k & x\in C,\ j=d,\\[0pt]
 0 & \text{otherwise}.
 \end{cases} \qquad (3)
```

Here is one derivation to challenge. Interpret $`k_Z`$ as extension by zero and $`Rf_!`$ as derived direct image with proper supports. Apply the stalk formula and composition for these direct images in the real constructible setting. The closed factor pushes to $`k_R`$ by proper base change and the canonical constant-to-fiber map. The open factor pushes to $`k_{\mathrm{relint}(Q)}[-(d-q)]`$. For the latter identify the affine source with the image times the kernel by a splitting. Use the open inclusion over the relative interior into the product with the kernel. Extension by zero on each fiber induces an isomorphism onto the compactly supported cohomology of the kernel, by the top-dimensional orientation class of a nonempty open convex subset. A single orientation of the fixed kernel suffices. Outside the relative interior all stalks of the proper-support image vanish.

Now $`k_R\simeq k_C\star k_Q`$ by the same closed-fiber argument. The object $`k_Q\star k_{-\mathrm{relint}(Q)}`$ has zero stalk complex at every nonzero displacement by the line-slice argument of A, since a bounded half-open interval has zero compactly supported cohomology in every degree. At the origin its only cohomology is $k$ in degree $q$. It is therefore the point sheaf shifted by $`-q`$. Compose the direct images and add the shifts. This gives the object $`k_C[-d]`$ and (3). This argument needs sheaf functoriality in addition to an Euler identity. Compare [Kashiwara–Schapira, Corollary 2.7](https://arxiv.org/pdf/1805.00349#page=7) and [Benchoufi v3, Theorem 4.8](https://arxiv.org/pdf/2604.23872v3#page=13).

If (3) holds, a nonempty $D_x$ outside $C$ has a nonempty removed part with the reduced cohomology of a point. Indeed use the exact sequence of the compact pair consisting of $D_x$ and its removed part. The [closed convex nerve theorem](https://arxiv.org/pdf/2203.03571#page=23) then gives this acyclicity for $N_x$. Acyclicity is weaker than contractibility. This argument does not force a cheap compatible choice of contractions. It sends the cost question back to the joint realization of the intersections.

## Controls to reproduce

1. A redundant hidden interval in $B$ increases $d$ by one and flips the raw Euler answer. A duplicate inequality can change the nerve without changing the answer.
2. In the plane take $`C=[-1,1]^2`$, $`R=[-2,2]^2`$ and $`Q=\{v:\lVert v\rVert_1\le1\}`$ with identity lifts. The set of $x$ with $`x+Q\subseteq R`$ is exactly $C$. Yet $`C+Q`$ misses the corners of $R$. At $`x=(3/2,3/2)`$ the removed diamond boundary consists of one arc and one isolated point. Its Euler characteristic is two, yielding a false answer of $-1$ outside $C$. Compare the genuine sum using the same $Q$.
3. For a zero-dimensional negative lift the boundary list is empty. For a hidden positive-dimensional factor mapping to a point, it need not be empty. This distinction catches normalization by visible dimension.

The accompanying [finite controls](controls.py) exercise these conventions. They do not verify the general implications. The [literature assessment](LITERATURE.md) distinguishes the older factorization results from the proposed cost comparison.
