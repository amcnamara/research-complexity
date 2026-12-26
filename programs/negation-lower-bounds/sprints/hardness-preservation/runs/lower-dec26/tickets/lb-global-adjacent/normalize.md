# Pricing the pin rules when many gains are present

**GLOBAL · an equivalence for arbitrary polynomial prices.** The [connected controls](footprint.md) and [degree-one control](pairs.md) satisfy the pin conditions at a real linear cutoff in the number of edge inputs. They stop doing so at some polynomial cutoff. Here we give a different test. If the requested polynomial bound fails, even one such failure sequence can be made to satisfy the full simultaneous price and gain conditions at **every fixed polynomial cutoff**, on a sequence where many gains can be chosen freely in advance. Conversely, the simultaneous condition at these prices already includes hardness at the empty state.

This gives a restricted class on which resolving the price question would suffice. For any fixed fraction $`0\lt\theta\lt1`$, an instance of order $v$ in this class has $`\Theta(v^\theta)`$ low vertices. Potential gains cover a constant fraction of **all** pairs of low vertices on the source side. Almost all the surplus can be in components whose coordinates are removable by positive gates. We track the cost of the remaining graph explicitly.

## Statement

Use the [model and notation](height.md) for fixed $r$. Write $`P(A,B)`$ for the positive price and $`P(A,B;f)`$ for the price after imposing a specified partial matching of source and target vertices at common physical labels. Which distinct physical labels are used has no effect on price by a wire permutation. All graphs are simple and the two full orbits are used before pinning.

Fix any $`c\gt0`$, $`0\lt\theta\lt1`$ and $`0\lt\eta\lt1`$. The following are equivalent.

1. For every fixed $`C\gt0`$, the price is polynomial in the order for all pairs in the question at $`d\le C\log_2 N`$, with a common exponent for each fixed $C,r$.
2. There is a common polynomial bound even just for pairs of order $v$ having all the following properties, for large $v$. Denote their parameters by primes.

```math
\begin{aligned}
d' &= \left\lfloor c\log_2\binom v2\right\rfloor,\qquad E'\le\eta d',\\[0pt]
v^\theta/4 &\le \#\{\text{low vertices}\}\le 8(r+1)v^\theta
\qquad\text{on each side}. \qquad (11)
\end{aligned}
```

Both minimum degrees are at least $r$. A low vertex has degree $r$. The equivalence still holds if in 2 we restrict to the explicit construction below.

3. For some fixed $`k\ge2`$ and $`p\ge1`$, on all sufficiently large pairs as in 2 there is **no** collection containing the empty state that satisfies the [three pin conditions](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/pins.md#states-and-conclusion) and the [strict reverse of (4)](height.md#a-stronger-condition-on-the-common-collection-of-pins) with budgets $`s=H=J=\lceil v^p\rceil`$, **and** the extra abundance requirements described below.

Use these extra requirements on one and the same collection.

* Wherever two places are free the number of possible gain positions in the target is at least $`v/32`$ and in the source is at least $`v^{2\theta}/64`$.
* Wherever one place is free the number of possible high target vertices of a promotion is at least $`v/32`$.

Here a gain is a source nonedge matched to a target edge by a retained extension adding just the missing endpoints. A promotion matches a low source vertex to a high target vertex. These extensions must remain in the same collection of states of anchored price above $s$. For clarity, at a state with $l$ pinned gains, each of the two numbers $u$ of gain positions must satisfy $`\binom{u}{d'-l}\gt H`$. With $`b_0`$ promotions already pinned and $w$ possible promotion targets one needs $`\binom{w}{g'-b_0}\gt J`$.

Statement 1 implies 2. Statement 2 implies 3 by taking $p$ above the price exponent even at the empty state. We prove the converse, including the extra position guarantees. This does not posit that a superpolynomial sequence exists.

## Large components with many choices of the added edges

Start with any pair $A,B$ on $n$ vertices in 1 at fixed $C$. We can assume that both preliminary threshold tests in [the degree argument](height.md) fail to separate. Choose a sufficiently large **constant** $K$ and set

```math
M=\lceil n^{K\theta}\rceil,\quad
z=\lceil n^{K(1-\theta)}\rceil,\quad
v=n+2rMz . \qquad (12)
```

Take $K$ with $`K\theta\gt1`$, $`K(1-\theta)\gt1`$ and $`K\gt4C/(c\eta)`$. Then $`z\gt n`$, $`M/n\to\infty`$, and $`v\sim 2r n^K`$. Set $`d'=\lfloor c\log_2\binom v2\rfloor`$. For all large $n$, $`d/d'\le\eta/2`$, so $`E\le2d\le\eta d'`$ by (1). Write $`D=d'-d`$.

On the lower side add $M$ disjoint copies of the Cartesian product of a path of order $z$ with a clique of order $r$. These are paths of $z$ fibres. Each fibre is a clique and consecutive fibres are joined by matching equal indices. All degrees are $`r+1`$ except for the $`2r`$ vertices in the end fibres which have degree $r$. Also add $M$ cycles of order $z$ with the same clique product on **both** sides. This common supply is important because any one of the many target cycles can be used for a closure. In addition to those cycles the upper side, disjoint from $B$, has the following components.

* Close $`a=\lfloor\lfloor D/r\rfloor/2\rfloor`$ of the paths into cycles by joining end fibres at equal indices.
* Join $`b=\lfloor D/r\rfloor-a`$ pairs of paths end to end in the same way, giving paths of order $`2z`$ before the product.
* If $`D\bmod r`$ is nonzero, close just that many indices of the ends of one more path. Leave the others unchanged.

Here the letters $a,b$ count component operations, independently of the high counts in (1). Both are $`\Theta(\log v)`$ and the paths suffice. Exactly $D$ edges are added, a matching between previously low vertices. These choices give a single upper template. The high-count growth increases by $`2D`$, and $`E'=E`$. The lower low count is $`2rM+O(n)`$, and the upper low count is $`2rM-2D+O(n)`$. Both are asymptotic to $`(2r)^{1-\theta}v^\theta`$, as needed for (11).

All added components on the lower side have order greater than $n$, so a spanning containment must send every one into the added part. The added vertex totals agree. A containment on the old vertices would follow, which is impossible.

## The two circuit inequalities

Fix a full assignment of the new components as follows. Each source cycle goes to a distinct target cycle, and each remaining target cycle gets a path with the closing link omitted. Each double path gets two source paths, one per half. Remaining single paths get one source path each. Allow reversals of source paths and arbitrary permutations of the indices constant along each source path. On a target cycle the cut can be at any consecutive pair of fibres. The assignment gives a bijection carrying every added source edge to an added target edge.

Take $`f'=f\cup u`$, where $f$ pairs old vertices only and $u$ is the restriction of some such full assignment. This includes the empty state. For the new templates $`A',B'`$ we have

```math
P(A,B;f)\le P(A',B';f')\le P(A,B;f)+v^{O(1)}. \qquad (13)
```

For the first inequality choose physical positions for the added lower components and place fixed lower edges there. Set cross edges to zero. A lower input extends to a lower input. With the chosen correspondence an upper input extends to a **subset** of an upper input respecting the pins, so a positive separator still rejects. This substitution only uses wires and constants.

For the second inequality, by positive reachability and counting, mark each vertex in a component of size greater than $n$. Exactly $`v-n`$ are marked on each side. Get the opposite signs by testing for this full count on all other positions. Route the unmarked induced graph to the old separator, with prescribed old positions retained in its labelling and other unmarked vertices sorted by physical index. The routing uses polynomial ordinary logic on the signed marks and positive selection of the raw edges. No extra copy of the old separator is used. Thus adding the components also preserves anchored prices up to common polynomial overhead.

## The collection with high price

Suppose 1 fails. Pass to a sequence of old pairs with $`P(A,B)\gt n^w`$ for $`w\to\infty`$ at one fixed $C$. We can assume the two preliminary degree tests fail. Use the construction above for the constants in (11). Fix any $k,p$ as in 3. We recall the part of [the original elimination argument](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/pins.md#building-the-gates-without-paying-per-history) that we need on the **old** pair. At cutoff $`s=\lceil v^p\rceil`$ we get a collection through $k$ pins having the following properties.

1. The empty state belongs, and restrictions are retained.
2. Every state has price above $s$, preserves forward edges, never maps high to low, and has fewer than $d$ gains.
3. At each state of size below $k$ there is a bijection of the free vertices all of whose individual extensions are retained.

Indeed delete states of price at most $s$, states with a deleted restriction, and violations of forward edge or high preservation. The last two violations have wire or threshold witnesses. If at least $d$ gains are pinned, clear any $d$ of them. The ordinary recognizer of $A$ with signed inputs from the fixed edge count separates, since the cleared upper is still missing every lower copy. Finally, if the possible one-pair extensions do not support a bijection, take a set of free sources with fewer available neighbours by Hall's theorem. At each physical free position OR over these sources the AND of the earlier separators against all targets outside the neighbour set. A threshold at the size of the source set accepts every lower placement and rejects every upper one. Store earlier tests at all physical positions on the same input. If this deletes the empty state, its price is at most $`(n+1)^{3k+O_r(1)}(s+1)`$ by counting triples of source, target and physical label. This contradicts the choice of the sequence. This part only uses bounded-degree ordinary recognition. No hypothesis about the number of possible old gains was used.

Keep all $`f'=f\cup u`$ above with $f$ in this collection and $`|f'|\le k`$. By (13) **every** such state has price above $s$. Restrictions stay within the collection. For a bijection combine the old offer with a full assignment witnessing $u$. The added part preserves forward edges and never maps high to low. Its gains form a matching, so with $l$ total gains, $`b_0`$ total promotions,

```math
d'-l\ge D+1-k/2,\qquad g'-b_0\ge 2D-k . \qquad (14)
```

In particular both differences are of order $`\log v`$.

### Counting the positions in the same collection

Fix a witness to $u$. Freeze the assignments at all target components touched by its pins, including both halves of any touched double path. There are at most $k$ such components. On the others the roles may be reassigned. At least $`a-k`$ closures and $`b-k`$ joins are still free.

* An untouched target cycle can be given the role of any untouched closure by swapping cycles. Choose the cut at any consecutive pair of fibres. Each of the $`rz`$ matching edges around this cycle can thus be a gain. One endpoint alone gives a promotion. The $`M-k`$ or more untouched cycles give at least $`v/32`$ positions of either kind.
* Among the at least $`M-2k`$ unassigned source paths, take any two and one end vertex of each. Make them the two halves of an untouched join. Reversal and independent index permutations can align the prescribed endpoints with a link at that join. The number of source positions available is at least
  $`(2r)^2\binom{M-2k}2\ge v^{2\theta}/64`$ for large $v$.

These assignments extend fully because unused paths can fill the remaining path roles in any order. They also work for lists of prescribed target gains on distinct fresh cycles and source gains on disjoint fresh paths, subject to the remaining counts of closures, joins and pins. For simultaneous lists first allocate the joins, then allocate still unused paths to the requested cycle cuts. The claimed one- and two-pair extensions use only their required pins. The old price lower bound applies to every such choice. By (14) and $`\binom ix\ge(i/x)^x`$, each required binomial is $`v^{\Omega(\log v)}`$ and exceeds the fixed polynomial budgets. This contradicts 3 and proves the equivalence.

### A subsequence with even fewer low vertices

One can take $`M=n`$ and $`z=n^j`$ with $`j=\lfloor\min(\sqrt w,\log_2 n)\rfloor`$ along the same failure sequence. Then $`v=n^{j+1+o(1)}`$, so $`P(A',B')`$ still exceeds every fixed power of $v$ eventually. Now each side has only $`\Theta(n)=v^{o(1)}`$ low vertices and $`E'/d'\to0`$. These are statements on the chosen sequence. The new order is allowed to be superpolynomial in the old order for this last consequence alone.

For every fixed $k,p$ the proof of the collection works as before, since the old cost of eliminating the empty state would have exponent $`O_{k,p,r}(j+1)=o(w)`$ in $n$. There are still $`\Omega(v)`$ target choices and $`\Omega(n^2)`$ source choices. For the latter the logarithm of the required binomial is at least $`\Omega((\log v)\log n)`$ since $`\log v=O((\log n)^2)`$. Thus the old subset and promotion tests still hold at every fixed polynomial budget. In particular a uniform polynomial bound just for instances with a sufficiently small fixed positive power of the order as the number of low vertices would suffice by (11), even though that number could be too large for a direct enumeration.

## Scope and checks

This reduction deliberately leaves the unknown original price intact. Large sets of positions, even jointly realizable choices, can all come from components detached from what forces that price. A structural test applied *after* discarding such components is not covered by this obstruction. The exact-surplus comparison complements [the earlier normalization on a star](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#normalizing-the-surplus) by preserving adjacent degrees, anchored costs and many possible gains.

[Normalize.lean](Normalize.lean) checks a bijection of unused positions after an equal number of assignments, the account for reserving a join and the positive restriction in (13). Its three declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [normalize.py](normalize.py) checks 270 small product modifications and 820 assignments to fixed path roles, including 492 with free joins. The state argument, placements on cycles, quantifiers and circuit costs are hand proofs.
