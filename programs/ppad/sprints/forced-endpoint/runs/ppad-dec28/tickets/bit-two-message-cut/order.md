# When the predecessor holder speaks first

The following two-message game costs essentially the whole private input of the first speaker. It allows an adaptive reply of arbitrary computational complexity. We use the [equality boundary game](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) with one change. The **replier** chooses which coordinates come first.

## The game

Fix $`p,n\ge 1`$. The first speaker has $p$ letters $`X_1,\ldots,X_p`$ of $n$ bits each, excluding one reserved letter $`\bot`$. The second speaker has a subset $`I\subseteq[p]`$ and $p$ letters $`Y_1,\ldots,Y_p`$ with no exclusion. Let $`\sigma`$ list $I$ in increasing order followed by its complement in increasing order. Compare

```math
  E_j=[X_{\sigma(j)}=Y_j]\quad(1\le j\le p).
```

If $`E=1^t0^{p-t}`$ the first speaker must output $`t\bmod 2`$ after seeing the reply. There are no other constraints in this game. In the [application to the printed pair](prints.md) some extra comparisons may be forced by a stronger promise, which does not affect the lower bound.

Suppose the first message has at most $A$ values. For each one, allow up to $B$ reply values on valid pairs reaching it. The reply may depend on that message and on **everything** the second speaker knows. Then

```math
   AB\,3^p\ \ge\ (2^n-1)^p. \qquad (1)
```

In particular for fixed bit budgets $a,b$,

```math
 b\ \ge\ p\log_2(2^n-1)-a-p\log_2 3 .
```

For every $`0\le a\le np`$ a reply of at most $`np-a+2p`$ bits suffices. Send $a$ fixed bits of the first word array. The reply gives the $p$ membership bits of $I$, the opposing bits for the remaining $`np-a`$ positions in original coordinate order, and $p$ flags giving equality on the supplied portions of each letter. This recovers every comparison, hence even an arbitrary public function of them. The calculation fits polynomial physical size by prefix counting and multiplexing, including the final decoding. There is no public certificate of the correct position in the lower bound.

## Extracting a large projection

Partition the first inputs by their first message. Work within one class $C$. For $`I\subseteq[p]`$ put $`M_I(C)`$ equal to the largest number of leaves in a tree of projected words from $C$ on $I$ in increasing order, with **at least three distinct children** at every nonterminal node. All leaves are at depth $`|I|`$. Empty trees are allowed. At depth zero the number is one if $C$ is nonempty and zero otherwise.

We claim

```math
 |C|\ \le\ \sum_{I\subseteq[p]} 2^{p-|I|} M_I(C). \qquad (2)
```

The empty sequence gives the base case. Split $C$ into first-letter fibres $`C_x`$ of remaining suffixes. For a subset $J$ of the remaining coordinates, either at least three fibres have a nonempty tree on $J$, or at most two do.

* In the first case join all the nonempty trees under their respective first letters. Their leaf counts add and the joined tree qualifies on $`\{1\}\cup J`$.
* In the second case each such tree is available on $J$ alone by forgetting the first letter. Their sum is at most twice $`M_J(C)`$.

Consequently

```math
 \sum_x M_J(C_x) \le M_{\{1\}\cup J}(C)+2M_J(C).
```

Multiply by $`2^{p-1-|J|}`$, sum over $J$ and apply the induction hypothesis in every fibre. This proves (2). The weights sum to $`3^p`$. The argument uses ordered projections, with available symbols at a level allowed to depend on earlier symbols.

## Distinguishing replies

Fix $I$ and one qualifying tree. Each leaf defines a second input with this same $I$, the projected word at the front of $Y$, and $`\bot`$ everywhere else. The second input occurs on a valid pair with the chosen first message, by lifting its leaf to a word of $C$.

Take any two different leaves. Follow the common path through the first $`j-1`$ levels, then take the first leaf's symbol at their first disagreement $j$. At each subsequent level choose a child differing from **both** leaves at that level. At most two choices are forbidden. Lift the resulting leaf to any first input in $C$. The rest of the comparisons fail because of the reserved symbol.

This one first input makes both pairs valid. It gives exactly $j$ initial agreements against one second input and $`j-1`$ against the other. Their forced colours are opposite. If the two replies coincided, the first speaker would see exactly the same private input, first message and reply. This remains a contradiction even with a different decoder for every first input. Hence $`M_I(C)\le B`$. Equation (2) gives $`|C|\le 3^pB`$. Summing over the first messages proves (1).

The argument also prices variable lengths. For a binary protocol with a prefix-free set of first messages $u$ and worst total length $D$ on promised pairs, $`B_u\le 2^{D-|u|}`$. The bound $`|C_u|\le 3^p B_u`$ summed over $u$ gives $`3^p2^D\ge(2^n-1)^p`$ by Kraft's inequality. If two delimited strings of total length at most $D$ have free boundaries, there are at most $`(D+1)2^{D+1}`$ pairs of strings. This changes only a logarithmic term. For crossing producers the fields can be treated as fixed wires.

## Why ordering matters

On the same game with order fixed before the first message, send every $`h`$-th letter. The second holder locates the interval of at most $h$ unsampled positions containing the change, sends its index and the letters there. This takes $`O(n(p/h+h)+\log(p+1))`$ bits. Setting $`h=\lceil\sqrt p\rceil`$ rules out (1) for that version at growing $p$. With a replier-selected order, an **extra** message of $p$ bits can disclose it first, restoring that sampling protocol. This is a separation by the permitted timing of information.
