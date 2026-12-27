# What length makes an ordinary separation relevant?

Use [the same branch test](short.md#exact-models-and-claim) with query ceiling $`c q(t)`$ and restricted ordinary ceiling $`cL(t)^2`$. In this comparison $q$ is nonnegative and polynomial-time computable on unary inputs unless otherwise specified. Say that a **separation** occurs if the restricted problem has an exact polynomial-per-description inspector and the unrestricted problem has none at the same recursive oracle.

| Query function | Conclusion |
|---|---|
| $`q=O(L)`$ | A separation would imply ordinary $`\mathrm P\ne\mathrm{NP}`$. In fact failure of unrestricted inspection alone suffices. |
| $`q=L`$ | A separation would also put an explicit ordinary language in $`\mathrm{NP}`$ outside nondeterministic simultaneous polynomial time and squared-logarithmic space. |
| $`q/L`$ unbounded | For every such fixed $q$ there is a recursive oracle giving a separation, with no ordinary separation premise. The construction works even for merely total computable $q$. |
| $`q=L^2`$ | At the constructed oracle, the upper and infinitely often lower bounds agree in order of the logarithm of unrestricted inspection time on fixed descriptions. |

Thus the common squared-logarithmic cap is on the side admitting a separation. For instance the shorter $`q(t)=L(t)\lceil\log_2(L(t)+1)\rceil`$ still works. A ratio unbounded only on rare spikes also suffices. The result does not decide whether a logarithmic separation exists.

## Logarithmic queries can be tabulated

Given $`(M,c,1^n)`$, compute
```math
b=\max_{0\le t\le n}\min\{t,cq(t)\}.
```
When $`q=O(L)`$, the list of all words of length at most $b$ has $`2^{b+1}-1`$ entries, polynomial in $n+2$ for fixed $c$. Write each word and record its answer in length-lexicographic order, including the empty word.

Consider the ordinary language of descriptions, unary horizons, a bound $b$ and a full binary table of that length for which there exists an unrestricted qualifying branch using the table. Verify formatting, including the formula for $b$. If the table is too short, reject before any large enumeration. This language belongs to ordinary $`\mathrm{NP}`$. Guess the final time and branch, check every charged step, use explicit lookups for replies and enforce the final ceiling on submitted and unfinished words. The verification time is polynomial in the total explicit input length, uniformly even for binary $c$, since arithmetic can be clamped at the unary horizon.

If ordinary $P=NP$, run the polynomial algorithm for this language on the generated input. This gives a single exact unrestricted inspector at **every** oracle with the allowed per-description time. In contrast, at the squared-logarithmic cap a full table may already have $`2^{\Theta_c(L(n)^2)}`$ entries.

## A second logarithmic control using the restricted inspector

Take $`q=L`$. Suppose just the explicit-table language above has an ordinary nondeterministic algorithm running simultaneously in polynomial time and $`O(\log^2(N+2))`$ work space on input length $N$, with a read-only input. Here the table is part of the input. Then at every oracle the restricted inspector implies an unrestricted one.

For fixed $M,c$, compile a new blank source, independently of the inspection bound. It guesses a nonnegative horizon $m$ in canonical binary, then simulates this ordinary algorithm on the **virtual** explicit input for $m$.

* The header consists of fixed data and fields determined by $m$, including unary $m$ and $`b=\min\{m,cL(m)\}`$. Track the input-head position in binary. The input length is polynomial in $m+2$ for fixed $M,c$.
* At an input position for a table bit, subtract the known header length. For the zero-based offset $j$ in the table, remove the leading one from the binary representation of $j+1$ to obtain the word. Emit the word at the charged rate, take the reply and use the resulting input bit. No other external data are needed. The writing can be deterministic.
* These operations, including binary arithmetic and repeated lookups, give polynomial time and $`O_{M,c}(L(m)^2)`$ ordinary cells on a successful branch. Each query has length at most $`c L(m)`$. The simulator can use explicit polynomial time and space bounds for the fixed ordinary algorithm. Once those constants are fixed, upper estimates on the polynomial degree and coefficients of the simulation are computable in $M,c$.

A clock is needed because the guessed $m$ must be compared to the actual requested horizon $n$. On a successful simulation wait for approximately $`H(m)=(m+2)^d`$ more steps, using the [low-bit-first binary countdown](https://github.com/amcnamara/research-complexity/blob/240b597d0004d813c5aa9a34b9cf795c10149170/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-packing/realization.md#paying-for-an-actual-wait). On $`v=\lfloor H(m)/4\rfloor`$ in $w$ bits its cost is $`4v-2\mathrm{popcount}(v)+w+1`$, within $w+3$ of $H(m)$. Binary setup costs a fixed polynomial in $L(m)$ with constants depending on $d$. The additional space is $`O_d(L(m))`$, including intermediate products.

Choose a computable $a$ bounding the simulation degree and the setup degree in $m+2$, allowing e.g. ordinary quadratic bit scans per multiplication of the fixed number of factors. Take $d=a+3$. Every acceptance on guess $m$ is at time $t$ with
```math
|t-H(m)|\le C(m+2)^a
```
for some computable $C$ depending on the description. By enlarging constants if needed, the new source can ensure $`t\ge m`$ on every successful guess, for example by a preliminary counted loop of $m$ steps or more in binary. Include its cost in $a,C$. A computable new coefficient $c'$ covers both query and ordinary cells at the actual $t$, since $`L(t)\ge L(m)`$.

Ask the restricted inspector on this one fixed description at
```math
Q(n)=\left\lfloor \frac{H(n)+H(n+1)}{2}\right\rfloor .
```
For all sufficiently large $n$ the half gap exceeds $`C(n+3)^a+1`$ since the difference of powers is at least $`(n+2)^{a+2}`$. A threshold is computable, for example by using $`(n+3)^a\le 2^a(n+2)^a`$. Successful guesses $`m\le n`$ finish by $Q(n)$, and for $`m\gt n`$ the same gap at $m-1$ gives $`t\gt Q(m-1)\ge Q(n)`$. If the original bit is yes then $m=n$ works. Any successful $`m\le n`$ implies the original bit by monotonicity of bounded existence with actual-time tests. Use exact finite search for the computably bounded initial prefix.

All call preparation and the unary $Q(n)$ cost polynomial time on the slice. No exponent of the restricted inspector has to be computed. This proves the second control, which uses a hypothesis about a particular table language, independently of the first control.

## Why the ordinary implications stop

The [construction](short.md#the-graph-blocks) works with **any** fixed recursive $Z$ at addresses $00z$. Take $Z$ polynomial-space complete under ordinary polynomial-time reductions. Then $`\mathrm P^Z=\mathrm{NP}^Z`$, as in [Baker, Gill and Solovay, Theorem 1](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=4). Both are contained in polynomial space by direct simulation and polynomial-space nondeterminism elimination. Polynomial space reduces back to $Z$. The two inspection problems still separate when the additional graph and summary words are present. All roles have access to the same combined set.

Thus an inference from the squared-logarithmic example to an ordinary separation cannot hold uniformly with such a common relativized background. The [hard unary language](workspace.md#a-uniform-unary-consequence) does separate the two polynomial classes at the **combined** oracle. There is no logical independence claim about the unrelativized classes.

At the other end, the [old uncapped construction](https://github.com/amcnamara/research-complexity/blob/fbc9567621a0235acbf5a324fdf031fac45f57eb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-write/write.md#raw-words-and-coded-answers) used two matching halves of one long word. A word within $`cL(t)^2`$ fits on one ordinary tape at final time $t$. That old local obstruction disappears. In the present proof each individual graph word fits too. The lower bound comes from the need to keep enough vertices consistent across many different pairs while preserving all negative probes.
