# A bound on all gates that could fall

Fix a positive binary AND and OR DAG with $s$ gates. Give every gate two input positions, called pins. Two uses of the same signal occupy two pins, even at the same gate. The proof counts the $2s$ pins of this one DAG. It allows constants, arbitrary depth, free fan-out and arbitrary gates that need never feed an output.

Start at a fixed Boolean input $x$. Permit any nonempty family of substitutions $`x'\le x`$ changing only a designated set of $m$ input coordinates. A signal **falls** if it is high at $x$ and low after substitution. Write $W$ for the maximum number of pins whose supplied signal falls in any **one** substitution. Write $D$ for the number of gates that can fall in **some** substitution, which may differ from gate to gate.

**One step.** For every integer $`d\ge1`$, put $`L=4^d`$. Then

```math
D\ge 2^{4L}\quad\Longrightarrow\quad m+W\ge dL/32.
\qquad (1)
```

A single count of the falling gates in one substitution misses the cost of using signals repeatedly at other gates. To prove (1), measure those uses at many different frequencies.

## Selecting losses

Set $`A=m+W`$. If $`A\gt L^2`$, the conclusion follows immediately. Otherwise suppose $`D\ge N=2^{4L}`$. Select $N$ distinct gates. Give each selected gate a label and choose for that label any witnessing substitution where the gate falls. Different labels can have identical substitutions. All frequencies below use the **same** uniform label, with these witnesses fixed once.

Let $`p_v`$ be the fraction of labels where signal $v$ falls. Each falling gate has a falling pin, so any label drops at most $W$ gates. In particular

```math
\sum_{v\ \mathrm{gate}} p_v\le
\sum_{e\ \mathrm{pin}} p_{\mathrm{source}(e)}\le W.
\qquad (2)
```

For each integer $`2^d\le r\lt L`$ call a signal rare if $`p_v\le2^{-r}`$ and common otherwise. Call a label rare when its selected gate is rare. By (2) and distinctness there are at most $`2^r W`$ common labels.

## Recovering the rare losses

Let $`Q_r`$ consist of the rare designated inputs and all rare gates with a common signal at one or both pins. Write $`q_r=|Q_r|`$ and let $`D_r(a)\subseteq Q_r`$ record the members falling at label $a$.

Knowing $`D_r(a)`$ determines **all** rare falls. Indeed the values at $x$ are fixed. Undesignated inputs and constants never change. On designated rare inputs and on rare gates with a common child, the record gives the fall bit directly. At all remaining rare gates the two children are rare. Recover their final values by induction in topological order and apply the gate. Monotonicity rules out rises, including at gates already low. No restriction on the common subcircuit is necessary.

Thus at most $W$ rare labels can have any one record. All their distinct target gates must fall together in a substitution with that record.

## Counting the records

For each $r$, (2) bounds the number of pins supplied by common signals by $`2^r W`$. Consequently

```math
q_r+1\le m+2^rW+1\le 2^{r+4d}+1\le 2^{4r},
\qquad (3)
```

since $`2d\le 2^d\le r`$. There are at most $`2^L`$ records of cardinality at most $`\lfloor L/(4r)\rfloor`$. List their elements in a fixed order and pad to that length with one extra symbol. Each symbol has at most $`2^{4r}`$ possibilities.

The number of common labels plus the number of rare labels with such short records is at most

```math
(2^r+2^L)W\le 2^{L+1}L^2\le N/2.
```

The last inequality uses $`L^2=2^{4d}\le2^L`$ and $`L\ge4`$. At least half of the labels therefore have more than $`L/(4r)`$ falls on the record. Each member is rare, so

```math
2^{-r}q_r\ \ge\ \frac1N\sum_a |D_r(a)|\ \ge\ \frac{L}{8r}.
\qquad (4)
```

## Charging physical pins

A pin supplied by $v$ can contribute to the bound on $`q_r`$ only for $`2^{-r}\lt p_v`$. The sum of $`2^{-r}`$ over those indices is at most $`2p_v`$, by the geometric series. Each designated input contributes weight at most one. Using (2) gives

```math
\frac{L}{8}\sum_{r=2^d}^{L-1}\frac1r
\ \le\ \sum_{r=2^d}^{L-1}2^{-r}q_r
\ \le\ m+2W.
\qquad (5)
```

The reciprocal sum contains $d$ complete intervals $`2^j\le r\lt 2^{j+1}`$, each contributing at least $`1/2`$. This proves (1). In particular no independence of gate events was assumed. Using new witnesses at different frequencies would invalidate the geometric charge.

## One circuit along a chain

Visit disjoint blocks in any order from the all-high input. For each free block use any nonempty list of allowed words and set it to a word maximizing the number of falling pins at the current step. Keep all previously chosen words. Write $`m_i,W_i,D_i`$ for the parameters just before step $i$. Each pin changes at most once along this decreasing chain, so

```math
\sum_i W_i\le 2s,\qquad
|\{i:D_i\ge 2^{4L}\}|\ \frac{dL}{32}\le \sum_i m_i+2s.
\qquad (6)
```

The order can also be chosen adaptively. A block with many possible losses can be visited first whenever one is available. In that version we can **stop** when no such block remains. By (6) a prefix with at most $`32(\sum_i m_i+2s)/(dL)`$ blocks suffices to give one common background with $`D_i\lt 2^{4L}`$ on **every** remaining block, keeping the others high. Here the sum in the prefix bound may use all block widths. The conclusion concerns that background. Later choices can change the sets of possible losses.
