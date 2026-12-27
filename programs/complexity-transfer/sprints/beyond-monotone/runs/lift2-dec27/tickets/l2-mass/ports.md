# Allow different source vertices at every port

Use the same graphs and law as in [the star argument](stars.md) at `859dba3773895321ecb0fb0ce079c007f03358ae`. Replace the producer there by the raw weight threshold

```math
g(Z)=[\,|Z|\gt 3v/2\,].
```

It costs at most $`2P(\lfloor 3v/2\rfloor+1)`$ binary gates by the threshold recurrence. The total physical port count $`P=\sum_w2^{d_w}`$ lies between $`4v`$ and $`2^\Delta v`$.

Here the preprocessing $`\pi`$ is any monotone circuit supplying $P$ bits in arbitrary positions. It can duplicate, drop or scatter signals, use unrestricted wires, do arbitrarily much computation separately at individual vertices, and use $k$ binary gates whose output depends on ports at **more than one** input vertex. Each physical gate is counted once. The following lower bound even allows the single-vertex gates to be free. The original size upper bounds in [the routing result](routing.md) pay for them.

Let $F$ be any monotone function of these $P$ bits, accepting every row after preprocessing and rejecting mass $`p\gt0`$. Put $`D=2^\Delta`$, $`A=B_{2R}/q`$ with the constants in [the star law](stars.md). If $`F\le g`$ or $`F\ge g`$, then

```math
(4D+2)k+(D^2+D)A\log(1/p)\ \ge\ v/2 . \qquad (1)
```

In particular any conjunction of $r$ such tests with $`k\le v/(4(4D+2))`$ per test rejects mass at most $`r\exp(-v/(4(D^2+D)A))`$. This applies to the two guarded comparisons on a physical NOT, to the two unguarded continuations in the example in the star proof, and to any other monotone logic with the indicated pointwise bounds. A nonlinear function at a single output port can read the whole input table of its chosen vertex.

## Proof

Call a nonconstant signal local when it depends on one input vertex. The preprocessing outputs that are local, together with all local operands read by the $k$ other gates, form a bank of at most $`P+2k`$ distinct functions. Constants require no input. This bank determines the preprocessing outputs monotonically. To see this, leave the local functions in the bank as independent inputs, and evaluate only the other gates in their original order. A gate that happens to forget all but one vertex can itself be treated as a local input whenever used. This is a mathematical factorization, without an extra cost claim for the original circuit.

At most $`a=A\log(1/p)`$ input vertices can be exceptional in the sense of the star proof. At every other vertex $w$, the **whole bank of local functions from that vertex** must distinguish every point from every opposite hyperplane by set inclusion. Indeed use the same row satisfying the rejected column away from $w$. All bank functions from other vertices are already ordered there. The monotone receiver cannot distinguish that row if the functions from $w$ are ordered too.

Thus if $`n_w`$ is the number of distinct bank functions from $w$, then $`n_w\ge 2^{d_w}`$ at every nonexceptional vertex. Equality forces the singleton permutation and containment on all larger tables. The total excess on these vertices is at most $`2k+Da`$. Consequently at most $`a+2k+Da`$ vertices can be exceptional or have positive excess. The remaining vertices account for at least $`P-D(a+2k+Da)`$ rigid functions. At most $`2k`$ of those can be absent from the physical output positions, since they must then be operands of the other gates.

Choose one distinct output position for each such surviving rigid function. At most

```math
L=D(a+2k+Da)+2k
```

positions are left unaccounted for. On a raw row the chosen positions have at most $v$ ones. On a sampled column their weight is at least $`2v-L`$, because each intact vertex's full list would have at least two ones and the missing lists and positions together have length at most $L$. Thus when $`L\lt v/2`$, the producer is zero on **every** preprocessed row and one on **every** preprocessed column from the law. This contradicts either required comparison and proves (1).

For a conjunction accepting all rows, apply (1) to every constituent with positive rejection mass and take a union bound. In a literal circuit of size $s$ one can use $`r\le s+P+2`$, even with unrestricted reuse. The gate restriction is on the computations supplying each comparison's $P$ physical inputs. It is **not** a bound on the size of the monotone comparison after those inputs. A linear number of mixed gates above the stated fraction, or a receiver that can combine partial row tests by other logic, remains outside this deduction.
