# One free bit per entire incident row

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Strengthen the [hidden ring](overlap.md#hide-the-whole-ring-from-these-tests). Each free bit can now vary exactly eight decoded entries on eight labels disjoint from those of every other bit. An arbitrary nonlinear function of **all** entries and both signed fields incident to any one label depends on at most one free bit. Nevertheless a nonpositive cut still has to give every terminal relation. All entries can be made strictly positive. This is a section of the full registered grid.

## Switches of constant weighted degree

Use $`m\ge3`$ ring segments, $`h\ge2`$ controls per segment and $t$ the least odd integer at least $h$. Follow the [two kinds of paths](../cc-reflect/cycles.md#the-restriction) with the same segment bits $`x_{ja}`$. Each bit is used once directly and once complemented. Replace each of the $`2mh`$ controlled edges by a path of length three with two private internal vertices. Use the control on the middle edge and make the outside edges constant. The total number of original and private vertices becomes $`u=m(t+5h)`$. A completed replacement still reverses color. An incomplete one puts no constraint between its endpoints.

Make a twin $`i'`$ for each vertex $i$. Include all twin edges $`ii'`$ and both copies of every constant edge at weight two. On a middle edge $`ij`$ with private endpoints choose a weight $`s\ge2`$, using the same weight for both alternatives below.

| Control | Add weight $s$ on each of |
|---|---|
| Present | $`ij`$ and $`i'j'`$ |
| Absent | $`ii'`$ and $`jj'`$ |

In the absent case the two earlier twin edges receive more weight. There is no new connection across that switch. The total added weight is always $`2s`$ and each of these four vertices gains exactly $s$. The underlying graph is bipartite precisely when the original ring is. A valid coloring of the original graph extends along the substituted paths, then to the opposite coloring on the twins. Conversely it restricts to an original coloring. A selected odd cycle extends in the first copy alone by replacing the present links. No odd cycle may be lost in a cancellation.

Use $`q=2r-1`$ variable labels with $`2u+3\le q`$. Pick three isolated labels $I$ among the unused ones. Every variable, even an isolated one, is included when forming the [bundles](overlap.md#which-inputs-the-sign-resolves). Write $`s_{ij}`$ for the total weight on variable pair $`ij`$. Put $`L=r(r-1)`$, take a power-of-two base $`A=2^{\lceil\log_2(128r^4)\rceil}`$ and reserve $`R\ge 2mh`$ blocks for switches. Put one switch in each of $`2mh`$ distinct blocks, using $`s=A^l`$ in slot $`1\le l\le R`$. Put $`D=A^{R+1}`$ and $`U=A^{R+2}`$. Form

```math
 Y=3P_p-C+\sum_{i\lt j}s_{ij} B_{ij}
                   +D P_I+U\left(P_p+\sum_iP_{pi}\right).       \qquad (10)
```

The middle high block is now **one triple**. This change forces a split of three completely interchangeable labels.

## Signs, symmetry and the encoding

Use the same loss $`f_Y`$ and padded averages as in [the calculation with two backgrounds](overlap.md#hide-the-whole-ring-from-these-tests). If the sum of the $m$ segment products is odd, the odd cycle and positive bundles absorb $C$ with nonnegative remaining coefficients. All added terms are genuine. Otherwise take $p$ and a coloring of the actual graph, splitting $I$ one against two. The extra masks meet this cut once or twice and $`f_Y=-L`$. These certify the genuine and strictly forbidden sides with their actual signs.

The top block again forces $p$ present and all fillers absent at any nonpositive cut. The exception with $p$ and a single filler and no variable has strictly positive loss by a present edge. Violating any actual edge would cost more than $L$ by the two masks $`P_{ij}`$ and $`P_{pij}`$. Selecting zero or three of $I$ costs $`DL\gt L`$. Thus all nonpositive cuts are strict, split $I$, and obey (9) from [the previous construction](overlap.md#hide-the-whole-ring-from-these-tests), namely

```math
 b_j\oplus b_{j+1}=\prod_{a=1}^h x_{ja}
```

on the original terminals. Here $`b_j`$ denotes membership of the first copy of terminal $j$. Positive cut losses are at least one by integrality. The negative field prints $C$, the positive field every other term.

There are fewer than $`3r`$ constant edges including twin edges. Each bundle uses $`2q+1`$ masks with multiplicities, so the positive low block uses at most $`3+6r(2q+1)`$ masks. A switch block uses $`2(2q+1)`$ masks. The two high blocks use one and $`2r`$ respectively. Thus each digit in base $A$ is below $`A/2`$, and $`3P_p\ge C`$ prevents borrow from a switch block. The width required is $`(R+3)\log_2 A`$ per field. With $`w=dJ=\Theta(r^7)`$ take $`R=\lfloor w/(2\log_2 A)\rfloor-3`$. This leaves room for $`\Omega(r^6/\log r)`$ disjoint slot choices **per switch** even for $`mh=\Theta(r)`$. There is no need to generate any search over placements.

For definiteness shift the whole printing up by the remaining $`\ell=w-(R+3)\log_2 A`$ places. Add the same integer one to every positive low field of width $`\ell`$ and zero to every negative low field there. This means the decoded array is $`2^\ell Y+\mathbf1`$ with $`\mathbf1`$ the constant edge array. It is genuine whenever $Y$ is since uniform clique averaging gives a positive constant. Each entry is now positive, while $`|f_{\mathbf1}(S)|\le d\lt2^\ell`$ for large $r$, so **all cut signs** persist. This avoids relying on any answers at ties. Using the unshifted version is also valid. All field layouts, powers and printed names at fixed slots have polynomial bit length and are evaluable by polynomially many bit operations. These are choices of input examples for a lower test.

**Symmetry.** Every permutation of $I$ fixes the array and both fields as indexed by unordered labels. No equivariant subset rule on these data can give a nonpositive cut. Equivariance means that permuting the labels permutes the proposed subset in the same way. This failure also holds for **any equivariant graph** on the labels followed by the [canonical bipartite selection](overlap.md#the-observed-test). If three interchangeable vertices are included, all or none of their internal pairs are edges. All three edges preclude bipartiteness. With no internal pairs they either share a neighbor, forcing one color, or are isolated and all taken. Identical treatment also holds if all three are omitted. This includes arbitrary level intervals of the three scores there when the distinguished pin is outside $I$ and the retained vertex set respects the triple. For those particular pin tests, a wrong pin still removes $p$ by strict ordering, even with label tie breaks in choosing the remaining fillers. The true pin removes exactly the fillers. These statements allow a decision rule to break other symmetries. Selecting by label **within** $I$ can evade this individual obstruction.

## Locality of the varying entries

Recall $`d_i=\sum_j s_{ij}`$ and $`D_0=\sum_{i\lt j}s_{ij}`$. Both are fixed over this literal section. The bundle sum's variable pair entries are

```math
                     2L((q-3)s_{ij}+d_i+d_j).
```

All other entries in the sum depend only on degrees and total. Indeed $`pi`$ has value $`2Ld_i`$, and pin-filler and filler-filler entries have fixed contributions per bundle. A variable-filler entry gets $`2(r-1)(r-3)`$ per unit when the variable is off the edge, and $`(r-1)(2(r-2)+(2q-3)(r-3))`$ otherwise. These formulas also hold separately for the two equal-weight edges of each switch block. Thus changing a switch alters exactly its four indicated pairs by $`\pm 2L(q-3)s`$. The controlled edge and the complementary one use disjoint private vertices, giving exactly eight pairs on eight labels per free bit. Different bits use disjoint label sets.

Every affected field varies only within the corresponding switch block. Its individual digits are constants or literals on one free bit. In the [packed representation](../cc-reflect/packed.md) there is no borrow and a high zero per block. For complemented Gray digits the high zero separates neighboring blocks, and the fixed leading bit at each translated field separates fields. A varying Gray digit can also be assigned to the one block it reads, allowing the adjacent fixed separator when needed. Thus both an individual digit and a full incident row have the claimed locality. On this section any fixed low-degree polynomial over the two-element field in arbitrary star observations has at most that degree in the literal bits. Here a star is the set of pairs containing one specified label.

## Checks

[Twins.lean](Twins.lean) checks incidence conservation, the entry change, path reversal, the strict cost of failing to split a triple and the common-color implication. All five printed declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [switches.py](switches.py) imports [the overlap driver](overlap.py). It compares both real bundle patterns at $`r=5`$, then checks all 576 switch configurations for $`m=3`$ at $`h=2,3`$ with $`r=41,56`$ respectively. It finds 176 odd and 400 even graphs. It constructs the unshifted arrays by formulas at zero, at each one-bit change and at all ones, checking 48 and 72 disjoint varying rows and the split loss when even. It does not allocate zero padding. General graph, dominance, encoding and symmetry arguments are by hand. No independent verdict or priority claimed.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features
python3 -B "$d/switches.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Twins.lean")
```
