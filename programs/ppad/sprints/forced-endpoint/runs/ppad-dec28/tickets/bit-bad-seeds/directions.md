# Counting flips that lead to a failed target

[Printed family](cube.md) · [Probe model](replay.md#model) · [Lean](Directions.lean) · [Finite checks](check_directions.py)

**Stronger bound.** With all the hypotheses of the assignment, including valid sources on bad seeds, one-third failure implies

```math
p+6q+e\ \ge\ d,\qquad
B=p+4q+e\ \ge\ \frac{2d}{3}=(1/6-o(1))N. \qquad (3)
```

Even **average** success at least $2/3$ under the uniform law on the entire printed parity cube suffices. The cost bounds are worst case on this cube. Setup with budget $p$ is common to all target vertices. The budget $q$ covers any one whole proposal after setup, even at a name on a failed seed. The report costs at most $e$. No complexity assumption is needed.

The [one-centre proof](replay.md) also gives a conditional expectation bound and allows more general target promises. Here we use uniqueness, directed source validity and all $`2^d`$ assignments to the varying printed bits.

## One seed, with units sent along flips

Assume $B\lt d$ and put $r=d-B$. Fix the seed and let $G$ be its successful inputs in the cube. Write $U$ for failed inputs with just one nonzero endpoint, and $A$ for those with more than one. Validity implies these three sets partition the cube. Indeed, each mutual edge contributes once to both indegree and outdegree, so the numbers of sources and sinks agree. The designated vertex is a source. If there are $j$ further sources, there are $j+1$ sinks and $2j+1$ nonzero endpoints. In particular **every input of $A$ has a nonzero source**, which no input of $G$ can have. See also [the balance proof](../bit-check-model/Endpoint.lean) at `c0b6412568df691ae070706fa38f1510439fa803`.

For each input with just one nonzero endpoint, consider the deterministic test of that named endpoint and its reported bit. Record the distinct cube positions read, including the setup. Enlarge this set to size exactly $B$ using the first unused positions in a fixed order. This is bookkeeping and uses no additional observations. Let $F(x)$ be the remaining $r$ positions. It suffices to do this on $G$ and on inputs of $U$ reached by replay. We may define any set of size $r$ elsewhere.

From each $`x\in G`$ count a directed pair to $`y=x^{(i)}`$, the flip of position $`i\in F(x)`$. The test replays at $y$ with the same endpoint, transcript and report. Parity changes, so $`y\notin G`$. In particular the shared setup at $y$ never sees $i$.

* At $`y\in U`$ the replayed name must be its unique name. Hence $F(y)=F(x)$, by determinism of the test and padding. At most $r$ pairs can arrive, since each direction determines at most one neighbour.
* At $`y\in A`$ fix **one** nonzero source there. Test that it has an outgoing mutual edge and no incoming mutual edge. The two compositions take at most four proposals. Let $C(y)$ be the cube positions read after setup, so $`|C(y)|\le4q`$. Every incoming direction must be in $C(y)$. Otherwise the common setup and this test both replay at the successful neighbour, giving it a nonzero source. Thus at most $4q$ pairs arrive. This test uses no report and the choice of source is the same for all incoming pairs.

Counting both ways gives

```math
r|G|\ \le\ r|U|+4q|A|\ \le\ \max(r,4q)(2^d-|G|). \qquad (4)
```

This bound does not grow with the number of sources on any failed input.

## Averaging and limits

For $B\lt d$ it follows that each seed's success fraction, hence also the average over seeds, is at most

```math
\max\!\left(\frac12,\frac{4q}{d-p-e}\right).
```

For success at least $`1-\epsilon\gt1/2`$ this forces $`p+4q/(1-\epsilon)+e\ge d`$. If $`B\ge d`$ the same cost bound is immediate. Setting $`\epsilon=1/3`$ gives (3). If targets always have just one answer, $A$ is empty for every seed, so even a positive average advantage over a fair coin requires $`B\ge d`$.

The adversarial distribution is explicit. Draw the $d$ suffix bits independently and uniformly in [the printer](cube.md#layout). These are short-path inputs and the bit is a parity of known positions. The argument prices checking subject to the given access restrictions. An unrestricted polynomial-time transformation may read the full description. No matching upper constant on the full promise is claimed.

## Verification boundary

[Directions.lean](Directions.lean) proves the double count via involutive flips, the last inequality in (4) from the two replay implications and failure of the flipped input, seed selection from pointwise success with arbitrary finite real weights, and the integer inequalities in (3). Determinism and preservation of the read set under replay, directed balance, the realization of the cube and the application of these hypotheses to named tests are hand arguments. The average-success extension follows by applying the displayed success cap to each seed. The Lean 4.19.0 reports at trust zero use `propext`, `Classical.choice` and `Quot.sound`.

[check_directions.py](check_directions.py) varies the choice of padding, adaptive setup, reporting and a detached edge requiring two cooperating proposals. It scans 325,184 inputs over 406 test cases. Of the directed pairs, 719,580 hit a failed singleton, 26,480 hit a target with an extra source and none hit a success. These three-bit targets are finite tests of (4), with no claim that they attain the required success rate.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bad-seeds
python3 -B "$d/check_directions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Directions.lean")
```
