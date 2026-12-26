# Sampling a Poisson count using only clicks

MIX · cr-click · candidate hand proof · one virtual observation

In a fixed-duration experiment let a nonempty requested pool $A$ have unknown intensities $`0\le q_i\le1`$, total $`\mu=\sum_{i\in A}q_i`$. A query on any subpool $S$ returns the indicator of a positive fresh Poisson count, with zero probability $`\exp(-\sum_{i\in S}q_i)`$. Independent coins are free. A complement may also be observed at no extra charge. We can ignore it. In the oscillator all requested pools are proper, so every nonempty subset is also legal. Treat an empty subset as a known zero.

**Claim.** With adaptive subpool selection we can draw an exact $`\mathrm{Pois}(\mu)`$ variate, without knowing any of the intensities, in expected $`O(1+\mu)`$ queries. For a single requested count this is sharp up to absolute factors at every intensity vector in the unrestricted box above. With access to just the same scalar click repeatedly, the sharp expected cost on the unbounded scalar family is $`e^\mu`$.

## One fixed pool

Let $`z=1-e^{-\mu}`$. Repeat the identical query until the first zero. Let $K$ be the number of clicks before it. Draw a uniform permutation on $K$ symbols and return its number of cycles. Equivalently at click $j$ add an independent $`\mathrm{Ber}(1/j)`$ to the output. Insert label $j$ into its own cycle or immediately after one of the $`j-1`$ old labels, with all $j$ choices equiprobable. Deleting $j$ uniquely reverses the operation, so this produces the uniform permutation.

This is [Shepp and Lloyd, Section 2, equations (1)–(2) and the conditional law on p. 341](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Ordered-cycle-lengths-in-a-random-permutation.pdf#page=3), [journal record](https://doi.org/10.1090/S0002-9947-1966-0195117-8), read in the sampling direction. Indeed a finitely supported sequence of cycle counts $`(a_j)`$ with $`\sum j a_j=k`$ has probability

```math
 (1-z)z^k \prod_{j\ge1}\frac{1}{j^{a_j}a_j!}
 =\prod_{j\ge1}\exp(-z^j/j)\frac{(z^j/j)^{a_j}}{a_j!}.
```

The permutation factor removes rotations within cycles and permutations of equally long cycles. Since $`\sum_{j\ge1} z^j/j=-\log(1-z)=\mu`$, these independent Poisson counts have a finite Poisson sum of mean $`\mu`$. At $`\mu=0`$ the permutation is empty. The expected number of queries including the zero is $`1/(1-z)=e^\mu`$.

There is a matching obstruction when the only oracle is that scalar bit and the same simulator must be exact at every finite $`\mu\ge0`$. Any positive tape probability of stopping after $k$ consecutive clicks and returning a fixed integer $j$ would lower bound its output probability by that constant times $`z^k`$. This is impossible as $`\mu\to\infty`$. Take the union over $`k,j`$. Every exact algorithm must wait for at least one zero almost surely. This proof uses the unbounded family. A fixed finite oscillator has a bounded range.

## Learning how finely to split

At scales $`m=1,2,4,\ldots`$ draw six independent subpools by keeping each site independently with probability $`1/m`$. Test each with a fresh query. Stop at the first scale with six zeros, denoted $M$. Discard those data except for $M$. Independently assign every site of $A$ uniformly to one of $M$ bins. Run the fixed-pool sampler on each nonempty bin using fresh coins and shots and **sum** the results. Conditional on the entire preliminary history and assignments, this is exactly the desired Poisson law by additivity. No learned approximation to $`\mu`$ enters the output.

On reaching scale $m$, the chance of a single zero is

```math
 \prod_{i\in A}\left(1-\frac{1-e^{-q_i}}m\right)\le e^{-\mu/(2m)} .
```

Here $`1-e^{-q}\ge q/2`$ for $`0\le q\le1`$. The failure probability for the six tests is at most $`6\mu/m`$ by a union bound and $`1-e^{-q}\le q`$. Thus $`\Pr(M=m)\le e^{-3\mu/m}`$. Starting at the smallest dyadic $`m_*\ge24(1+\mu)`$, each further scale is reached with probability at most one quarter **conditional on reaching the previous scale**. This proves almost sure termination and $`\mathbb E M=O(1+\mu)`$ by geometric summation. The number of preliminary queries is at most $`6(1+\log_2 M)`$.

Conditional on $`M=m`$, one bin has expected exponentiated intensity

```math
 \prod_{i\in A}\left(1+\frac{e^{q_i}-1}{m}\right)\le e^{2\mu/m}.
```

This uses $`e^q-1\le2q`$ on the same interval. The bins need not be independent. For $`m\le m_*`$, multiplying the total expected cost by the stopping probability bounds its contribution by

```math
 m e^{2\mu/m} e^{-3\mu/m}=m e^{-\mu/m}\le m . \qquad (1)
```

These terms sum to at most $`2m_*`$. Above this range the exponential factor in the work bound is uniformly bounded, so the remaining contribution is $`O(\mathbb E M)`$. In particular an early stop at a dangerously small scale is already priced. Using independent assignments after choosing the scale is important.

## Sequential composition

For a virtual count policy let $`\mathcal U_j`$ be the subset of its two counts used at shot $j$, chosen before that response. Simulate each requested side independently, skipping the other side. If both are used, both simulations are charged. Reveal only the resulting virtual counts to the policy. Conditional on its virtual past, its decisions, fresh randomness and stopping have exactly the full-count distribution, by induction at finite horizons. Keep the partition hidden until the corresponding virtual disclosure. The intermediate repetitions have no access to future decisions. For **each stage separately**, its expected real duration is at most

```math
 C\,\mathbb E_{\rm full}\sum_{j\in\mathrm{stage}} t_j
       \left(1+\sum_{A\in\mathcal U_j}\mu_{j,A}\right). \qquad (2)
```

Use conditional expectation given each request, then nonnegative summation. This controls even a data-dependent number of requests. The implementation can use additional feedback inside a request, allowed in this ticket. There is no blanket bounded-cost simulation of arbitrary full readouts. Conversely a full count can always be thresholded with no increase in duration.

## Cost of a single exact conversion

Suppose the simulator works uniformly on the box, including the zero vector. For $`\mu\ge1`$ compare the given input to one multiplying all intensities in $A$ by $`1-\delta`$, with $`\delta=1/(8\sqrt\mu)`$. The resulting count must have a mean differing by $`\sqrt\mu/8`$. The two target probabilities have TV bounded away from zero, since the affinity of Poisson laws of means $`\mu,\nu`$ is $`\exp(-(\sqrt\mu-\sqrt\nu)^2/2)`$ by direct summation, and TV is at least one minus affinity.

For any queried pool, even one straddling $A$, its intensities $`a,b`$ in the two worlds satisfy $`|a-b|\le\delta a`$. Write $`C_a`$ for the click law. When $`a\gt0`$ the KL is bounded by the binary chi-square divergence,

```math
 D(C_a\Vert C_b)
 \le\frac{(e^{-a}-e^{-b})^2 e^b}{1-e^{-b}}
 \le \frac{\delta^2 a^2 e^{-5a/8}}{1-e^{-7a/8}}
 \le C\delta^2 . \qquad (3)
```

Use the mean value theorem and $`7a/8\le b\le9a/8`$. The multiplier of $`\delta^2`$ is bounded at zero and infinity. At zero the laws agree. Both sides of a bipartition together cost at most twice this bound. At any finite truncation the sequential KL chain rule, conditioning on the independent tape, charges at most $`2C\delta^2`$ times the expected number of queries on the **given** input. Use a distinct unfinished symbol, apply Pinsker, and pass to the limit by almost sure termination on both inputs. This proves a pointwise $`\Omega(\mu)`$ lower bound. For small $`\mu`$ the probability of making at least one query is independent of the input. It is at least $`1-e^{-1}`$ by comparing the all-zero vector and one unit site inside $A$. Together these give $`\Theta(1+\mu)`$.

For the oscillator at a **fixed** duration the large-mean argument also stays physical. In $A$ at least half the intensity belongs either to sites of efficiency at most $`5/8`$ or to the remaining sites. In the first case increase those efficiencies by the factor $`1+\delta`$, in the second decrease them by $`1-\delta`$. The endpoints are admissible, (3) still holds and the gap is at least $`\sqrt\mu/16`$. This local argument concerns a fresh request without prior data. It does not add separate lower bounds across requests or restrict the policy used to solve the partition task.
