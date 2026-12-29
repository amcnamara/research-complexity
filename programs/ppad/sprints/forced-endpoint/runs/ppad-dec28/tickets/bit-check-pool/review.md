# Independent check of shared-pool parity mass

**Confirmed for the assigned statement.** I checked [the shared-pool claim](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/pool.md#L5-L21) of `bit-reconvergence` at `d717ca7da893cf804135af4d939a81f3362919b0` for `sharing`. The inputs range over the full independent Boolean cube. A representation is a finite real linear combination of terms. Every term is a conjunction of literals of the same inputs and the same acyclic pool, including intermediate outputs. Constants, negations, fan-out and top conjunctions are free. Equality is pointwise and the cost is the sum of absolute values of all coefficients, including the coefficient of the empty product.

For $`n\ge1`$ and nonnegative integral gate budgets, put $`R=r+3b=3q+j`$, with $`0\le j\le2`$, for at most $r$ binary AND/OR gates and at most $b$ additional binary XOR gates. For either parity indicator the minimum is

```math
\begin{cases}
1 & n=1\ \text{or}\ R\ge3n-4,\\[0pt]
2^{n-1-q}(3/4)^{[j=2]} & \text{otherwise}.
\end{cases}
```

My prior reviews covered the model, agreement and locality-two statements. I knew the signed-mass context. Before seeing this proof or its checks I froze a cancellation test on three inputs with two gates, including nested gates and observations of both outputs, and an audit of restrictions, saturation and the mixed budget. The result record contains the freeze and the ten pinned file digests.

## Attainment and the threshold

First take $b=0$. One accepting row forces mass at least one. Three gates form the parity of a pair by excluding the two equal corners and conjoining the exclusions. Repeating this on current bits compresses the list by one per step and preserves its parity. The current bits remain jointly surjective since they summarize disjoint groups. At two bits either target uses two exclusions in a free top product, so $`3(n-2)+2`$ gates suffice. One bit needs only a literal.

Below threshold use $`q=\lfloor r/3\rfloor`$ compressions. For remainder zero or one take all accepting minterms on the remaining bits. For remainder two, $`m=n-q\ge3`$. Spend two gates to make one pair diagonal available as a product. Use two singleton products for the other diagonal. Exactly half the assignments on the other $`m-2`$ bits demand each, giving $`3\cdot2^{m-3}`$ disjoint terms. In particular at budgets $`3n-6`$ and $`3n-5`$ this gives cost two. The next budget brings it to one.

For arbitrary $b$, replacing every XOR by three AND-type gates preserves its output at every use and gives the lower comparison at $R$. Conversely $`b\ge n-1`$ suffices by direct XORs. For $`b\lt n-1`$ compress $b$ times with XOR and apply the construction on $`n-b`$ bits with budget $r$. Both the threshold and the exponent shift by precisely the required amounts.

## Restriction with observable intermediate wires

For $`n\ge2`$ write $`\beta(r)=2^{-\lfloor r/3\rfloor}(3/4)^{[r\bmod 3=2]}`$. Prove the lower bound for AND-type gates by induction on $n$ below threshold. Move complements into literals, bypass constants and unary maps, and simplify repeated parents. If $x$ enters both a gate $g$ with sibling $y$ and a child $h$ of $g$, regard $h$ as a two-input table on $`(x,y)`$. Its direct $x$ literal makes a whole row constant. The other row is constant or a literal, so $h$ uses at most one signed AND on $`(x,y)`$. This identity holds even when $y$ depends on $x$. Keep $g$ for every other use, including top tests. Each rewrite deletes a gate or decreases the sum of parent indices in a fixed topological order.

If $x$ feeds at least three gates, either restriction removes at least three. If it feeds two and one has a child, force that parent constant. Both immediate gates simplify and the child simplifies too. Normalization ensures the child is distinct from both. For the **whole representation** choose just this one restriction. Every term becomes one term or zero, with no increase in mass. The target is a parity indicator on $`n-1`$ bits. Since $`r-3\lt3(n-1)-4`$, induction gives $`2^{n-2}\beta(r-3)=2^{n-1}\beta(r)`$. No independence of intermediate wires is used.

The remaining primary inputs have zero, one (private) or two (shared) gate uses, ignoring top tests. Shared inputs feed terminal gates only. Put one edge for each gate on two shared inputs. Each cycle in this multigraph of maximum degree two exhausts all gate uses at its vertices, hence is isolated even in the circuit. Count $a$ parallel pairs, $c$ longer cycles and $s$ gates off cycles. Then $`2a+3c+s\le r`$. Every term factors across the cycles and the remainder.

## One test for all products on a terminal pair

After output complementation the gates indicate corners $p$ and $q$, possibly equal. A product containing opposite points must contain **every** point outside $`\{p,q\}`$. Indeed, each primary wire takes both values on the opposite points. Each corner wire is zero on at least one of them. Thus any unary test on any of the four wires that passes both also passes every point outside the corners. This includes repeated tests and the empty list.

A diagonal alone is possible precisely when the excluded diagonal consists of $p$ and $q$. At most one is possible. Start with ordinary parity signs. If a diagonal is available, halve the weights on that diagonal. With no available diagonal the ordinary signs have discrepancy at most one because only a diagonal can give discrepancy two. Otherwise a term containing both heavy points fills the square by the preceding argument. Every other term has at most one heavy point and at most two light points of the opposite sign. This proves absolute sum at most one **uniformly**, total variation at least three and absolute signed total at most one.

In fact, for a fixed pool consisting entirely of such pairs the product test is tight for each phase. On one square use one product for an available diagonal and two singletons for each unavailable one. These counts equal the absolute weights of the respective phases. Multiply the covers across pairs and sum over tuples of phases of the desired parity. The resulting count equals the corresponding absolute weight of the tensor test.

## Contracting private inputs without copying a variable

On all other bits use ordinary parity signs and write $L$ for the unnormalized signed sum. A path of shared edges with any unary tests has absolute sum at most one. A suffix has two conditional values $`u,v`$ for fixed first bit, omitting that bit’s sign, with $`\max(|u|,|v|,|u-v|)\le1`$, starting with a unary indicator. The preceding edge permits zero, one, three or four entries. Its two row sums select from $`u,-v`$. A full row contributes $`u-v`$, a singleton row contributes $u$ or $`-v`$, and a missing row contributes zero. The only case with two distinct nonempty rows has one full row, so the invariant persists even after unary deletions. Take the difference at the start. This includes isolated vertices. Fixing one vertex of a longer cycle leaves a path with unary tests in each of two branches, giving bound two.

I checked the private step by summing **all chosen inputs simultaneously**. Choose one private input per distinct gate with such a parent, for $`\ell`$ gates. Expose one dummy output $`z_i`$ per chosen gate and enforce $`z_i=(x_i\land y_i)`$ in the sum. Normalize input polarity in $`x_i`$ at the cost of an overall sign and absorb output polarity into its uses. Here $`y_i`$ is the signed sibling. Acyclicity gives exactly one consistent output tuple per original row. With the unselected bits and proposed outputs fixed, every sibling is determined, even if it reads an earlier selected output. Each $`x_i`$ occurs only in its own equality and its direct top mask $`D_i`$.

For one such equality the four possible sums are

```math
\sum_{x\in D}(-1)^x [z=(x\land y)]
=
\begin{cases}
(-1)^z [y=1] & D=\{0,1\},\\[0pt]
[z=0] & D=\{0\},\\[0pt]
-[z=y] & D=\{1\},\\[0pt]
0 & D=\varnothing.
\end{cases}
```

The factors multiply conditionally on the proposed outputs. Substitute the pinned equations in topological order. Each free output becomes one alternating bit, with one extra sibling literal. **All** its uses see that same bit. If the sibling is itself private, it is pinned in the free case and can be summed out for a sign. In the pinned case only the sibling might remain. Thus, up to sign or zero, this is the alternating sum of one product with at most $`s-\ell`$ gates and at most $`\ell`$ bits beyond the original shared and unused inputs. This also checks the [reverse substitution in the pin](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/pool.md#L70-L80). A later contraction may copy an earlier output or test it directly. Its private input has no other use that could be exposed separately.

Two bounds now apply to that **same** sum.

1. Fix the at most $`\ell`$ extra bits. A gate touching a shared input was terminal. Substituting its output can only change top tests, and all nonterminal wires are determined by the fixed bits. Shared inputs therefore retain only the path edges and unary tests. Unused inputs have only unary tests. The path bound gives $`2^\ell`$ after summing the fixed choices.
2. With $k$ AND-type gates a single product has $`|L|\le2^{\lfloor k/2\rfloor}`$ by the [individual bound](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/diamonds.md#L83-L102). To check this, induct on the bit count, starting at zero. Simplify degenerate gates. A direct input pin leaves at most one branch, and an unused unpinned bit cancels. If some input has at least two gate uses, each of the two restrictions deletes at least two gates. Otherwise the first simplified gate has two private inputs. Summing both gives, up to sign, the difference between fixing its common output to one and to zero. If nonterminal, each branch drops the gate and a child, covering the factor two. If terminal, it cancels when untested and has at most one surviving branch when tested. This gives $`2^{\lfloor(s-\ell)/2\rfloor}`$ here.

The lesser exponent is at most $`\lfloor s/3\rfloor`$, since either $`3\ell\le s`$ or $`(s-\ell)/2\lt s/3`$.

## Assembly and the case with no spare bit

Tensor the fixed pair tests with the ordinary signs elsewhere. The resulting functional $`\mu`$ has $`|\mu(H)|\le2^{c+\lfloor s/3\rfloor}`$ on **every** product $H$. Hence the absolute value on the target divided by that bound is a lower bound on real coefficient mass by the triangle inequality. Private-input contraction is used only to evaluate a term under this fixed functional.

If any input is outside the pairs, flipping it splits absolute weight equally between parities. Each target gets magnitude at least $`3^a 2^{n-2a-1}`$. For a direct budget check, put $`P(r)=2^r\beta(r)=(1+(r\bmod 3))4^{\lfloor r/3\rfloor}`$. Adding one, two or three gates multiplies $P$ by at most two, three or four respectively, by the three residues. Also $`P(s)2^{\lfloor s/3\rfloor}\le2^s`$. Group the pairs, triples and any slack to obtain

```math
P(r)2^{c+\lfloor s/3\rfloor}\le3^a2^{r-2a}.
```

This gives mass at least $`2^{n-1}\beta(r)`$. If $`n=2a`$ and all inputs belong to pairs, then $`a\ge2`$ below threshold. The signed total has magnitude at most one, so even the lighter target has magnitude at least $`(3^a-1)/2`$. Here $`P(4)=8`$ and each further pair costs a factor at most three in $P$. Thus $`P(2a)\le8\cdot3^{a-2}\le3^a-1`$. Each unused gate can at most double $P$, completing this boundary case without assuming equal parity weights.

## Reproducible checks and limits

[The independent finite checks](witnesses.py) use truth sets and exact integer weights with denominators cleared.

* On three inputs I included repeated parents, constants, fan-out and both polarities at each insertion, then closed all observed literals under intersection, starting with the full cube. On every pool a disjoint cover matched one signed certificate for both targets. Among 114 pools adding two distinct new cuts up to complement, six cost three for both phases and 108 cost four. The six are exactly the pools with a pair diagonal among the terms. The initial pool and all 12 one-cut pools cost four.
* For two ordered terminal squares, including repeated corners, the exact (even, odd) costs were $`(4,5)`$ eight times, $`(5,4)`$ eight times, $`(6,6)`$ 96 times and $`(8,8)`$ 144 times. The first two cases test the unequal split directly.
* On a seven-input circuit with a fork that rejoins and meets the original wire again, all 2,592 choices of direct masks and polarities gave identical signed distributions before and after contraction. The comparison retains every gate output and every unselected input. It covers sibling masks depending on another selected output.

[Check.lean](Check.lean) derives support from arbitrary lists of wire tests, checks the common square weights, proves the conditional product of the private-input factors for any list, and checks the budget comparisons with slack. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` across the listed theorems. The circuit rewrites, graph decomposition, interpretation of the conditional sum on the DAG, tensor argument and attainment remain hand proofs.

I also replayed the pinned [Mass.lean](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/Mass.lean) and [prices.py](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/prices.py). The former checks local transfer, compression, conditional pair and exponent lemmas. The latter passed its disjoint odd-target checks through ten inputs and both-target lower checks through two gates on two inputs and four gates on three and four inputs. The [pinned attribution](https://github.com/amcnamara/research-complexity/blob/d717ca7da893cf804135af4d939a81f3362919b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reconvergence/pool.md#L105-L111) distinguishes Schnorr's gate elimination and Chen–Kabanets (Section 3.3) on single-output correlation. No outside theorem is needed here. I assessed no priority claim or later revision.

Run from this ticket directory with the pinned Lean toolchain.

```sh
python3 -B witnesses.py
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Check.lean
```

This closes the stated exact shared-pool price. Separate pools per term, restricted row sets and approximation change the hypotheses. A transfer to a broader separator model would need a bound on the mass and gate budget of its representation in this common pool. The unit cost at a linear budget already limits that use.
