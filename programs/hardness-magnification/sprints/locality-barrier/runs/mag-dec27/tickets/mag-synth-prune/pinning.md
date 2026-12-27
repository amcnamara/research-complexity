# Fixed observations after all single-gate constant simplifications

**Yes, with $N$ fixed observations necessary.** Use exact decision for $`N=2^n`$, $`s=n^2`$, with AND and OR of fan-in two, unary NOT and nullary constants charged once per physical gate at both levels. Raw inputs, fan-out and output designation are free. Let $Y$ be the accepted set. For every sufficiently large $n$, from **any** decision circuit of size $S$ there exists another of size at most

```math
S+7N-6
```

such that every single pin of a nonconstant gate output to either constant changes the decision on some input. Pinning changes all uses of that one physical output, including a final output designation. The resulting circuit needs $N$ simultaneous wire values to identify all accepted inputs, even with arbitrary free decoding. In fact $R$ new binary or lower arity gates and $D$ fixed outputs recovering the accepted inputs must satisfy $`R+D\ge N`$. Both estimates already hold on zero and the unit tables.

A variant of size below $`S+9N`$ also requires $`(1-o(1))\sqrt{Nn\log_2 n}`$ wires on one adaptive path. The fixed and adaptive conclusions have different proofs. All statements are nonuniform existence statements. No bound on $S$ is assumed.

## Pick a partition that detects either erroneous branch

Write $`B_j`$ for the ball of weight at most $j$. We use three properties of this decision problem.

1. The all-ones word is in $Y$, by a single constant.
2. For large $n$, $`B_{t+1}\subseteq Y`$ for $t=1$ or for the larger radius below.
3. $`\log_2|Y|=O(n^2\log n)`$ by counting ordered gate lists, each gate with an opcode and at most two references to one of at most $`n+n^2`$ wires, with a length and output choice.

For the larger radius take $`w=\lfloor\log_2 n\rfloor`$, $`h=\lceil n/w\rceil`$ and
```math
t=\left\lfloor(n^2-4h2^w)/h\right\rfloor-1\sim n\log_2 n.
```
The [earlier ball calculation](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md#accepted-family) splits an address into $h$ pieces of width at most $w$. Generate all equalities within each piece using prefix conjunctions with shared negations at cost at most $`4\cdot2^w`$. A disjunction of up to $`t+1`$ address equalities then costs at most $`(t+1)h`$ additional gates. Zero uses a constant.

Partition the $N$ input coordinates into $L$ and $H$ so that both sides have more than $t$ coordinates and both indicator words are at Hamming distance greater than two from $Y$. Indeed, with $`V_j=\sum_{i=0}^j\binom Ni`$, at most $`2V_t+2|Y|V_2\lt 2^N`$ choices of the first indicator are excluded. This uses $`\log_2 V_t\le O(tn)=o(N)`$. The partition costs only a choice of wiring. In particular for every $`x\in B_2`$,
```math
x\lor \mathbf 1_L,\quad x\lor \mathbf 1_H
\quad\text{are rejected and have weight greater than }t. \qquad (1)
```

## Two independent physical evaluations of the same test

Use the [group construction](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/redesign.md) with $t$ buckets and $q$ nonempty groups in each, $`q\ge2`$, $`tq\le N`$. These groups are independent of the partition $`L,H`$. Let $A$ be the product family with at most one 1 in each bucket, so $`A\subseteq B_t`$. Build a bit $P$ indicating $A$.

* Within each group take a binary OR tree of activities, including raw leaves. Also take the AND of the two child activities at every internal node.
* Within each bucket take the AND of each pair of distinct group activities. There is no OR of group activities across groups.
* OR together all the AND outputs, then negate. The lowest common ancestor detects a pair in one group. A pair in different groups of one bucket is detected at their pair gate.

Build **two physically disjoint copies** $`P_L,P_H`$ of this computation, with identical trees and sharing just the raw inputs. For each coordinate $i$ on side $J$ use the mask wire $`y_i=x_i\lor P_J`$. Replace every former input reference of the given circuit by the corresponding mask, including any output reference. The map $`x\mapsto y`$ sends $A$ to all ones and is the identity off $A$. It preserves the decision and has image exactly $`A^c`$, since all ones lies outside $A$.

There are $`m=N-tq`$ within-group internal nodes and $`p=t\binom q2`$ cross-group pairs. Each copy uses $`2m+p+(m+p-1)+1=3m+2p`$ gates. Including $N$ masks and allowing two shared constants for pruning gives at most

```math
S+7N+2t(q^2-4q)+2 . \qquad (2)
```

For $`t=1,q=2`$ this is $`S+7N-6`$. For the larger $t$ and $`q=\lfloor\sqrt{N/t}\rfloor`$ it is below $`S+9N`$.

## All single pins, including after pruning

First consider the gates of just one copy. A pin of **either polarity at every gate** flips the final value of that copy on some word of weight at most two. In the table, unnamed input positions are zero.

| Gate pinned | Pin to 0 | Pin to 1 |
|---|---|---|
| Within-group activity OR | One leaf in its subtree and one in its sibling. At a group root use one leaf in another group of that bucket instead. | One leaf in the sibling, or in another group of the bucket at a group root. |
| Within-group collision AND | One leaf in each child. | Zero word. |
| Pair AND between groups | One leaf in each of the two groups. | Zero word. |
| OR aggregating collisions | Use the witness of any one descendant collision AND. | Zero word. |
| Final NOT | Zero word. | Any pair in a bucket. |

In the two-leaf cases there is just one true collision initially. For an activity pinned to zero, the only collision loses an operand, and no other collision is created. For an activity pinned to one, a new collision is created with the sole genuine active sibling or other group. This checks all fan-out uses at once, including the group root feeding every pair containing it.

Now allow any number of pins **outside the two copies**, preserving the decision with the copies intact. This includes pinning mask gates. The remaining computation still factors as a single function $F$ of the formal mask vector $y$. A pinned mask is a fixed input to that function. The old circuit has no raw bypass. On every $`z\notin A`$ the normal input $x=z$ produces $y=z$, hence

```math
F(z)=\mathbf 1_Y(z)\qquad(z\notin A). \qquad (3)
```

Pinning a gate of either copy now makes their bits disagree on a witness $`x\in B_2`$ from the table. The formal mask vector becomes one of (1). It is outside $A$, so (3) forces rejection, while $`x\in Y`$. This proves that **no first pin in either copy can preserve the decision** after any previous decision-preserving pins elsewhere. The stronger point is that the faulty mask vector is also reached on a normal input. Pruning cannot change the answer there.

For a finite existence proof choose a maximum-cardinality set of mask and old gates with assigned constants that, taken together, preserves the decision. The empty set is permissible. Realize all pinned values by at most two shared constant gates. Any further harmless pin of either polarity at any remaining mask or old gate would enlarge that set. This also removes unused gates and semantically constant gates other than the designated constants. The table and (3) still apply. Alternatively, successively perform any harmless single pins until none remain. Both treatments give the required irredundancy. No procedure for finding a largest set is needed.

Each mask for an essential coordinate also has a direct test for both polarities. Any sensitive edge for that coordinate has a rejected endpoint of weight at least $`t+2`$, so both endpoints lie outside $A$. With the mask fixed they agree on all inputs to the old computation. Its answer must be wrong on one of them. For inessential coordinates one may pin their masks to zero before pruning the old gates since the original predicate ignores those bits. Their raw taps remain available.

## Fixed and adaptive observations

On zero and the $N$ unit inputs the two copies have identical activity sets. Each wire's **label** is the set of indices whose unit input changes its value from zero. Labels are empty for collisions, their aggregations, final tests, masks and all old gates, even after the permitted pins. The remaining labels are singletons or subtree leaf sets of one common forest. Thus any two are nested or disjoint. Among $d$ fixed wires, the smallest selected label containing the unit index, or absence of such a label, determines all observed changes. There are at most $`d+1`$ patterns including zero. Hence $`d\ge N`$ is necessary and all raw inputs suffice. The [previous Lean lemma](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/Taps.lean) proves this counting implication under its label hypotheses.

For any new circuit with $R$ gates computing $D$ fixed outputs on these wires, follow all output designations backwards, expanding each new gate at most once in reverse topological order. Expanding one wire replaces it by at most two, increasing the count by at most one. The resulting old boundary of at most $`D+R`$ distinct wires determines the outputs. It must separate the same inputs. This proves $`D+R\ge N`$, charging shared gates once. The statement concerns postprocessing with access to old wires and does not price arbitrary rewiring inside the old circuit.

On the zero path, one unit representative per group must each be distinguished. Each wire changes on at most one of these representatives, so at least $tq$ reads are necessary. This proves the second variant's adaptive lower bound. The [adaptive upper bound](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/adaptive.md) still applies. The fixed bound concerns distinct wires over the whole tree, not the number on any one path.

## Limit of the normalization

In the original unpruned single-guard construction the guard could be pinned to resume the original computation on every input. Here one physical copy can be **deleted with rewiring** by connecting its consumers to the corresponding identical signal in the other copy. That operation preserves all normal answers and saves gates. Even after tail pruning the two copies compute the same Boolean function. They are distinct physical vertices, and pinning one changes only that vertex and its downstream uses. In particular this construction is not minimum size. It excludes a narrow recovery theorem based solely on immunity to single global constant substitutions. It leaves open stronger normalizations and the unrestricted decision cost.
