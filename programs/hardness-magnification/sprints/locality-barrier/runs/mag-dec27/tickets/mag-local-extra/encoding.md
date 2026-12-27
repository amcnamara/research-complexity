# Sharing one selector among three possible collisions

**Upper bound for the [same problem](result.md).** Use one output for each retained unordered pair. On an equality of that pair its bit must be one. The bit can also be one on selected other collisions. No bit is one on a distinct list. With $`b=2w`$ and $`P=\binom m2`$, we will omit $`(2/3-o(1))P/b`$ pairs while keeping the decoder exact. The yes image has size one.

## A block construction

Take three disjoint blocks $`A,B,C`$ each containing $b$ positions indexed modulo $b$, and a separate position $z$. We write the position names also for their word values. Omit the $2b$ outputs for pairs of $z$ with $A$ or $B$. Adjust only the $`3b^2`$ pairs between different blocks. All tests below ask affine parities. For a word $X$, write $`X[r]`$ for its bit at $r$.

For each $`i,j`$, set $`r=i+j\bmod b`$.

* The output for $`A_i,B_j`$ first asks whether their bits at $r$ differ. On agreement finish the ordinary pair equality test using the other $`b-1`$ differences. On disagreement check whether $`A_i[r]=z[r]`$. Exactly one of $`A_i,B_j`$ matches $z$ in this bit. Report whether that one equals $z$, testing the remaining differences. This uses at most $`b+1`$ queries.
* The output for $`B_j,C_i`$ first tests their bit difference at $r$. On agreement finish testing their equality. On disagreement test all $b$ differences of $`A_i,z`$ and report equality.
* The output for $`A_i,C_j`$ similarly tests equality of its own two words on agreement at $r$, and equality of $`B_j,z`$ on disagreement.

Each cross pair occurs once. These are disjoint paths, including the cases where other words vary. The first tree can report any of three different equalities. Yet every retained equality is detected by its own output since its first comparison necessarily agrees.

Suppose $`A_i=z`$ and every adjusted output vanishes. For every $j$ the first tree forces $`A_i[r]=B_j[r]`$, since otherwise the chosen comparison would succeed. The second forces $`B_j[r]=C_i[r]`$. As $j$ varies these are all bit positions, so $`A_i=C_i`$. Its retained output must be one, a contradiction. For $`B_j=z`$, vary $i$ and use the first and third trees to get $`B_j=C_j`$. This proof includes multiple simultaneous collisions.

## Packing the blocks

Set $`L=\lfloor m/(b+2)\rfloor`$. Make $L$ blocks of $b$ positions each and reserve $2L$ additional positions for the role of $z$. Pack edge-disjoint triangles of the complete graph on blocks leaving $`O(L\log L)`$ uncovered edges. Here is a direct construction. On a set of $`n\ge3`$ blocks split off three parts of size $`k=\lfloor n/3\rfloor`$. Label each part modulo $k$ and take the triples with labels $`i,j,i+j\bmod k`$ in the three parts. These cover each between-part edge exactly once. Recurse inside each part. At each level, edges incident with the at most two leftover vertices per recursive call cost $`O(L)`$ omissions in total, and there are $`O(\log L)`$ levels. Sets of size below three contribute only $`O(L)`$ more omissions.

Assign one reserved position to each triangle, distinct for triangles sharing a block. Greedy choice works because any block belongs to at most $`(L-1)/2`$ triangles. Use the construction above on each triangle with its chosen $z$. Adjusted pairs cannot repeat by edge-disjointness and omitted pairs cannot repeat by the rule for $z$. They are separate kinds of pairs since $z$ lies outside all blocks. Keep all other outputs as ordinary equality flags.

The number of triangles is $`(1-o(1))L^2/6`$. Each saves $2b$ outputs and $`L=(1-o(1))m/b`$. Hence the total saving is $`(2/3+o(1))P/b`$. With the [lower bound](result.md), if $`T_*`$ denotes the minimum number of distinct nonaffine outputs up to complement, we have
```math
(2/3-o(1))\,P/b
\ \le\ P-T_*
\ \le\ (2+o(1))\,P/b .
```
Here the loss of $`O(m(b+1)w^4)`$ pairs from the affine restriction is $`o(P/b)`$. The lower estimate on savings counts even all output positions of this free-decoder construction. Any coincidence between its functions can only help.

## Free decoder and one decision table

For an arbitrary exact decoder, return distinct precisely on the all-zero output. Charge nothing for this test. In an ordinary binary De Morgan circuit each retained flag can be implemented with $`O(b)`$ gates by using the constant number of possible word comparisons and selectors in its definition. Free fan-out allows sharing. Conversely each distinct nonaffine function up to complement needs its own gate in every circuit for the same map, independently of whether parities are materialized. No claim about an additive charge for the decoder is required.

Now demand a single polynomial-length table for the exact MCSP decision slice at threshold $`n^2`$, where $n$ is table arity, with yes mapped to yes and no to no. Any such table map at this depth satisfies the [image hypothesis](result.md) eventually. Indeed $`n=O(w)`$ and gate description counting bounds its log yes image by $`O((n^2+1)\log(n+2))\le w^4`$ for sufficiently large $w$. Thus the same lower bound holds.

Conversely, use the [parent's nonuniform block construction](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md#the-decision-slice-and-the-boundary-construction) with $`n=3w`$. Choose a $w$-input truth table requiring more than $`n^2`$ binary De Morgan gates even allowing constant inputs. It exists by counting for large $w$. Assign one prefix of length $2w$ to each retained output, and fill its block with that output at the ones of the chosen table and zero elsewhere. Zero all unused prefixes. On a collision, fixing a prefix with a raised flag exposes the hard table. On a distinct list the table is zero. All copies of the same bit can reuse one wire, giving $`O(bm^2)`$ encoder gates. The $`m^3`$ table entries include repetitions. The saving proved for this transfer concerns distinct functions. The table length bound is separate. The construction is nonuniform and gives no lower bound on the MCSP decision circuit.
