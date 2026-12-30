# Why the cost of the fixed block body grows faster than cubic

**Author theorem for [slack](../../../../../../OBLIGATIONS.md).** Use [the fixed bodies and payment convention](cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Let $`k\ge2`$ divide $m$ and set $`r=m/k`$. Any polytope $`P\subseteq K\subseteq K_k`$ satisfies

```math
 \mathrm{xc}(K)\ \ge
 \max\left\{4pm^2,\ \frac{p r^2}{2}\left(\frac{3}{2}\right)^{k-2}\right\}.
 \qquad (1)
```

In particular, for $`p=m`$ and $`k\to\infty`$, the **minimum total** size with the actual simultaneous affine payments, even with norm parameter one, is

```math
 1\le\frac{c_\gamma(K)}{\mathrm{xc}(K)}
 \le 1+O\left(k^2(2/3)^k\right),\qquad \gamma\ge1 .
 \qquad (2)
```

The upper bound follows by [joining a one-bit lift on the same output](cells.md#3-a-simultaneous-stable-replacement). For $`K=K_k`$ the explicit block tables and bit cells give at most $`p r^2 4^k+4pm^2+O((p+m)^2)`$ inequalities. Thus ordinary and stable replacement sizes both have scale $`p(m/k)^2\,2^{\Theta(k)}`$ at balance, with the exponential base still open. In particular the overhead for stability in (2) is a vanishing **fraction of the ordinary minimum**, irrespective of the gap between the supplied block lift and that minimum. An additive gap is a different question.

## 1. A section using only displayed equations

Restrict by $`H=0`$, removing the guard. Take $`h=k-2`$. Give each left block a flag $a$, a copy of the corresponding right flag, and bits $`U_1,\ldots,U_h`$. Use symmetrically a right flag $b$, a copy of the corresponding left flag and bits $`V_1,\ldots,V_h`$. In formulas for an arbitrary block pair $e$ below the flags and bits refer to its own two endpoints. Correspondence for the copies uses a fixed perfect matching of blocks.

For any expression linear in singles and opposite products, brackets denote its visible reading, with total mass one. Brackets indexed by a label read that label's mass and first moments using the selector and selector-bank entries. Use the following equations.

1. For each flag $a$ and its opposite copy $a'$ impose $`[a+a'-2aa']=0`$ and $`[U_i-U_i a']=0`$ for every bit. Do likewise for the right flags and their bits. Each term is nonnegative on the matched table. Hence each positive entry there has $`a=a'`$ and $`U_i\le a`$. The **full block marginal** at that label now enforces $`U_i\le a`$ in every pair involving this left block. The analogous conclusion is $`V_i\le b`$.
2. For every opposite pair and bit impose $`[U_i b+a V_i-2U_iV_i]=0`$. Given step 1 the expression vanishes automatically if one flag is off. At two active flags it is the mismatch indicator. Hence in that table at every label the two strings agree whenever both flags are on.

These are free restrictions on the output of **any** proposed lift. To prove validity at a fractional point one can use any existence witness in $`M_k`$ by containment. Sums of nonnegative entries vanish only termwise. Nothing requires access to that witness from the new lift, a distribution on the whole word, or a common string in tables involving different pairs.

For columns, choose a label $j$, left and right flag words $`\alpha,\beta\in\{0,1\}^r`$ and a set $`T\subseteq[h]`$. Use a one-selector atom with exact copies and bits equal in each block to its flag times the characteristic vector of $T$. These columns belong to $P$ and satisfy every restriction. Keep all indices even for repeated points, using one preimage per point across all rows.

## 2. Two different losses with the same mixed coefficients

Index rows by an opposite block pair $e$, a set $`S\subseteq[h]`$ and a binary mask $`q\in\{0,1\}^p`$. This mask is independent of the sprint word choices. Write $`x=\sum_{i\in S} U_i`$ and $`y=\sum_{i\in S} V_i`$. The row slack on the section is

```math
 [(a-x)(b-y)]+\sum_{j:q_j=0}[1-a-b+x]_j .
 \qquad (3)
```

Only the affine correction depends on the label. In particular no selector times a mixed product is being read. To see nonnegativity, evaluate inside each table of $e$. At flags $`11`$ we have $`t=x=y`$. At the other flags the first term vanishes. The two values are

| Flags | $`q_j=1`$ | $`q_j=0`$ |
|---|---|---|
| $`00`$ | $0$ | $1$ |
| $`01`$ | $0$ | $0$ |
| $`10`$ | $0$ | $x$ |
| $`11`$ | $`(1-t)^2`$ | $`t(t-1)`$ |

The entry at $`11`$ in the second mode is nonnegative because $t$ is an integer **inside each table atom**. Every row attains zero, for instance with flags $`01`$. This proves validity on the complete section without rounding its means. These rows test extension size of a fixed body. They do not change the required payment experiments.

On the selected columns at flags $`11`$, $`t=|S\cap T|`$. Both modes vanish at a singleton intersection. Mark entries with disjoint sets, flags $`11`$ and $`q_j=1`$. They all have value one. With $`W=2^p`$ masks and $`Z=4^r`$ flag words in the two banks together, their number is

```math
 r^2\,3^h\,p\, (W/2)\,(Z/4).
 \qquad (4)
```

## 3. One positive rectangle covers few marks

As in [the exact one-bit count](cells.md#2-exact-rectangle-count-after-projection), any lift gives a cover of the positive entries by at most its inequality count. We bound the marks of one positive rectangle, allowing positive unmarked entries as well.

At each represented column label $j$ let $`A_j,B_j`$ be the sets of flags on the left and right that are one on **every** column of that label in the rectangle, across all sets $T$. Put $`E_j=A_j\times B_j`$. Order the represented labels by increasing $`|A_j|+|B_j|`$, breaking ties arbitrarily. Number the positions from zero.

Fix an edge $e$ with a mark. Let $i$ be the first position with $`e\in E_j`$, and let $u,v$ be the two set sizes at that position. Two observations control the count.

* For every row using $e$ the mask must be zero at all $i$ earlier labels. Otherwise a column missing one of its flags gives zero in (3).
* Take every set $S$ used in rows for $e$ and every set $T$ occurring in columns at labels with $`e\in E_j`$. No such cross pair can have singleton intersection, by the $`11`$ line of the table. There are at most $`2^h`$ disjoint pairs among these sets by [C1, Kaibel and Weltge v6, Theorem 1, proof on p. 3](https://arxiv.org/pdf/1307.3543v6#page=3). Here the input is their bound on valid sets of disjoint pairs, before dividing the total by that bound.

For clarity, the cited induction makes a cover by two families using the last position. Project pairs that use this position on the left into one family, and pairs that use it on the right into a second. For a pair using neither side add its projection to a family whenever the corresponding extension using that side is absent. At least one extension is absent since the two would cross at exactly the last position. Within each family the opposite side never uses the last position, so projection preserves validity and is injective there. This bounds the original count by twice the bound in one fewer position, starting at one.

Now fix one of those disjoint pairs $`S,T`$. Let $t$ count the labels with $`e\in E_j`$ seeing this $T$. If $`t=0`$ there are no marks for this triple. Otherwise all $t$ mask bits must be **one**, since the second mode is zero at disjoint $`11`$. These bits are distinct from the earlier $i$. All marked columns come from these labels, because a first-mode row forces both flags everywhere at its label. Each of the $t$ labels has at least $`u+v`$ fixed ones. The number of marks for this triple is at most

```math
 \frac{W}{2^{i+t}}\frac{t Z}{2^{u+v}}
 \le \frac{WZ}{2^{i+1+u+v}} .
 \qquad (5)
```

At most $uv$ edges have first position $i$. Multiplying (5) by $`uv\,2^h`$ and using $`uv\le2^{u+v}/4`$ bounds the charge there by $`2^h WZ/2^{i+3}`$. Summing the geometric series gives $`2^h WZ/4`$ per rectangle. Division into (4) gives the second term in (1). The first term is the one-bit count by containment. The sorting step keeps the factor $`r^2`$ even when different labels force different edges. Applying the single-pair lower bound repeatedly without this step would charge some inequalities multiple times.

## 4. Limits and checks

The proof needs the block marginals for step 1. For a concrete failure when $`k\ge3`$ in $`M_1`$, set all bit means to one half at one selector, and use identical fair bits on each matched flag-copy pair and each bit-copy pair. Use identical fair bits for every pair of types $`U_i,b`$, $`a,V_i`$ and $`U_i,V_i`$ in the second equation. Take the two flags $`a,b`$ opposite almost surely at a chosen crossing. Fill all unused pairs independently. The individual two-bit tables have consistent means. All the displayed equations hold, yet for $`S=\{i\}`$ the first mode is $`0-1/2-1/2+1/2=-1/2`$. Thus the projected rows (3) cannot be inferred even from the one-bit inequalities and those equations. The result makes no claim about an arbitrary added summand or signed graph.

**Provenance.** The [published dependency C1](../../../../../../LITERATURE.md) supplies the single-intersection bound. The [journal DOI](https://doi.org/10.1007/s00454-014-9655-9) and arXiv v6 were checked in the [same academic snapshot](cells.md#4-boundaries-and-verification). The authors flag a correction to the definition in their Lemma 2, so the locator here uses v6 of 25 February 2016. The rectangle connection is proved directly for these rows. S2AG returned 13 incoming matches and no outgoing ones, Crossref nine incoming and one outgoing, and an OpenAlex update on 30 December returned 68 incoming matches for the DOI. Search included unique disjointness, extension complexity, local marginal polytopes and bipartite Boolean quadric polytopes. The extra count here depends on both label-specific modes and the ordering in Section 3. Priority and independent verification remain open.

**Author checks.** [blocks.py](blocks.py) checks 65,786 admissible local assignments with subsets, and all 51,476 maximal positive rectangles at the four sizes in the script. It compares the charges back to the actual marked support. [Blocks.lean](Blocks.lean) checks second-mode arithmetic and (5), the sum at a fixed first position and the geometric summation given their cardinality hypotheses. Axioms were `propext`, `Classical.choice` and `Quot.sound`. Projection, the extraction of forced positions, the disjoint-pair bound and the passage from a cover to (1) are hand arguments.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment
python3 -B "$d/blocks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean")
node graph/github_math.cjs "$d/blocks.md"
```
