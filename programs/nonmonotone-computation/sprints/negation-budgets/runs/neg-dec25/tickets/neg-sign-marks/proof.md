# Choosing a different proof or balanced occurrence still costs exponentially many classes

SIGN · neg-dec25 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · extends [the matching construction](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/obstruction.md) and [the exchange bound](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/bound.md) at `621888d16`.

**No.** There are exact matching circuits of $`32k+1`$ gates on $`8k`$ bits with one NOT and two live consumers for which even the **minimum** conflict cost over all per-permutation choices is $`2^k`$. This holds on the full set of supported permutations. Every eligible cut in this example has disjoint signed row sets. Changing the brackets gives an exact formula for the optimum. Replacing the circuit by an ordinary product of local matching tests brings the cost down to one.

The obstruction also survives inside **any** monotone matching implementation used in the parent's projected copy. On its full switch distribution the price is exponential in the number of unrepeated marked core rows. This includes expanding cores, although their matching implementation may be large. A linear addition to the guard makes the price exponential even with arbitrary repeats.

## Which choices are free

Use the parent's simple bipartite core of maximum degree four with no isolated vertices, $k$ labels on each shore, $`n=2k`$ core labels and $h$ edges. Take $`k\ge 3`$. Each edge $`e=ij`$ supports a directed cycle

```math
i\xrightarrow{l_e}U_e\xrightarrow{a_e}j\xrightarrow{r_e}V_e\xrightarrow{b_e}i
```

and the four loops $`L_i,u_e,R_j,v_e`$ respectively. The private labels are fresh per edge. Each bit specifies a tail row and a head column. There are $`N=n+6h`$ bits and $`m=n+2h`$ rows. The function $P$ asks for a permutation on this board, at **all** input weights. A matching $X$ in the core gives the switch word $`W_X`$ using the selected cycles and all remaining loops.

Recall the circuit $`(A\land B)\lor(P\land T)`$. The test $T$ detects a row collision or any $`a_e v_e`$ or $`u_e b_e`$. Juxtaposition denotes AND. Write $`E_i`$ for the edges incident to left label $i$. The factor of $A$ there chooses

```math
L_i\bigwedge_{e\in E_i}u_e
\qquad\text{or}\qquad
\bigvee_{e\in E_i}\left(a_e r_e b_e\bigwedge_{f\in E_i\setminus\{e\}}u_f\right).
```

Conjoin the same $`z=\neg G`$ separately to both alternatives at one designated left label, where

```math
G=\bigvee_e (a_e v_e)\ \lor\space
  \bigvee_i\left[\left(\bigwedge_{e\in E_i}u_e\right)\land
  \left(\bigvee_{e\in E_i}l_e\right)\right].
```

Use any binary bracketing of the product. The other factor $B$ is any separate monotone implementation of $P$ with $`L_i,a_e,r_e,b_e`$ replaced by one and $`u_e`$ replaced by $`v_e`$. The parent proves full soundness, completeness and that both uses of $z$ matter under either constant replacement. Two monotone implementations costing $S$ each give $`2S+O(N)`$ gates, counting each original gate once.

On each $`W_X`$ the fallback is false. In any accepting proof the two factors have exactly the following positive supports, on disjoint bit alphabets even across different inputs.

```math
\begin{aligned}
I_X &= \{L_i:i\text{ idle}\}\cup\{u_e:e\notin X\}
       \cup\{a_e,r_e,b_e:e\in X\},\\[0pt]
O_X &= \{R_j:j\text{ idle}\}\cup\{v_e:e\notin X\}
       \cup\{l_e:e\in X\}.
\end{aligned}
```

Indeed each selected bit must occur positively since deleting it preserves every other positive test and any demand for $`G=0`$, yet destroys the permutation. Each factor uses exactly $k$ distinct positive core rows. The row sets of the two factors are disjoint for the same word.

For any chosen set of words, select an accepting proof and a marked **occurrence** separately for every word. In the unfolded proof keep both children at true AND and false OR, one sufficient child at true OR and false AND, and reverse polarity at NOT. Repeated gates may use different proofs. Require between $`n/3`$ and $`2n/3`$ distinct positive core rows in the marked subtree. Let $`D_X,C_X`$ be its positive bit set and the positive bit set of the rest of the proof. Let $`d_X`$ count the marked core rows and $`t_X`$ count those also appearing positively in the rest. Multiplicity and repeats of private rows are free.

Group words by **original** marked gate. Within a group the direction from $X$ to $Y$ is blocked if the retained pieces demand $z$ and $`G(D_X\cup C_Y)=1`$. Either piece can make that demand. Join two words if either direction is blocked. Let $K$ be the sum of chromatic numbers over labels. Thus each color at one label is one class. Even a fresh joint proof of absence cannot undo a blocked direction. In an unblocked direction the pasted proof accepts the union by gate substitution, using the common value of $z$ if needed.

## An untouched half determines the whole permutation

Every mark is in $A$ or $B$. The conjunction above them and the output both cover all $n$ positive core rows. Negative justifications have none, and the fallback contributes no accepting proof. Consequently, at equal labels every replacement changes only one positive alphabet. This uses the separate copies specified above. There is no bound on fan-out or proof length inside them.

Suppose a board containing a permutation has on one alphabet only a subset of the corresponding bits of $`W_Y`$. The other alphabet can be arbitrary. Write $F,H$ for the edges on which the permutation takes the first and second two-arc paths, respectively. Each path is taken in full or its private label loops. At each left label the two active indicators coincide and each direction uses at most one edge.

* If the $B$ alphabet is fixed, only edges of $Y$ can supply $`l_e`$. For those edges $`v_e`$ is unavailable. Thus $`F\subseteq Y\subseteq H`$.
* If the $A$ alphabet is fixed, only edges of $Y$ can supply $`b_e`$. For those edges $`u_e`$ is unavailable. Thus $`H\subseteq Y\subseteq F`$.

In either order the larger path set cannot add an edge. Its left label already uses an edge of the smaller set. Hence $`F=H=Y`$, and every remaining label loops. In particular the board contains **all** of $`W_Y`$.

Apply this to $`D_X\cup C_Y`$ in an unblocked direction. Full soundness supplies the permutation even for overweight hybrids. This proves

```math
W_Y\setminus C_Y\ \subseteq\ D_X\ \subseteq\ W_X . \qquad (1)
```

This one inclusion controls all choices below either factor. Fix a representative $Y$ of a class. At each of its $`d_Y-t_Y`$ unrepeated marked core rows, all words in the class have the identical selected bit. In particular, they agree on the active or idle status of all these labels. No list of locations is charged to a record.

## Price under the parent law

Let $`\mu`$ independently mark each edge with probability one half, keep the isolated marks, and switch a uniform subset of those. Proofs and marks depend on the observed word, with no hidden sampling information needed. Put $`b=\lceil n/3\rceil`$. For **every** selection on a set $`\mathcal F`$ of mass $`\eta`$,

```math
K\ \ge\ \sum_{X\in\mathcal F}\mu(X)\exp\!\left(\frac{d_X-t_X}{22016}\right)
\ \ge\ \eta\exp\!\left(\frac{\max(0,b-t)}{22016}\right)
\quad\text{if all }t_X\le t . \qquad (2)
```

Indeed, prescribing activity at $q$ core vertices costs a probability factor at most $`\exp(-q/22016)`$. Choose one incident edge per vertex, retaining at least $`q/2`$ different edges, each with one designated endpoint. Greedily keep edges at pairwise distance at least three in the line graph. Its maximum degree is six, so a pick excludes at most $`1+6+36=43`$ candidates. For each of at least $`q/86`$ picks, the event that the edge is an isolated mark and its fair switch coin contradicts the prescribed endpoint status has probability at least $`2^{-8}`$. If the coin leaves it idle, no other switched edge can cover that endpoint. These events depend on disjoint sets of marks and coins. This proves the factor since $`86\cdot256=22016`$.

In each class choose $Y$ maximizing $`d_Y-t_Y`$. By (1) the entire weighted mass of the class in (2) is at most one. Sum over classes. No expansion and no union bound over available proofs, positions or labels enter this argument. In particular a subexponential number of classes can cover only exponentially small mass at any fixed linear saving below $b$ repeats.

### What changes if repeats are free

The dependence on unrepeated rows has a real endpoint for the original $G$. On disjoint core edges include redundant right row tests in the monotone implementation used for $B$. This is a choice of **circuit**. It preserves matching before projection. After projection the extra product is $`\bigwedge_j(R_j\lor 1)`$. If there are at least $b$ idle right labels, prove exactly $b$ of these factors via their loops and the rest by one. Mark this product. The original copy still requires those loops, so $`d_X=t_X=b`$. No inserted loop affects $G$. Thus $`K=1`$ at this cost, on mass tending to one since the number of idle labels has distribution $`\mathrm{Bin}(k,3/4)`$ under $`\mu`$.

There is also a version where **every** mark costs exponentially many classes on positive constant mass even if all its positive rows repeat. Change the signal to

```math
G^+=G\lor\bigvee_{e=ij}(a_e R_j). \qquad (3)
```

This takes $`2h`$ extra binary gates and still just one NOT. It only tightens the guarded branch, stays false on every switch word and leaves the fallback alone. The two consumer tests from the parent still work. Exactness and both live uses follow. Now (2) holds **with $`d_X`$ in place of $`d_X-t_X`$**.

For a mark in $A$, each selected positive core entry occurs once, so (1) already gives the claim. For a mark in $B$, insert the marked piece of $Y$ into the context of $X$ in its class. That context retains all of $`I_X`$ and demands the guard. Every $`l_e`$ in the inserted piece requires its left label to be active in $X$, since otherwise all the incident $`u_f`$ are present. Every $`R_j`$ in the piece requires $j$ idle in $X$, since otherwise some incident $`a_e`$ is present. These are all marked core rows of $Y$. This proves activity agreement at all of them regardless of repeats. The same probability calculation applies.

### All negative rows

With $G$, falsifying the first family of terms on $`W_X`$ requires $`v_e`$ absent for selected edges and $`a_e`$ absent for the others. For every active left label one must use the missing $`u_e`$ of its selected edge. For every idle left label one must use all its missing $`l_e`$. These tests are forced, giving

```math
h+|X|+\sum_{i\ \mathrm{idle}}|E_i|
\quad\text{distinct negative addresses on}\quad h+k\text{ rows}.
```

The rows are all $`U_e`$, the selected $`V_e`$ and the idle left rows. With $`G^+`$ add exactly one missing $`R_j`$ per active right label. A term with both bits false gives a choice, but both addresses are already required elsewhere. Thus (3) uses another $`|X|`$ addresses and rows. In both versions all negative rows belong to $`I_X`$. At a descendant mark of $A$ they stay together on the side containing $z$ and may intersect the other piece. Equation (2) allows this in full. At either root the signed row sets of the two pieces are disjoint.

## Exact optimum for linear circuits

Take $k$ disjoint core edges. Every permutation is a switch word. Implement $P$ by conjoining, over edges, the choice of all four loops or all four arcs. Its projection simplifies to $`B=\bigwedge_{e=ij}((v_e R_j)\lor l_e)`$. Use the original $G$. With separate binary gates the costs of $`G,z`$ together, $A$, $B$, $P$, $T$ and the final combination are respectively

```math
4k,\quad 5k+1,\quad 3k-1,\quad 8k-1,\quad 12k-1,\quad 3.
```

This gives the claimed $`32k+1`$ gates, without any sharing discount for duplicate tests. Both product trees may have arbitrary orders and bracketings. Each true local choice is forced. No local proof covers more than one positive core row. The eligible gates are exactly the product nodes in either tree covering at least $b$ factors. A gate $g$ covers a fixed set $`S_g`$ of switches. Each occurrence has $`t_X=0`$.

Two words using $g$ conflict precisely when they differ on $`S_g`$. Agreement gives the receiving word back on positive bits, with a valid common guard. A difference exchanges the two incompatible halves at that coordinate, setting $`a_e v_e`$ or $`u_e l_e`$ to one. The combined proof demands $z$ in either direction, since the position of the designated factor relative to $g$ is fixed. The graph at this label is complete multipartite with parts indexed by the restrictions to $`S_g`$.

Write $`\mathcal F_g`$ for words assigned to $g$ and $`d_*=\min_g|S_g|`$ over all eligible nodes. Thus

```math
K=\sum_g|\{X\cap S_g:X\in\mathcal F_g\}|,\qquad
\min_{\text{choices on the whole cube}}K=2^{d_*}. \qquad (4)
```

Each class has at most $`2^{k-d_*}`$ words. Always choosing a smallest eligible product attains equality on the whole cube. On any subset of mass $`\eta`$ the same argument gives $`K\ge\eta 2^{d_*}`$ for uniform words and $`K\ge\eta(4/3)^{d_*}`$ for $`\mu`$, where each independent switch has probability one quarter. Adaptive selection is allowed even after inspecting all words together.

For $`k\ge4`$ split **each** root into two subproducts of at most $`\lceil k/2\rceil\lt b`$ factors. Now only $A$ and $B$ qualify. Each label induces a clique on its assigned words. The sum is exactly the number of retained words for **any** assignment, and at least one original gate carries half of them. All signed row sets across these cuts are disjoint. This is the announced example. The [address count](addresses.md) proves a linear average cost even when only distinct tests witnessing blocked directions are charged.

To see the effect of a circuit change, take the monotone implementation of $P$ alone, with one product node covering $`\lceil k/2\rceil`$ whole cycles. That node is balanced in core rows. Marking it everywhere has no repeats and $`K=1`$. Such regrouping crosses the two original factors and requires a different circuit.

## Evidence and limitations

* [Rigidity.lean](Rigidity.lean) proves the two path sets equal $Y$, containment of all of $`W_Y`$, and transfer of each lost entry in (1), using the [parent witness model](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/Transfer.lean). Run `python3 -B check_lean.py` here with `lean` on the path. Lean 4.19.0 passed with `--trust=0 -DwarningAsError=true`. The printed axioms are `propext` and `Quot.sound` for `sandwich`, with `Classical.choice` also for `fixed_halves`, `completion` and `transfer`. Gate substitution, the two-alphabet premise from the circuit syntax, the distribution and counts remain hand arguments.
* [marks.py](marks.py) imports the sibling [control](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/control.py). Run `python3 -B marks.py`. It generates every accepting proof on the indicated switch words including negative choices, visits every balanced occurrence, then collapses identical positive pieces and demand bits per word and label. It tests both replacements of each consumer, (1) for unblocked directions, signed supports, and the conflict rule used in (4). The first two rows enumerate 65,536 full assignments of marks each. Pair counts include diagonal pairs after collapsing. The other rows exercise alternative proofs and repeats. These are finite controls, with no exhaustive large-instance claim.

| Circuit | Words | Proofs | Ordered pairs at equal labels | Check |
|---|---|---|---|---|
| Three disjoint, successive products | 8 | 8 | 256 | Minimum $`K=4`$ |
| Four disjoint, balanced products | 16 | 16 | 512 | Minimum $`K=16`$ |
| Three disjoint with redundant tests, either guard | 8 | 27 each | 1,298 each | Four words admit a fully repeated mark in the extra product |
| Complete two by two with redundant tests, original guard | 7 | 14 | 1,291 | One such word |
| Same with (3) | 7 | 28 | 1,291 | Same supports despite more proofs |

**Comparison.** The parent gives the definition of the conflict graph and an upper bound on its color cost from distinct negative addresses. Its general counting bound uses expansion and its counterexample fixes one mark. Here the special decomposition of the example makes an unchanged alphabet determine the whole permutation. This gives (2) without expansion and (4) after optimizing over every permitted mark. The class count is internal to a specific representation.

[Jukna and Lingas, JCSS 129 (2022), pp. 90–105](https://doi.org/10.1016/j.jcss.2022.05.003) minimize the negative extension required to witness each prime implicant in the formal DNF. Our disjoint example has $`2k`$ forced distinct negative variables per permutation and one NOT. [Kadri, v1.1, 22 December 2026, Theorems 3–4, pp. 9–12](https://zenodo.org/records/25533898) treats proof exchange on dense matching. The signed statement counts a fraction of all permutations with bounded distinct negative variables, and sharpens the bound under a positive length cap. Our order of choice also permits a separate proof for each input, but the measure here is conflict at one balanced occurrence on a sparse board. No dense fraction, length cap or size consequence for a redesigned circuit follows. Neither paper is a proof premise.

**Search and status.** Program and history searches by proof exchange, matching and overlap led to the two SIGN parents. Also screened the Lean libraries, semantic paper index, public web and the primary statements above, using the [local source ledger](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/metrics/2026-12-25-circuits/documents.tsv) for Kadri. The 10 November 2026 S2AG CS subset reports 13 references and zero incoming citations for the JCSS DOI. No corpus ID resolved for Kadri's deposit. The metadata window for arXiv runs through 25 December, with Crossref to arXiv through July and selected updates. Priority and independent verification remain open.

**Decision.** Park attempts to bound this exchange cost by the gate count and the single shared NOT by optimizing proofs and one balanced occurrence. A separate next test would allow a bounded number of marked pieces with their original labels. Already on disjoint edges, aligned product trees allow a pair of pieces to take whole cycles. The question would be whether unrelated product orders prevent that regrouping. No such multi-piece obstruction or lower bound on NOTs is claimed.
