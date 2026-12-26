# Where the one-fall lower bound stops

**SEPARATION · [extract](../../../../../../OBLIGATIONS.md) · candidate.** The history does not give an increasing adjacent separation through any of the following routes. This leaves the general comparison open. All bounds concern one total bit with arbitrary nonuniform redesign. Count every binary AND, binary OR and unary NOT in a DAG once. Inputs, constants and fan-out are free. Write $`S_b`$ for the optimum with at most $b$ NOTs.

| Route from the [one-fall history](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/one.md) | Obstruction |
|---|---|
| Add tags computed cheaply with fewer than $j$ NOTs | [No increasing completion exists](lift.md#when-can-this-extension-absorb-a-fall). The fall at height one starts the rank induction. The embeddings propagate this cost even when the tags compute arbitrary shared signals. |
| Substitute a positive circuit supplied with one polarity per new input, allowing logarithmically many exceptions | Every increasing result is cheap with zero NOTs by (13) below. |
| Add independent complement inputs for any admissible subset, then take the least increasing extension | [Positive with polynomial size](rails.md#least-and-greatest-answers), including incomplete and contradictory inputs. |
| Take the greatest extension, with at most $d$ missing signs in each certificate separately, or the completion $`V_d`$ of the same partial answers | At every budget $`q\le j+O(1)`$ on the history scales, polynomial cost requires $`d=O(\log N)`$ under the sparse matching premise. Then even positive size is polynomial. [Bound (9)](rails.md#cost-of-bounded-uncertainty) allows arbitrarily many missing data bits. For the unrestricted greatest extension, the reviewed dense Hall bound already excludes the polynomial source on the two original scales. |

Here $j$ is the history height and $N$ counts **all** independent inputs of the new bit. The history has a polynomial source at $j$ NOTs. It is the positive cost of rank cuts that amplifies the single decrease. For increasing answers the strict increase of the rank on a falling pair no longer gives even the first unit. In the last row a new lower bound comes from independent choices of perfect matching certificates instead. It makes the proposed **source** too expensive when the certificate cap grows faster than logarithmically. The [variable-budget estimate](rails.md#why-both-multiplicities-count) gives a necessary allowance even above this range.

## Signed substitutions

Let the new inputs be $x,y$. Feed the history the vector $`G(x,\bar y)`$ where $G$ is any positive DAG, allowing shared gates and repeated inputs. Denote the resulting length by $T(x,y)$ and its evenness by $h(x,y)$. Suppose $h$ is increasing on the entire new cube. If $h(0,0)=1$ it is constant. Otherwise $`v=T(0,0)`$ is odd and

```math
h(x,y)=[T(x,0)\ge v+1]\lor[T(0,y)\lt v].                          \qquad (13)
```

Indeed $`T(0,y)\le v\le T(x,0)`$ and $`T(0,y)\le T(x,y)\le T(x,0)`$. When $h(x,y)=0$ both side points reject by monotonicity. Their images under the substitution are each comparable with the image of the origin, so both lengths equal $v$ by [odd-length rigidity (5)](rails.md#the-answer-and-the-encoding). Conversely equality at both sides forces length $v$ in the middle. [Lean](Rails.lean) checks this implication as `signed`.

If $G$ costs $p$ gates and the positive history costs $P$, the first test is a positive cut and the second a dual positive cut. Their sum with the OR costs at most $`2(p+P)+1`$. The original substitution could pay a NOT for every $y$ input. The new circuit needs none. With $y$ empty this recovers the single-cut positive substitution argument. Allow $r$ additional inputs used with both signs by fixing them in all ways. Recombine by $`h_0\lor(z\land h_1)`$ for each fixed coordinate $z$, valid since $`h_0\le h_1`$. The cost is at most $`2^r(2(p+P)+3)`$. This excludes the whole class with polynomial charges and $`r=O(\log N)`$.

## Freedom away from codewords

There is a reason to specify how partial assignments are answered. Even fixing the least answer on all words without holes leaves room for **any** increasing bit on most of the original variables. Use the [notation of (6)–(8)](rails.md#least-and-greatest-answers). At the root, choose $m+1$ entries of $Y$ and $2u$ of $Z$. Let $B$ be their conjunction, forcing $a=s=1$, hence an even length. Omit those coordinates and one mandatory $X$ cell from the original input $x$, leaving $`D-(m+1+2u)-1`$ bits $w$. For any increasing $H$ on $w$ use

```math
E_H=L\lor(B\land H(w)).
```

With no holes and $B$ true the codeword for $x$ lies below the input and accepts, so the answer agrees with $L$ on every complete word. Set all negative ports to zero, the omitted $X$ cell to zero and the guard inputs to one. This leaves a hole, forces $L=0$ and recovers $H$ by constants alone. Thus for every $b$,

```math
S_b(H)\le S_b(E_H)\le S_b(H)+S_0(L)+m+2u+2.                     \qquad (14)
```

This uses no additional inputs beyond the chosen rails and the restriction has no collisions. Choosing the off-code rule by inserting an unknown hard bit would simply relocate the open problem. A useful further test needs an independently cheap source and a forced hard residual, for example on partial assignments outside the local caps in (9).

## Consequence for the general comparison

For an **increasing** size $s$ source with $q$ NOTs, [the prefix construction](lift.md) exposes the first $k$ complements as independent raw inputs. It costs $`s+3k`$ gates with $`q-k`$ NOTs. Any $b$-NOT redesign recovers the original at $`b+k`$ NOTs and additive cost at most $s$. With $`k=q-1`$, polynomial padding reduces the entire adjacent question to the last NOT with a linear source, preserving both subsequence and eventual lower bounds. This addresses the [sprint's open direction](../../../../SPRINT.md#the-comparison-that-counts). No superpolynomial jump or uniform polynomial simulation follows yet. The general reduction avoids disjoint copies, while the matching lower bound in (9) still pays for them. The [proof obligation](../../../../../../OBLIGATIONS.md) remains open.

Count this equivalence once. See the parallel [COMPOSITION](https://github.com/amcnamara/research-complexity/blob/30c8b8f7287a52c58e486884782217e0e8626e3b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/reduction.md), [RANDOM](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md) and [supervisor](https://github.com/amcnamara/research-complexity/blob/5ee54717a120cc6657faf7f47e4fbad1ccb01c01/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-26-161346-startup.md) arguments. This ticket's [DAG proof](Lift.lean) checks the additive cost and recovery with arbitrary redesigned targets. The [history extension proof](rails.md#checks) separates the hand arguments, finite checks, local Lean lemmas and external sparse host premise. Independent review of these results and priority are open.

## Receiving decision and source coverage

Before disclosure on December 26 at 16:16:44 UTC I expected the published adjacent transfer to lose monotonicity, as the brief warned. I required a total increasing extension with polynomial charges and extraction from **every** redesign at no extra NOT. The [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/a1e38eed9c27260269de507e0e7eb650e12d2786/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-prior/sources.md) gives the following verdict.

* **Mismatch.** [McGuire's Cslib transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L54-L88) attaches $`2^r-1`$ terms $`a_i\land\neg z_i`$ by OR to a seed $h$ on at most $`2^r`$ bits. Polynomial ordinary seed size gives polynomial cost for this answer $A$ at $r+1$ NOTs and $`S_0(h)\le S_r(A)+3`$ with free constants. Even $h(x)=x$ at $r=1$ gives the fall $`100\le110`$ in order $a,z,x$. Replacing the negative literal by a positive one removes the fall and the forced rank increment. Setting the controls low still recovers $h$ but the restricted circuit can still use all $r$ NOTs.
* **Adopt.** By [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10), an increasing replacement of length $`N\le C2^r`$ with a polynomial ordinary circuit has polynomial size at $r$ NOTs for fixed $C$. Choose a fixed saving at least $`\max(1,\lceil\log_2 C\rceil)`$. This rules out a repair at the original constant length ratio. For the signed history without padding, $`N/2^{j-1}=\Theta(m^2)`$ by (6). The fixed-saving estimate leaves this case open. The class threshold in Section 6 has different quantifiers.

I searched the shared historical and program indexes, paper text and the academic graph for inversion complexity, restricted negations, rank, dual rails, hazard-free circuits and partial extensions. Semantic coverage was partial, with lexical fallback. The available collections included S2AG CS through November 10, arXiv updates through December 25 and Crossref to July 2026. Citation data for recent items were sparse. I used indexed text for [Fathi, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) when the direct PDF was unavailable. [Ikenmeyer et al., Section 5](https://arxiv.org/pdf/1711.01904#page=14) consider instability at prescribed positions and combining those tests. [Jukna, Theorem 2](https://arxiv.org/pdf/2012.10976#page=7) gives a term-erasure criterion. Here the extension is one Boolean output on independent sign inputs, with explicit charges for both missing and contradictory signs. The parity device, cut argument and matching premise have separate attributions in [the bounds](rails.md). None of these searches establishes novelty.
