# What symmetry costs a checker on sentence text

**SYMMETRY · transfer mismatch.** There is a fragment of first-order sentences with one order comparison where an ordinary checker takes polynomial time even in the combined input length. If $h$ of the $m$ names in the description must remain interchangeable throughout the circuit, the optimal largest orbit of gates is $`2^{\Theta(h)}`$ for large $h$. These statements concern **the same bits**. The general inspector’s time bound permits the large symmetric construction on this fragment. This rules out deriving the needed orbit bound from output invariance or from that time requirement alone.

## Decision and input

Use the [sentence construction and equation (1)](guard.md) with the six Boolean relations $`R^j_a`$ for $`1\le j\le3`$ and $`a\in\{0,1\}`$. Membership means that the $j$ bits sum to $a$ modulo two. Exactly $`q(m)=2(m+m^2+m^3)`$ text bits vary, independently. They give the relation table $A$ on $m$ names. Every setting is a valid sentence. The inspector checks order independence on all structures through the unary bound $n$. Its **negative** answer occurs exactly when $`n\ge d`$ and $`A\to B`$, where $B$ is the fixed Boolean template. Only the directed path of size $d$ can witness it, by a single adjacent exchange. One can take $`d=2`$ or $`d=\max(2,m)`$ before receiving the bound.

The answer is invariant under every permutation of the $m$ names. Transport the witnessing map by inverse permutation. This action on the holes of the printed formula is different from reordering the $d$ vertices of a tested digraph. In particular, a symmetric circuit on digraph vertices for each **fixed sentence**, taking the order as an input relation, may have the truth of $`A\to B`$ hardwired. It gives no orbit bound in $m$ for a circuit taking the text as input.

### What the ordinary checker sees

Recognize the syntax and read the holes by their text offsets, using the binder positions as a linear order of the names. This gives an ordered table without any query to the path evaluator. In that order, the standard column-span criterion for an affine table is equality of the ranks of the coefficient and augmented matrices over the two-element field. Use one row per slot, a zero row for absent tuples and multiplicities modulo two for repeated coordinates. The right-hand bit of a marked row is its relation label $a$. Each matrix has at most $`q(m)`$ rows and $`m+1`$ columns. Both ranks have polynomial bit cost by elementary linear algebra. See also the [classical comparison preceding Theorem 5, ITCS 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.35/LIPIcs.ITCS.2026.35.html). The criterion and comparison with $n$ give one polynomial-time test on this syntax. Neither ranks nor an ordered enumeration of the names are primitive queries in [the symmetric majority model](orbits.md).

For two or more names, no equivariant procedure assigns them distinct positions in a fixed list on every unordered table. On the empty table every transposition is an automorphism, so its two names would have to receive the same position. If a name-to-position bijection $`P(i,u)`$ is supplied as an extra relation, even a fully symmetric circuit can recover each ordered table bit by

```math
T_{R,\bar u}=\bigvee_{\bar i}
  \left(A_{R,\bar i}\land\bigwedge_{b=1}^{r_R}P(i_b,u_b)\right). \qquad (3)
```

Permutations move names and rows of $P$ together. Each $`T_{R,\bar u}`$ is fixed. There are $`O(m^6)`$ gates and wires for this conversion, and an ordinary polynomial circuit on the ordered bits can sit above it with every gate fixed. The answer is independent of the supplied bijection since every resulting ordered table is isomorphic. Only bijections are promised for this control. A disjoint order of length $m$ without $P$ supplies no such link. If the link is hardwired to the print order, a name permutation need no longer preserve it.

## Partial access to names

Keep the original inputs. Fix a set $F$ of individually distinguished names and let $H$ be its complement of size $h$. Only the permutations fixing $F$ pointwise must lift to the wiring. Both sets are specified independently of the table. Measure the largest orbit as in [the lower bound](orbits.md). For $`n\lt d`$ the answer is constant. For every $`n\ge d`$ we obtain

```math
\binom h{\lfloor 2\lfloor h/12\rfloor/8192\rfloor}
  \ \le\ \min_C\ \max_g |\mathrm{Orb}_C(g)|
  \ \le\ \max\{1,h^3,2^h\}                                      \qquad (4)
```

for all sufficiently large $h$. The upper bound works for every $h$. The minimum is over symmetric majority circuits for the bounded answer on the entire template at those parameters. The lower bound is [equation (2)](orbits.md) and permits any total size.

**Upper bound.** Give each coloring $`c:H\to\{0,1\}`$ a copy of a circuit on the fixed ordered domain $`F\sqcup\{z_0,z_1\}`$. Keep names in $F$ and replace $`i\in H`$ by $`z_{c(i)}`$. Mark each image tuple by OR over its preimages. Add the unary marks $`R^1_b(z_b)`$ for $`b=0,1`$. These pins force the two new symbols to their indicated values. Take the disjunction of the image tests for a map into $B$, complementing for invariance.

* If $A$ maps to $B$, use its restriction to $H$ as the **one common coloring** and keep its values on $F$. The image maps to $B$ with the pins.
* In reverse compose an image map with the replacement of names. This preserves every marked tuple. OR of duplicate marks loses no requirement. Choosing colors separately for each slot would fail already for the two opposite unary marks on a single name.

Inside a copy the ordered test uses only fixed indices. A permutation $`\pi`$ of $H$ takes the copy for $c$ to that for $`c\circ\pi^{-1}`$. Corresponding OR gates have exactly the transported input sets. Thus all noninput gate orbits have at most $`2^h`$ elements, and tuple inputs have at most $`\max(1,h^3)`$. Use constants for empty preimages, with distinct slot gates if needed. Each copy has polynomial size in $m$, including all incoming wires. The circuits have size at most $`2^h m^{O(1)}`$ for $`m\ge2`$ and can be generated within this form of bound from the shape and the bound comparison, plus the cost of reading those parameters.

Consequently, along either choice of $d$ with $`n=d`$, **polynomial size in $m$ is possible exactly for $`h=O(\log m)`$**. This compares fixed subgroups supplied with the shape. A preprocessing step that chooses which names to expose after reading the table requires separate accounting. In the extreme cases $`h=0`$ leaves an ordered test, and $`h=m`$ leaves a symmetric exponential circuit. The exponent counts interchangeable description names. The printed text can be much longer.

## The actual clock permits symmetrization

The [target](../../../../../../STATE.md) charges one computable procedure polynomially in $n$ for each fixed sentence. At $`h=m`$ the preceding symmetric upper bound is already admissible. The following general simulation explains why a bound on orbit growth in the number of description names is an extra premise even if structural symmetry is imposed.

Let a computable shape $s$ specify a finite list of $`q_s`$ bit positions, a total computable printing map on their assignments, and a group permuting the positions under which the correct answer is invariant. Assume the shape and bits can be read back from valid descriptions. For this family the following are equivalent.

1. One inspector works in time polynomial in $n$ for each fixed description.
2. One generator on $`(s,1^n)`$ emits a symmetric circuit on the $`q_s`$ bits in time polynomial in $n$ for each fixed $s$. It must be correct on every completion of the shape.

Run the inspector on all $`2^{q_s}`$ printed descriptions at the supplied bound. This costs a finite sum of polynomials in $n$ for fixed $s$. Emit a disjunction of full minterms for the accepting assignments, using a constant for an empty disjunction. Each allowed position permutation acts on literals and permutes the accepting minterms, fixing the output. The additional gate and wire count is $`O((1+q_s)2^{q_s})`$. The generator uses actual halting computations and never asks for the degrees or coefficients of their time bounds. Conversely generate and evaluate, which preserves the per-description clock. This proof requires no advice about the first failing size.

Composition preserves the obstruction whenever the **combined** circuit retains the required lifts and small orbits. For example, the layers can use compatible actions at their shared wires, with an orbit bound for every layer. The ordinary inspector can use binder order and it can pay for large orbits. A different transfer would have to control both permissions. The full least fixed-point inspector and the two-head comparison remain open here. [Source and verification record](checks.md).
