# Choices that can read the input

The [fixed-direction test](squares.md) sees a defect in each triple of the [grid extension](grid.md), yet a free cyclic choice succeeds. Here the choices may read **the whole raw word**, with their joint binary cost $t$ charged once. There is an exact test for a given choice, another for existence at unbounded cost, and a packing bound even for the actual guard of an arbitrary redesign.

## Which holes count

Use [the notation and construction of (1)](pivots.md). Write $b(x)$ for the set of zero positions of $T(x)$. The direction set $b$ is used in the proof. The physical signals are positive. At a pivot $x$, individually possible insertions in $b(x)$ and deletions outside it are taken simultaneously to define $R(x)$.

For an upper square with the top missing from $W$, let $y$ be its bottom and $i,j$ its free positions. Count it if there is some $`x\in W`$ below or equal to $y$ with

```math
(y\setminus x)\cup\{i,j\}\subseteq b(x).
```

For a lower square with the bottom missing, take $y$ to be its top. Count it if some pivot $x$ above or equal to $y$ requests every deletion down to the missing corner, meaning $`((x\setminus y)\cup\{i,j\})\cap b(x)=\varnothing`$. All three present corners must be pivotal as before. For constant choices this gives precisely the old test by taking $`x=y`$.

**Test.** The three statements below are equivalent.

1. On every coordinate restriction the restricted vector in (1) works for all compatible positive guards there. Keep the directions at the full word and use just the free outputs of the vector with the dual of the guard on that face.
2. For every $`x\in W`$ both $`x\cup R(x)`$ and $`x\cap R(x)`$ belong to $W$.
3. No square counts.

On any face through $x$ the restricted image agrees with $R(x)$ on the free positions, since all single changes tested there are free. Extend the image by the pinned positions of $x$. As the face varies this gives the entire interval between the two words in item 2. Apply (4) on each face and order convexity.

If the union fails, take a minimal subset of the requested individually possible insertions that exits $W$. There are at least two. Save any two for last. The others lead to a square counted from $x$. Conversely, a counted upper square has a pivot $x$ from which every insertion to its missing top is individually possible. Indeed any such single insertion lies below one of the two pivotal side corners, and above $x$. Thus the union contains the missing top, which activates $A$. Reverse all inclusions and use $D$ for a lower square.

Checking only $b(y)$ can miss every defect. Take three bits, $`D=1`$, $`A=x_1\land x_2\land x_3`$ and cyclic $`T_i=x_{i+1}`$ with wraparound. At each singleton one of its two missing bits is blocked by the direction. Still $`R(000)=111`$. All three upper squares count from zero. If $D$ instead requires a nonempty word, the same cyclic choice passes item 2. At each singleton it adds one bit and at each doubleton it removes one bit. The product with exact grid orientations and other such triples still passes item 2.

**Payment for exceptions.** Count only low upper and high lower squares for the actual guard. Take any maximal disjoint packing of their triples of present corners, of size $`\nu`$. Use all the packed corners, sorted by guard value, as masks in (13). A bad low pivot $x$ lies below the bottom $y$ of a counted low upper square by the preceding proof. The packing meets that triple, so it supplies a low mask above $x$. The dual argument supplies the needed high masks. Thus

```math
P\le 2nh+2n+t+g+3\nu(h+1).
\qquad (18)
```

[The formal repair](Corners.lean) uses exactly these permissions on the motion from $x$ to $y$. Its `image` is the image of (1) on $W$, since the insertion reply is there at most the deletion reply. `Corners.repair` proves simultaneous correction under mask coverage, even for arbitrary pointwise directions. Positivity of the implementation uses positive $T$ in (1). Packing, costs and restriction arguments are separate.

## Existence of a common vector

For every $`x\in W`$ choose a minimal pivot $`\tau(x)\subseteq x`$ and a maximal pivot $`\sigma(x)\supseteq x`$. The exact condition for existence in item 1 without a cost bound is

```math
x,y\in W,\quad x\subseteq y\quad\Longrightarrow\quad
\tau(y)\subseteq\sigma(x).
\qquad (19)
```

This extends [the endpoint graph in (6)](pivots.md) to two copies of **all** pivotal words. If item 2 holds, choose the lower word below the intersection and the upper above the union. Order reversal gives (19).

Conversely define $`Z(x)=\bigcup_{y\in W:\ x\subseteq y}\tau(y)`$. Then $`x\cap Z(x)`$ contains $`\tau(x)`$ and $`x\cup Z(x)`$ lies in $`\sigma(x)`$ at each pivot. Both belong to $W$. Compute the complement of $Z$ as in (7), using all $y$ in place of the maximal words. At most $`2n|W|`$ gates suffice by sharing the clause for each $y$. Taking this as $T$ gives $`R=Z`$ on $W$, since all proposed moves are individually possible. In fact the formula for the complement of $Z$ can supply $s$ directly, for $`P\le 2n|W|+g`$. The size bound can be exponential.

[Incidence.lean](Incidence.lean) proves the equivalence of item 2 for some positive $T$ with (19). It constructs the choices from finite endpoint witnesses and proves that (1) leaves $Z$ unchanged on pivots. Item 1 and the gate bound are hand consequences.

**Strict difference even if the vector may change.** On seven bits numbered zero through six, take $D$ to require some bit among zero through three. A string in the table denotes its set of digits.

| Column | First four positions present | Extra positions present |
|---|---|---|
| $a$ | $01$ | $45$ |
| $b$ | $02$ | $46$ |
| $c$ | $03$ | none |
| $d$ | $012$ | none |
| $e$ | $123$ | $56$ |

Use $`A=D\land[\text{no column contains }x]`$ and the positive continuation $`H(x,z)=A(x)\lor(D(x)\land z)`$. The minimal pivots are the first four singletons and the maximal pivots are the five columns.

For (6), choose a singleton from each column. For each row (one of the four singletons), one column must contain that row and all choices of the columns containing the row. The only possible tuples, in column order, are

```math
(0,0,3,0,1),\quad(0,0,3,0,2),\quad
(1,2,0,1,3),\quad(1,2,0,2,3).
```

If $c$ chooses three then row zero can use only $c$, forcing zero at $a,b,d$. Row one precludes three at $e$. If $c$ chooses zero then row three forces three at $e$. Rows one and two preclude zero at $a,b,d$. Each remaining tuple passes by taking a containing column for each row.

Every tuple fails (19). For the first two tuples, if $e$ chooses one then pivot $26$ lies in just $b,e$ and neither contains both their choices. If $e$ chooses two use $15$ in $a,e$. For the last two tuples use $04$ in $a,b$. Thus in each case that pivot has no possible upper choice. The endpoint graph is connected, so each actual compatible guard is constant on $W$. This example separates the two requirements on one vector across guards. It imposes no lower bound on eliminating any one guard.

## Disjoint failures for the actual guard

One can insist that the starting words themselves witness wrong answers. For each failed low minimal or high maximal pivot in (3), take **one** inclusion-minimal set of individually possible insertions from $`R(x)\setminus x`$ or deletions from $`x\setminus R(x)`$ exiting $W$, with $x$ the failed endpoint. Each resulting coordinate cube has at least two free bits. Every corner except the one opposite the starting pivot belongs to $W$ and has the starting guard value. Keep the missing corner as part of the cube too. Take a maximal disjoint packing of these entire cubes. Write $r$ for the number packed. Then

```math
P\le 2nh+2n+t+g+nr(h+1).
\qquad (20)
```

For a selected upper cube whose missing top is $z$, use **all low pivotal immediate predecessors** of $z$ as low masks. There are at most $n$. Any other upper cube meeting it at a pivot starts below that pivot, and that pivot lies below a selected mask. If the intersection is only at $z$, an immediate predecessor from the other cube is itself a selected mask. Reverse for selected lower cubes. Opposite types cannot meet, since their pivotal colors differ and upper holes satisfy $`A=1`$ whereas lower holes satisfy $`D=0`$. Hence the masks correct all wrong endpoints, including those of selected cubes. The other endpoints stay correct by the safety of (13). Positivity propagates agreement from the endpoints. This proves (20).

**Survival under source and auxiliary redesign, conditional on SM.** Use the [same parameters and selected words as (15)–(17)](squares.md#what-cheap-redesigns-must-contain). On every indicated face, allow a fresh source of size at most $K$ and any fresh positive vector with joint cost $`t\le V/2`$, where $`V=K^\beta 2^{\rho m/2}`$. By (16) and (20), including the final copy of $H$ and bounding the free dimension by $m$,

```math
V\lt (2m+2)K+2m+V/2+mr(K+1),
\qquad
r\gt \frac{V}{3m(K+1)}
\qquad (21)
```

eventually. Thus **every** such choice has exponentially many wrong extremal pivots with disjoint entire witnessing cubes, even with changed guard, branches, and vector on that face. This includes raw choices such as those that repair the grid. It is a structural consequence of the earlier fixed-power gap. No stronger separation of unrestricted minimum sizes follows here.

**Finite checks.** [directions.py](directions.py) enumerates all distinct pivotal sets through three bits, all positive choice vectors, and both incidence conditions. It tests the face criterion, coverage of failures by both packing rules, and cyclic directions. It also checks all 72 lower tuples of the seven-bit example and verifies the whole-cube construction on its 48 pivotal words.
