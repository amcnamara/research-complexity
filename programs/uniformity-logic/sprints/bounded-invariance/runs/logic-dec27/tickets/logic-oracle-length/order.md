# Why the widths and time scale are chosen first

The [oracle theorem](length.md) fixes a width function $w$ and an exponent scale $a$ before choosing the recursive oracle. Even if we restrict to functions computable in polynomial time on the unary input, neither choice can be postponed universally. Here are two obstructions, each using just the corresponding lower bound. They hold at **any recursive oracle** with that lower bound.

## Delaying a test

Use an effective list of pairs $`(D_e,d_e)`$, $`e\ge1`$, of deterministic oracle programs and positive integer exponents, covering every pair. For a total computable test $`B(e,i)`$ for a defect, define
```math
g(0)=1,\qquad
g(j+1)=g(j)+
\mathbf 1\{\exists i\le j:\ g(i)=g(j)\ \text{and } B(g(j),i)
\ \text{returns true within } j\ \text{steps}\}.
```
A single ordinary program for $B$ takes the two integers as inputs. Its running time may be enormous. To compute $g(k)$ on $`1^k`$, tabulate $g$ up to $k$ and use only the stated bounded simulations. This is polynomial time in $k+1$, since $`1\le g(j)\le j+1`$. The ordinary program for $B$ can use the code of a decider for the recursive oracle. A simulated oracle algorithm inside $B$ is charged according to the original oracle model, separately from the outer step limit on $B$.

Suppose for each fixed $e$ there are defects at unbounded $i$. Then $g$ is unbounded. If it stayed at $e$ eventually, a defect at a sufficiently large $i$ would be recognized after finitely many more steps and raise the value. The function visits every positive integer. Whenever it leaves $e$ there was an actual defect at some $i$ with $`g(i)=e`$.

## One slowly shrinking fraction of output

Let a binary $`\mathrm{NE}^A`$ language have no deterministic quadratic-exponent first-word algorithm with $A$. Let $X(h)$ have exactly $h+1$ bits, a presence bit and the first word, or all zeros for absence. The function $X$ can be computed in deterministic $A$-space $`2^{O(h+1)}`$ by enumerating words and branches.

For fixed $e$ spread $X(h)$ over $e$ consecutive inputs. At length $i$ put
```math
h=\lfloor i/e\rfloor,\qquad t=i\bmod e,\qquad
v_e(i)=\lceil(h+1)/e\rceil .
```
Let $`P_e(i)`$ be chunk $t$, numbered from zero, when $X(h)$ is padded on the right with zeros to exactly $`e\,v_e(i)`$ bits and cut into equal chunks.

Use the defect test that $`D_e(1^i)`$ with $A$ fails to produce $`P_e(i)`$ within $`2^{d_e(i+1)^2}`$ transitions. For each fixed $e$ there are arbitrarily late defects. Otherwise the $e$ calls on lengths $`eh,\ldots,eh+e-1`$ reconstruct $X(h)$ in quadratic-exponent time for all large $h$, and the remaining answers can be hardwired. The test is total computable, including when the candidate program fails to halt.

With the resulting delayed $g$ define
```math
v(k)=v_{g(k)}(k),\qquad Y(k)=P_{g(k)}(k).
```
The width $v$ is computable in polynomial time on $`1^k`$. It lies between one and $k+1$, and
```math
\frac{v(k)}{k+1}\le \frac1{g(k)}+\frac1{k+1}\longrightarrow0 .
```
The function $Y$ is computed in deterministic $A$-space $`2^{O(k+1)}`$ by forming $g(k)$, computing $X(h)$ and taking the indicated chunk. In contrast, every candidate quadratic-exponent algorithm for $Y$ fails. When the schedule leaves index $e$, the tested output at the detected defect is precisely $Y(i)$, since $`g(i)=e`$. A correct algorithm with an asymptotic time bound has some index whose exponent covers **every** length, even the finitely many exceptions. It would pass that test as well.

Thus the shorter-output simulation cannot hold at one such $A$ for **every** polynomial-time computable sublinear width. This uses full outputs fitting the width, without requesting truncation. Even requiring the widths to be nondecreasing does not help. Replace $v(k)$ by its running maximum and pad $Y(k)$ to that length. The maximum is still sublinear, by splitting off a fixed initial segment. The original length is easy to compute for decoding.

## One slowly increasing exponent

Suppose a unary $`U\in\mathrm{NE}^A\setminus\mathrm E^A`$ exists. This time test $`D_e(1^i)`$ against the correct bit of $U$ within $`2^{d_e e(i+1)}`$ steps, again using an ordinary total computation for verification. For fixed $e$ the clock has linear exponent, so there are arbitrarily late defects. Use a new $g$ from these tests and set
```math
a(k)=(k+1)g(k).
```
This is polynomial-time computable in unary, at most $`(k+1)^2`$ and of unbounded, nondecreasing ratio to $k+1$. At the defect discharging index $e$ the clock is exactly $`2^{d_e a(i)}`$. Thus $U$ has no deterministic $A$-algorithm in time $`2^{O(a(k))}`$. Choosing one recursive oracle that works for all such superlinear scales is impossible.

The delaying argument uses the computability of $A$ to determine the defect tests without an oracle in the computation of the rate. It never estimates how long an undecided defect search will take.
