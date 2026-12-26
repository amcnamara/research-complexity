# Which false terminals can actually repeat?

Keep [the K3 seed, ordinary assumption and supplier](replay.md#normalization-at-a-chosen-size). Write $h$ for the seed, $`m=\Theta(L^2\ell^3)`$, $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\lambda=\log_2\log_2 m`$, $`r=\Theta(L)`$, $`s=r-1`$. There is a precise cost for requiring an entire family of negative terminals to repeat. It involves a positive separator at **one lower weight**. We then remove the restriction in the first replay construction to high terminals in one common false pool.

## Necessity by waiting for a fixed point

Fix the terminal weights $`l,q=l+g`$ with $`k/2\le l\le k`$, $`1\le g\le s`$. Define

```math
 a_l=m-l,\qquad a_q=m+s-q=a_l+s-g,\qquad v=a_q+1=m+r-q .
 \qquad (1)
```

Call a word $y$ stationary for a supplier if at some input address $u$ it returns itself with address $`u-1`$, has identity head on the child bit, and $`m+1\le |y|+u\le m+r`$. For a family $Y$ of stationary false words of weight $q$ the following positive test $D$ exists.

```math
 D(x)=P(x,v,0)\lor[a(x,v)\ge v],\qquad\space
 \begin{cases}
 D(x)=1 & \text{if } h(x)=1,\ |x|=q-r,\\[0pt]
 D(y)=0 & \text{for every }y\in Y .
 \end{cases}
 \qquad (2)
```

Here $P$ is the original head and $a$ the supplier's returned address. For a true input at that weight, if $`a\lt v`$, even full retention gives sum below $m$. Its required child bit is zero. Hence the head must force acceptance. For any indicated $y$, stationarity gives $`u\le v`$. Positivity gives full retention and $`P(y,v,1)=1`$. This is a required false input at $v$, so $`P(y,v,0)=0`$ and there can be no child overflow. Hence $`a(y,v)\le m+s-q=v-1`$. This proves (2) at the price of one supplier and an OR. In fact only full retention and head acceptance on one at some $`u\le v`$ were used for this direction.

Stationarity may be imposed in the rank proof. In [the fresh replay after the common deletion](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#from-the-original-classes-to-a-second-terminal) increase its length from $`r+1`$ to

```math
 d_*=(m+1)(m+r+2)+r+1 .
 \qquad (3)
```

Keep the first trace and the choice of the large loss unchanged. Use the same clipped composition, including the two endpoint answers at the leaf. The [one-child bounds](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/repeat.md#one-child-and-an-arbitrary-positive-deletion) apply to any finite further number of transitions. On undecided rows the intermediate heads pass the child through, words retain their truth and every subsequent sum lies in $`[m+1,m+r]`$. On the low side this follows by comparison with the true test at the smallest address, and on the high side by comparison with the false test at the largest. A deciding exterior clip precludes an undecided row.

There are at most $m$ strict word losses. For a fixed word $x$ the map $`u\mapsto a(x,u)+1`$ is increasing in the weak sense on the chain $`0,\ldots,m+r`$. Once its iterates take one strict step they are monotone during that run of equal words. There are at most $`m+r`$ strict steps in such a run. A transition with both fields unchanged repeats forever. Thus (3) guarantees that the last input is stationary. The inclusion in the old terminal still holds by the original comparison followed by further deletions. For the final minimal true subset $V$ use [the same progress estimate](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#why-passing-to-a-minimal-support-costs-no-extra-gap) on the last $`r+1`$ transitions, throughout which it is present. The address and gap inequalities survive. One pays for $`O(m^2)`$ steps in all and polynomially many labels on the **same** selected endpoints. No split by the entire sequence of addresses is needed. The extra tests can remove rows. This reasoning applies to residual contexts after that extension, with no assertion that every original context has a stationary terminal.

## Two caps give the converse

Suppose instead we start with **any** common supplier and a positive test $D$ satisfying the two promises in (2) for any given family $Y$ of false words of weight $q$. We need no small predicate for $Y$ itself. There is a common polynomial supplier for which

* every minimal true word of size $l$ repeats at $`a_l+1`$, with returned address $`a_l`$,
* every member of $Y$ repeats at $v$, with returned address $`a_q`$.

The heads at these inputs are identity. For $`g=s`$ the addresses on the two sides coincide. The distinction for smaller $g$ is useful.

Use the [first normalization](replay.md#normalization-at-a-chosen-size) with its $C$, positive short test $U$ for a smaller true subset at weights $`l-1,l`$, and upper-total construction. Let $E$ be zero below total $`m+r`$ and agree there at equality with

```math
 [u=v]\land[|x|=q]\land[\neg D(x)] .
```

Use the old $`Z,a,P`$, $`P_1=P(x,u,1)`$. Take

```math
 \begin{aligned}
 B_q&=[u\ge a_q+2]\lor D(x),\qquad B_l=[u\ge a_l+2]\lor U(x),\\[0pt]
 Z'&=Z\cup((C\lor E)x),\\[0pt]
 A&=\max\{a,C\min(u,m+s),C a_l,E a_q\},\\[0pt]
 A_q&=\max\{\min(A,a_q),B_q A\},\\[0pt]
 a'&=\max\{\min(A_q,a_l),B_l A_q\},\\[0pt]
 P'(x,u,b)&=b\land(P_1\lor E).
 \end{aligned}
 \qquad (4)
```

All products by bits are unary masks. On required true inputs the old $`P_1`$ is one, $E$ is zero and $`Z'`$ is true with $`|Z'|+A\ge m`$. Indeed $C$ restores the whole word when active. Otherwise the original ideal bit had to accept without overflow.

* Put $`l_0=q-s`$, so $`a_q=m-l_0`$ and $`q-r=l_0-1`$. If $`B_q`$ is zero on such a true input then $`|x|\ge l_0-1`$. If $`|Z'|\lt l_0`$ one could extend this true subset within $x$ to size $`l_0-1`$. Positivity and (2) would give $`D(x)=1`$. Hence the first cap is safe.
* If $`B_l`$ is zero, a required true input has weight at least $`l-1`$ and at most $l$ by the clip in $U$. It must be a minimal true word of weight $l$. Thus full retention holds and the second cap is safe.

On a required false input $C$ vanishes. If $E$ is zero retention is unchanged and the address and head can only decrease. If $E$ holds, the first cap gives exactly $`a_q`$ and $`U(x)=1`$ since $`q\gt l`$. Full retention therefore gives sum $`m+s`$ on a false word. This proves validity everywhere required.

At a minimal true $l$-set and input $`a_l`$ we get full retention, output $`a_l`$ and identity head. At $`a_l+1`$ positivity preserves these lower bounds and the second cap still applies. At a marked high word and $v$ the exact-total case gives full retention with the stated output. Both fixed points are inside the required interval. This proves the equivalence for stationary negative families. In particular if $`q-r\lt\lceil k/2\rceil`$, one may take $`D=0`$. Another sufficient test, if every true subset of a region $F$ has size at least $`q-s`$ and $Y$ lies inside $F$, is OR of the bits outside $F$.


## Dense starts for many different false pools

Fix a terminal region $F$ containing all the low and high terminals to be realized. Assume a disjoint stock $W$ with

```math
 h(y\cup W)=0\qquad (y\in Y).
 \qquad (5)
```

The union of the different $y$'s need not be false. Use one supplier for every start $p$ in the following range. Let $`b=q\lceil\log_2(m+1)\rceil`$ and $`w=(r+1)b`$. Reserve a code area $`R\subset W`$ of size $`2w`$ and a disjoint set $`J\subset W`$ of size $`r-g`$. Use $`p\gt l+w`$ with $`p\le m-r`$ and choose a common filler $`A_p\subseteq W\setminus(R\cup J)`$ of size $`p-l-w`$. Thus $`|W|\ge p-l+w+r-g`$ suffices and $`w=o(m/\lambda)`$.

Encode a sorted list of up to $q$ positions, padded by zeros, by $b$ bits. Use $`r+1`$ positions per sign of each bit in $R$. Let $`R(z)`$ include the whole group of the appropriate sign per bit. At input $`m-p`$ use the following physical roots.

| Root | Admissible terminal | Desired first output |
|---|---|---|
| $`x\cup A_p\cup R(x)`$ | minimal true $`x\subseteq F`$ of size $l$ | $`x,a_l`$ |
| $`y\cup A_p\cup J\cup R(y)`$ | $`y\in Y`$ | $`y,a_q`$ |

The roots have weights $p$ and $`p+r`$. Write $z$ for an arbitrary supplier input word in the rest of this construction. Use [the low guard](replay.md#attaching-dense-starts) $T$ with all repetitions of a sign required, decoding a true $l$-set contained in $`z\cap F`$. Include the same total threshold $`u+|z\setminus R|+w\ge m`$. On the low branch return the decoded word intersected with $z$, address $`a_l`$ and the identity head. This works at every required true input where enabled. On either prescribed total the signs are consistent whenever $T$ holds, since $`r+1`$ extra positions would exceed the upper total. Thus $T$ never holds on a required false input.

To disable (4) at the selected **high** roots, we need a positive guard that accepts every required true input. For this guard alone read a sign if **any one** of its repetitions is present. Define $G$ as the OR of the following events.

1. $`u+|z\setminus R|\ge m-w+r+1`$.
2. Some bit has both signs.
3. Every bit has a sign, and the decoded list either fails to specify a $q$-set $`y'\subseteq F`$, or satisfies $`h(y'\cup W)=1`$, or has $`z\not\subseteq y'\cup W`$.

The last alternative uses an OR of present data bits AND the decoded signs of nonmembership. All other operations on the signed list are ordinary circuits dualized on those signs. Inconsistent signs do not matter when event 2 holds.

At a required true input, if events 1 and 2 fail then there are at least $`w-r`$ code positions, with at most $`r+1`$ positions per bit. Omitting both signs of any bit would allow at most $`w-r-1`$. The unique list must activate event 3 since a true word cannot be a subset of a false one. Thus $G$ accepts. At a displayed high root the first test misses by one and both remaining events fail by construction and (5).

Let $H$ vanish below total $`m+r`$ and agree at that total with $`[\neg G]\land[u\lt a_l]\land[|z\cap F|=q]`$. Use $H$ for the branch returning $`z\cap F,a_q`$ and identity head. Use (4) with mask

```math
 (G\lor[u\ge a_l])\land\big([|z|+u\ge m+1]\lor[\neg T]_m\big).
 \qquad (6)
```

As in [the first replay](replay.md#attaching-dense-starts), each exact-total computation uses positive complements supplied by thresholds on the other bits. OR the three masked outputs. On every required true input exactly one of the low branch and (4) applies. On a required false input $T$ vanishes and $H$ excludes (6). When $H$ holds, retention is false and the sum is $`m+s`$. If all branches vanish the head is zero. This establishes both promises, including inputs unrelated to the displayed examples.

At the displayed roots only the desired branch applies. At either terminal there is no code, $`u\ge a_l`$, and the total is at least $`m+1`$. Thus only (4) applies and the terminal repeats. The first losses are $`p-l`$ and $`p-l+r-g`$, the advances are $`p-l`$ and $`p-l+s-g`$. The first step is the selected loss at dense starts. The five words after the first two in [the joint observation](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#assumptions-and-rows) are all the indicated terminal. All heads pass through on the traces and the two endpoint comparisons at the root use the same input address. The sums after the first step with the next input address are $`m+1,m+r`$. These statements hold on the original traces and the longer fresh one.

## Costs and limitations

Take the cost of [the first normalization](replay.md#price-and-scope) plus the size of $D$ and a fixed polynomial in $`m+r`$, the ordinary seed size and the size of $D$ for the added signs, list checks and total predicates. There is a constant number of copies of the old supplier, of (4) and of the other guards. No choice of $Y$ has to be listed in these gates and no extra price per start occurs. In particular $D$ can be any fixed positive separator satisfying (2), with no behavior prescribed off those classes.

The construction is for physical **terminal** tests. For the displayed samples a positive circuit on root bits alone can read the low guard at the start address. Thus a hard numerical example transferred by this method would still admit a perfect positive separator on its sampled roots.


[Stationary.lean](Stationary.lean) proves descent of the number of remaining possible steps via an integer potential, arrival at a fixed point from that descent, the numerical clauses of (2), safety given the two cap bounds, the code omission inequality and endpoint arithmetic. [stationary.py](stationary.py) tests $`r=3`$ at both gaps on a small increasing function. The two high terminals have a true union. Two bits suffice for the list in this test. It tries three old suppliers, groups mandatory inputs by the counts in repetition groups and filler, and evaluates 1,680,000 such cases per gap representing 1,610,612,736 mandatory tests per gap. All pass, as do 36 root and fixed point checks per gap. The transformations of gates, symbolic membership conditions, prices and unrestricted K3 application are hand proofs.
