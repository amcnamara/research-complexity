# One comparison of a supplied mean can cost as much as all the samples

**SYNTH · circuit · hand argument.** Let $`P=16v`$ and $`s=\lfloor P^b\rfloor`$ for fixed $`b\gt3`$. Let $M$ be a power of two from one through $2P$. Use the [same family and both closures](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md#fixed-experiment). The following fact is unconditional for all sufficiently large orders, uniformly over these $M$.

There are two indexed sets of legal words $`y(w)\le x(w)`$, respectively negative and positive, differing only in the all-zero tuple port $z$ at the charged vertex. There is a family of means $H$ of $`O(PM^2)`$ equally weighted monotone Boolean tests of individual binary size at most $s$. Each mean ignores $z$ and takes the same value $`H(w)`$ on both copies. For some member of the family even the following **one partial output** needs $`\Omega_b(PM^2 s)`$ physical gates.

```math
\begin{array}{ll}
1 & H(w)\ge 1/2+1/(512M),\\[0pt]
0 & H(w)\le 1/2-1/(512M).
\end{array}\qquad (1)
```

It suffices to require (1) on the lower copy alone. The bound allows arbitrary binary AND and OR, unary NOT, sharing, depth, fan-out and free constants, inputs and wires. For positive circuits, one may even require the ones **only below** and the zeros **only above**, by monotonicity. These statements concern the cost of a specified comparison with indifference near the boundary. The two legal signs alone have a much cheaper decision on these copies.

## The two legal copies

Take all the zero-tuple ports except $z$. At the uncharged vertices set aside pairs of distinct additional ports, disjoint between pairs. Encode one bit per pair with precisely one port present, the first for zero, the second for one. All remaining ports are absent. This gives $y(w)$ for a string $w$ of bits. With all Bob table entries zero, every selected tuple meets its local equation and the charged block is empty. Adding $z$ gives $x(w)$ containing the zero Alice row. There are $`15(v-1)`$ additional ports available. The common weight **omitting** $z$ will be denoted by $h$. It is fixed even when the string changes.

## Packing many tables

Put $`B=\lfloor P/8\rfloor`$, $`n=M^2`$, $N=Bn$. Use the sign matrix $W$ of order $n$ with entry $`(-1)^{a\cdot j}`$ at binary row and column labels, taking the dot product modulo two. Orthogonality follows by pairing columns differing in one bit where two rows differ. Thus $`W/M`$ is orthogonal, including at $M=1$. On $B$ blocks of length $n$ write $R$ for its block diagonal repetition.

Choose a code $`\mathcal C\subseteq\{0,\ldots,31\}^N`$ satisfying

```math
|\mathcal C|\ge 2^N,\qquad
\|R(c-c')\|_1\gt N\quad(c\ne c'). \qquad (2)
```

Indeed greedily keep a point and delete points within this distance $N$. The unit cubes centered at deleted lattice points have disjoint interiors. Rotation preserves their volumes and takes every displacement within a cube into a vector of Euclidean norm at most $`\sqrt N/2`$, hence of one-norm at most $N/2$. The rotated cubes lie in a translated one-norm ball of radius $3N/2$. Splitting by orthants into simplices gives volume $`(3N)^N/N!\le(3e)^N\lt9^N`$, using $`\log(N!)\ge\int_1^N\log t\,dt`$ with natural logs. This proves (2) by division.

Use an address of $d$ bits indexing $`L=2^d=\Theta_b(s\log_2 s)`$ entries, choosing its constant below. For **each** address independently choose one word of this code. Thus there are at least $`2^{NL}`$ distinct tables. The data word $w$ contains this address, a **single** row $a$ of $W$, $B$ independent signs $`\sigma_l`$ and an integer $`0\le t\le 2048 M`$ in binary. The total length $`B+O_b(\log P)`$ fits the pairs. Extra binary representations of $t$ can saturate at the maximum.

For the selected codeword $c$ define the first mean and its offset version by

```math
 A_c(a,\sigma)=\frac12+
 \frac{\sum_{l=1}^B\sum_{j=1}^n \sigma_l W_{aj}(2c_{lj}-31)}{62N},
 \qquad H=\frac12\left(A_c(a,\sigma)+\frac{t}{2048M}\right). \qquad (3)
```

The first is an average of $31N$ Boolean tests. For each column in each block take the indicators $`[c_{lj}\ge u]`$ for $`1\le u\le31`$, flipping each if $`\sigma_l W_{aj}=-1`$. The second term is the average of $2048M$ comparisons. For uniform weights repeat the $31N$ tests $2048$ times and each offset comparison $31BM$ times, using $`2\cdot2048\cdot31N`$ tests.

For two tables choose a differing address. By (2) there is a common row $a$ with

```math
\sum_l \left|\sum_j W_{aj}(c_{lj}-c'_{lj})\right|\gt BM.
```

Indeed summing over the $n$ rows gives more than $MN$. Choose each sign to take the absolute value. The first means then differ by more than $`1/(31M)`$. Set $`t/(2048M)`$ nearest to one minus the midpoint of the first means. This target lies in the unit interval. The two resulting $H$ values straddle $1/2$ with distance greater than $`1/(124M)-1/(8192M)\gt1/(512M)`$ on each side. Thus the two partial output requirements conflict at the **same** address, row, signs and offset. Independent row addresses would have used $`B\log_2 n`$ data bits. The common row keeps $B$ linear in $P$.

## Individual prices and a simultaneous lower bound

We include a lookup implementation to avoid losing a logarithm. Both signs of each encoding bit are present as raw wires on the indicated words. An arbitrary $d$-bit entry predicate has a positive circuit on these wires of size at most $`32L/d`$ for large $d$. Split off $r$ low bits with $`d/4\lt 2^r\le d/2`$. Generate exact-pattern conjunctions for both groups of bits by extending prefixes, costing at most $`2(2^r+L/2^r)`$. Generate every subset disjunction on the low patterns with at most $`2^{2^r}`$ more gates by adding one member at a time. For each high pattern use the appropriate disjunction, AND with that high pattern and OR over the results. This uses at most $`2L/2^r`$ more. Choose $L$ the largest power of two at most $`s\log_2 s/1024`$. Computing both polarities by this construction fits with room for $`O(\log P)`$ further gates. The parity for a fixed column updates both signs by AND and OR at each row bit. Selecting the desired polarity and the offset comparisons also work with both signs. Off the paired words use the very same positive gates, giving monotone tests on the entire raw cube. No complemented input wire is free in the physical model.

On the lower copies alone there are at least $`2^{NL}`$ pairwise conflicting partial functions. At most $`(3(P+g+2)^2)^{g+1}`$ one-output circuits of size at most $g$ exist, by listing predecessors and gate types, padding and naming an output. For $`g=c_b Ns`$ rounded down, $`\log_2(P+g+2)=O_b(\log s)`$. Taking $`c_b\gt0`$ sufficiently small makes the count strictly less than $`2^{NL}`$. This proves (1). It charges a whole DAG just once, even when it exposes no test wires. Conversely all tests and a majority at the midpoint cost $`O(PM^2s)`$ using a positive sorting network. The scalar majority itself has a positive implementation on the full cube.

## Two consequences for discretization

If one approximates the supplied mean to error below $`1/(512M)`$ on even just the lower copies by **any** convex combination of $q$ tests of size at most $s$, then $`q=\Omega_b(PM^2)`$ in the worst case. More generally, if they are outputs of a single joint binary DAG of size $g$ and $`q=O(PM^2)`$, then $`g=\Omega_b(PM^2s)`$ there. These claims can hold for the same table as (1).

To see this even for arbitrary real weights, just count midpoint signs. On $q$ Boolean outputs a strict affine comparison admits integer coefficients of $`O(q\log(q+2))`$ bits each. Perturb its threshold so the induced Boolean map has no ties, and scale the signed constraints on all binary patterns to right side one. There is a feasible point with $q+1$ independent tight rows. Otherwise move in a nonzero direction orthogonal to the tight rows, choosing its sign to approach an inactive constraint, until one becomes tight. The full rows span since they include the augmented zero vector and the augmented units up to sign. Cramer's rule and expansion of the determinants bound the numerators and positive common denominator by $`(q+1)!`$. Hence the comparison has a description of $`O((q+1)^2\log(q+2))`$ bits. Ties on unconstrained patterns do not matter.

For $`q=O(N)`$ this is $`o(NL)`$ since $`N=O(P^3)`$ and $`b\gt3`$. Add $`O((g+q+1)\log(P+g+2))`$ bits to describe the joint DAG and its selected outputs. As above, for $`g\le c_b Ns`$ the total is below $NL$ by a fixed fraction, even allowing a union with the previous circuit count. Summing over $q$ up to a fixed multiple of $N$ changes no conclusion. Taking $`g\le qs`$ gives the first claim. A small selected list with repeats and free weights is covered. For arbitrary numbers of outputs the gate lower bound (1) still applies once the comparison itself is physically implemented. None of these claims requires matching the supplied tests one by one.
