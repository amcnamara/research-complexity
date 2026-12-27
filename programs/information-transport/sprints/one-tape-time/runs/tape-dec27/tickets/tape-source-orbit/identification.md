# How much can identification explain?

Use the [same hidden transformations and tests](trade.md). Let $`\rho`$ be the maximum probability of acceptance by the deadline over **fixed** words outside $Y$. These restrictions concern the observations and their later uses. No part of a preliminary pass, pause, query, transfer of state, input drain or final decision is excluded from the machine clock.

## A causal prefix with a variable stopping time

Use the three single shears with one common target and three possible controlling bits. Allow the first phase to run adaptively. Call a schedule late if the first phase **observes** more than the first $`W=nD`$ input bits before handing over, counting a visible symbol even during a pause. Termination without a handover can be treated as handover to a constant decision. On a deadline, use only observations by the deadline. The event of observing the next bit in this phase is common to all three parents and all their hybrids. Until such an observation the histories agree by causality. A switch to the second phase decided using that next symbol already counts as an observation in the first.

On early schedules require the [one-branch condition](trade.md#the-restriction) for acceptance by the deadline, after arbitrary processing of the common prefix. Place **no** restriction on the later decision on late schedules. For some fixed parent the probability of accepting on a late schedule is at least

```math
1/4-3\rho .
\qquad (4)
```

To see this, write $A$ for the number of accepted parents, $G$ for that number on late schedules and zero otherwise, and $C$ for the number of ordered pairs of distinct accepted parents on early schedules and zero otherwise. Pointwise

```math
6A\le6+3C+4G.
```

On early schedules this follows from $`C\ge 2(A-1)`$. On late ones it follows from $`A\le3`$ and $`G=A`$. Each ordered pair contributes at most $`2\rho`$ in expectation by the two complementary NO words in [the proof of (2)](trade.md#two-complementary-no-words-per-pair). Use $`\mathbb E A\ge3/2`$ and $`\mathbb E C\le12\rho`$ and divide the resulting bound on $`\mathbb E G`$ by three. This proves (4).

**The subsequent decision also costs time.** For each parent, fix its first $`N-H-1`$ bits. The $`2^{H+1}`$ completions include a NO word. Acceptance on that parent while observing at most this many bits implies acceptance on the chosen completion under the same schedule. Such acceptance has probability at most $`\rho`$. Consequently on the **same parent** from (4), with probability at least $`1/4-4\rho`$ all of the following hold on a single run.

* It accepts by the deadline.
* The initial phase sees $`J\gt W`$ distinct input bits.
* The two phases together see at least $`N-H`$ distinct bits.

The first phase costs at least $J$ steps. The second costs at least $`\max(0,N-H-J)`$ more. These minima already count the input steps. Extra work during pauses and any required marker or final step still has to fit. A claimed additive lower bound of $`W+N-H`$ from this accounting would count part of the prefix twice.

Choose $D$ as the largest power of two at most $`M/(8(H+2))`$ when this is at least two. Then $`W\gt N/(16(H+2))`$. The bound applies when the early branch windows fit this width. It forces initial access of order $`N/H`$ with constant probability at small error. In particular a short prefix cannot simply be charged a guessed transformation and then treated as informed. This result is consistent with a linear total clock.

[Handover.lean](Handover.lean) verifies (4) and the same-run probability from the early-pair and short-read caps. Causality, the completion count and the time interpretation above are by hand. After [the other modules](trade.md#formal-scope), run `lean -j2 -t0 -DwarningAsError=true -o Handover.olean Handover.lean` in the same scratch environment. The two axiom queries returned only `propext`, `Classical.choice` and `Quot.sound`.

## Adaptive observations before choosing the local tests

There is another way to account for first-phase information. Even grant arbitrary positions for queries of entire windows of at most $W$ bits, one response per query. The next location, query function and stopping rule on a fixed schedule may depend on all previous replies. Once queries stop, the transcript selects a branch with arbitrary local conditions and a threshold as in [the finite bound](trade.md#finite-bound). It may reuse all replies. An actual one-way computation in this class must pay for the movements, pauses, responses and subsequent decision. The observation bound below grants each window table and the choice of positions for free.

Use one branch per terminal transcript reached by at least one accepted parent. Append the requirement of getting each prescribed reply to its local conditions. The specified replies force exactly that path by induction on the query number. Thus a hybrid satisfying these conditions really reaches that leaf. The branch count includes the identification phase, even if its record is erased before the decision. A variable schedule of coin reads can be included when it is fixed by the transcript. A hidden dependence of the later test on other observations would break this reduction.

Take all $`2^a`$ matrices with **one** target bit and $a$ tag bits in (1). On these donors one queried interval meets at most two consecutive cells. In a given cell the changed bit is the same shift added to every row. There are at most four possible views under a fixed query, even if the response is the entire window. Hence $k$ preliminary queries give at most $`4^k`$ donor transcripts per schedule. The later single threshold can be arbitrary within the stated restrictions.

If $`2k+2\le a`$, use $`q=4^k`$ and $`L=4q`$ of these donors in (2). This forces

```math
\rho\ \ge\ 1/(16\cdot4^k-4).
\qquad (5)
```

For $`D=2R`$ as in [the preceding comparison](trade.md#single-shear-with-unknown-position), take $`S=\lfloor N^\mu\rfloor`$, $`0\lt\mu\lt1/2`$, and $`a=\lfloor\gamma n\rfloor`$ with $`0\lt\gamma\lt1-2\mu`$. Indeed $`D=O(S/n)`$, $`m=\Omega(N^{1-\gamma}/S)`$ and $`H=O(nS)`$, so (1) holds eventually. A cap $`\rho=N^{-\omega(1)}`$ then requires a worst-case query count $`\Omega(n)`$, since $`4^k\le 2^a\le N`$ in the contrary range. Several later alternative branches per transcript multiply the branch count accordingly.

## Variable records and the loss from forgetting them

The following entropy calculation concerns the **record defining a valid branch**. It does not assert that a final work-tape configuration must contain the record. Take all $`L=2^{at}`$ transformations, a uniform parent independent of the schedule, and average completeness $`\alpha\ge1/2`$. For each accepting parent and schedule choose one accepting branch deterministically. Write $`u_{\omega b}`$ for the fraction of all parents assigned to branch $b$ at schedule $`\omega`$, and $`a_\omega=\sum_b u_{\omega b}`$. Allow the number of branches to vary.

Two independent parent draws on the **same** schedule are both assigned to the same branch with probability

```math
C_*=\mathbb E_\omega\sum_b u_{\omega b}^2
\ \le\ \frac{\alpha}{L}+2\rho(1-1/L).
\qquad (6)
```

The diagonal contributes $`\alpha/L`$. For every two different parents use the fixed two-hybrid argument. The choice of branch may change with the coins, while the two NO words still do not.

Let $`B_*`$ be the chosen label and $E$ be acceptance. Write $`h_*=\mathrm{H}(B_*\mid\omega,E)`$ in bits under conditioning on acceptance. Under this conditional law the mean of $`u_{\omega B_*}`$ is $`C_*/\alpha`$. Also

```math
\mathbb E[-\log_2 u_{\omega B_*}\mid E]
=h_*+\mathbb E[-\log_2 a_\omega\mid E]
\le h_*-\log_2\alpha .
```

Only positive masses are sampled. The inequality follows from convexity of $`x\log_2 x`$ with value zero at zero, since conditioning weights schedules by $`a_\omega/\alpha`$. Convexity of the negative logarithm now gives $`C_*\ge\alpha^2 2^{-h_*}`$. Consequently

```math
h_*\ \ge\ \log_2\frac{\alpha^2}{\alpha/L+2\rho(1-1/L)}
\ \ge\ \log_2\frac1{2/L+8\rho}.
\qquad (7)
```

For the same $a$ as above, take all $`t=d-a`$ outside bits as targets. Then $`\log_2 L=\Theta(n^2)`$. A superpolynomially small cap requires $`\omega(n)`$ conditional bits. This applies to the mean length on accepting draws of any prefix-free binary encoding of the branch available given the schedule. Indeed, for each schedule with positive acceptance, Kraft's bound gives $`\sum_b 2^{-\ell_b}\le1`$. With conditional probabilities $`p_b`$ on the supported labels, concavity of the logarithm gives $`\sum_b p_b\log_2(2^{-\ell_b}/p_b)\le0`$, yielding the length bound.

For example, if all subsequent dependence on the initial phase can be accounted for by a label with at most $N$ states, polynomially many time and head positions and $`O(n)`$ additional bits **and** fixing that label is certified by local conditions, its entropy is $`O(n)`$. It cannot suffice here. A short final state can have a nonlocal preimage. Its name alone need not give such a branch. In particular arbitrary contents of a work tape, or a global equality imposed on two running totals, are outside this inference.
