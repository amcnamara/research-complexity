# Two guards around an arbitrary centre

Let $h$ be an increasing bit on $m$ coordinates with an ordinary circuit of size $S$. Use the [binary gate model](blocks.md). Suppose positive rows give true words of weight $t$ and negative rows give false words of weight $`t+g`$, $`0\le g\le r`$. For a nonnegative integer $e$ let $`D=e+r`$. At cost

```math
 2^{O(D+1)}(m+1)^{O(1)}(S+1)
 \qquad (1)
```

a positive circuit can accept the positives within Hamming distance $e$ of **any fixed centre of weight** $t$ and reject *every* negative. Another circuit accepts *every* positive and rejects all negatives within distance $e$ of a fixed centre of weight $`t+g`$. The centre can have either truth value.

Consequently for laws as in [the large shift test (4)](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#conditional-statement) with price including (1), every such ball has mass less than $`n^{-J}`$ in the corresponding law. Indeed the first circuit's directed advantage is at least the positive ball mass. For the second circuit it is at least the negative ball mass. Taking a maximal subset of the support at pairwise distances greater than $e$ gives **more than** $`n^J`$ distinct words on each side, since the balls cover. If a polynomial list of centres covers one whole side instead, an OR of the first circuits or an AND of the second separates exactly. All prices count the copies.

## A rectangle of missing and added positions

Fix the centre $A$ as a subset of the coordinates. Write $`a=|x\cap A|`$, $`b=|x\setminus A|`$ and $`c=|A|`$. We buy a positive circuit $R$ agreeing with $h$ on

```math
 c-a\le D,\qquad b\le D .
 \qquad (2)
```

Use the following two tests at the respective centre sizes.

```math
 \begin{aligned}
 c=t     &\qquad [a+e\ge c]\land R(x),\\[0pt]
 c=t+g   &\qquad [b\gt e]\lor R(x).
 \end{aligned}
 \qquad (3)
```

The appropriate guard lets a word in the ball use the exact value in (2). At $c=t$ any negative meeting the lower bound on $a$ has $`b\le g+e`$. At $`c=t+g`$ any positive with $`b\le e`$ has $`c-a\le g+e`$. This proves the directed promises, including overlap of the two weights.

## Paying for both groups

Use the shared colour construction of [Artsemyeu, Hexagon v1, Theorem 1.6(ii) and Section 5](https://hexagonmath.org/pdf/2612.06086#page=4), specifically [the one-sided recursion in SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L763-L810). We give the version with other inputs held as parameters to justify doing it twice.

For a group of input bits, compile an increasing function on weights through $D$ of that group, setting its value to one at higher weights. Other inputs keep their exact values. Start with a positive signed circuit using both signs of those inputs it needs. This costs at most two copies of the original circuit by duality. The compilation removes all negative uses of the group and preserves any existing absence of negative uses elsewhere.

If $D=0$, set the group to zero in the function and OR with the test for any one there. Otherwise take a family of $`2^{O(D)}(m+1)`$ colourings by $D$ colours such that each set of at most $D$ positions is injectively coloured by some member. An independent random colouring succeeds on each such set with probability at least $`D!/D^D\ge\exp(-D)`$. A union bound over at most $`2^m`$ sets suffices. Fix the family.

At depth $d$ force one above group weight $d$. At zero depth use the preceding zero construction. At positive depth run the signed circuit with each negative of a group bit $i$ replaced by the OR of these two answers.

* Another current one has the same colour as $i$.
* The child at depth $d-1$ accepts with that entire colour set to zero.

On a true input every absent bit gets one. Either the first test fires or clearing that colour changes nothing, so the recursive test accepts, including by overflow. On a false input of group weight at most $d$ with injective colouring on the ones, every present bit gets zero. Its colour has no other one, clearing it keeps the function false, and the new weight is at most $d-1$ with injectivity preserved. Induction and positivity in the supplied signs prove both statements. Take the AND at depth $D$ over the family. For one colouring share by depth and the subset of cleared colours, at most $`(D+1)2^D`$ states. Group counters, alternative tests and all signed inputs, including signs of positions cleared to constants, cost polynomial in $m+D+1$ beyond the signed circuit per state. This gives (1) for one pass.

First compile the group outside $A$. The function obtained on consistent signs is $`f(x)=[b\gt D]\lor h(x)`$, increasing on the full cube. Dualize the resulting signed circuit to represent $`\neg f(\bar x)`$ by swapping AND and OR and the constants, keeping the sign labels. It still uses the outside group only positively. Compile on the group $A$ and dualize back. The result represents

```math
 R(x)=[a+D\ge c]\land([b\gt D]\lor h(x)).
 \qquad (4)
```

The negative inputs from both groups have disappeared. The second pass multiplies the one-pass price by at most $`2^{O(D+1)}(m+1)^{O(1)}`$, which still gives (1). Thresholds in (3) use ordinary positive prefix counts. This is a deduction from the colour recursion on two disjoint groups. No negative of the input is supplied to the final circuit.

## Evidence

[Near.lean](Near.lean) checks the two guard implications, ball containment, the elementary alternatives in a colour step and reversal of the exterior. Run [near.py](near.py) with `python3 -B near.py`. It implements the two consecutive recursions on all 197 increasing functions on one through four bits, with two signed extensions to inconsistent signs. It checks 440,944 clipped values against (4), 368,824 guard values in the balls and 182,580 opposite rows. The colouring existence estimate, circuit count and packing consequence are hand proofs.
