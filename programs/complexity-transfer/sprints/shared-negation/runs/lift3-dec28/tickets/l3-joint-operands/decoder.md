# Fewer redundant versions for the same joint operand

The one feature required of [the group code](blocks.md#fixed-data-and-good-events) is positive recovery of a single common message from incomplete flags, with arbitrary behavior on fewer than $s$ positions. We can do this with a **constant** ratio $`p/s`$, instead of $`16^h`$. This improves the overhead in (27) from $`O(u/\log_2 u)`$ to $`O(\sqrt u)`$ in the exponent. The constants here are deliberately loose to isolate a scalable mechanism.

Compare [Sipser and Spielman, Expander Codes, Section V, Theorem 11 and Proposition 12](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf). Their parallel correction uses majorities of violated constraints on a received word. Our gates cannot test a missing sign, identify an error, or start with a single received word. We use their expansion idea with two independent value flags. At a local check predict the value from the **other** coordinates alone. We give a proof for this observation model including the gate price, allowing unbounded check sizes.

## A fixed linear code

For any group length $s$ set $`p=2^{64}s`$. Take $`p/2`$ checks, each being the parity of its neighbors. Choose 64 distinct check neighbors for each position so that for every set $U$ of at most $`2s`$ positions,
```math
                         |N(U)|\ge60|U| .                              \qquad (33)
```
To see existence draw the neighbors independently across positions without replacement within one position. For $`1\le j\le2s`$, the probability that some $j$ positions see at most $`60j`$ checks is at most
```math
 \binom pj\binom{p/2}{60j}(120j/p)^{64j}
       \le\left[e^{61}120^4(j/p)^3\right]^j
       \le 2^{-60j}.
```
Indeed $`j/p\le2^{-63}`$ and $`e^{61}\lt2^{89}`$. Sum over $j$. Fix such a graph. At most $`p/2`$ homogeneous constraints leave dimension at least $`p/2`$. Select $s$ independent coordinate functionals on that solution space and a linear right inverse of their joint projection. This encodes each group in a fixed word satisfying every check, with the group bits in the designated positions. All sender coordinates are linear observations, as required by the [transport lemma](bundle.md#transport-lemma). The encoder is applied to fixed constants at circuit design or to existing encoded bits by linearity, exactly as before.

## Correct two flags

At each position allow a subset of the two binary values. In the upper-bound task, outside an exceptional set $E$ the flags may give only the true value or be silent. In the exactness task, outside $E$ they give precisely the true value. On $E$ either subset is arbitrary, including both values together. Assume $`|E|\le s`$. For each incident edge take the possible parity values on **all other neighbors of its check**, by adding the flag sets. The empty sum is the singleton zero. In parallel replace each position by all values getting at least 33 of its 64 votes. All votes use the previous round.

Call a position exposed if at least 32 incident checks touch another position in $E$. At an unexposed position, at least 33 predictions use only nonexceptional inputs. They cannot give a wrong answer in the upper task and all give the right answer in the exact task. This includes unexposed positions in $E$ itself. Hence the new exceptional set can be taken to be the set $`E'`$ of exposed positions, regardless of which input values the arbitrary positions asserted. No majority over an unknown number of present flags is used.

If $`|E|=0`$, then $`E'`$ is empty. Otherwise choose any subset $R$ of $`E'`$ of size $`\min(|E|,|E'|)`$. Apply (33) to $`U=E\cup R`$. Out of $`64|U|`$ incidences, at most $`4|U|`$ are in excess of one per touched check. Thus at most $`8|U|`$ incidences are at checks touched twice or more, by $`j\le2(j-1)`$ for $`j\ge2`$. Each position in $R$ has at least 32 such incidences. Consequently
```math
          32|R|\le8(|E|+|R|),\qquad
          3|R|\le |E|,\qquad 3|E'|\le|E| .                             \qquad (34)
```
The last inequality follows because $`|R|=|E|\gt0`$ is impossible. After $`1+\lceil\log_2 s\rceil`$ rounds every position has the required guarantee. Read the systematic positions. Fewer than $s$ failures in (31) therefore still suffice. The two guarantees are separate. No claim that a silent answer can always be filled in is needed.

For each check make left and right partial sums of its inputs, then combine the two appropriate partial sums at every edge. Two flags for parity addition take a constant number of binary AND and OR gates, even for absent or contradictory inputs. Thus one round has size $`O(p)`$ by the number of edges, including all constant-length threshold votes. The entire decoder has size $`O(p\log_2(2s))`$. This proof uses no bound on fan-in beyond the paid binary implementations, and does not charge or require any change to the underlying image equations.
