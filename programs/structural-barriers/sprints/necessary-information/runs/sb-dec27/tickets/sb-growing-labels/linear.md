# Binary linear questions have quadratic worst cost

Take the [exact model](patterns.md) on all vectors $`x\in\mathbb F_2^n`$, with a nonzero linear form $z$ for each question and incidence

```math
P(x,z)=[z(x)=1].
```

Allow arbitrary repetitions, predicates and observer promises, and optionally omit some forms. For this subclass the following hold.

1. Even with **zero** supplier bits there is a common reader with $`O(b^2)`$ report bits, independently of $n$.
2. For every positive integer $`d\le n-p`$, the full relation with predicate copies has a single task requiring $`q\ge d(b-2d)`$ against **every** first map of length $p$. In particular one may take $`d=\lfloor b/4\rfloor`$ when $`b\ge4`$ and $`n-p\ge\lfloor b/4\rfloor`$. For $`b\ge8`$ this gives $`q\ge b^2/16`$.
3. No bounded coloring of the forms can ensure that any three forms of one color reached by a first class have a common incident supplier, uniformly at $`p=\lfloor\delta n\rfloor`$. Thus even in this quadratic subclass that strengthening of the pairwise coloring test fails.

The full relation has triangular length $n$, so item 2 also gives a lower bound on the original supremum with $`R=n`$. All binary vector spaces here are finite. The only extra cost in the upper proof beyond the [vote test](gates.md) is to describe projected vectors of a small set of witnesses. It does not send the basis forms.

## Length and simultaneous misses

For any set $E$ of forms its triangular length on all suppliers equals its span dimension. In a triangular list each form lies outside the span of its successors, by evaluating on its diagonal supplier. Conversely, for independent forms the evaluation map onto the corresponding binary coordinates is surjective, so one can realize the unit vectors. The uniform supplier distribution misses all of $E$ with probability exactly $`2^{-\dim\langle E\rangle}`$ by counting the common kernel. This gives [admissibility](majority.md#two-prices) at price one.

## A reader that never needs to know the subspace

Use the [vote list](gates.md#one-large-record) on all forms, with $`\rho=1/2`$, $`\eta=1`$ and $`k=b+3`$. The proof there uses just the hit mass and the simultaneous miss inequality. In detail, with $`K=2^b`$ and $`h(x)=\beta(x,y)`$ retain labels of mass at least $`1/(8K)`$. For each form, at least $`3/8`$ of the normalized retained mass belongs to the image of its support. For each retained label the forms on which it is absent have span dimension at most $k$. The VC dimension of the family of images restricted to retained labels is therefore at most $`k+1`$, using the first label in a triangular list. Send a list of $`O(b)`$ labels approximating all these masses to error $`1/16`$ by the [sampling fact](sampling.md#a-sampling-fact).

Use the answer with more than three quarters of the votes when it exists. On permitted questions at least $`5/16`$ of the positions witness the correct answer. Thus the rule is correct when it decides. Let $E$ be the forms of permitted questions for which it does not decide. In an independent subfamily of $E$ each form excludes at least a quarter of the positions, and each position is excluded at most $k$ times. Hence

```math
r=\dim\langle E\rangle\le 4k.
```

Choose an ordered basis $`z_1,\ldots,z_r`$ for this span and let $`v(x)=(z_i(x))_{i=1}^r`$. For $`r\ge1`$ choose $`s=8r`$ suppliers $`x_j`$ so that for every two nonzero vectors $`c,c'\in\mathbb F_2^r`$, including equal vectors, some $j$ satisfies

```math
c\cdot v(x_j)=c'\cdot v(x_j)=1. \qquad (1)
```

Independent uniform draws suffice with positive probability. Each vector of evaluations is uniform. For distinct nonzero coefficients the two bits are independent, and for equal ones they coincide. Failure probability is at most $`2^{2r}(3/4)^{8r}\lt1`$. Fix deterministic choices.

Send $r$ and the $s$ pairs $`(v(x_j),h(x_j))`$, padding for the public maximum $`r=4k`$. At $`r=0`$ omit the pairs before padding. The total length including votes is $`O(b^2)`$. For an undecided question compute the predicate $`t(l)=D_2(l,z)`$ of the actual copy. For each nonzero $c$ consider the values $`t(h(x_j))`$ at positions with $`c\cdot v(x_j)=1`$. If a list is constant, use that constant. All lists are nonempty and any two have a common position by (1), so two constants cannot disagree. Default to zero if none exists. When an answer is required, the true coefficient vector of the form in the basis gives a constant list of the right bit. This proves item 1, even though the reader cannot identify that vector.

## Packing label sets after an arbitrary first map

Use the [universal task](universal.md#a-task-forcing-all-the-edges) with all nonzero forms, all Boolean predicate copies and all supplier labelings. Fix any first map. A largest class $F$ has size at least $`2^{n-p}`$, so its linear span has dimension at least $`n-p`$. Take a surjective linear projection $`v:\mathbb F_2^n\to\mathbb F_2^d`$ whose image of $F$ spans the codomain. For instance map $d$ independent members of $F$ to the coordinate vectors and extend linearly on a basis. Every nonzero linear form on the projected space yields a question meeting $F$.

It suffices to consider $`2d\le b`$ since otherwise the claimed bound is nonpositive. Put $`N=2^d`$. Choose a collection of $N$-subsets of the $K$ labels with pairwise intersections of size less than $d$. There is one of size at least

```math
(K/N^2)^d=2^{d(b-2d)}.
```

Indeed for fixed $S$ of size $N$, the probability a uniform $N$-subset contains a particular $d$-subset of $S$ is at most $`(N/K)^d`$. There are at most $`N^d`$ such subsets. The neighborhoods with overlap at least $d$ around a maximal collection cover the entire space, proving the size estimate.

For each chosen $S$ take a bijection $`g_S:\mathbb F_2^d\to S`$ and label by $`h_S=g_S\circ v`$. For two different sets $S,T$ there are fewer than $d$ points in $`g_S^{-1}(S\cap T)`$. Some nonzero linear form $c$ vanishes on them all. The question $`c\circ v`$ meets $F$, but on its **full** support the labels of $`h_S`$ avoid all of $T$. The predicate distinguishing these two disjoint images forces different reports at the one first message for $F$. This gives the required clique. The task was fixed before the first map, although the clique can depend on it.

## Failure of a stronger coloring rule

Use the same largest class and projection with $`d=n-p`$. Given any fixed number of colors, take $d$ large enough to force a monochromatic triangle in an edge coloring of the complete graph on $d$ vertices. This elementary Ramsey fact follows by repeatedly taking one vertex and retaining a largest single-color neighborhood among the rest. With sufficiently many starting vertices one can take one more vertex than the number of colors and still have a vertex left. Two of the selected vertices have the same outgoing color and make the triangle with the last vertex.

Give edge $`ij`$ the color of the question with form $`v_i+v_j`$. Every such question meets $F$. The three forms of a triangle sum to zero, so no supplier can give value one to all three. This proves item 3. In particular even the questions admitted somewhere in one first class need not admit a constant coloring into families with three-wise intersection. The upper proof uses pairwise intersection of the projected tests instead.
