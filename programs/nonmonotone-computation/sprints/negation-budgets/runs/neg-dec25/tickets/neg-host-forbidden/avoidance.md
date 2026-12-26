# Keeping prescribed edge coordinates fixed on the cubic host

**Candidate for `extract`.** Use exactly the family at [`9534a85d2`](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/matching.md). It is one logspace-generated family of simple connected cubic bipartite expanders with $m$ vertices per side and $N=3m$ bits, one independent bit per edge. Take either total predicate on the spanning subgraph of selected edges, PM or EVEN, separately. PM asks for a perfect matching and EVEN asks whether every component has even order, including isolated vertices in the test. Both are monotone and every coordinate is essential. Use the same host for all budgets, intervals, forbidden sets and coin distributions.

For some absolute $`\varepsilon\gt0`$ and integer $A$, for all sufficiently large admissible $N$, take **any** $S$ of at most $`\varepsilon N`$ edge coordinates. Take any $D$ consecutive layers of weights $`[l,l+D-1]\subseteq[0,N]`$ containing either rounding $w$ of $N/2$. Let $`\mathcal A`$ be this input domain. The one-output DAGs have constants, binary AND and OR, and charged unary NOTs. Depth and sharing are unrestricted. A finite input-independent distribution over such circuits of at most $s$ gates each must succeed with probability at least $2/3$ on each input of $`\mathcal A`$. This includes deterministic computation.

For each outcome separately, mark any NOT gates whose individual output values on $`\mathcal A`$ depend only on $`x|_S`$. Equivalently, each marked output agrees on every pair of inputs in $`\mathcal A`$ agreeing on $S$. Let $`q_*`$ bound the number of **unmarked** NOT gates in each outcome. Then

```math
D\le A\,\big[6(2^{q_*}-1)+1\big]\cdot128\lceil\log_2(s+2)\rceil .
\qquad (1)
```

In particular if the first NOT reads only $S$ and each draw has at most $`q\ge1`$ NOTs, use $`q_*=q-1`$, allowing draws with no NOT. If a prefix of $r$ NOTs in each draw uses only the inputs in $S$ and earlier gates of this prefix to generate its signals, use $`q_*=q-r`$. Induction shows that every such signal is determined by $S$. The marked positions can even be nonconsecutive. The functions of $S$ and gate positions may differ by draw. The set $S$ must be common.

A single decrement alone can be absorbed by the big-O constant. The content is a common restriction on which all the marked gates actually disappear from the charge, with one uniform constant in (1) even for growing $r$. For instance at $D=N+1$, $`s\le N^d`$ for fixed $d$, some draw needs at least $`\log_2 N-\log_2\log_2 N-O_d(1)`$ NOTs outside the marked set. Consequently, for every such $S$ some draw needs that many NOTs whose outputs vary on some pair agreeing on $S$, with the pair allowed to vary by gate.

## What survives for every forbidden set

Here are the exact geometric inputs used from the earlier [induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) and [matching conversion](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/matching.md#a-single-sparse-graph-of-hard-copies). Use the fixed clone multiplier $K$, unsplit degree cap $C$ and packing fraction $`0\lt\rho\le1`$ there. Put

```math
a=\left\lfloor\sqrt{m/17}\right\rfloor^2,\quad
n=\left\lfloor\frac{a}{(2C-1)K}\right\rfloor,\quad
U=Kn,\qquad u_0=(2C-1)U\le a .
```

Fix $`\delta\gt0`$ with $`n\ge\delta N`$ eventually and take $`\varepsilon=\rho\delta/2`$. At each integer order $`\lceil\log_2 n\rceil\le v\le n`$ above the constant separation threshold, there are $`B\ge\rho n/v`$ disjoint candidate copies. Each uses $v$ points and hence $Kv$ vertices on either shore after the blow-up. Its predicate $g$ uses $e$ distinct edges with $`1\le e\le CKv`$. The earlier [separation price](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Stock.lean#L11-L35) gives $`2^{2v}\lt e+k+2`$ for every zero-NOT test of size $k$ for $g$. For either predicate this uses acceptance of perfect matchings and rejection of a closed odd surplus. The charge includes the edge inputs and two constants.

The copies can be labeled before deciding which to retain. Each of their unsplit edges has **one** physical edge at a fixed position in the third matching of the final cubic graph. Indeed the port path in degree reduction is built for the whole ambient graph, and so is the [cycle embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md). Powers of a walk can give many descriptions of an edge, which contributes only one bit. The path, cycle and unused edges will all be set to constants. Thus the sets $`H_i`$ of local positions mapping into $S$ satisfy $`\sum_i|H_i|\le |S|`$ over **all** candidates, before centering.

Suppose $`b\ge1`$ satisfies

```math
bv\le\rho n/2,\qquad CKbv\le D-1 .
\qquad (2)
```

Discard candidates with more than $v$ hits. Each discarded copy costs at least $v+1$ hits. Since $`(B-b)v\ge\rho n/2\ge |S|`$, there remain at least $b$ candidates. This is why a linear allowance for $S$ is possible even if every copy is touched. Choose any $b$ survivors.

For **any** $`R\ge1`$ with $`e+R+2\le2^v`$, [the cofactor lemma](finite.md#fixing-prescribed-positions) supplies a value assignment on each retained $`H_i`$ leaving a predicate $`g_i`$ too hard for tests of budget $R$. Each $`g_i`$ accepts all ones in its remaining inputs. Their truth tables can differ. For large $v$ this gives, for example, $`R=2^{v-1}`$ independently of the circuits. In particular $b=1$ already gives a single exponentially hard residual at linear order on the full cube, even after a prescribed linear set of positions is fixed to suitable values.

## Center first, then take the cofactors

To justify using these residuals **together**, first expose the entire $m'=be$ dimensional cube in the selected copies. On the unsplit graph set the diagonal matching high off the selected points and every other nonfree edge low. All edges inside the $2C-1$ vertex paths used in degree reduction are high. A perfect matching must use exactly one external edge per path and every such choice extends internally. For EVEN the component orders are multiplied by $2C-1$, an odd integer. Unselected diagonal pairs always pass. Thus both predicates give an AND of the selected predicates, each in its own application. The subcubic source has $`u_0`$ pairs with fixed weight

```math
h_0=2(2C-2)U+(U-bKv).
```

There are two paths per original pair, and $U-bKv$ unused diagonal ones. In the final [cycle embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md#restricting-the-bits) the paths representing source vertices have five vertices each. Again each needs exactly one external matching edge, and each original component grows by an odd factor. The extra pairs and the optional neutral paths always pass. Set

```math
j=\min(w-l,m'),\qquad z=w-(h_0+j)-m-3a-(a-u_0).
```

Take exactly $z$ of the $m-7a$ optional edges high. Indeed $`0\le h_0+j\le 3u_0`$ since the entire source is subcubic. With $`m\ge17a`$ and $`u_0\le a`$ this yields $`0\le z\le m-7a`$ for either rounding of $3m/2$. The $m+3a$ forced cycle ones, $`a-u_0`$ extra pairs and all fixed source bits have now been counted. The full cube has weights $[w-j,w-j+m']$ inside the interval. If $j=m'$ the top is $w$, and otherwise the bottom is $l$ and $`m'\le D-1`$ by (2).

Now apply the chosen assignments on the $`H_i`$. They take a subcube of the cube just centered, so there is **no further shift to pay**. Every position of $S$ is a constant. All live wires use distinct physical edge coordinates. Keeping the $`|H_i|`$ ignored inputs per block in the formal domain simply allows the same vote price with $m'=be$. Such ignored inputs do not feed any edge. The restriction may choose zeros or ones on $S$ and is fixed before any coins are drawn.

## Charging the remaining negations

On this restriction, each marked NOT has constant output for its own draw. Replace all of them at their original gate indices by the appropriate constant gates. By topological induction every wire agrees on the restricted cube. This includes a gate fed by several replaced gates and a gate shared between many paths. Gate count is unchanged. The input substitution adds at most two shared constant gates. The distribution now computes the conjunction of the $`g_i`$ on the padded cube with the original pointwise success, size at most $s+2$ and at most $`q_*`$ NOTs per outcome. The circuit for a given outcome uses its own frozen outputs, on the same input restriction as every other outcome. No probability is spent on guessing a transcript.

We check the budgets before invoking this argument. First $`N\le12s+6`$ holds on the original interval by the [central swap](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/result.md#an-estimate-at-every-budget-on-the-same-family). The cubic bipartite edges split into three matchings. Permute the edges by advancing the left vertex and the matching color cyclically. For each edge, omit it from its color class, then fill to weight $w$ with its partner included and its left endpoint isolated. There are $N-3$ available edges and the partner uses a different left endpoint and color. Swapping the partner back for the edge restores a perfect matching. On this pair at least $1/3$ of the draws are correct twice and must read a changed coordinate. Each coordinate belongs to two pairs and an outcome reads at most $2s+1$ bits, proving the bound.

Take

```math
L=\lceil\log_2(s+2)\rceil,\qquad v=128L,\qquad Q=2^{q_*},\quad b=6(Q-1)+1.
```

Choose $`A\ge CK`$ with $`(N+1)/A\le\rho n/2`$ eventually. If $`D\gt Abv`$, then $`D\le N+1`$ gives (2) and $`v\le n`$, and the swap bound gives $`v\ge\lceil\log_2 n\rceil`$ above the separation threshold for large $N$. In this case $`Q\le b\le m'\le N`$. Use

```math
J=1024(m'+1)Q,\qquad R=J(s+2+q_*+1)+40(J+1)^3+6.
```

By [`Host.price`](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Stock.lean#L37-L104) we have $`e+R+2\le 2^{128L}=2^v`$. Thus the entire cofactor loss fits, since $`e+2^v(R+2)\le2^{2v}`$. This is the reason to use $128L$ in place of $64L$. The [mixed AND estimate](finite.md#spending-negative-votes-from-above) now gives $`b\le6(Q-1)`$, a contradiction. This proves (1). When (2) does not fit, the argument only needs the numerical inequality. It makes no claim of exponential hardness inside a single layer.

## Scope and adverse cases

* **The values matter.** Put the three edges incident to one vertex in $S$ and require all three to be zero. Whenever that slice is nonempty both predicates are identically false, even with the other bits unrestricted. This obstruction fits any fixed positive allowance at sufficiently large lengths.
* **The order of quantifiers matters.** A separate sparse support in each draw can have a union equal to the full edge set. Separate input restrictions for different draws do not preserve a pointwise success promise for one common input. The proof also gives no mechanism for making an arbitrary dense first signal constant while keeping a hard residual.
* **The packing still costs independent bits.** One hard cofactor handles the case where all charged gates are frozen. For a nonzero remaining budget the transfer still uses many disjoint factors. No conclusion follows here for the unrestricted extraction problem or for a possible logarithmic-width universal simulation.

## Verification boundary and replay

[Freeze.lean](Freeze.lean) checks `Remaining` and `freeze` for a Boolean straight-line program over the actual De Morgan basis. [Reserve.lean](Reserve.lean) checks `prune`, `restrict_reserve` and `saved_budget`. The hypothesis `Reserve` is the unpatched stock with a hit list per candidate, a total hit bound, room for pruning and full-cube placements for any choice of survivors. The conclusion of `restrict_reserve` literally maps every $S$-wire to a constant. The last theorem derives the numerical inequality from the size and scale bounds and the stock premise in the nontrivial regime. The geometry supplying that premise, distinct routing, center count, swap bound and asymptotic choice of constants are hand arguments. The earlier separation premise and the cited graph construction remain dependencies. No independent review is claimed.

Use [the finite replay](finite.md#replay) first, keeping `work` and the environment. Return to this ticket directory and run

```sh
prior=bf6b132256758aaf731d17ec3d3ff73bc102461d
stock=9534a85d2038bda605f03e82ecfe7a342c7d805b
for mod in Slots AndTransfer; do
  git show "$prior:./../neg-host/$mod.lean" > "$work/$mod.lean" || exit 1
done
git show "$stock:./../neg-host-induced/Stock.lean" > "$work/Stock.lean" || exit 1
cp Freeze.lean Reserve.lean "$work/"
cd "$scratch/frontier"
for mod in Slots AndTransfer Stock Freeze; do
  LEAN_PATH="$work" lake env lean -R "$work" -o "$work/$mod.olean" "$work/$mod.lean" || exit 1
done
LEAN_PATH="$work" lake env lean "$work/Reserve.lean"
```

The pinned builds passed. The reported axiom sets for `freeze`, `prune`, `restrict_reserve` and `saved_budget` consist of `propext`, `Classical.choice` and `Quot.sound`.
