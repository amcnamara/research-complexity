# How many substitutions can use a star?

**NATIVE · candidate for [native](../../../../../../OBLIGATIONS.md).** Exact weight doubling forbids three simultaneous copies of the earlier star proxy at one center. On two adjacent central weights, even two distinct target edges at one center are impossible. A separate test with groups of vertices restores simultaneous certificates for arbitrary linear arity on sufficiently wide blocks.

## Assumptions

Take native HALF-CLIQUE on $v$ old vertices with $`k=\lceil v/2\rceil`$ and $`n=\binom v2`$, and similarly $V,K,N$ for the physical graph. Let $E$ be the old pairs. Identify words with sets of ones. Use the [earlier placement rule](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/force.md#model-and-range). A fixed increasing map $F$ obeys

```math
|F(x)|=c+2|x|\qquad(x\subseteq E). \qquad (1)
```

Every nonconstant output occupies its own link outside a forbidden set $R$. The latter contains every link read negatively by a signed source, including those read in both polarities. Constants are fixed within the block. The nonconstant coordinates number $`2n`$ by (1) and are functions of at most $a$ essential old bits each, with no restriction on reuse or depth. In particular $`V\ge v`$. We require the physical clique bit to equal the old one on **all graphs** of weights $`b,\ldots,b+w-1`$, where $`b\in I_n=[\lceil n/3\rceil,\lfloor2n/3\rfloor]\cap\mathbb Z`$. Take $v$ sufficiently large. A circuit consequence additionally needs a small signed circuit correct throughout a physical band. The structural tests do not assume such a circuit exists.

## Exact star proxies

The [one-edge construction](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/replacement.md) uses, for distinct $`i,j,t`$, the output

```math
Y_{t,i,j}=x_{ij}\lor\bigwedge_{u\notin\{i,t\}}x_{tu} . \qquad (2)
```

When $t$ is missing from the chosen old set, the star allows replacing $i$ by $t$. For $t$ inside the chosen set, the other test uses $`x_{ij}\land x_{ti}`$. The earlier construction uses $`2(v-1)`$ binary gates, preserves (1), omits the raw coordinate for $`ij`$ and is exact on every weight.

Fix $t$. No more than two physical positions can carry outputs of form (2), even with repeated labels, distinct omissions and arbitrary other outputs. Given three positions choose $u$ outside their endpoints and $t$. Start with every spoke except $`tu`$ present and all target edges absent. Adding $`tu`$ raises all three positions. Monotonicity and (1) allow exactly two.

Suppose two positions use **different unordered targets** $`e_1,e_2`$. First take a $k$-set $S$ through $`t,u`$ avoiding all target endpoints. Plant its clique and the full star at $t$. Keep the excluded endpoints adjacent only to $t$. Fill to weight $b$ using edges from remaining outsiders to $`k-3`$ members of $S$ other than $t$. This fits because the initial count and a lower bound on capacity are

```math
M=\binom k2+v-k\le n/3,\qquad M+(v-k-4)(k-3)\ge 2n/3 .
```

The limiting coefficients are $`1/8`$ and $`3/8`$. Every outsider has degree at most $`k-2`$. Delete $`tu`$. Both proxy positions fall, so **all other output positions are unchanged**. Add $`e_1,e_2`$. Both proxies return high and all other outputs weakly increase. But every excluded endpoint has degree at most three, the other outsiders still have degree below $`k-1`$, and $S$ is missing $`tu`$. The result is negative at weight $`b+1`$. A physical clique that survived this change contradicts correctness for $`w\ge2`$.

For two positions with the same target the analogous exchange adds only that target and contradicts correctness even at $`w=1`$. Thus the one-target bound per center on adjacent weights is attained for a single center. The counting bound of two per center uses (1) alone. These conclusions concern the **displayed output functions**. More general conditional replacements need a separate argument. In particular one shared *internal* star gate does not itself require multiple output positions.

## A common restricted set of links

There is no need to use the deletion list at the all-ones input on the whole cube. Fix **one** allowed set $`U\subseteq E`$ before varying the tests. For $`e\in U`$ put

```math
D_e(U)=F(U)\setminus F(U\setminus\{e\}).
```

Its two positions are eligible. If either is high on $`x\subseteq U`$ then $`e\in x`$. This implication follows by monotonicity and may fail outside $U$.

We use the following test. Suppose every old clique in $U$ has one of a specified family of required pair sets $`Q_i`$. Suppose $`x\subseteq U`$ has one accepting physical clique $W$, and for a fixed choice $i$ every other choice $j$ satisfies $`|Q_j\setminus x|\gt2a`$. Allow $x$ to be below the promised weights provided

```math
|U|-1\ge b,\qquad b\le |x|-1+2a\lt b+w . \qquad (3)
```

For each $`e\in Q_i\cap x`$, **the same** $W$ must use a link of $`D_e(U)`$. Indeed, suppose all its links were high on $`U\setminus\{e\}`$. At most two links fall on deleting $e$ from $x$. For each fallen link required by $W$, add the at most $a$ bits of its essential support present in $`U\setminus\{e\}`$. This restores that link. All others required by $W$ remain high. Extend arbitrarily within $`U\setminus\{e\}`$ to weight $b$ if needed. By (3) the result is in the block and contains at most $`2a`$ new pairs outside $x$. It misses $e$ and cannot realize any other choice. This contradicts correctness.

### Two choices per group

For $`a\le Cv`$ with any fixed $`C\gt0`$, take

```math
q=\lceil8C+2\rceil,\quad m=\lfloor v/(64q)\rfloor,\quad
r=k-mq,\quad p=v-k-mq .
```

Use $r$ mandatory core vertices, $m$ slots each with two disjoint groups of $q$ vertices, and $p$ spare vertices. Define $U$ by allowing every edge among core and slots except edges between opposite groups of the same slot. Allow all core-spare links but no other links involving spares. Since $`r\lt k-1`$, no spare can participate. In a $k$-clique each slot contributes at most $q$ vertices. Equality in $`r+mq=k`$ forces all core vertices and exactly one whole group per slot.

For each subset $T$ of slots take the first group exactly on $T$ and let $`Q_T`$ be the internal pairs of the resulting $k$-set. Start with $`Q_T`$ and fill to $b$ using core-spare links. There is room, including at least one unused link, since

```math
b-\binom k2\ge v^2/24-O(v),\quad
rp\ge(31/64)^2 v^2-O(v),\quad b-\binom k2\le5v^2/24+O(v).
```

Changing even one slot requires the $`qr\gt2a`$ absent links from its opposite group to the core. For $`w\ge2a`$ the graph at $b$ and any one of its accepting physical cliques meet (3).

Designate one representative in the first group of each slot. For the edge $e$ between two such representatives the preceding test gives the following simultaneous identity for a physical clique $`W_T`$ for each $T$.

```math
\text{Both slots belong to }T
\quad\Longleftrightarrow\quad
W_T\text{ contains a link of }D_e(U). \qquad (4)
```

In fact the forward implication holds for every chosen accepting clique and every such pair inside it. The reverse implication uses that the representatives' edge is absent unless both slots were selected. The lists stay fixed across all $`2^m`$ words. This repairs [the specific failure of global lists](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/replacement.md#all-outputs-and-the-cost) by using a different test family and a common restriction. No claim of a raw coordinate on the whole cube is needed.

## Verification

[Groups.lean](Groups.lean) proves `two_changes`, `restore_two`, `restore_local` and `forced`. The last takes the missing-pair cost, (3), local high supports and soundness of a single set of required physical links as premises. It gives a link in the relative deletion list. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. The star and group instantiations and asymptotics are hand proofs. [groups.py](groups.py) checks 14,772 pairs of oriented proxies on distinct targets, 18,977 capacity cases and 5,440 pairs of group words. From this directory use an already built project at that pin.

```sh
python3 -B groups.py
file="$PWD/Groups.lean"
(
  cd "$mathlib_project" || exit 1
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b || exit 1
  for name in Data/Fintype/Powerset Data/Finset/Attach Algebra/Order/BigOperators/Group/Finset
  do
    test -s ".lake/packages/mathlib/.lake/build/lib/lean/Mathlib/$name.olean" || exit 1
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  lean --trust=0 -DwarningAsError=true "$file"
)
```
