# Reusing the same step when the deletion reads the address

Use [the supplier model (1)](retain.md#supplier-model) on the same increasing $m$-bit function $h$ with a true subset of size at most $k$ in every true input. Here the head and **all** retained words can depend on the unary address. Drop the reference deletion and the fixed-point hypothesis entirely. Positive means increasing gates on the data and unary wires together. The incremental bound of two is allowed throughout but unnecessary for these results.

Write $`B_r(x,u)`$ for the [clipped comparison](envelope.md). A supplier takes a word and an address. Before the exterior clips, the answer is its positive head on those inputs and the child bits. The child bits in the premise are the ideal $`B_{s_j}(Z_j,a_j)`$, all on the specified positive bindings and with $`Z_j\subseteq x`$. The two root tests are imposed **universally on that supplier**. Namely the head with these bits accepts at $`u=m-|x|`$ for every yes, and rejects at $`u=m+r-|x|`$ for every no. By positivity its response therefore agrees with $h$ in the whole interval. The tests have to hold on the new inputs when the supplier is used again.

## Two consequences

1. For one child of span $s$ set $`g=r-s`$, $`d=\lfloor r/g\rfloor+1`$. There is a positive circuit for the full $`B_r`$ using $d$ copies of the supplier and just **one final** span $s$ call. That call needs correctness only on

```math
|z|\le k+s,\qquad m-k\le v\le m+s .
\qquad (1)
```

   Here $z,v$ are its own data and address. In particular all starts from $-s$ through $k$ suffice. Negative starts are clipped on the left. There is no limit on the deletion in this statement.

2. For $M$ children put $`g_j=r-s_j`$, $`g=\min_j g_j`$, $`d=\lfloor r/g\rfloor+1`$. Suppose that at every true word of weight $t$ with $`k+M(B+1)\le t\le m`$, on the low address $`u=m-t`$, the head can accept using only actual ones from children that delete at most $B$ positions **of that word**. Formally there exists a set $J$ such that

```math
 P(x,u,{\bf 1}_J)=1,\qquad
 b_j(x,u)=1,\quad t-|Z_j(x,u)|\le B\quad(j\in J).
 \qquad (2)
```

   The set can depend on the word. It can be empty. One may use arbitrary positive guards and reuse the same reply at any number of gates. An upper bound $`a_j(x,u)\le u+B`$ on the required low replies implies this loss bound, since firing requires sum at least $m$. There is no loss bound on the other children or on any no input.

   Under (2), a positive circuit using **no** child oracles handles every span $r$ interval starting at $`p\ge H`$, where

```math
 H=k+r+(d-1)B+M(B+1).
 \qquad (3)
```

   Its cost is specified below. The interval can be truncated at $m$. For $M=1$ this threshold is $`k+r+dB+1`$. The two results apply even if a child gives a one by overflow on false retained data. In the large-deletion case of the first result one must still pay for the specified sparse call.

## The common construction

At every internal node on data $x$ and address $u$ copy the same supplier. For each used physical binding feed a fresh node the pair

```math
 (Z_j(x,u),\,a_j(x,u)+g_j).
 \qquad (4)
```

The new address lies in $`[0,m+r]`$ and its first $`g_j`$ unary bits are constant ones. Read that node's answer as the replacement for the child bit. Apply the original head to the resulting vector and clip at the original span $r$ of the node. In particular a sum above $m+r$ forces a one. Repeat to a depth of $d$ transitions. This is finite circuit composition with no gate cycles. The construction in (4) keeps the **parent** span at the next node, even though the ideal child in the premise has a smaller span.

In the second result the leaf returns just the strict upper clip. In the first result write $`(z,u_d)`$ for the single leaf. With $C$ any positive circuit agreeing with $`B_s`$ on (1), return

```math
 [|z|+u_d\gt m+r]\lor
 \big([u_d\ge m-k+g]\land C(z,u_d-g)\big).
 \qquad (5)
```

The final address is at least $g$ and subtraction in (5) is a wire offset. The second term uses a single binding of $C$. When its guard is enabled and the first term is zero, (1) holds since $`|z|\le m+r-u_d\le k+s`$. There is no off-promise use that can affect an answer.

**Soundness on no words.** Work at any node with false data and sum at most $m+r$. Below $m$ the node rejects by its lower clip. In the interval the ideal head rejects. For every ideal zero its child data are false by deletion and its child sum is at most $`m+s_j`$. After (4) the sum is at most $m+r$. Inductively that child still rejects. True child bits need no constraint for this argument. Hence the actual vector is below the ideal one and the head rejects. At either type of leaf rejection follows from its definition, using (1) when needed. This proves soundness simultaneously for all branches, including heads that tolerate inconsistent signs.

## One child and an arbitrary positive deletion

Follow a true input through the circuit while the sums lie in the interval and no head already returns one on a zero bit. At each such node the ideal reply must be one. If its sum exceeds $m+s$, (4) forces overflow at the next node. Otherwise that node is again true and its sum is at least $m+g$. Thus a trace that still needs a decision at the leaf stays true, with all sums in the interval. At every visited nonconstant head the child bit passes unchanged.

Write $`w=|x|`$ at a live node, $`q=|Z(x,u)|`$ and $`a=a(x,u)`$. The decisive implication is

```math
 a\lt m-k\quad\Longrightarrow\quad q+(a+g)\ge w+u+g .
 \qquad (6)
```

To see this, a true subset of size $t$ at its own low address $`m-t\le u`$ must use a one there. Otherwise the head on that subset must accept with zero and, by positivity, so would the current head. Its child on the subset has at most $t$ retained positions, forcing $`a\ge m-t`$ by positivity of the address too. If $`u\ge m-k`$, take $`t=\min(k,w)`$ by extending a witness within $x$. This forces $`a\ge m-k`$.

Consequently in (6) we have $`p=m-u\gt k`$ and $`p\le w`$. Take a true $p$-subset containing a witness and **at least** $`\min(w-q,p-k)`$ of the positions deleted on $x$. The union fits in $p$ and can be filled arbitrarily within $x$. The same unary argument $u$ is used on both words. By positivity of the retained word those positions are still lost on the subset. For its child to fire,

```math
 a\ge u+\min(w-q,p-k).
 \qquad (7)
```

Since $`a\lt m-k=u+p-k`$, (7) gives $`a\ge u+w-q`$, proving (6). The subset is used only in the proof.

If the address never reaches $m-k$ before its shift, then each live sum increases by at least $g$, which is impossible after $d$ transitions since $`dg\gt r`$. Once $`a\ge m-k`$, the next unary input is at least $`m-k+g`$, so the same bound on $a$ persists by the small-witness test above. A live leaf therefore satisfies $`u_d\ge m-k+g`$, $`|z|\le k+s`$ and $`|z|+u_d-g\ge m`$. Its data are true, so (5) accepts. This proves the first result.

If $T$ counts the positive head and suppliers on one tuple, and $`T_{\rm small}`$ pays for $C$, the size for one comparator taking all unary starts is at most

```math
 dT+T_{\rm small}+O((d+1)m^2).
 \qquad (8)
```

Count two thresholds of the concatenated word and unary input per node, using e.g. a prefix counting table. The ideal answers themselves do not appear at internal nodes.

Conversely $`B_r`$ supplies $`B_s`$ at the same address after forcing one when the sum exceeds $m+s$. For $`s=r-1`$, the [envelope construction](envelope.md#one-step-as-a-family-of-separation-tests) on unchanged data also obtains the supplier with $`O(m)`$ copies of $`B_r`$ and $`O(m^2)`$ additional gates. Thus at polynomial price, for a reduction by one, existence of the full comparator is equivalent to existence of the supplier **together with** the sparse comparison. The first result localizes the missing part of that equivalence even when the given deletion reads the address.

## Many children and a single low subset

Use the second construction. Start on any true word of weight at least $H$ within the interval. At depth $`i\lt d`$, suppose the word has weight $`w\ge H-iB`$. If already overflowing, it accepts. Otherwise its address gives $`p=m-u\ge w-r\ge k+M(B+1)`$ and $`p\le w`$. Here the lower bound on $w$ ensures $`u\le m`$. For each child mark any $`\min(B+1,w-|Z_j(x,u)|)`$ positions it deletes. Pick **one** $p$-subset of $x$ containing all marks from all children and a witness. The size bound permits this before we know which group will suffice.

Apply (2) to that subset. Every chosen child still deletes at least its marks on the subset. Hence it deleted at most $B$ positions on the larger word, and all of those positions were included. Its positive address on the larger word is at least $u$ plus the entire loss there. Consequently (4) gives, for each chosen child,

```math
 |Z_j(x,u)|\ge H-(i+1)B,\qquad
 |Z_j(x,u)|+a_j(x,u)+g_j\ge w+u+g.
 \qquad (9)
```

By monotonicity its ideal reply also fires on the larger word. This yields true data or immediate overflow after (4). Induct on remaining depth with the invariant that the current sum is at least $`m+ig`$. Every chosen child accepts, because at depth $d$ the sum strictly exceeds $m+r$. The head then accepts on the larger word by positivity and (2). This proves the claim. Choosing a different low subset for each child would not justify the common group of answers.

A full tree suffices. Put $`V=\sum_{i=0}^d M^i`$. Charge at most

```math
 V\big(T+O(m^2+M)\big)
 \qquad (10)
```

for the entire comparator including the leaves. A binding used under many guards is a single scalar reply and each guard enters $T$. Identical input tuples at a given depth can be shared. For a DAG bound in (10), count the actual number of distinct nodes with compatible tuples and remaining depths, including the cost of wiring any different positive bindings. A single gate cannot be valued separately on simultaneous paths. A small price per selected proof would be insufficient.

## Fixed-seed consequence

Use the [fixed K3 seed and notation](envelope.md#one-step-on-the-seed) with $`L=\log_2 n`$, $`\lambda=\log_2 m`$, $`\tau=\log_2\lambda`$, $`r=\Theta(L)`$ and $`k=\Theta(\sqrt m)`$. Under the eventual ordinary K3 premise $`n^A`$, suppose the additional supplier costs one fixed polynomial, $`d\log_2 M=O(L)`$ and

```math
 (d+M)(B+1)=O(m/\tau).
 \qquad (11)
```

Then (2) gives the requested seed width $`O(m/L)`$ at one polynomial price. Indeed (10) and at most $m+1$ copies give all high intervals. Use the [earlier ROOT construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) with its [independent check](https://github.com/amcnamara/research-complexity/blob/fe6688bebaf823a245d48492a5da273d60beb975/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks/review.md) to buy blocks of $`1+\lfloor L/\tau\rfloor`$ weights below $H$. They cost one polynomial at this same seed and may be further clipped at $H$. By (3), $`H=O(m/\tau)`$. With indices starting at zero the rank width is at most

```math
 \left\lceil\frac{H}{1+\lfloor L/\tau\rfloor}\right\rceil
 +\left\lceil\frac{m+1-H}{r+1}\right\rceil-1=O(m/L).
 \qquad (12)
```

Use the same block thresholds and clipped answers as in [the rank calculation](envelope.md#one-step-on-the-seed). All intervals share one polynomial degree. In particular for constant fan-out into distinct requests and $`g=1`$, even $`B=O(m/(L\tau))`$ is allowed. When $`H=O(m/L)`$ one can pay just ordinary singleton simulation in the low range instead.

With unbounded loss, (8) suffices on its own if $`s=O(L/\tau)`$, since the same earlier construction then supplies even all starts of $`B_s`$. For the unary version, AND the clipped answer at each fixed address $j$ with $`[u\ge j]`$ and OR these terms. The target increases in the address. For $`s=r-1=\Theta(L)`$ the earlier bound at that full length does not give one polynomial. The sparse comparison remains a separate premise there.

## Controls and verification

The terminal in (5) can matter even on dense inputs. Take $`h=x_1\land x_2`$, $`s\ge2`$, a single child keeping just the first two positions, constant address $m$ and the identity head. This satisfies all tests. Iterating (4) keeps only the two positions, with sum at most $`m+g+2\le m+r`$. Both a true and a false input of weight at least $m-1$ can reach the guarded terminal. Neither constant answer serves both. The [retained-word method](retain.md) works easily here. This control only rules out dropping the terminal by that shortcut.

For the number of steps, take the same function with unchanged data and use $u$ on a yes and $`(u-g)_+`$ on a no, clipped to $m+s$ in each case. Each threshold $j$ is $`[u\ge j+g]\lor([u\ge j]\land h(x))`$. On a low yes of weight greater than $s$, the first overflow in (4) occurs at exactly step $d$. Both controls have easy positive answers.

Run `python3 -B repeat.py` in this directory. [The replay](repeat.py) checks 72 DAGs on 1,950,720 rows, including 125,336 in the guaranteed high range, with up to 206,546 compiled gates. It checks both the ideal step and the repeated circuit, and counts 296,832 increments of two at the first port. The common-subset check includes 156 cases permitting both selected replies. The two controls check 2,976 sparse terminal rows and 2,232 first overflows at $d$. [Repeat.lean](Repeat.lean) checks eight local lemmas including the progress dichotomy along a live trace, the common debit and the induction on remaining room. The subset choice, general assembly and prices are hand proofs.
