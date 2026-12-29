# Nonmonotone schedules with correlated tests

The [single-boundary protocol](checkpoints.md) uses agreement of the earlier prefix. Here we drop monotonicity. Consider bits $`E_0=1,E_1,\ldots,E_p,E_{p+1}=0`$. It suffices to find any $j$ with $`E_j=1,E_{j+1}=0`$. In the [two-edge realization](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md) this gives a genuine endpoint. Return its public colour. All nonzero endpoints must agree on a promised input, and no bit is required on mixed inputs.

Assume a public sequence of predicates on hidden data. Both parties can evaluate a chosen predicate by a deterministic protocol at cost at most $c$ bits, including the reply. Computation of the next index must use only public information or paid messages. For equality of two locally generated $m$-bit vectors, $`c=m+1`$ suffices. No independence, ordering property or bound on the number of changes is required.

## Removing repetitions

On a current set of possible data, labels which compute the same predicate may be identified. Consider an interval with true left and false right values. From the current label take its **last** occurrence in the interval. If it is the final position, stop. Otherwise retain the original edge from that occurrence to the next index, advance there and repeat. Consecutive retained edges have equal values at their touching ends on every remaining input. The path has distinct labels and has length at most the number of available predicates minus one.

Binary search by path ordinal locates an original edge from one to zero, in at most $`\lceil\log_2 q\rceil`$ tests for $q$ retained edges. At a midpoint of unknown value, a one keeps the right subpath, a zero the left. The labels may have appeared at positions of different parity. Keep the **original edge index** to determine the answer. No parity of a newly shortened path is used.

## A general accounting rule

Start with $M$ possible hidden assignments and keep the ones consistent with successful tests. Ignore other information revealed by the communication. Fix a positive integer $d$. Suppose that at every such restriction there are at most $R$ distinct predicates in the schedule which hold on more than $`2^{-d}`$ of the remaining assignments. A public count suffices, without any distributional assumption on the actual pair.

From the known one at the left find the first later nonconstant predicate true on at most $`2^{-d}`$ of the remaining assignments **or** the first constant zero, whichever comes first. The final sentinel guarantees one. Test it if nonconstant.

* On success advance the left end to that position and restrict the domain. Each such operation shrinks it by at least a factor $`2^d`$.
* On failure or constant zero, the intervening predicates, including the current left value, come from at most $R$ labels. Add the failed position as one further label. Apply the path rule and stop.

The total communication is at most

```math
 c\left(\left\lfloor\frac{\log_2 M}{d}\right\rfloor+1+
       \left\lceil\log_2\max(1,R)\right\rceil\right). \qquad (3)
```

In particular there is at most one failed test before the final path search. Domain counts need only apply to a public **superset** of possible hidden assignments on which the predicates are defined. Only the actual pair must evaluate correctly. This distinction matters with a partial promise.

## Conjunctions of hidden bits

Let there be $r$ latent bits. Every position tests a conjunction of literals, possibly including negations. This includes testing whether all entries of any specified sublist are equal to specified values. The hypothesis charges $c$ for the **entire** test at a position. One cannot assume such an implementation from cheap individual literals.

Start with the whole cube. After success, substitute the fixed literals. Positive restrictions remain cubes. All predicates of relative size greater than $`2^{-d}`$ fix fewer than $d$ remaining bits, so one may use

```math
 R=\sum_{i=0}^{d-1}2^i\binom ri,\qquad M=2^r .
```

For $`r\ge2`$ take $`d=\lceil\sqrt{r/\log_2(2r)}\rceil`$. The logarithm of $R$ is $`O(d\log(2r))`$ by counting ordered literal lists. At $`r=O(\log m)`$ and $`c=O(m)`$ the result is

```math
 O\!\left(m\sqrt{\log m\log\log m}\right)=o(m\log m)
```

even for exponentially many tests in $r$. The result permits repeated clauses, arbitrary order and arbitrary private realizations of the charged predicate. With a public list of length $p$, restriction, comparison of reduced clauses and path construction take polynomial local work in $`p,r`$ plus the work of the chosen tests. The general rule can instead use exhaustive enumeration over all $M$ states.

## Binary linear combinations

Take $r$ columns of $n$ bits on each side, matrices $`X,Y`$ over $`\mathbb F_2`$. Position $j$ compares $`Xv_j`$ and $`Yv_j`$ for a public vector $`v_j\in\mathbb F_2^r`$. Thus the hidden kernel $`K=\ker(X+Y)`$ determines all predicates. Use $`v_0=0`$ and a special false symbol at the end.

If the nonzero difference columns are independent, **on this promise** every test is a conjunction of the equality bits of the selected columns. The preceding sublinear result applies for $`n=O(m),r=O(\log m)`$. Linear combinations can encode arbitrarily many correlated projections at one word per party. Just increasing their number does not remove the barrier. If two nonzero differences coincide, the sum of those columns is zero, so extending this conjunction argument to general matrices would be unsound.

Two other protocols work on arbitrary matrices. Put $`s=\dim K`$. Keep subspaces $`U\subseteq K\subseteq W`$ initially zero and the entire space, respectively. The final sentinel is never considered a member of any such space.

1. **From below.** Find the first transition from a vector in $U$ to one outside it. Test the right end. If false, return the transition. Otherwise add that vector to the basis of $U$. There can be at most $s$ such additions.
2. **From above.** Find a transition from inside $W$ to outside. Test the left end. If true, return it. Otherwise Bob receives Alice's vector of $n$ bits and finds a row witnessing inequality. He sends the negative reply, the row index and his $r$ row bits. Alice returns her $r$ bits there. Both intersect $W$ with the kernel of that row difference. This preserves $K$ and cuts dimension by one, since the tested vector was in $W$. There are at most $`r-s`$ such cuts.

Alternate these procedures, stopping at either success. Each transition is found locally by both parties since the spaces are public from the transcript. The cost is at most

```math
 2(1+\min(s,r-s))\left(n+1+\lceil\log_2 n\rceil+2r\right). \qquad (4)
```

One may pay a further $`O((p+1)r^2+nr)`$ bit operations locally per step using explicit bases and scanning the list. With $`n=\Theta(m)`$ and $`r=\Theta(\log m)`$, linear cost in the total printed length therefore requires instances with **both** rank and nullity of order $`\log m`$ in this model. Formula (4) alone leaves that case open. The general graph problem does not supply this projection structure.

## Tests

Run `python3 -B jumps.py`. The [check](jumps.py) tests all length-five interior sequences of the nine consistent conjunctions on two bits, for each of the four assignments. All 236,196 runs returned an actual one-to-zero edge within the bound. It also tests all orders of the seven nonzero three-bit vectors and all ordered pairs of three-bit difference rows. Both protocols in (4) passed, 645,120 runs in total. These checks require an actual transition even when its colour would be unconstrained. They do not establish general asymptotics or an embedding into short maps.
