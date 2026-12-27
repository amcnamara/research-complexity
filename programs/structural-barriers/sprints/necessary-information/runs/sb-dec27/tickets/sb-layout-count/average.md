# How often the head has to travel

Use the [same hard member](layout.md) with $`m=2^a`$, $`k=\lfloor\delta a\rfloor`$, $`0\lt\delta\lt1/2`$, $`w/a\to\infty`$, $`w\le a^2`$ and $`c=a+1+w`$. To make all width constants depend only on $`\delta`$, one explicit choice in (1) is
```math
\lambda=(1-H_2(\delta))/2,\qquad r=\lfloor\lambda a\rfloor.
```
Indeed the derivative of $`xH_2(\delta/x)`$ is $`-\log_2(1-\delta/x)\lt1`$ for $`x\ge1`$. Write $`S=m(a+r)`$, $`T=mr`$.

**Sharpness in the number of tests.** Fix a positive constant $C$ and take $`R=\lfloor Cm\rfloor`$. Among the $S$ positives testing digits and active columns, the smallest possible number escaping radius $R$ is between $`T-O(m)`$ and $T$. Thus the fraction tends to $`\lambda/(1+\lambda)`$. This holds for each fixed choice of signs and nonpivot payload, with one upper implementation serving all choices. Use sufficiently large fixed state and alphabet bounds for optimization.

**Mean movement.** In a fixed slice include all $c$ columns, giving $`mc`$ positives. Require exact decision on every finite word, and average the work moves through halt on these positives uniformly. The optimum for the hard member is
```math
\Theta_\delta\left(m+\frac{ma^2}{c}\right). \qquad (5)
```
The same holds over all positives since every slice has the same size. The repeated member has mean $`\Theta(m)`$. At $`w=a^2`$ the means thus have the same order even though the worst cases differ by a factor of order $a$. The $`\Theta_\delta(ma)`$ movement on a positive fraction of the $S$ tests need not apply to a positive fraction of all $`mc`$ tests.

## Lower bounds

The small-radius claim follows on the lower side from [inequality (2)](layout.md) for bounded $g$. For the mean, use radius $`\lfloor T/(8\log_2 g)\rfloor`$. More than $`T/2`$ positives in every slice travel farther than this for large $a$. The sum of their movement is $`\Omega(T^2/\log g)`$. Dividing by $`mc`$ gives the second term of (5). Each positive also costs $`\Omega(m)`$ by wrong-length rejection and the stationary argument in the [proof](layout.md#many-tables-in-a-profile-with-a-cheap-member). Taking the maximum gives the sum up to a factor of two. No distributional correctness assumption was used.

## A matching reader for every member

Choose the following single physical order. For each column put its positive and negative sign slots in sign order zero then one, each front bit immediately followed by its required reverse copy. First give the digits, zero and padding columns. Then give the active columns. Next give all rows in **descending** address order with the analogous paired slots, and finally the payload. In all branches check both bits of every pair for equality. Reject a second signed hit in either selector, both signs of the same address included. Reject a missing hit, premature marker, extra input or failed final parity. Early rejection after a fault is allowed.

Use a local directory followed by a distant part of the same work tape. The directory has two binary counters, a record for each nonactive column and a strip of $r$ cells for checking zeros. A digit record specifies one required one at its bit of the address. A padding record specifies the high $b$ digits of the indicated block. Use $a$ cells per pattern, least significant first with a wildcard elsewhere. The zero column has a special tag. Mark the selected record while scanning the nonactive column pairs.

* **A nonactive hit.** Require all active pairs to be zero at the $r$ strip cells. Read rows using a binary counter initially $`m-1`$, including the last row at zero. At the unique hit, pause and compare the counter with the marked record. For each bit, shuttle between the next unused bit and the next unused pattern position, recording progress on an auxiliary track. Save the bit indicating a match, or zero for the special tag. Preserve the binary value and return to the counter base. Resume the row scan.
* **No nonactive hit.** Move to the distant part. It contains $r$ marked vectors of $m$ entries each in descending row order, one vector per active column. Read the corresponding paired column slots at each vector header and mark the selected vector. Traverse all vectors, check uniqueness and return to the marked header. Read the rows with one group per cell along that vector. Retain the value at the unique signed row hit.

In both cases return to the payload counter, initially $m$. Read exactly that many bits while accumulating parity. Compare with the retained entry XOR the two signs and require the terminal marker. Save state and sign information in finite control. All boundaries and returns use marks, with no clock, position query or second head.

Use the [narrow decrement](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#linear-implementations) with a top mark on the highest one or on the base if empty. Start and finish each decrement at the low end. Over the full countdown from $m$, trailing zeros contribute $`\sum_{i\ge1}\lfloor m/2^i\rfloor\le m`$ visits up to constant factors. The two countdowns cost $`O(m)`$ total movement. They need only $`O(a)`$ cells. The directory has length $`O(ac+r)=O(a^3)`$ and the shuttles cost at most $`O(a^4)=o(m)`$ over one hit.

Thus on the first branch the radius is $`O(a^3)`$ and movement is $`O(m)`$. On the second both are at most $`O(mr+m)`$, including every return. These bounds hold on erroneous inputs following each branch as well. The latter branch traverses the full vector area whenever a positive selects an active column. For large $a$, exactly $T$ of the $S$ positives escape $`\lfloor Cm\rfloor`$. In the full slice a fraction $`r/c`$ of positives take the second branch, so mean movement is $`O(m+mr^2/c)`$, proving (5).

## The alphabet constant

For all fixed controls, [inequality (2)](layout.md) gives an explicit radius of order $`mr/\log g`$, with one common hard sequence. The coefficient in a displacement or movement bound of order $`ma`$ cannot in general be required to stay positive uniformly over unbounded choices of the fixed alphabet and state count.

To see why, pack $B$ consecutive old work symbols into one new symbol for any fixed $B$. The initial preparation can be packed in advance with the virtual head in the central block. Hold that block and the two adjacent blocks in finite control. Simulate the old steps and input advances while the virtual head remains in these three blocks. When it first crosses the outer boundary, pause input, flush the old three blocks and reload a window centered at the entered block. Each refill takes a bounded absolute number of work moves, including recentering. Between refills at least $B$ virtual work moves are needed. Thus an old cost $M$ becomes at most $`O(1+M/B)`$ with an absolute movement factor and larger fixed states and symbols. This applies in particular to the direct $`O(ma)`$ upper bound here. The fixed-resource convention and the simultaneous bit bound account for this dependence.
