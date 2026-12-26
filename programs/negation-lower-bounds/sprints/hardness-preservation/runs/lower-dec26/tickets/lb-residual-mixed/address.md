# A common restriction can lose almost every word

We strengthen [the triangle obstruction](triangle.md) for shared positive data. At all sufficiently large lengths an exact recovery with **legal proposals on the entire cube** can have $`r=D-o(D)`$ yet require $`D-o(D)`$ losing pins just to make its two tree answers constant on the one-winner probes. One can simultaneously require $`\Omega(Q)`$ bits for the leaf-by-leaf test (13) of [the high leaves](high.md). Both obstructions can occur even when the extra tests are dispensable in the corrected answer.

## Selecting a few words on losing inputs

Take $g$ graph words, truncating [the group placement](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) at $`D/2`$ words by setting unused flags to zero. Thus $`g=D/2-o(D)`$ and the actual graph reports their seed OR. Write $`x_i`$ for these words.

Choose $g$ different maximal losing words $`M_i`$. They exist. Otherwise the CNF with one clause $`\bigvee_{x\notin M} y_x`$ per maximal loser $M$ would compute the seed with $`O(gm)`$ positive gates, contradicting [the fixed seed separation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate). This uses that every losing word is contained in some maximal loser. No uniform construction of the tags is required. No losing word contains two different maximal losers.

Set $`a=\lceil\log_2 g\rceil`$, $`d=\lfloor g/(a+1)\rfloor+1`$. Define a positive bit for each address by

```math
u_i=\left[\#\{j:M_i\subseteq x_j\}\ge d\right].
```

If all graph words lose, at most $a$ addresses can have $`u_i=1`$ since $`(a+1)d\gt g`$. On any input these bits are computed by $`O(g^2m+g^3)`$ binary positive gates using conjunctions and unary threshold tables. Each $`u_i`$ is shared by all its consumers.

## A small subtree

Choose a power of two $b$ in $`[2a^2,4a^2)`$ and a collection of $p$ maps $`[g]\to[b]`$, where $p$ is a power of two of order $`a\log g`$. Require that each subset of at most $a$ addresses is separated by some map, meaning it maps them to distinct values. For a uniform random map a fixed such subset has collision probability at most $`\binom a2/b\le1/4`$. Independent choices suffice by the union bound over at most $`(g+1)^a`$ subsets, taking $`p\ge a\log_2(g+1)+1`$. Fix good maps in the nonuniform wiring.

For each map $`\phi`$ and each value $`j\in[b]`$ feed one physical bottom with

```math
y_{\phi,j,x}=\bigvee_{i:\phi(i)=j}(u_i\land [x\in x_i]),\qquad x\in\mathbb F_m .
```

The empty OR is zero. This costs at most $`gm`$ gates for all masked bits shared across the maps and at most $`pgm`$ further gates to form all unions. Use a subtree of $`B=pb=O((\log g)^4)=o(D)`$ bottoms to compute

```math
T=\bigwedge_{\phi}\bigvee_{j=1}^{b}h(y_{\phi,j}).
```

At each OR use a fresh identity image and at each AND use a fresh zero word. Balanced trees of the specified power-of-two sizes give precisely the required shape. Its score is between zero and $B$ on the whole cube by the score recurrence.

If every graph word loses, one map separates the active addresses. At that map every bottom is either zero or a single losing word, so $`T=0`$. Conversely, if $`u_i=1`$ and $`h(x_i)=1`$ then for every map one bottom contains the winning word. Thus $`T=1`$ in this case, with no assumption on the other addresses. When several winning words occur we need no converse to this last implication.

## Installation and budget

Give the first tree this one aligned subtree and $`f=D/2-B-1`$ raw free bottoms disjoint from it. Put $`2U`$ fixed losing words of score one on spare bottoms, which fit since $`B+f=D/2-1`$. Use zero on remaining bottoms and an identity image at every fresh position outside the subtree. Thus the first answer is the OR of $T$ and the $f$ raw seed answers. Its score lies in $`[2U,2U+f+B]`$. The requested count is

```math
r=f+g=D-o(D).
```

The second tree can simply be constant true with score $D$. Alternatively, for each of the $r$ words install $`h(C\cup x_i)`$ in one bottom with the **same** size-$`s`$ mask from [(14)](high.md#a-high-projected-leaf-can-require-linear-information), using the index $i$ now for all source words. Fill unused bottoms with $C$, and all fresh positions with identity images. This second tree still scores $D$ identically. Its answer dominates the requested OR.

In either version, the OR of first tree and graph is exactly the target, so the majority is also exact. All graph inputs except $`gm`$ are fixed. The first tree uses $`fm`$ raw input positions and at most $`Bm`$ generated input positions, with every other input fixed. The second uses either no variable positions or $`r(m-s)`$ projections. Padding is zero. In the notation of the fixed prefix,

```math
2P_0\le W\le Q(D+2U+f+B+U)=3P_0-Q .
```

The shared proposals $`(0,1)`$ are therefore legal everywhere. The outside gates are the selector, mask and union computations counted above. Use the single suffix with every later negation counted and the eight wrapper gates.

## Pinning cost and relevance to the proof

After arbitrary losing pins the remaining zero input gives first answer zero. Every raw word must be pinned or it can raise that answer on its own. If at least $`d+1`$ graph words remain, choose one unpinned $i$ to win. Put its tag $`M_i`$ on $d$ other unpinned words. All other unpinned words are zero. This makes $`u_i=1`$ and raises the first tree with just one winner, regardless of the losing pins. Hence at least

```math
f+g-d=D-o(D) \qquad (18)
```

sources must be pinned. In the version with constant second tree the old exception number $E$ is zero. Every generated bottom vanishes on an isolation since $`d\gt1`$ eventually. In the second version $`E=r`$, since a minimum support containing one fixed point of $C$ with that point deleted is a losing isolated activation for the corresponding leaf. Even just the $g$ graph words give $`\Omega(gm)=\Omega(Q)`$ required signals in (13), by fixing the other words to zero.

This last example separates the information needed to represent the high leaf answers from the information needed at the root. In the proof of [the capacity theorem](capacity.md) one may substitute **virtual** constant answers for any base-high leaves whenever the resulting decoder expression is still exact on all inputs with at most one winner. Keep all actual scores, proposals and physical data unchanged. Indeed (10) is only used on those inputs, $`A,B`$ are independent of the substituted K3 answer, and the marked-proof charge allows a base-high leaf an upper value of one. True constant substitutes persist in the transfer. The high second tree here can be replaced in this way by the all-passing tree. The example has no excess capacity. In particular (18) measures the failure of literal freezing in a case where the sparse comparison still applies.
