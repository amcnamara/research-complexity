# The price of the cell bound

Use the [oracle and machine conventions](separation.md) of the separation. There are two further conclusions. One concerns the degree paid by the restricted inspector on that oracle. The other gives the exact cost of translating an unrestricted question to a fixed finite set of restricted descriptions, with all unary writes charged.

## One machine forces growing polynomial degrees

Let $J$ be **any one** deterministic inspector correct for $`S^A`$ on every description. There is a single underlying machine $D$, depending on $J$, with no accepting run relative to $A$, such that for **each** integer $`c\ge 1`$ and all sufficiently large $j$ the running time satisfies

```math
T_J(D,c,2^j-2)=\Omega_{J,c}\big(2^{j\sqrt c}\big).
```

For $c=1$ the linear lower bound holds at all sufficiently large unary bounds. Thus the exponent $`\sqrt c`$ in the restricted upper bound is attained on a specified subsequence. No common polynomial degree works even when the only description field allowed to vary on this family is $c$.

**A one-sided consequence of the construction.** Recall that $`I_i`$ is tested on $`(M_i,1,m+1)`$ with budget $`2^{K(m)}-1`$. Suppose only that whenever this program returns no within budget on these inputs, the unrestricted answer is indeed no. Then $`M_i`$ has no accepting run, and for all sufficiently large $m$ the program cannot return no within budget. In fact every mark in column $i$ would contradict the supposition by replay, and every timely negative at an active length would cause a mark. This is the precise hypothesis of `SpaceDiagonal.separation` in [Space.lean](Space.lean). The program can be partial and may behave arbitrarily on unrelated inputs.

**Allow waiting.** Transform $M$ to $`D(M)`$ by replacing each accepting state by a holding state that may wait or accept, without moving, writing or querying. No other state can accept. All tapes remain in place during the wait. An acceptance by $M$ at time $`t\le m+1`$ can therefore be made an acceptance by $`D(M)`$ at any time $`N\ge m+2`$, with at most $m+2$ visited cells per tape. Consequently, for every oracle $X$,

```math
N\ge m+2,\quad c\,\ell(N)^2\ge m+2
\quad\Longrightarrow\quad
U^X(M,1,m+1)\ \Longrightarrow\ S^X(D(M),c,N).
```

The $m+2$ covers the initial cell and every move. Waiting exploits the test at the **actual** accepting time. The converse for this pair of bounds is unnecessary. An accepting run of $`D(M)`$ at any time does require an accepting run of $M$ at some time.

**One program for all coefficients.** Compile the following deterministic partial inspector $I$ from $J$. On the relevant input with positive bound $m+1$, set $`k=K(m)`$. Choose a fixed overhead allowance $d$ as below. For $`1\le c\le k-d`$, in increasing order, allow $J$ at most $`B_c=2^{k-d-c}`$ transitions on the description $`(D(M),c)`$.

* For $c=1$, simulate an endless unary input. Any finite negative computation also occurs on all long enough finite unary inputs. Some such length satisfies both waiting inequalities.
* For $`c\ge 2`$, let $j$ be the least positive integer with $`cj^2\ge m+2`$. Use $`N=2^j-2`$, so $`\ell(N)=j`$. Skip this test if $`N\lt m+2`$.

Return no on the first timely negative. If none occurs, continue idling. On irrelevant or malformed inputs the program can idle. Every negative is sound for unrestricted acceptance by the waiting implication. The endless tape can be simulated by supplying a one at each new cell reached, preserving the ordinary left end. A finite run sees exactly the same tape as on any sufficiently long finite input.

For each fixed $M$, all the tests up to the first negative, including the final report if any, fit in $`2^k-1`$ transitions for large $m$. Here are the costs.

* Use one compiled copy of $J$ and reuse its tapes sequentially. Each simulated step, including each actual query write, costs constant time apart from the clock. An expiring binary counter costs $`O(k+B_c)`$ in total by the geometric sum of carry lengths. On a timeout a pending query can be issued and its answer ignored to reset the query tape. Rewinding and cleaning other tapes costs at most linear time in the input supplied and the simulated steps.
* Besides polynomial work in $m$ for fixed $M$, preparing all finite unary inputs costs $`O(k2^{k/\sqrt{2}+2})`$, since $`m\le k^2`$ and $`c\ge2`$ in these tests. This is $`o(2^k)`$. Supplying the endless input uses only the simulated steps.
* The remaining time is bounded by $`a\sum_c B_c\lt a2^{k-d}`$ for a fixed simulation constant $a$. The allowance $d$ affects only clock initialization and the loop limit. Take $`2^d\gt 2a`$. No estimate on the running time of $J$ is used.

Take the index $i$ of this **single** program and set $`D=D(M_i)`$. The one-sided consequence now gives an empty column and forbids every timely negative from $I$ for large $m$. Thus $J$ answers no on every finite input in this family. For $c=1$, if it ever answered without seeing the right end of the unary word, that same negative would be seen on the endless tape once $`B_1`$ grew large enough. Hence it has to traverse the unary word.

For each fixed $`c\ge2`$ take $`m=cj^2-2`$ and let $j$ grow. This very $j$ is selected, $`N\ge m+2`$ eventually, and $`c\le k-d`$ eventually. The test must exceed $`B_c`$ transitions or it would report a timely negative. Since $`k=\lceil\sqrt{cj^2-2}\rceil=j\sqrt c+O(1)`$, this proves the claimed bound. The program keeps the same index across all these choices.

## How much unary padding is necessary?

Fix an integer $`C\ge 1`$. Allow a deterministic reduction to query $X$ directly and to ask $`S^X`$ questions, with every call charged for its full description and unary bound. For each fixed input description require that the restricted calls use only a fixed finite set of descriptions, with coefficients at most $C$. The set need not be supplied or effectively bounded. This condition allows substitution of a polynomial-per-description algorithm. It is a condition on this **translation question** only. The original inspectors have no such restriction.

* For every $X$ one call suffices to decide $`U^X`$ in reduction time $`O_{M,C,c}(2^{\sqrt{n/C}})`$, with one output description independent of $n$ and $X$.
* For $X=A$ every such uniform correct reduction costs $`\Omega(2^{\sqrt{n/C}})`$ for all sufficiently large $n$ on some one fixed input description, even with adaptive calls.

### The clock for the upper bound

For fixed $C$ choose a large integer offset $h$. Build a blank machine $`P_C(M)`$ that simulates $M$ on its own tapes and runs a deterministic timer on separate tapes. At simulated time $s$, starting with $s=0$, compute the least positive integer $`k_s`$ satisfying

```math
Ck_s^2\ge s+h.
```

At $s=0$ and whenever this integer increases, perform one delay of at least $`2^{k_s}`$ and at most a constant times $`2^{k_s}`$ transitions. A counter running through every bit string of length $`k_s`$ with the head returning to the low end after a carry does this. The carry lengths sum to $`O(2^{k_s})`$. All other work per simulated step, including computing $`k_s`$ and preparing the counter, takes polynomial time in $s+h$.

Here are implementation details relevant to the bounds.

1. The timer keeps $s+h$ in binary, with the initial string for $h$ written by fixed control states. It can increment a trial integer until its square times $C$ reaches the target. Binary addition, repeated addition for multiplication, comparison, and counter initialization use a fixed number of tapes with $`O_C(1+\log_2(s+h+1))`$ cells each apart from the delay counter. The latter uses $`k_s+O(1)`$ cells. All tapes are reused from their left ends. With an implementation independent of $h$ apart from initialization, choose $h$ so that these cell bounds are at most $s+h$ for every $s$. This is possible effectively since the bounds grow sublinearly in $s+h$.
2. Each simulated transition, including a query or a write, is a single ordinary transition. During the timer the simulated heads stay put and the query tape is untouched, even between two bit writes. The finite control remembers the simulated state. After each timer block, including the initial block, use one transition to announce the saved halting result or proceed to the next simulated step. This keeps the schedule independent of choices and oracle answers. Initial acceptance and rejection use the same convention.

Let $`F_C(s)`$ be the time of the announcement for a run first halting at simulated time $s$. It is strictly increasing, including between adjacent steps with the same $`k_s`$. The delay for the current integer has already occurred by that announcement. The simulated tapes have visited at most $s+1$ cells each, and the timer has used at most $s+h$ per tape. Thus

```math
2^{k_s}\le F_C(s),\qquad
C\,\ell(F_C(s))^2\ge Ck_s^2\ge s+h.
```

Every accepting run therefore qualifies at its actual accepting time. Conversely the wrapper accepts only after a simulated acceptance. Strict increase gives, for **all** $X$,

```math
U^X(M,c,n)\quad\Longleftrightarrow\quad
S^X(P_C(M),C,F_C(n)).
```

Each delay occurs only once for its integer value. Their sum is $`O(2^{k_n})`$ by the geometric series, even across a long interval where $`k_s`$ is constant. The extra polynomial in $n+h$ is absorbed for fixed $C,h$. Since $`k_n=\sqrt{n/C}+O_C(1)`$, the total is $`O_C(2^{\sqrt{n/C}})`$. To generate the exact unary bound, run the deterministic schedule for $n$ dummy steps, including the initial block, and append one symbol per scheduled transition. No oracle answers are needed. The mapping pays for the output and never receives a time degree.

In particular, over **any** $X$, a polynomial-per-description inspector for the restricted test yields a $`2^{O_{M,c}(\sqrt{n+1})}`$ unrestricted inspector by taking $C=1$. Its leading exponent constant may depend on the restricted inspector's degree.

### The lower bound by substitution

At $A$, replace each restricted call by the one-query algorithm of the [separation](separation.md). For a fixed input description its finite set of target descriptions admits a common multiplicative constant. The replacing algorithm is uniform and needs no list of those descriptions. If $W$ is the reduction time, and $`N_r`$ the unary bounds of its restricted calls, the resulting deterministic inspector uses time

```math
O\!\left(W+1+\sum_r (N_r+2)^{\sqrt C}\right)
=O\!\left((W+1)^{\sqrt C}\right).
```

Indeed $`\sum_r(N_r+2)=O(W+1)`$ by the writing charge and $`\sqrt C\ge1`$. Call tapes can be reset in linear time in their use. If a direct query is partially written during another call, buffer it and copy it once on issue. This costs at most linear time in its charged writes. Adaptivity preserves the bound because all replies are exact on the same $A$.

The unrestricted lower bound on the resulting inspector gives one fixed description where $`(W+1)^{\sqrt C}=\Omega(2^{\sqrt{n-1}})`$ for every large $n$. Taking the fixed root proves the asserted cost. In particular, polynomially many adaptive calls with a polynomial total writing and computation budget cannot bridge the two tests in this model.

A general polynomial-per-description bound provides no uniform constant on infinitely many target descriptions. The finite-set hypothesis explains exactly where that substitution argument would stop. The separation itself requires no assumption on the form of an inspector's queries.
