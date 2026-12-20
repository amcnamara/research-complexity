# Two rational certificates for four reports

Seat 4 · `dc-dual` · 20 December 2026 · starting revision `1d82b2d02`

Both experiments below have minimum worst-row TV exactly $1/6$. The second uses all six pairs as states and only pair events to certify the loss. The [working record](README.md) tracks the universal upper bound separately.

## An inequality for every common rule

Choose a distribution $`\pi`$ on states and one event $`T_x`$ per state. Give report $i$ at observation $y$ the score

```math
c_{yi}=\sum_{x:\, i\in T_x}\pi_x A(x,y).
```

For any stochastic matrix $K$,

```math
\begin{aligned}
\max_x \mathrm{TV}(B(x,\cdot),(AK)(x,\cdot))
&\ge \sum_x \pi_x B(x,T_x)-\sum_y\sum_i K(y,i)c_{yi} \\[0pt]
&\ge \sum_x \pi_x B(x,T_x)-\sum_y\max_i c_{yi}.
\end{aligned}
```

The first step averages signed event deficits, each at most half the rowwise absolute sum because the row difference sums to zero. The events are tests of the finished rows. The simulator gets only $y$, so the same row of $K$ multiplies every contribution to its score. This gives the second step by convexity, including for asymmetric rules. In each example use uniform $`\pi`$ and a test that succeeds surely under $B$.

## Opening blank experiment

In the [opening example](README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing), state $x$ has test $`T_x=\{1,2,3,4\}\setminus\{x\}`$. Each reveal has maximum score $`(1/4)(1/3)=1/12`$. Every report on the blank has score $`(3/4)(2/3)=1/2`$. Thus the gap is $`1-4/12-1/2=1/6`$. Using the target row on a reveal and uniform on a blank puts $1/6$ on the forbidden coordinate and $5/18$ on each allowed one, attaining the bound.

## Six pair states

Let $I$ contain four labels. A state $T$ is any two-element subset of $I$. Take $T$ itself as the test. Sensor $B$ reports a uniform member of $T$. Sensor $A$ reveals $T$ with probability $1/2$ and names each excluded label $`j\in I\setminus T`$ with probability $1/4$. Pairs and labels are distinct observation types.

For a singleton question answer yes exactly when the observation is a pair containing that label. For a pair question $S$ answer yes with probability $`\lvert S\cap T\rvert/2`$ on a reveal, and answer yes on a named label precisely when it lies outside $S$. The total yes probability is

```math
\frac{\lvert S\cap T\rvert}{4}
+\frac{\lvert I\setminus(S\cup T)\rvert}{4}
=\frac{\lvert S\cap T\rvert}{2}=B(T,S).
```

Complement the singleton rules for triples and use constants for the empty and full sets. This checks the promise.

Each revealed pair has maximum score $1/12$. At a named label $j$ the score of $j$ is zero. Each other report belongs to exactly two pairs avoiding $j$, giving score $`2(1/6)(1/4)=1/12`$. Thus all ten observations together give at most $10/12$, proving the gap $1/6$.

On a revealed pair output a uniform member. On a named label $j$ output a uniform member of $`I\setminus\{j\}`$. Each target label receives $`1/4+2/12=5/12`$, and each excluded label receives $1/12$. Every row therefore attains TV $1/6$.

## Evidence and scope

Run `python3.13 -B metrics/decision-comparison/dc-dual.py` from the repository root. The [exact checker](dc-dual.py) verifies 64 and 96 state-event identities, respectively, computes all 20 and 40 scores, and checks the attaining rules by both TV formulas. These are author checks. The extension from score maxima to arbitrary randomized rules is the handwritten inequality above.

The [opening record](README.md#the-question) cites Bertschinger and Rauh, Proposition 9 and Example 18, for the binary comparison and related three-state construction. See the sprint priority review for further comparisons. No priority claim or change to class obligations is made here.
