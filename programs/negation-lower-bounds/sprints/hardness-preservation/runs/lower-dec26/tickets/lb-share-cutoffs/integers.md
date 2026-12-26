# The simultaneous pin equations have integral word assignments

**Candidate feasibility result before imposing order.** Let $w$ be the number of vertices, $`Q=\binom w2`$ the graph length and $`r=2m(2^j-1)`$ the actual tree length in [K3, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). Use [the fixed seed, labels and padding](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Put $`K=100mj^2`$. At all sufficiently large lengths with
```math
r-Q\ge 2K, \qquad (1)
```
there is a Boolean table $`A(x,s)`$, indexed by **individual** tree words $x$ and graph edge counts $`0\le s\le Q`$, satisfying **every** named single-bit pin of K3. This includes both values of each bit and all remaining weights. It imposes neither order across $s$ nor order in $x$. The table is deterministic. There is no certificate that each row has a cutoff.

Condition (1) holds infinitely often. Take $`n=2^L`$ with integer $L$ and $`g(L)=L^2(\log_2 L)^3`$. By the prime number theorem $`m/g(L)\to1`$. We have $`Q=2^{L-4}(1+o(1))`$. The increasing unbounded sequence $`\log_2 g(L)`$ has increments tending to zero. Along a subsequence its fractional parts tend to $`3/4`$. Then $`\log_2(Q/m)`$ has fractional part tending to $`1/4`$ and $`r/Q\to 2^{3/4}`$. The length test here is sufficient. No impossibility on the other lengths is asserted.

## The exact equations

Use $`B_s=\binom Qs`$. For a fixed total weight $J$, a cell has tree weight $`h=J-s`$. Record the number $`a_{h,s}`$ of selected tree words and the vector $`b_{h,s}`$ of counts containing each tree coordinate. Thus $`\sum_i b_{h,s,i}=h a_{h,s}`$. Omit infeasible cells. The three required data at $J$ are
```math
\sum_s B_s a_{J-s,s},\qquad
\sum_s s B_s a_{J-s,s},\qquad
\sum_s B_s b_{J-s,s}. \qquad (2)
```
The middle quantity divided by $Q$ gives the count containing any particular edge. This uses transitivity on edges in K3 and full edge-position symmetry in the table. Subtraction from the total gives the other pin value. These counts are on the active cube. Keeping the suffix ignored gives all the original pins by convolution. Conversely, a proposed increasing control with matching pins ignores that suffix by zero influence, and the convolution factor can be cancelled.

Let $`p_s`$ be the fraction of $s$-edge graphs containing a $`\lceil w/2\rceil`$-clique. Take $`U(x),V(x)`$ to be AND and OR of the branch bits. The exact fractional table
```math
f(x,s)=(1-p_s)U(x)+p_s V(x) \qquad (3)
```
has the target data. In particular the middle entry of (2) is an integer multiple of $Q$. The $`p_s`$ are nondecreasing by the random edge ordering coupling. Comparing all of them with **one** uniform random number gives a mixture of nested Boolean tables with the correct data in expectation. This is the usual distribution of the rank at which a monotone ballot first accepts. It leaves open the realization by a single ordered table.

We may choose to count zeros instead of ones on any entire diagonal, replacing the target by its dual $`1-F(1-\cdot)`$ on the complemented inputs. The same equations then apply to rejections, subtracting from known layer sizes to recover the desired data. The dual has the same majority structure and dual seeds. In either direction a nonintegral cell needs $`s\ge w/3`$ eventually. The ordinary graph needs $`\binom{\lceil w/2\rceil}{2}`$ edges to win, and fewer than $`w-\lceil w/2\rceil+1`$ missing edges always leave the required clique by deleting one endpoint per missing edge.

## Local freedom on interior tree layers

For $`K\le h\le r-K`$, in every cell one can realize **any** integer count and incidence vector satisfying the sum condition within
```math
D=Q^{0.7K}
```
in each coordinate of the data from (3). The realization is a simple family of words of weight $h$, with no repetitions.

Here are the details.

* On this tree layer there are at least $`Q^{0.9K}`$ words forced to value one for both $U,V$, and as many forced to zero. Two paths force the branch votes. Each path uses at most $jm$ fixed bits.
* For a coordinate $i$ of one branch and $l$ of the other, consider a pair of words related by changing $`(x_i,x_l)=(1,0)`$ to $`(0,1)`$. There are at least $`Q^{0.9K}`$ such pairs with the first value of (3) at least one half and the second at most one half. Expose $i$ through its seed and then make the two siblings at each majority opposite, spending at most two paths per level. Each seed coordinate is essential by translation symmetry and nonconstancy. Force the other branch to one independently of $l$ if $`p_s\le1/2`$, and to zero otherwise. At its root one can force the two inputs not containing $l$. This gives the two values $`(1,p_s)`$ or $`(p_s,0)`$. The whole exposure, including the exchanged positions, fixes at most $`5mj^2`$ coordinates.

For both estimates, fixing at most $`5mj^2`$ coordinates leaves at least $`\binom{r-5mj^2}{K-5mj^2}\ge Q^{0.9K}`$ completions eventually, since $K$ is polylogarithmic.

For a fixed ordered pair the available interchanges are disjoint. Reserve polynomially many disjoint words and pairs for final integer repairs, greedily avoiding reuse across types. Reserve $`(r+2)^4`$ of each type. Fix each pair to the values one and zero respectively, and the two kinds of singletons to one or zero as already forced. The change of data is polynomially bounded.

Now correct the count exactly in the remaining fractional table by increasing zero words or decreasing one words. The required change is at most $D$ plus a polynomial. The remaining incidence corrections sum to zero. Transfer mass from excess to deficient coordinates using the interchanges in the required direction, through one intermediate coordinate of the opposite branch if both are in one branch. Each pair moves up to one half of a unit with no other incidence change. Pair excesses with deficits greedily. There are $`O(rD)`$ transfers of size at most one half including fractional remainders, and the discarded words rule out at most that many pairs of any one type. This is well inside the available supply.

While more than $`r+1`$ fractional entries remain, vary them along a nonzero linear dependence of their vectors $`(1,x)`$ until one more entry becomes integral. All entries stay in the unit interval and the data are unchanged. Round the last entries to zero. The errors are now integers of magnitude at most $`r+1`$. Use the reserved singletons to correct the count, then the reserved pairs to correct the zero-sum incidence difference, using whole units. This proves local freedom. The same linear dependence step without reservations rounds any boundary cell to error at most $`r+1`$ in each coordinate, and leaves already integral cells untouched.

## Weighted transfers on one diagonal

By (1) count in whichever direction makes $`J\le(r+Q)/2\le r-K`$. If $`J\le K+1`$, the whole diagonal is already integral. Otherwise process cells in order of increasing tree weight, equivalently decreasing graph weight.

Suppose a rounded cell leaves weighted count and incidence deficits $`E,Y`$ (target minus actual, **including** its factor $`B_s`$). To send these to two later cells with respective graph weights $a$ and $`a-1`$, write $`d=s-a`$, $`h=J-a`$. Increase their weighted targets respectively by
```math
\begin{aligned}
& (d+1)E,\qquad && Y+(h+1)dE\,v,\\[0pt]
& -dE,           && -(h+1)dE\,v ,
\end{aligned} \qquad (4)
```
where $v$ is the first unit vector. Divide by the receiving binomials to obtain the change of unweighted targets. The two count changes sum to $E$ and their first graph moment is $sE$. Their incidences sum to $Y$, and the entries in each vector sum to its receiving tree weight times the count change because $`\sum_iY_i=(h-d)E`$. These are precisely the invariants of (2).

1. Round every cell with tree weight below $K$ by the boundary procedure. Send its error directly to tree weights $K$ and $`K+1`$. Any cell with an error has $`s\ge w/3`$, so the receiving cells exist and their graph weights are at least $`w/4`$ eventually. The ratio of source binomial to either destination binomial is at most $`(5\sqrt Q)^{K+1}`$ eventually, by successive ratios. Even after the polynomial factors in (4) and summing the errors, the target shift is below $`Q^{0.6K}`$.
2. At each remaining cell with $`s\ge2`$, round the adjusted count to a nearest integer. Round all but the first incidence to nearest integers and choose the first to restore the sum condition. The rounding error is $`O(r)`$. Realize these integers by local freedom. Send the rounding error to the next two cells by (4) with $`d=1`$. The binomial ratio is at most $`Q^2`$. Only the two immediately preceding interior cells can send error to a given cell and it is only their rounding residual that moves. The total adjustment stays below $D$ including step 1.
3. At $`s=1`$ the remaining weighted moment is divisible by $Q$ since every $`sB_s`$ is, and all earlier counts are integral. The adjusted count at this cell is therefore integral. Round its incidences as in step 2 and send just the incidence residual to $`s=0`$. There the count and incidences are forced integers by subtraction from the total data in (2). Local freedom still applies at both cells. If the initial graph weight is below one there was no rounding to do.

Apply this independently at every $J$. This proves simultaneous integer feasibility, including the Boolean capacities and all the individual incidences. Independent diagonal choices do not imply either order condition. The proof uses no circuit-size premise.

[Carry.lean](Carry.lean) checks the count and moment preservation, the two incidence sums and the final divisibility subtraction over integers after clearing denominators for (4). The combinatorics, bounds and realizations are hand arguments. From the root use standalone Lean 4.19.0.

```sh
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs"
env -u LEAN_PATH "$HOME/.elan/toolchains/leanprover--lean4---v4.19.0/bin/lean" -DwarningAsError=true -j 2 --root="$ev" "$ev/Carry.lean"
node graph/github_math.cjs "$ev/integers.md"
```
