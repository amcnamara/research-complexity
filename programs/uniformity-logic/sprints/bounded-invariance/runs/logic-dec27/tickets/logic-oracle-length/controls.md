# Comparison tests

## The two earlier oracles both allow the quadratic-exponent output

Use the [pinned statement](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#two-recursive-oracles) at `eaa4402520b36eeb742822d662dc4bb589f2e7fb`. Both earlier oracles employ the same charged membership convention.

* The full-width oracle already permits the complete first word or absence at the **linear** exponent. Its separate lower bound is for arbitrary binary membership.
* The second oracle permits every one-bit unary deterministic linear-exponent **space** computation in linear-exponent **time**. This holds for each allowed width $`w(k)\ge1`$, by storing a single bit followed by ones or zeros and reading the first bit. The [pinned storage convention](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#a-common-encoding) deals even with widths that cannot be computed quickly. Unary $`\mathrm{NE}`$ therefore collapses to $`\mathrm E`$ there.

For the second oracle and any binary nondeterministic linear-exponent language, define the unary bit problem at $`k=h^2+j`$ for $`0\le j\le 2h`$. Use position zero for presence, the next $h$ positions for the first word with zeros on absence, and zero elsewhere. A deterministic linear-exponent **space** algorithm at $k$ can enumerate all $h$-bit inputs in order and all clocked branches until finding a success or exhausting the list. It retains the full leading-zero representation and pays for all query tapes. Even space $`2^{O(h+1)}`$ suffices. Thus the second oracle makes each bit available in deterministic time $`2^{O(k+1)}`$. The $h+1$ unary calls through $`k=h^2+h`$ yield deterministic quadratic-exponent output. The earlier failure at linear exponent is consistent with this reconstruction.

There is a precise change of source here. Without the space simulation, guessing a word with a requested bit tests the bit of the first word only under an extra condition such as uniqueness. The [short example](short.md#the-unary-bit-test) has uniqueness and also prevents the unary linear-exponent simulation.

## What the new unary guarantee gives simultaneously

In [the new construction](summaries.md) take $`a(k)=(k+1)\lceil\log_2(k+2)\rceil`$. At the very same oracle the one-bit time simulation covers **all** larger constructible exponent scales in the following sense. Let $b(k)$ be any positive integer function with $`b(k)\ge a(k)`$ whose binary value can be computed from $`1^k`$ in deterministic $`2^{O(b(k))}`$ time. Then
```math
\mathrm{DSPACE}^A_{\mathrm{unary}}(2^{O(b(k))})
\subseteq
\mathrm{DTIME}^A_{\mathrm{unary}}(2^{O(b(k))}).
```
This concerns decisions and requires no common running constant across machines or scales.

Given $k$, take the least power of two $M$ with $`a(M)\ge b(k)`$ and $`M\gt k`$. Put $m=M+k$. Then $`M\le m\lt 2M`$ and $`b(k)\le a(m)=O(b(k))`$. Indeed, for $M\gt1$ either $`M/2\le k`$ or $`a(M/2)\lt b(k)`$, and $a$ increases by at most a constant factor on doubling. Searching by doubling and writing $`1^m`$ fits the stated time. A fixed padded machine on $`1^m`$ recovers $k$ by deleting the highest binary one, retaining the remaining bits as an integer. It need not verify the padding. Run the original machine on $`1^k`$ with an explicit $`2^{D a(m)}`$ space cap, rejecting on overrun or a nonhalting cycle. A sufficiently large fixed $D$ works on the intended inputs. A configuration counter or two copies moving at different speeds enforce termination within the same space class even on unintended inputs. Handle $m=0$ separately. Apply the one-bit simulation at $m$. This proves the inclusion. The proof permits $b$ to vary irregularly.

For example this includes every fixed power $`(k+1)^d`$ with integer $`d\ge2`$. Nevertheless, a bit address near $`h^2`$ at the smallest displayed scale may cost $`2^{O((h+1)^2\log_2(h+2))}`$. The direct reconstruction at that price leaves the forbidden quadratic exponent uncovered. Repeating a query, encoding its answer into other summaries or computing it indirectly are all covered by [the count over all reachable addresses](summaries.md#counting-all-the-shorter-bits-together).

## Ordinary graphs and the scope of the obstruction

The [prescribed-size comparison](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/classes.md#one-sentence-suffices) uses an ordinary two-variable sentence on a simple undirected graph with a unary singleton. Its machine formulation at the linear exponent uses the first word, or equivalently a final interval. For a shorter threshold the [published graph argument at this revision](https://github.com/amcnamara/research-complexity/blob/fb0d6074f7ad280221bdfff426721fa1de6b6bf2/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/ramsey.md#exact-size) uses stabilization and ordinary graph structure. At the square-root logarithmic threshold its constant-count block has endpoints
```math
2^{(k-1)^2}\le n\le 2^{k^2}-1 .
```
Its claimed eventual **single answer for that block** uses more than the ability to decide arbitrary unary languages at the quadratic exponent.

The barrier here refutes the machine implication from that unary decision bound alone to first-word output at the same exponent under simultaneous relativization. It leaves the ordinary graph argument untouched. In particular no relation naming the oracle is added to the graph, and no encoding of a relative accepting history by an ordinary two-variable sentence is asserted.
