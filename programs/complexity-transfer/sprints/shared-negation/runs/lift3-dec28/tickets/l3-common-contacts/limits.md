# Sharp dependence on the allowed change of integer rank

**Candidate for reuse.** Let $r=\lfloor x/g\rfloor$ at raw weight $x$, $g=\lfloor\ell/128\rfloor$ and $k=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil$. Measure the actual word as an integer in one fixed legal order. Use the [joint installation and strict fresh steps](selector.md#one-placement-all-choices), with $m=\Theta(P/\ell)$ and each task on at most a fixed multiple of $\ell$ raw ports. Let $\tau$ be the smallest number of gates to omit to get all pairs witnessed in every restoration order, still measuring gains on the full list of gates.

For each $0\le E\le2^k-1$, impose

```math
                          |p-r|\le E.                                      \qquad (1)
```

The maximum possible $\tau$ over full decisions of this count and size at most $P^8$ is

```math
                          \log_2(E+1)+O(1).                                \qquad (2)
```

The upper bound needs (1) only on the chains used. The lower example satisfies it on the **whole raw cube**. One may choose successful points adaptively for each order, including the option of taking a union of within-chain witnesses over choices. Use minimizing choices for the hard intervals. The conclusion also holds if all choices producing a strict drop at each step are included. Any specified $E=E(P)$ tending to infinity therefore permits unbounded simultaneous loss. The price in physical gates stays at one fixed exponent independent of that rate.

## Upper estimate

The integer jump on the measured chain is at most $2E+C$ since the jump of $r$ is bounded by a fixed $C\ge1$. The span is at least $m\ge \rho 2^k$ for some fixed $\rho\gt0$. In [the bucket argument](move.md#a-sufficient-condition-with-sharp-local-density) take

```math
 b_0=\lceil\log_2(2E+C)\rceil,\qquad 2^{-a_0}\lt \rho/4 .
```

With $a_0$ constant, this deletes $a_0+b_0\le\log_2(E+1)+O(1)$ positions for **all** the chains, leaving complete witnesses with at least $2^{k-a_0-b_0-2}$ disjoint comparisons per remaining pair. When fewer than two such positions remain, use the trivial deletion of $k-1$ positions.

Even if the choice of eligible gate order is allowed to vary, the same upper estimate holds provided the jump cap holds for every chain and order tested. Obtain a physically ordered set of $k-O(1)$ gates from [one chain](orders.md#a-common-ordered-subset). Remove its first $a_0$ and last $b_0$. Every survivor lies in the free positions in all the tested orders. This argument does not use a uniform bound on the number of orders.

## Change only the last digits

Set $s=\lfloor\log_2(E+1)\rfloor$ and $W=2^s$. It suffices to treat $s$ above a fixed constant. Keep the first $k-s$ digits of $r$ exactly. Write

```math
 n=\lfloor r/W\rfloor,\qquad y=r-nW,\qquad
 a=\lfloor y/8\rfloor,\qquad
 q=n(W/8)+a=\lfloor x/(8g)\rfloor.
```

In the $s$ low digits use the [three tags and split high encoding](selector.md#keep-different-digits-fixed-near-the-top), with **local** width $s$ in place of $k$. Use one marker for each inserted position with inserted value one, plus the extra marker $c$. The same $s-1$ control tasks serve every block. Here $a$ ranges over $2^{s-3}$ values. No correction by minimum-weight indicators is used.

For each leading value $n$, intersect its raw weights with the interval between joint top weight and that weight minus the number of control ports. If nonempty, take $[d_n,u_n]$ to be the range of $a$ there. Otherwise take $[0,0]$. The range length is $O(s)$ in each block, since controls have $O(s\ell)$ ports altogether and $g=\Theta(\ell)$. This fits both groups of the split high encoding for all sufficiently large $s$, uniformly in $P$. Use this range for the high map in that block. At joint top the local rank is the upper endpoint in its block, hence the high suffix there is all ones.

The measured integer is $nW$ plus the local word. Its distance from $r$ is at most $W-1\le E$. Each threshold on this integer has a positive implementation. For a boundary inside block $n_0$, pass on $r\ge(n_0+1)W$. Within the block a proposal with local threshold $a\ge h$ uses the test $r\ge n_0 W+8h$ and its positive marker guard. OR these terms, using constant false for an impossible proposal. This is false below the block and correct throughout it. Binary search by the full tree thus produces this word with exactly $k$ physical NOTs in a forced order. Each leaf identifies its block, and the same inverses and middle marker guards as before recover $a$, hence $q$.

The selected prefix has $P-8gq$ identity columns. It is the **exact** reviewed mask for width $8g$. The positive decision therefore gives both signs of the full closures at physical cost

```math
 O(P^2+k2^k)+P^5 2^{296g+O(\sqrt\ell)}/(8g)^2+O(P^3)=o(P^8).
```

## The matching lower example

For each of the last $s-5$ digits use its [isolating order](selector.md#the-traversals). The target digit is one in middle and high regardless of block. The split high variant uses the same group of positions in every block. If $c$ moves first, only joint top has the other variant in high, and its suffix is all ones. If $c$ moves last among the other controls, every high point uses the chosen variant. The sole low point can have either value. The digit cannot drop. Every gain in it must be accompanied by an earlier gain, either in the changed block number or in the local tag. Thus each of the $s-5$ digits is isolated on its own order. This holds for arbitrary proper successes on controls, since the reasoning does not use which proper settings they have. Each order admits the hard sequence by the three lower premises and the positive guard.

A common complete witnessed set with at least two vertices cannot contain any such digit. A singleton also needs at least $s-5$ deletions. Hence $\tau\ge s-5$, proving (2). This version takes witnesses within a single execution at a time. For pooling arbitrary trials over ties with sublinear skips see [the separate construction](trials.md).

One can state the result entirely in terms of a jump bound. If consecutive jumps on the chosen hard chains are at most $G$, the same upper estimate is $\log_2 G+O(1)$. For any $G\to\infty$ with $G\le2^k$, take $E=\lfloor(G-C)/2\rfloor$ eventually. The lower example has jumps at most $G$ and requires $\log_2 G-O(1)$ exceptions. Thus a large jump is necessary at the corresponding scale, and that necessity is sharp in the worst case. No such jump buys extra NOTs.

## Checks

[Range.lean](Range.lean) checks jump perturbation, radius, local decoding, positive block thresholds and block order. [limits.py](limits.py) imports the [finite selector](selector.py) and checks 692,224 ordered labels and 143,910 isolation cases, including ranges crossing between blocks. The scaling, choice of installation and passage to physical selectors use the hand arguments above.
