# Separate the vertex choices from the edge choices

**GLOBAL.** Write $`N=\binom n2`$. Let $A,B$ be simple graphs on $n$ vertices with $`|A|=t`$, $`|B|=t+d`$, $`d\ge0`$, with no copy of $A$ contained in $B$. Accept every relabelling of $A$ and reject every relabelling of $B$ by one nonuniform binary AND and OR circuit. Count gates once, with free inputs, constants, wires and fan-out, arbitrary sharing, depth and redesign for each pair. Outside the two orbits the answer is free. An ordinary circuit can also use NOT.

Fix $`r\ge1`$ and suppose every degree in $A$ is $r$ or $`r+1`$. Write $`H(X)`$ for the set of vertices of degree at least $`r+1`$ in $X$, called high vertices, and put

```math
a=|H(A)|,\quad b=|H(B)|,\quad g=b-a,\quad
E=\sum_v\max(0,\deg_B(v)-r-1).
```

If $B$ has a degree below $r$, test minimum degree at least $r$. If $`b\lt a`$, test for at least $a$ high vertices. Both are positive polynomial tests. Hence assume henceforth that $B$ has minimum degree at least $r$ and $`g\ge0`$. The two degree sums give

```math
g+E=2d. \qquad (1)
```

For each fixed $r$ the positive separation price is at most

```math
n^{O_r(1)}\left(1+\binom bg\right)^2 2^{2(r+2)d}. \qquad (2)
```

In particular this is polynomial throughout $`d\le C\log_2 N`$ if $g$ is bounded, even if $E$ tends to infinity and both degree classes have linear size. It is also polynomial if $`b=O(\log n)`$. The proof only uses ordinary recognition of $A$. The [common ordinary premise](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) suffices, and [Luks, JCSS 1982, sections 2–3](https://ix.cs.uoregon.edu/~luks/iso.pdf#page=1) already supplies this part unconditionally. Reject degrees above $`r+1`$ with ordinary logic and use bounded-valence graph isomorphism on the remaining domain. Hardwire $A$ and unroll the polynomial computation with a common polynomial size for fixed $r$. No bound on the maximum degree of $B$ was imposed.

## A positive way of passing signed information twice

The [residue argument for deletion cards](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#identifying-a-feasible-word-using-both-signs) has the following useful form. At each coordinate let positive bits allow inclusion and omission. Consider words of one specified weight respecting these permissions. Assume that on a required positive there is exactly one such word. On each negative let there be at most $M$ such words. A further circuit can use both signs of a feasible word along with the **unchanged** positive data. It should accept at the unique positive word, and reject at each feasible negative word.

If the words have length $m$ and the application has at most $`2^N`$ distinct raw negative inputs, one can compose these tests using polynomial overhead in $`m+N`$ and a factor $`(1+M)^2`$ in the price of the further circuit. The permissions and earlier replies are shared. For clarity, here is the construction.

* Label a word by the sum of coefficients at its ones modulo $`1+M^2`$. For a fixed negative input, independent uniform coefficients have collision probability below one half over its whole list. Each distinct pair has one coefficient with difference one or minus one. For $`M\le1`$ no distinction is needed. Take $`N+1`$ independent labellings and fix a family for which every negative has some injective labelling by the union bound.
* At each labelling a positive table over prefixes, selected weight and residue tests existence. Start at weight and residue zero. Keeping a bit requires its inclusion permission and increments weight and residue by one and its coefficient respectively. Omitting it requires omission permission and preserves both indices. OR the arriving transitions. Also compute existence with each bit forced either way by disabling the other transition. This uses $`2m+1`$ tables of size $`O((m+1)^2(1+M^2))`$. One may impose exact local counts or permitted patterns on disjoint blocks by finite additional table states as specified below.
* At each residue conjoin existence with the further test using the forced flags as its two input signs. Ordinary gates on signed data propagate both signs by De Morgan's laws. OR over residues and AND over labellings. A positive has exact signs at its own occupied residue for every labelling. A negative has one labelling where all occupied residues supply exact signs and reject. Empty residues fail and other labellings cannot rescue it.

For nested uses, choose the inner labellings to work simultaneously for every required raw input **and** exact auxiliary word. Here there are at most $`2^{N+n^2+n}`$ possibilities, so $`N+n^2+n+1`$ repetitions suffice with the same polynomial overhead. Auxiliary signs can be arbitrary at collisions. Every composed gate is positive in the wires it receives.

### First pass over vertices

Let $z$ be the raw graph. At each vertex allow inclusion if it belongs to $`H(z)`$ and allow omission always. Ask for $a$ included vertices. On a lower copy the unique possible list $D$ is its high set. On an upper copy there are $`\binom bg`$ lists. For each such signed list define

```math
m_i=r+[i\in D],\qquad \sum_i m_i=2t .
```

On a lower input these are its actual degrees. On an upper input all its degrees are at least their respective $`m_i`$.

### Second pass over edges

For a candidate $t$-edge word, inclusion of $`e=ij`$ requires $`z_e`$. Omission requires that the degrees of both $i,j$ after clearing $e$ are at least $`m_i,m_j`$ respectively. The selected threshold is a positive gate using the two signs of the corresponding membership bit. The lower word is feasible and unique.

For an upper copy $y$ write $`s_i=\deg_y(i)-m_i`$. These nonnegative integers sum to $`2d`$. Every present edge permitted to be omitted has **both** endpoints in $`S=\{i:s_i\gt0\}`$. Thus the number $u$ of such edges satisfies

```math
2u\le\sum_{i\in S}\deg_y(i)
\le\sum_{i\in S}(r+2)s_i=2(r+2)d. \qquad (3)
```

Every feasible word is obtained by omitting $d$ of those edges. There are at most $`2^{(r+2)d}`$ choices. None can be a copy of $A$. At a signed feasible word simply use the ordinary recognizer of $A$. Applying the two composition bounds gives (2). A per-vertex quota assignment was paid for just once per outer residue. There is no separate factor for its physical placement.

A related easy case needs no outer pass at all. Write $`e_X`$ for the number of edges induced by $`H(X)`$. Testing the number of edges touching at least one high vertex is positive. Unless this separates, comparing those counts gives

```math
e_B\le e_A+(r+1)g+E\le e_A+2(r+1)d .
```

Use the constant requirement $`m_i=r`$ for the edge pass alone. The permitted upper omissions are confined to those $`e_B`$ edges. Every lower copy itself is feasible since absent edges can be omitted. So $`e_A=O(\log n)`$ also suffices throughout the logarithmic range, even if $g$ grows and both degree classes are large.

## A stronger condition on the common collection of pins

Apply the elimination in [the anchored comparison (20)–(22)](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/pins.md#states-and-conclusion), taking the nonnegative surplus as in [its model](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/result.md#model-and-quantifiers). Recall that a state $f$ is a partial bijection of at most $k$ matched vertices. Each paired source and target is placed at the same prescribed physical label in the respective promises. Earlier erased states supply positive separators for every physical placement, on the unchanged graph. Keep all earlier rules. Take a positive integer $J$.

Delete any state mapping a high vertex to a low vertex by its degree test. Write $p$ for the number of low to high matches in the state. If $`p\gt g`$ the threshold on the number of **free** high positions separates. For the remaining states with a place free, let $`P_f`$ be the set of free high target vertices to which some free low source vertex can be paired in a still retained one-pair extension. Add the deletion rule

```math
\binom{|P_f|}{g-p}\le J. \qquad (4)
```

Indeed the signs of the intended source high set at pinned positions are fixed constants. If $j$ pinned source vertices are high, the free heights have counts $`a-j`$ and $`b-j-p`$. In the outer pass use only free positions with desired weight $`a-j`$. At each such position allow omission by the OR over free low source vertices of the AND of all earlier extension separators to free high target vertices whose corresponding extensions were deleted. All these gates refer to that same physical position. On a lower low position its own source row passes. On an upper high position the actual target column forces a failure in every row unless its vertex is in $`P_f`$. Hence a feasible upper list omits its $`g-p`$ free high positions only within the image of $`P_f`$. Including the pinned values, every outer list still supplies the quotas for (3). This proves the deletion rule, also when no list exists on the upper side.

For example, with initial price cutoff $s$ and old edge-subset cutoff $H$, the price at the empty state if deleted is at most

```math
(n+1)^{3k+O_r(1)}
\left(s+(1+H)^2+(1+J)^2 2^{2(r+2)d}\right) . \qquad (5)
```

For the old rule in the complement orientation, this display uses the stated ordinary premise, with its exponent absorbed in the polynomial. Alternatively omit that orientation for an unconditional bound. There are at most $`\sum_{i=0}^k n^{3i}`$ entries including physical assignments. In one entry each lookup of an earlier separator uses its output wire, including through the two passes. No new copy on an edited input is needed. Consequently in the surviving alternative to (5), the same hard collection satisfies the **strict reverse** of (4) everywhere it has a place free, along with all retained older conditions.

In particular, take $k$ fixed and $`d\le C\log_2 N`$. If $`g\lt k`$, one could repeatedly pin a promotion until $`p=g`$, when (4) automatically applies. More generally, along any sequence with price exceeding $`n^q`$, $`q\to\infty`$, one may take $`k=\lfloor q/12\rfloor`$ and $`s=H=J=\lfloor n^{q/8}\rfloor`$ under the ordinary premise. Then (5) is smaller than $`n^q`$ eventually. The trivial OR over copies ensures $`k\le n`$. Every state with a free place now has more than $`(q/8)\log_2 n-1`$ possible high targets of promotions. It follows that $`g\ge k`$ and one may successively force $k$ promotions, avoiding any fixed multiple of $`\log n`$ forbidden target vertices at each step. The chosen extension need not lie on the offered bijection. This argument concerns vertices even when some gains occur at target degrees above $`r+1`$.

## The reverse direction has a different cost

One may favour the number of low vertices in $A$ instead. Under the ordinary premise a second upper bound is

```math
n^{O(1)}(1+M)^2(1+L)^2,\qquad
M=\binom{n-a}g\binom{n+E-1}E,\qquad
L=\binom{\binom{2d}2}{d}. \qquad (6)
```

Use $`\binom00=1`$. For bounded $E$ this is again unconditional since $B$ then has bounded degree. It gives polynomial price, for example, when $E$ is bounded, the lower has at most a fixed power of $`\log n`$ low vertices, and $`d=O(\log n/\log\log n)`$.

To prove this, dualize the whole task by complementing graphs and interchanging AND and OR and the constants. The positive inputs in this direction are complements of upper copies. At each vertex consider the unary word for the degree in the complement. Choose a prefix of ones no longer than that word allows, using positive inclusion permissions. Interpret this as specifying an original degree **cap** $`c_i`$ equal to $`n-1`$ minus the chosen length. Require $`c_i\ge r`$, exactly $b$ cap values above $r$, and sum $`2(t+d)`$. The prefix table can process one vertex at a time by choosing among $n$ lengths, tracking total length, high count and residue. To force a bit disallow the incompatible lengths. This has polynomial overhead per residue.

On a complement of $B$ the caps equal all original degrees since their sum is exact. On a complement of $A$ one must promote $g$ of the $`n-a`$ low vertices and allocate $E$ additional units. Allowing all weak compositions among $n$ positions gives the bound $M$. Now use minimum degrees $`n-1-c_i`$ on the complement in the edge pass. At a negative with signed caps, the total slack is $`2d`$. There are at most $`2d`$ vertices of positive slack, giving at most $`\binom{2d}2`$ possible omitted positions. The last ordinary test recognizes the complement of $B$, equivalently recognizes $B$ after flipping the input signs. No feasible negative can pass by noncontainment. Dualizing back preserves the positive price.

Here even $`E=0`$ need not force (6) to be polynomial at full logarithmic surplus. The complement has large degrees. The number of possible missing edges *among* the $`2d`$ vertices can be quadratic in $d$, unlike (3).

## Checks and comparison

[Height.lean](Height.lean) checks (1), the incidence budget for (3) with one endpoint charged per allowed edge, and the free high-count difference used in (4). The factor of two improvement when both endpoints are charged is by hand. All three pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [height.py](height.py) checks 133,575 sets of upper parameters and 745,445 masks on graphs through six vertices, including 21,310 equal-list cases at positive surplus. It also checks 23,967 candidate degree vectors in 337 groups against the counts in (6). The composition and state elimination arguments and asymptotic prices are hand proofs.

The older [bounded degree multiplicity argument](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cells.md) distinguishes vertices using small classes. Here each of the two classes may have order proportional to $n$. The charge in (2) is for their **count difference**. For the ordinary bound see also [Grohe, Neuen and Schweitzer](https://arxiv.org/abs/1802.04659). No priority claim.
