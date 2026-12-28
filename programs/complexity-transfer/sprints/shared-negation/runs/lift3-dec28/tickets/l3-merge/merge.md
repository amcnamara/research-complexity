# Two outputs with one extra NOT

**MERGE · reuse · reconstruction.** The full-cube bound holds. The [shifted replay](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) and [exact-total replay](https://github.com/amcnamara/research-complexity/blob/b3e594d4b29af8a2a47a259eec48e72aee1f860a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-pair-credit/compose.md) are one historical construction. I use the latter replay and refine the price by locating the gates that have to be copied in this implementation. The argument requires no restriction on the family of inputs. Its application to a negative cover is separate.

Take two finite acyclic Boolean circuits on the same inputs with respectively $u,v$ binary AND or OR gates and at most $k$ unary NOTs apiece. All inversions, including input complements, require physical gates unless already supplied. Inputs, constants, wires, fan-out and depth are free. Charge any common gates to both original circuits separately. Write $a,b$ for their respective numbers of binary gates on a directed path **from one NOT to another NOT**. For $`k\ge1`$ the following layout computes both original answers everywhere, with $k+1$ unary gates and total size

```math
\begin{aligned}
E(k)&=(k+2)\big(4k+(k+1)(24k+22)\big)+k+1,\\[0pt]
M&=u+v+(k+1)a+\big((k+2)(k+1)-1\big)b+E(k)\\[0pt]
 &\le (k+2)u+\big((k+2)(k+1)+1\big)v+100(k+2)^3 .
\end{aligned}
```

This counts an unpruned layout, even gates with constant inputs or abandoned outputs. At $k=0$ just take the two circuits with $u+v$ binary gates. At $k=1$ the unmodified pair also fits the NOT allowance.

## A pass through cut gates

Order each circuit's NOTs topologically. Write $p,q$ for the integers whose bits are the true **inputs** of these gates, high bit first, appending constant zeros to reach $k$ bits. A pass substitutes a wire at each cut in place of the negated value. Every original consumer gets the same substitute. If all preceding substitutes were correct the current producer gives its true bit. This includes consecutive NOTs and arbitrary wires bypassing the cuts.

Given producer and substitute bits $d,s$, fold from the end toward the beginning with the four binary gates

```math
 J(d,s,y)=(d\land s)\lor((d\lor s)\land y).
```

Opposite bits pass the tail $y$. Two ones force one and two zeros force zero. Thus the first equal pair renders every later error irrelevant.

### Inner comparison

With both polarities of a $k+1$ bit target $T$ and a $k$ bit word $z$ available, test $`q+z\ge T`$. Compute $`T+\overline z+1`$ in $k+1$ bits with carry, complementing the zero extension of $z$. A missing carry means $T\lt z$ and accepts. With carry the low word is $T-z$. Its high bit being one rejects, since $`q\lt 2^k`$. Otherwise compare $q$ to the remaining word by supplying the complements of its bits to the second pass and folding from terminal one. At a first disagreement the producer is still true, so the forced value gives the correct order. On equality the entire pass is exact. In particular, $`T=q+z`$ gives all the second circuit's wires.

Use both polarities throughout the adder. A two-input XOR and its complement use two products and one sum each. Two such XORs give the sum bit in twelve gates. Majority is $J$, so carry and its dual take eight. The final range decision ORs the missing-carry wire with the AND of the low word's complemented high bit and the fold. The charge beyond the pass is exactly $`20(k+1)+4k+2=24k+22`$ binary gates. No complementary input has been presumed. An invalid pair of rails still gives an acyclic Boolean computation.

### Outer comparison

Test $`p+q\ge T`$ in a first-circuit pass. At cut $i$ form $`z_i`$ from the previous producers followed by zero and then all ones. Use the previous substitutes for the complementary prefix and constants for both suffixes. Feed this cut a fresh inner answer $`s_i=[q+z_i\ge T]`$. After the last cut take one more inner answer, now with the complete tentative first word and its substitutes. Use that answer as terminal for the outer fold.

Before any equal pair, all preceding supplies are exact. Thus the current producer is $`[p\gt z_i]`$, since $`z_i`$ is the greatest extension of this prefix with next bit zero. A pair of ones implies $`p+q\gt T`$. A pair of zeros implies $`p+q\lt T`$. If no pair forces, the terminal compares with $z=p$ accurately. In particular, at $T=p+q$ no pair can force. The first pass and the terminal second pass both recover the original computation. Each inner call reads only earlier outer pairs, the target and the original inputs, so there is no feedback path.

## Recover the sum and pay once for each physical gate

The sum lies between zero and $`2^{k+1}-2`$. For each digit from high to low use the recovered prefix, a one and trailing zeros as the target. The answer is exactly this digit. Negate it once. This supplies both polarities for later calls and uses one circuit per digit, independent of the number of possible prefixes. Query the exact sum once more without negating that answer. The two recovered outputs need no multiplexer.

Each of $k+2$ outer calls uses one first pass, $k+1$ second passes, $4k$ outer fold gates and the stated inner overhead. Among binary gates feeding a NOT, those with no NOT ancestor have their ordinary values in **every** pass. Compute them once. The remaining binary ancestors of NOTs are exactly the $a,b$ gates and are copied once per respective pass. All other binary gates feed no NOT and can wait until the exact replay. Compute them once from recovered wires in original order. This gives $M$. For the stated comparison use $`a\le u`$, $`b\le v`$ and $`E(k)\le29(k+2)^3`$ by bounding each summand separately. Putting the smaller between-NOT count second minimizes this layout's charge.

The other replay uses comparison at one above the total, then subtraction to recover the second word. It also fits the claimed price. Its per-pass overhead is at most $`22k(k+2)+4(k+1)(k+2)+4k+1`$, with $`44(k+2)`$ more binary gates, one further second traversal and $k+1$ NOTs in all. The exact-total method avoids this extra traversal.

## Literal cap and source boundary

For any two sets covering the negatives and circuits accepting every common positive and rejecting their respective sets, spend **one binary AND**. For $`k\ge1`$ the layout fits just when $`M+1\le P^8`$. At zero use $`u+v+1\le P^8`$. No membership signal is required. The two separate caps supply neither inequality. For instance two disjoint specified layouts of size $`P^8`$ apiece already use $`2P^8+1`$ including the AND before merging. This is a failure of a budget inference only. Identical functions realized by separate copies could instead reuse one circuit. With $`k=O(\log P)`$ two individual caps still give size $`O(P^8\log^2 P)`$, eventually within $`P^{8+\epsilon}`$ for every fixed $`\epsilon\gt0`$. That is a changed cap.

[Fischer's revised lectures, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) separate the system inversion count from the size theorem. Along an increasing chain each output can fall on at most $`2^k-1`$ steps, so the union of falling steps already gives the $k+1$ bound by the system formula. The size theorem uses $`\lceil\log_2(P+1)\rceil`$ NOTs, potentially more than $k+1$. Neither inference by itself prices this replay. Priority for the physical bound is open. This reconstruction is a hand proof. [Gate tests](replay.py) check selected circuits, including prices, without establishing the general theorem or independent review.

Run `python3 -B replay.py` here. The check passed 365 circuit pairs over 12,884 inputs counted with multiplicity for $`0\le k\le5`$. These include every pair of possible words on separate input positions at each positive width and examples with serial, padded and identical circuits. The script compares every recovered wire to direct evaluation and checks both gate counters.
