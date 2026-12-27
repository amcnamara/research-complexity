# How much a padded unary oracle can reveal

Use the [charged interface](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#a-common-encoding). Every machine sees the same membership oracle. Query tapes start empty, cost at least one step per symbol to write, and are cleared on the charged reply step. There is no word supplied by the input for free. Count all input preparation, oracle operations and output writing. For deterministic space take a bounded input head and a finite number of one-sided tapes with the origin, query tape and readable result tape included in their respective cell bounds. This convention lets us recognize nonhalting within a finite space bound by repetition of a configuration.

Here is a way of storing unary results in an oracle while leaving its words starting in zero free to be chosen. It uses **two** scales in the same oracle. Fix the following functions on nonnegative integers before making any choices.

* $`r(k)=(k+1)^2`$. At this scale let $w$ be an arbitrary total computable integer width with $`1\le w(k)\le k+1`$. Assume
```math
\liminf_{m\to\infty}\frac{\sum_{k=0}^{m-1} w(k)}{m^2}=0. \qquad (1)
```
* Fix any integer $a(k)$ computable in polynomial time on $`1^k`$ such that $`k+1\le a(k)\le r(k)`$ and $`a(k)/(k+1)\to\infty`$. At this scale take width one.

For instance $`a(k)=(k+1)\lceil\log_2(k+2)\rceil`$ works. Condition (1) holds for every prescribed $`w(k)=o(k)`$. It also permits whole $k+1$ bit results at every power of two, taking width one elsewhere. No efficient computation of $w$ or effective rate in (1) is required.

## Two unary simulations

For either pair $`(b,v)=(r,w)`$ or $`(a,1)`$, every fixed deterministic oracle transducer on $`1^k`$ using $`2^{O(b(k))}`$ space and returning a finite binary result can have the **prefix** of that result of length
```math
\min\{v(k),\text{result length}\}
```
returned in deterministic time $`2^{O(b(k))}`$ with the same oracle. In particular the simulation returns the complete result whenever it fits, including leading zeros and the empty result. There is a single rule for the storage, valid for every choice of the words starting with zero.

Enumerate triples consisting of a scale, a deterministic oracle machine and a positive integer $`d_e`$, with indices $`e\ge1`$, covering all triples. At $`1^k`$ cap each tape at
```math
t_e(k)=2^{d_e b(k)} .
```
Use the empty result on overrun, malformed output or a repeated configuration before halting. This is an effective finite test once oracle answers on words through length $`t_e(k)`$ are available. In particular a machine may have a genuine bound only at the final oracle. We apply the cap on every provisional oracle as well.

For $`0\le j\lt v(k)`$ store two bits, the presence of position $j$ in the result and the bit there, using zero if absent. Use words
```math
1\,1^e0\,1^k0\,1^j0\,s,\qquad s\in\{0,1\},
```
padded with zeros to length
```math
\lambda(e,k)=2^{(d_e+2^e+5)b(k)}.
```
Here $s$ selects presence or data. These headers parse uniquely, fit the padding even at $k=0$, and are disjoint from the raw words. Every other word starting with one gives zero. The empty word gives zero. Since $`t_e(k)\lt\lambda(e,k)`$, an initial segment by length can always be filled by computing summary answers in increasing length order. This remains true if a machine itself requests previous summaries.

For a given correctly bounded machine, choose its fixed index with a sufficiently large exponent. Query both bits for every $`0\le j\le k`$, using the displayed padding even for positions outside the stored width. Out-of-width positions give zero presence. This recovers the truncated result without evaluating $w$. Computing the exponent, counting off and writing the padded strings, reading all replies and returning the prefix cost $`2^{O_e(b(k))}`$ in total. One routine suffices given the index, with the time constant allowed to depend on it. Converting a decision into one output bit gives the decision version.

Consequently every unary language in nondeterministic $`2^{O(a(k))}`$ time can be decided deterministically in that time. Enumerate the branches of a sufficiently large fixed clock, using $`2^{O(a(k))}`$ space including the choice history, and apply the width-one simulation to the resulting Boolean test. This includes all unary $`\mathrm{NE}`$ languages relative to the oracle. The analogous decision consequence holds at the quadratic scale as well.

## Counting all the shorter bits together

Let $H(R)$ count **all** valid summary addresses of length at most $`2^R`$ across both scales. It is computable by finite enumeration. In particular the leading charge $`2^e`$ bounds the indices, and both scale functions are at least $k+1$. We claim
```math
\liminf_{R\to\infty}\frac{H(R)}R=0 . \qquad (2)
```

For real $x\ge0$ put
```math
F(x)=\sum_{r(k)\le x}w(k)+\#\{k:a(k)\le x\}.
```
The first term is bounded by the sum of the integers through $`\lfloor\sqrt x\rfloor`$ and hence by $x$. The second is at most $x$ and is $o(x)$, since beyond any fixed threshold where $`a(k)\ge C(k+1)`$ it contributes at most $x/C$. Thus $`F(x)\le 2x`$, and $`F(m^2)/m^2`$ tends to zero along an unbounded subsequence by (1).

For a fixed positive integer $J$, count the first $J$ machines by monotonicity and the rest by a geometric tail. Each valid position costs two bits. We obtain
```math
H(R)\le 2\sum_{e\ge1}F(R/2^e)
       \le 2J F(R)+4R\,2^{-J}.
```
Choose $J$ large, then use the subsequence of squares. This proves (2). If the ratio in (1) converges to zero, then $`F(R)=o(R)`$ and $`H(R)=o(R)`$ on the entire sequence.

The count includes lengths that an observer never probes. It also includes every legal recoding of a unary input by padding or changing its machine. An observer with at most $`2^R`$ transitions can exploit an arbitrarily complicated function of the reachable summaries, but the entire assignment still has at most $`2^{H(R)}`$ possibilities. This bound applies jointly to runs on all inputs sharing this clock and oracle. It requires no independence or consistency of the auxiliary bits in the trials.
