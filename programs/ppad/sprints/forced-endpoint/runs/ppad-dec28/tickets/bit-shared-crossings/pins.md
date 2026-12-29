# A size budget that forces communication on a unique path

Use the [explicit model](https://github.com/amcnamara/research-complexity/blob/5f0e0079b41c2a17a219507ec09db7d53bdd063e/programs/ppad/CONTROL.md). Alice owns all successor pins and Bob all predecessor pins. A gate computes an arbitrary Boolean function of at most two inputs. Fix any public assignment of the gates to these owners. Count a pin or gate once if it feeds **any** consumer on the other side. Count all physical gates toward size, even those processing local data. Fan-out is free. There is one output at either side. Every circuit and every completion of the specified promise is eligible.

**Claim.** There is an explicit family of locality-two pairs with exactly one nonzero endpoint, containing $`n=\Theta(N)`$ separately variable pins per side, on which

* the minimum size is $`2n-1`$ gates, and at this size the minimum crossing count is exactly $n$,
* with $`4n+O(\log^2 n)`$ gates the optimal crossing count is $`\lceil\log_2(n+1)\rceil`$, even compared with unlimited size.

The two bounds concern the **same** printed family. A fixed factor in size matters. A promise about this family alone permits arbitrary outputs on all other descriptions. The examples do not separate polynomial size from polynomial size with a small cut.

## The input pattern needed for the bounds

Let $`r\ge2`$ and $`u\ge1`$. A nonempty choice is a pair $`i=(d,j)`$ from $`[u]\times[r]`$, with column $`\gamma(i)=j`$. Write $`n=ur`$, and use $`\bot`$ for no choice. Each side has $n$ designated Boolean input pins. Its vector is zero at $`\bot`$, otherwise it has a single one in the chosen position. The other pins on each side depend only on a local cutoff, $`a\in[r]`$ for Alice and $`b\in[r]`$ for Bob. Public constants are included. Let $`X,Y`$ be their choices and $`h=\min(a,b)`$. Impose the two restrictions

```math
 X\ne\bot\ \Longrightarrow\ \gamma(X)\ge h,\qquad
 X=Y\ne\bot\ \Longrightarrow\ \gamma(X)=h .
```

The required bit on these pairs is $`[X=Y\ne\bot]`$. Equivalently it is the OR of the $n$ matched ANDs. The following distinguishability holds despite the partial domain.

1. With Alice's cutoff fixed to $r$, every two choices for Alice can be distinguished by **one common Bob input** on which both pairs are promised. Choose the nonempty one with smaller column, say $i$, breaking ties either way and treating $`\bot`$ as last. Use $`Y=i,b=\gamma(i)`$.
2. With Bob's cutoff fixed to $r$, take any nonempty $i$ of two different Bob choices and use $`X=i,a=\gamma(i)`$. Again both pairs are promised with different bits.
3. Setting each local cutoff to its own chosen column, or $r$ when empty, gives an entire product of $`n+1`$ inputs on each side.

In particular **each** of the $`2n`$ pins can change the output by itself. In the first two tests compare the relevant singleton with $`\bot`$. The two tests need not fix the same cutoffs.

## Realization with printed records

Use $`L=2r`$ clock coordinates, $`2^L`$ mask coordinates, $u$ two-bit slots and two additional two-bit slots for the cutoffs. Optional zero padding gives

```math
 m=2^L+L+2u+4+\mathrm{pad},\qquad
 \ell=\lceil\log_2(m+1)\rceil,\qquad N=2m(6+2\ell).
```

Every row prints two arity bits, two one-based $`\ell`$-bit names and four table bits, filling unused fields with zeros. This counts both maps and the fixed layout. For all sufficiently large $m$ take $`r=\lfloor(\log_2 m)/4\rfloor`$, $`u=\lfloor(m-2^L-L-4)/2\rfloor`$ and zero or one padding coordinate. Thus $`n=\Theta(m\log m)=\Theta(N)`$.

Use the [earlier clock and mask rules](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md#forcing-the-clock-and-the-named-controls) with new numbering. At time $k$ the clock is $`t_i=[i\le k]`$ and each mask $`R_A=[k\in A]`$ for $`A\subseteq[L]`$. All these coordinates vanish at zero.

* The successor clock outputs one, $`t_1`$, then $`t_{i-1}\land t_{i-2}`$ for $`i\ge3`$. The predecessor shifts backwards with a trailing zero. Composing forces a mutual tail to be a prefix of ones ending with zero, and its head advances by one. This excludes malformed clocks.
* Empty masks are constant zero. Singleton $`\{i\}`$ at a successor is $`\neg t_1`$ for $`i=1`$ and $`t_{i-1}\land\neg t_i`$ otherwise. At a predecessor use $`t_{i+1}\land\neg t_{i+2}`$ with out-of-range positions zero. For larger masks split off the least singleton. In the successor OR the two masks shifted down one, using $`\neg t_1`$ for the singleton at one. In the predecessor OR the two masks shifted up one, dropping out-of-range elements. Negations are part of the truth table. These rules give the required values at the two ends of every clock step. They force these values by simultaneous induction on subset size. No output reads another output within one map evaluation.

Give the odd-time mask printed name one, making the first bit the parity of the clock. Put the empty mask at printed name $`D=2^r`$ and the mask for $`\{2j-1,2j\}`$ at $`D+2^{j-1}`$ for $`1\le j\le r`$. These are distinct legal positions disjoint from the colour position. Complete the remaining bijection publicly, for instance in increasing mask order. Write $`A_d`$ for the empty mask unless $`X=(d,j)`$, when it is the mask for column $j$. Define $`B_d`$ similarly from $Y$.

Primes indicate the head of a proposed edge. In slot $d$ use the following successor and predecessor equations, respectively.

```math
 (z',w')=(A_d\land\neg w,0),\qquad
 (z,w)=(0,B'_d\land z').
```

Here $`A_d`$ reads a tail coordinate, $`B'_d`$ a head coordinate. Use the mask as the **first name** in each nonconstant record. Changing the empty mask to column $j$ flips exactly the bit of weight $`2^{j-1}`$ in that name. No second occurrence, table, arity or helper changes. This realizes the required independent printed pins.

In the two cutoff slots reuse the variable names locally. Put $`t'_{L+1}=0`$. The equations are

```math
\begin{aligned}
 (z',w')&=(t_{2a}\land\neg w,0), & (z,w)&=(0,z'),\\[0pt]
 (z',w')&=(w,0), & (z,w)&=(0,t'_{2b+1}\land\neg z').
\end{aligned}
```

The two slots are forced zero while $`k\lt 2h`$. At any later tail one of them requires a bit to be its complement. Thus neither party needs the other's cutoff to print its own rows. Every output uses at most two input names. Padding outputs are zero.

## All edges, including the final step

For a data slot on a clock step, if both masks are on then $`z'=\neg z'`$ is impossible. Otherwise its only solution has $`z=w=w'=0`$ and $`z'=A_d`$. At $`k\lt 2h-1`$ all successor data masks are off by the first restriction, so the zero payloads match at every intermediate vertex. The edge from zero advances the clock, and $`P(0)=0`$ directly. This proves source validity.

At the last possible tail $`k=2h-1`$ a conflict occurs exactly when both parties selected the **same** row at column $h$. By the second restriction this is equivalent to $`X=Y\ne\bot`$. In that case the path stops at the odd time $`2h-1`$, giving red. Otherwise the last step exists and the path ends at even time $`2h`$, giving blue. It may have a nonzero final payload, with no outgoing edge possible. All mutual edges have been accounted for, so every other vertex is isolated. If the second restriction is dropped, choosing the same row and column two with $`a=b=1`$ gives blue although the matched AND is one. The family separator cannot just be reused on all unique descriptions.

## Exact minimum size

The OR of matched ANDs uses $`2n-1`$ gates and crosses $n$ values when all gates go to Bob. To see optimality discard vertices with no path to the output. Identify repeated presentations of a pin with that pin, which cannot increase the crossing count. With $G$ gates and at least $`2n`$ required pins, the connected underlying graph needs at least $`G+2n-1`$ wires and has at most $`2G`$. Thus $`G\ge2n-1`$.

At equality the graph is a tree using just these $`2n`$ input pins. In particular the circuit cannot read any cutoff. By the full product in point 3 it agrees with the target on **all** pairs of singleton or zero pin vectors. A subtree containing two Alice pins whose respective matching Bob pins are both outside is impossible. Each singleton in that subtree must change its output from the all-zero value, by testing against its outside partner. Both singletons then give the same subtree bit. Testing them against the first partner requires different answers, a contradiction. The same argument applies with the parties exchanged.

Orient the undirected tree path from each Alice pin to its matching Bob pin. Charge it to the first edge going from Alice ownership to Bob ownership in that traversal. If this edge goes from child to parent, at most one Alice pin in that child subtree has its partner outside. If from parent to child, at most one Bob pin in the child subtree has its partner outside. Hence no charge repeats. Every nonoutput vertex has just one consumer, so $`c\ge n`$ distinct values must cross. This permits arbitrary gates, reordering and any completion.

## Optimal crossings with a larger size budget

One bit per crossing in topological order gives a deterministic transcript with the output side deciding locally. On the product in point 3, all $`n+1`$ diagonal pairs, **including the empty pair**, need different transcripts. If two nonempty diagonals shared one, the rectangle would include a crossed pair where the output side has the same local input as on a red diagonal but the required bit is blue. With the empty pair and one red diagonal take the crossing retaining the red side's local input. This proves $`c\ge\lceil\log_2(n+1)\rceil`$.

For the matching upper bound put $`k=\lceil\log_2(n+1)\rceil`$. Number choices from one to $n$ and encode empty by zero. Each side can locally convert its pins to this $k$-bit index. Use a balanced binary tree of $`2^k`$ leaves with the real inputs in slots one through $n$, zeros elsewhere. A node reports occupancy and the low bits of its occupied index, zero if empty. OR the child occupancies, use right occupancy for the highest new bit, and OR corresponding lower bits. At height $j$ this takes at most $j$ gates per nonempty block of positions. There are at most $`n/2^j+2`$ such blocks. Since $`\sum_{j\ge1} j/2^j=2`$, the cost is $`2n+O(k^2)`$ per side. Alice's index bits are the only crossing values. Bob tests equality and nonemptiness in $`O(k)`$ gates. Depth $`O(\log n)`$ suffices with unrestricted fan-out.

This circuit reads the whole relevant input and can choose any completion. At very small budgets the obstacle was sharing these encodings, even though the final message is short.

## Finite checks

Run `python3 -B pins.py`. The [check](pins.py) prints and decodes each half, verifies each changed bit, exhausts clock inputs, checks decreasing mask dependencies and tries all four tail assignments per slot on every possible clock step. It compares the complete edge list with one path and checks the distinguishability tests directly on the endpoint bits. The last column removes **only** the second restriction and counts the additional pairs on which the matched AND fails.

| $r$ | $u$ | $n$ | $m$ | Blue | Red | Additional blue pairs |
|---|---|---|---|---|---|---|
| 2 | 2 | 4 | 28 | 76 | 8 | 6 |
| 2 | 3 | 6 | 33 | 154 | 12 | 9 |
| 3 | 3 | 9 | 80 | 684 | 27 | 39 |
| 4 | 1 | 4 | 272 | 280 | 16 | 34 |

The Boolean slot check is exhaustive after forcing the clock and controls. The graph argument for all lengths and both circuit bounds are hand proofs.
