# Two coordinates need no extra decoder bits

**MINIMALITY · decoder · candidate.** For two supplier coordinates, any positive alphabet size $h$, any positive entry length $b$ and any nonnegative integer supplier budget $p$, the two optimized report costs coincide. Their common value is

```math
b\min\left\{k\in\{1,\ldots,h\} :
\left\lceil\frac{h}{k}\left\lceil\frac{h}{k}\right\rceil\right\rceil
\le 2^p\right\}.
```

For example, take $h=5$ and $p=3$. A product of disjoint size-at-most-two block partitions takes at least nine labels. Eight overlapping squares suffice, and one decoder uses exactly $2b$ bits. The same eight-label threshold works at $h=8$ with $k=3$. This improves the range of the [block control](../../../../../../TRANSFER.md#one-codebook-for-all-first-messages) at revision `669d03fcec2f568e6c873125e56768f20ea0e2e6`.

## Costs and the box formulation

Use $t,h,b\ge1$ and zero-based indices. The supplier sees $x\in[h]^t$ and sends one of at most $M=2^p$ labels. Only the observer receives it. The observer sees a coordinate $u$ and a free table $V$ of $h$ arbitrary $b$-bit entries. The reader sees only the report and $`(u,i,j)`$ with $i=x_u$, and requires bit $j$ of $V_i$. Messages have fixed binary lengths. All maps are public and deterministic, local computation free and error zero on every legal input.

For a supplier cell $F$ write $E_{F,u}$ for its projection at $u$. Let $N_b(\mathcal E)$ be the fewest words on the indices with alphabet of size $2^b$ realizing every assignment on every edge in $\mathcal E$. For nonempty supplier partitions $\mathcal P$ with at most $M$ cells, define

```math
K=\min_{\mathcal P}\max_{F,u}|E_{F,u}|,\qquad
Q=\min_{\mathcal P}\left\lceil\log_2\max_u N_b(\{E_{F,u}:F\in\mathcal P\})\right\rceil .
```

The individual cost is $bK$. In the common cost $Q$, each report number specifies all the reader's answers at a given $u$, hence a word. For each fixed $F,u$, varying the table forces all restrictions to $E_{F,u}$. Conversely pad the arrays to a common length and number their rows. The observer sends a matching row number and the reader uses $u$ to choose the array. This proves the [fixed-partition formula](../../../../../../TRANSFER.md#one-codebook-for-all-first-messages) and $Q\ge bK$. No extra information about $F$ is available to the reader. The trivial bound $Q\le bK+p$ follows by sending the cell label and the requested list.

Both minima are unchanged if the cells are replaced by a cover by at most $M$ boxes $`\prod_u E_{F,u}`$. Enlarge each cell to its box without changing its projections. Conversely assign each word to the first containing box and drop empty cells. Both costs are monotone under shrinking projections. Thus all lower bounds below permit arbitrary supplier redesign.

## Square proof

Fix $1\le k\le h$ and put

```math
a=\left\lceil h/k\right\rceil,\qquad
m=\left\lceil ha/k\right\rceil.
```

On each horizontal line at least $a$ boxes are needed if every side has at most $k$ points. Each box touches at most $k$ lines. Double counting gives at least $m$ labels. This is the first step of [Square.lean](Square.lean), `SupplierSquare.slices`.

Now label the points of a circle by $0,\ldots,m-1$. For each label $i$ use the square of $a$ consecutive points in each direction starting at $`(i,ai)\bmod m`$. Given a point $(x,y)$, the starts that work in the first direction are $z+d$ for $z=x-(a-1)$ and $0\le d\lt a$, modulo $m$. Divide the least residue of $y-az$ by $a$ to get quotient $d$ and remainder $e$. Since $m\le a^2$, both are below $a$, so $y=a(z+d)+e$ modulo $m$. This proves coverage, including wraparound (`SupplierSquare.cyclic`).

Pull the squares back along $x\mapsto\lfloor mx/h\rfloor$ in each direction. A lifted interval starting at integer $s$ has preimage the integers in $[sh/m,(s+a)h/m)$ modulo $h$, at most $`\lceil ha/m\rceil\le k`$ cyclically consecutive points. Empty sides cause no difficulty. The construction uses at most $m$ labels, attaining the lower bound. Its first binary length is $`\lceil\log_2 m\rceil`$.

**One codebook.** There is a binary $k$ by $h$ matrix with every cyclic run of $k$ columns independent. Here is the recursion of Hollmann and Tolhuizen. Normalize the first $k$ columns to the identity. When $h=k$ use that identity. For $h\ge2k$ prepend a second identity to the shorter construction at $(h-k,k)$. Windows through the duplicated block are permutations of the identity or windows of the shorter matrix. For $k\lt h\lt 2k$, construct rank $h-k$ at length $h$ and take the orthogonal complement of its row space. A word of this complement vanishing on a window of size $k$ is supported on the complementary window of size $h-k$. Independence there forces it to vanish. Normalize again or rotate to a systematic block. The recursion decreases length or, at fixed length, rank.

Use the $2^k$ row-space words independently in each of the $b$ bit positions. The projection onto each size-$k$ window is bijective, so any smaller required edge inside a window is covered. This gives exactly $2^{bk}$ report numbers with no header. Choosing the least feasible $k$ proves the claim. More generally **any** cover by products of such intervals in any dimension gives $Q\le bk$. The slice bound in higher dimension iterates $L_0=1$, $L_{d+1}=\lceil hL_d/k\rceil$. No claim of attainment for all $d$ is needed.

## Attribution and replay

* [McEliece and Taylor, JCTA 14 (1973), pp. 119–124](https://doi.org/10.1016/0097-3165(73)90069-1) give the square torus count. The publisher text was inaccessible here. [Kopparty and Sha, *Small Shadow Partitions*, v1, 29 October 2024, Theorems 3.5 and 3.6](https://arxiv.org/pdf/2410.22040v1#page=7) restate that theorem and give the iterated slice converse even for arbitrary parts of the unit cube. Thickening each discrete symbol to a half-open interval gives the corresponding projection bound. Neither count includes the cost of an array.
* [Moura, Raaphorst and Stevens, v2, 31 March 2019, Section 3](https://arxiv.org/pdf/1901.05386v2#page=8) compare bounds for a prescribed cyclic consecutive hypergraph, citing [the earlier array paper](https://doi.org/10.1002/jcd.21602), Theorem 3.8. [Hollmann and Tolhuizen, v1, 13 December 2007, Corollary 2.2 and Theorem 2.3](https://arxiv.org/pdf/0712.2182v1#page=3) already give the exact linear construction over every field via wrap-around burst erasures. See also the [2008 journal version](https://doi.org/10.1109/TIT.2008.928287) and [Dittmer and Ostrovsky, ICALP 2026, Theorem 1.6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.79/LIPIcs.ICALP.2026.79.html) for the binary window property. The application here chooses one cover to meet both costs. No priority claim for the ingredients or their combination.

Run from the ticket directory with the repository's pinned Lean 4.19.0 and built sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3 -B square.py
file="$PWD/Square.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file"
```

[Replay](square.py) checks every window and every square point for all 91 pairs $1\le k\le h\le13$. It also checks every legal triple for $(h,k,b)$ equal to $(5,2,2)$, $(8,3,1)$ and $(7,5,1)$, respectively 102400, 32768 and 12544 triples. Lean checks only the two named steps. `#print axioms` reports `propext` and `Quot.sound` for both, plus `Classical.choice` for slicing. The pullback, array and optimization arguments are hand proofs awaiting independent review. No unrestricted model consequence follows.
