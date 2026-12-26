# Complete supplier executions below a negative row

The [previous control](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#a-family-of-adverse-rows-on-the-actual-seed) counted tuples satisfying the column restrictions. A proposed low tuple under the negative might never arise by running the supplier. Here **every** terminal choice counted below occurs on a real input with one fixed supplier, with the prescribed comparison data and both replays. We also control the response to every terminal deletion at every unary address. The extra low executions are false. This distinction is necessary because a true word cannot be contained in a false one.

## Model and fixed seed

Use [Kardeş v1, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6) at parameter one and the constants in [CKR v2, proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12). Logs are binary. Write $`L=\log n`$, $`\ell=\log L`$, $`\tau=\log\ell`$, and $m$ for the least prime at least $`L^2\ell^3`$. Keep $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$. The seed $h$ tests containment of an image of $`1,\ldots,k`$ under a polynomial of degree less than $c$ over the field of order $m$, with at least $`k/2`$ distinct values. These witnesses have size at most $k$ and number at most $`m^c\le 2^{(1/2-\gamma)k}`$ for fixed $`\gamma\gt0`$. Only these combinatorial properties and existence of a witness are used here.

Assume the [one-child supplier](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#assumptions-and-rows) with $`r=\Theta(L)`$ and $`s=r-1`$. On input $x$ and unary $`u\in[0,m+r]`$ its positive outputs are a retained word $`Z\subseteq x`$, a unary address $`a\in[0,m+s]`$ and a head $`P(x,u,b)`$ accepting one additional bit as input. At

```math
 b=[|Z|+a\gt m+s]\lor([|Z|+a\ge m]\land h(Z))
```

it must accept on every true word at $`u=m-|x|`$ and reject on every false word at $`u=m+r-|x|`$. No bound on displacement or on the change between consecutive addresses is imposed. The child is ideal in the premise. Gates are nonuniform positive binary AND and OR, with constants, wires and fan-out free. The construction below needs only the supplier premise. The ordinary K3 size premise for the full width question is separate.

## A protected set of false inputs

Write $`\delta(Q)=\min_T |T\setminus Q|`$ over witnesses $T$. Take $`D=r+1`$. Choose a set $Q$ of size $`\lfloor m/16\rfloor`$ with $`\delta(Q)=D`$. Indeed [the exchange argument](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/anchors.md#a-distance-crossing-on-the-fixed-seed) starts with a word of deficit greater than $`\lfloor k/8\rfloor`$. At this density the union bound for lower deficit is at most $`2^{(1/2-\gamma)k}2^k16^{-3k/8}`$. Exchange one coordinate at a time to a padded witness. The deficit changes by at most one, and $`D=o(k)`$.

Add a set $B$ of $D$ missing positions achieving truth. Choose a minimal true word $`I\subseteq Q\cup B`$ of size $l$. Every true word in this union contains $B$, since otherwise it supplies a witness of smaller deficit. Thus $`I\setminus Q=B`$. Fix $`D+s`$ new positions in $`Q\setminus I`$ and add them to $`I\cap Q`$ to form $J$. Then $`|J|=l+s`$. Reserve one further $`e\in Q\setminus J`$. Both $J$ and every word between it and $Q$ have deficit $D$.

## Three positive guards

For data $`x,u`$ put

```math
 \begin{aligned}
 G&=[|x\setminus Q|\gt r]\land[x\not\subseteq I]\land\space
 \bigvee_{i\in I}[|x\setminus\{i\}|+u\ge m],\\[0pt]
 H&=[|x\cap Q|+u\ge m]\land[|x\cap J|\ge l],\\[0pt]
 T&=[I\subseteq x]\land[|x|+u\ge m].
 \end{aligned}
 \qquad (1)
```

Each containment test here is positive in $x$, including $`[x\not\subseteq I]`$ which is the OR of bits outside the fixed set $I$. Combine three vectors of outputs by bitwise OR after masking each by its guard.

| Guard | Retained word | Address | Head |
|---|---|---|---|
| $G$ | Original | Original | Original |
| $H$ | $`x\cap J`$ | $`m-l`$ | $b$ |
| $T$ | $I$ | $`m-l`$ | $b$ |

The head column is evaluated on the supplied bit, with no computation of the ideal child. OR of unary outputs gives their maximum and retains the nesting of the bits. Every retained bit is in $x$ even away from the promises. The extra cost beside one old supplier is $`O((m+r)^3)`$ by a positive prefix counter per deleted position in (1), the remaining counts, comparisons of unary inputs, masks and outputs.

**All mandatory tests.** On a true low input at least $`r+1`$ ones are outside $Q$, so $H$ is off. If $`I\subseteq x`$, each indicated single deletion reduces the total below $m$. Only $T$ fires and the retained sum equals $m$ on $I$. Otherwise some indicated deletion leaves the total unchanged and $x$ has a bit outside $I$ by minimality of $I$. Only $G$ fires.

On a false upper input $T$ is off. If more than $r$ ones are outside $Q$, then $H$ is off. Either the original test is used or the head is zero. If at most $r$ ones are outside $Q$, then $G$ is off. Even when $H$ fires, the retained word is false and its sum at the prescribed address is at most $`l+s+m-l=m+s`$. Thus every negative test rejects. This argument explains the use of deficit $`r+1`$. For a set just one addition from truth, a true low test can occur inside the region where $G$ is disabled.

## The entire lower family under one upper execution

For **every** $`\lceil m/32\rceil\le p\le\lfloor m/24\rfloor`$ choose any filler $`A\subset Q\setminus(J\cup\{e\})`$ of size $`p-l`$. Use input address $`u_0=m-p`$ in each of the following rows.

| Row | Input | Next word | Next address |
|---|---|---|---|
| True low | $`A\cup I`$ | $I$ | $`m-l+1`$ |
| False high | $`A\cup J\cup\{e\}`$ | $J$ | $`m-l+1`$ |
| For every $`W\subseteq J`$, $`\lvert W\rvert=l`$ | $`A\cup W`$ | $W$ | $`m-l+1`$ |

The true row is pivotal at each element of $B$. The high row has weight $`p+r`$ and deficit $D$, which lies within [the original sparse false tolerance](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/anchors.md#the-promises-and-what-can-supply-them) eventually. The third row has low weight $p$ and is false. Its truth is never used as if it were a positive sample.

Use the [original trace convention](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#conventions-and-precise-statement). Apply $`(x,u)\mapsto (Z,a+1)`$ for $`d=r+1`$ transitions. Query the deletion before the first large loss at the common low address and at the prescribed separate endpoint. Run a fresh $d$ transitions from the common deletion and its successor address. In the table, the true row uses $T$ at the root, the others use $H$. The two actual endpoint addresses coincide at the root. On a third row even its own upper test at $`u_0+r`$ would use $H$. The losses are $`p-l`$ or $`p-l+1`$, so step zero already suffices. The returned output address rises by $`p-l`$.

Every later step retains the indicated word unchanged at input address $`m-l+1`$. On $I$ the outside-$I$ condition in $G$ fails and $H$ is off. On the other two words only $H$ fires. The head on these paths is always identity. Sums after transition are $`m+1`$ on the two low shapes and $`m+r`$ on the high shape. All exterior clips remain open and [both leaf guards](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#from-the-original-classes-to-a-second-terminal) pass as $`l\le k`$. This includes the fresh replay. In the seven observations $`X=Y`$ is the original input and $`R=F=T_{\rm end}=U=V`$ is the indicated terminal. For the true row this uses minimality of $I$. On false executions take the available input $`V=U`$, exactly as at substitution in the separation proof. There is no certificate of positive minimality on a false execution.

For each filler, these executions run with the **same circuit on the full input set**. No answer of the old supplier on an unlisted input has been presumed. The comparison uses actual histories and the bits at both values of the head input, excluding the uncomputed ideal answer.

## All downward terminal probes

Let $Z$ be $I$ or any $l$-subset of $J$. For **every** $`z\subseteq Z`$ and every unary $u$, the supplier has the following response.

* If $`z=Z`$ and $`u\ge m-l`$, it returns $`(Z,m-l)`$ with the identity head.
* Otherwise the word, address and both head answers are all zero.

For subsets of $I$ the old guard fails by containment and $H$ fails since $`|I\cap Q|=l-D`$. For subsets of $J$ the old guard fails by membership in $Q$, and $T$ fails. The other conditions are immediate from (1). In addition at $`u_0`$ all strict subwords of the low inputs at the root have zero response because every guard requires total at least $m$. Thus all these response tables commute with any permutation fixing the filler and carrying one displayed low terminal to another. This does not require such a permutation to be a symmetry of $h$. We use the complete tables as an upper allowance on observations in a lower bound. Literal materialization would cost copies for every probed pair.

[Patch.lean](Patch.lean) checks the guard arithmetic at the two kinds of required inputs, absence of overflow in the new false branch, replay sums and the essential-set inference. [patch.py](patch.py) tests a 14-bit two-witness control, with 2,342,912 order comparisons, 16,384 required tests, 24 executions including replays and 6,336 terminal probes. It realizes ten different lower terminal choices per upper row. The asymptotic construction is a hand proof.
