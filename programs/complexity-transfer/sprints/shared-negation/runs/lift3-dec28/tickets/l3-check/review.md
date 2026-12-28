# Two outputs with one extra negation

**Confirmed for the full cube.** For every pair of finite acyclic circuits on the same Boolean inputs with at most $k$ unary NOTs each and $u,v$ binary AND or OR gates respectively, one circuit computes both outputs exactly, simultaneously, with at most $k+1$ NOTs and total gate count at most

```math
 (k+2)u+((k+2)(k+1)+1)v+100(k+2)^3.
```

Each physical gate counts once, including an input inverter. Charge shared original gates to both original budgets. Inputs, constants, wires, depth and fan-out are free. The construction is deterministic and uses one fixed wiring for all inputs. Neither input dimension nor the relative order of $u,v$ needs a bound.

This CHECK of `l3-merge` concerns only [the historical comparison](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) at `376173076427d400927457c27e42f0d2fa67efbf`. The pin matches the file digest in the result record. Before seeing any proof or sprint results I knew the general chain-decrease idea. I froze tests of collisions at fixed sum, carry boundaries, arbitrary behavior after an incorrect substitution and physical copying costs. The argument below uses interval endpoints in the first transcript directly, bypassing the clipped auxiliary rank.

## What a surviving prefix certifies

Order each circuit's NOTs topologically. Read their **inputs** most significant first as integers $p,q$ in $[0,N)$ with $`N=2^k`$, padding with trailing zeros. In a copied circuit remove each NOT and supply a wire to all its former consumers. As long as earlier supplies are correct, the current producer is exact by induction in gate order. This includes the producer at the first incorrectly supplied cut. The argument permits consecutive NOTs, bypasses and multiple uses of a common producer. No property of a producer on a wrong history is needed.

Fold wire pairs $(c,b)$ backwards by applying

```math
 (c\land b)\lor((c\lor b)\land z)
```

to the tail $z$. An opposite pair passes $z$. The first equal pair forces its common value for **every** possible suffix.

For an inner comparison of a word $x$ against $w$, take the second circuit with any required constant leading bits, so $x$ is either $q$ or $N+q$. Give it the complementary bits of $w$ as supplies. Fold the producer and supply pairs with terminal one. Through the first disagreement, the producer is exact and the other wire complements the proposed digit, so the fold decides $`x\ge w`$, including a tie. Constant leading bits participate in the fold only.

For a full query with threshold $`0\le a\lt 2N`$ available in both polarities, OR the guard $`[q\ge a]`$ with an outer fold ending in zero. To check the shifted supplies of the pin, suppose all earlier outer pairs are opposite. Let $L,R$ be the integers given by those producer and supply prefixes respectively, each followed by zeros. If the remaining interval has width $2d$, then

```math
 L\le p\lt L+2d,\qquad L+R+2d=N.
```

Indeed the earlier supplies complement the true producer bits. The next producer tests the midpoint $m=L+d$. The pin forms the word $B=R+d$ by appending a one and zeros to the supply prefix. Hence $B=N-m$ and the two wires at this step are

```math
 c=[m\le p],\qquad b=[a+B\le N+q]=[a\le m+q].
```

The last expression is a mathematical check. The actual wiring adds $a+B$ and uses the inner comparison with $N+q$. For $B$ the prefix's opposite wires are already present, and $`a+B\le 3N-2\lt 4N`$. No complementary midpoint or hidden comparison gate is assumed. The next supply uses only earlier pairs, a fresh copy of the second circuit, the original inputs and the threshold. In topological order we can insert each inner module at the corresponding outer cut without duplicating earlier gates. A malformed pair later in the pass cannot feed backwards.

If the guard fails, put $y=a-q-1$. Then $b=[y\lt m]$. Two ones imply $p\gt y$, two zeros imply $p\le y$. Opposite bits put both numbers on the same side of $m$. Even if $`y\ge N`$, both start at least $L$ and stay at least the updated lower endpoint while the pairs are opposite. If that lasts to width one, $p=L\le y$, exactly the terminal zero case. Thus this fold decides $p\gt y$, equivalent to $`p+q\ge a`$. If the guard succeeds the sum comparison is true already. Dropping the guard fails at $p=0,q=a=1$ with $k=1$.

## Equal sums and the last pass

Query the midpoint of the remaining interval for $t=p+q$ starting from $[0,2N)$. Each answer is the next digit. The threshold takes the earlier answers, a one and trailing zeros. Spend a single physical NOT on each answer for its other polarity. There is one query per position, independent of the number of possible prefixes.

Equal sums alone do not identify the split. At $a=t+1$ the guard fails and $y=p$. Every outer pair must be opposite, so the **same** pass returns the first output and both rails of $p$. This works even at $t=2N-2$. Compute $q=t-p$ on those rails and feed its complementary digits through one final copy of the second circuit. Output wires may be original inputs, constants or cut wires as well as binary gate results.

For example, take two independent one-bit inputs with one NOT each. Both $(p,q)=(1,0)$ and $(p,q)=(0,1)$ give $t=1$. At $a=2$ the outer pairs are $(1,0)$ and $(0,1)$ respectively. Changing the increment to zero in this wiring gives $(1,1)$ on the first input and returns the wrong first output. The [overlapping account](https://github.com/amcnamara/research-complexity/blob/7cefb68f6588275eed6cb1c546c69ae25bf69d10/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-pair-credit/compose.md) changes the inner boundary and terminal rule as well. Its exact-sum replay is a variant of this construction. I count it once and give no separate verdict on that account.

## Gate audit

Each full query uses one first copy and $k+1$ second copies, including the guard. There are $k+1$ queries to read the sum and one for replay. Counting even unused parts of the last query and adding the final second copy gives exactly the two coefficients in the claim.

A full adder on valid pairs uses two XORs with both polarities (six binary gates each) and two three-product majorities (five each). Complementation of a known pair just swaps wires. Subtraction adds the complemented zero extension of $p$ with carry one, keeping the low $k$ bits. The increment and subtraction each need $k+1$ full adders. A fold cell costs four binary gates. Thus the auxiliary gates **per query** are

```math
 D=22k(k+2)+4\big(k(k+2)+(k+1)\big)+4k+1=26k^2+60k+5.
```

The terms count the shifted additions, inner folds, outer fold and guard OR. With the two final arithmetic operations and all NOTs, the overhead is $`(k+2)D+45(k+1)`$. Since $`D\le26(k+2)^2`$ this fits $`100(k+2)^3`$ for all $`k\ge0`$. Zero binary budgets need no exceptions. At $k=0$ one may also just keep the given circuits.

## Reproduction and limits

Run from the repository root with the pinned Lean 4.19.0 toolchain and Python 3.12 or later.

```sh
D=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-check
(cd lean && "$HOME/.elan/bin/lean" "../$D/Midpoint.lean")
python3 -B "$D/netlist.py"
REV=376173076427d400927457c27e42f0d2fa67efbf
P=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams
git show "$REV:$P/Cross.lean" | (cd lean && "$HOME/.elan/bin/lean" --stdin)
git show "$REV:$P/gates.py" | python3 -B -
```

- [Midpoint.lean](Midpoint.lean) proves the strict and weak fold rule with unconstrained suffixes, the shifted query, exact first transcript replay, adaptive digit extraction and the pin's slightly looser polynomial overhead inequality. `#print axioms` reports `propext` and `Quot.sound`, plus `Classical.choice` for `order`, `query` and `finalPass`. The cut-to-trace argument, arithmetic gate implementation and assignment of costs to actual copies are hand proofs.
- [netlist.py](netlist.py) builds explicit gate lists before evaluation, validates forward dependencies and counts every operation. It checks both output bits, both polarities of both transcripts and their sum, and every threshold separately. All 21,877 input cases and 863,378 input/threshold cases passed. The independent registers use $k=0$ through $6$ with $u=v=0$. At $k=3$ independent enables for every conjunction of earlier supplies realize every monotone response at each cut, including on incorrect histories. The last two tests use the same shared prefix with consecutive NOTs in the longer circuit and zero padding to $k=5$, swapping the costs $7$ and $1$. To repeat the negative control, replace `constant(1, k+1)` by `constant(0, k+1)` in the final increment. The width-one register test fails.
- The only supporting files used from the historical ticket were `Cross.lean` and `gates.py` above. Both passed at the same revision, with the Python run reaching 518,400 pairs at $k=4$. These are historical checks. The new proof and gate-list test run separately. Finite tests alone cannot certify the universal bound.

## Attribution and decision

[Fischer’s Yale lectures, April 1996 revision, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) give the Markov formula for systems. Each output drops on at most $`2^k-1`$ steps of any increasing chain. Their union has at most $`2(2^k-1)`$ steps, so the unary ceiling already follows without a size guarantee. [Theorem 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) controls size with $`\lceil\log_2(n+1)\rceil`$ NOTs on $n$ inputs, which can exceed $k+1$. [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136#page=17) control monotone decision tree height for one output. Height alone does not pay for all physical gates. The checked argument is self-contained.

I searched the program and historical indexes for serial circuits, shared negations and two streams, used semantic search and `scholar find` for inversion complexity, and checked both citation directions for [Markov](https://doi.org/10.1145/320941.320945), [Fischer's survey](https://doi.org/10.1007/3-540-07407-4_9), [Minimal Negative Gate Networks](https://doi.org/10.1109/T-C.1972.223425) and both the [preprint](https://arxiv.org/abs/2301.00136) and [proceedings](https://doi.org/10.1007/978-3-030-58150-3_23) identifiers of the tree paper. The local history index warned of staleness. S2AG CS v2 (2026-11-10) covers citing years from 2020, Crossref-to-arXiv is from July 2026 and arXiv changes run through 2026-12-25. Web checks used the Yale and arXiv versions. Earlier editions and the 1972 full text remain unaudited here. Priority stays open.

For `reuse`, this permits charging one shared circuit when the copying cost fits. It supplies no lower bound, optimality statement or fixed-cap application. A later cover would need its own check of coverage, both component costs and every final combining gate against the same cap.
