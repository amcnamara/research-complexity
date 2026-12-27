# When a synchronous comparison forces a return

CLOCK · [clock register](../../../../../../OBLIGATIONS.md) · complements the [rank test](rank.md)

**Principle.** At any fixed large gap, consider any finite directed graph of relative first-arrival records and realizable moves to the next fresh position or a later one. Each edge uses a positive number of fresh bits, preserves all old overlap, encounters no marker and ends before reading the next fresh position. A nonnegative circulation forbids all its positive vertices on any raw accepting path if the eligible lengths contain no progression. Indeed every positive edge lies on a directed cycle. Otherwise the set reachable from its head would have a positive incoming edge and no outgoing edge, contradicting balance. A cycle at an accepting record pumps on one tape by [replaying the fresh segments](bounds.md). Unused alternative edges, higher peaks during the return and behavior on rejected words are immaterial.

This applies to subgraphs of arbitrary machines. The following more explicit result is about a restricted class. It includes the long part of the [four-letter example](four.md), and explains why persistent memory of output history matters there.

## Scope of the test

Consider an interior phase at a fixed gap of $n$ whole letters over an alphabet of size $`D=2^b`$ with $b$ bits per letter. Read the old letter $a$ at the rear, check the fresh letter $y$ at the front, move in lockstep and change control. On the valid interior transitions of this phase, the old control and $a$ prescribe **at most one** pair of $y$ and next control. Other behavior, including on EOF or departure from the phase, need not be functional in this sense. Each internal transition is executable wherever the required control and letters occur. Count only full letters in this argument. The bit implementation with a fixed phase alignment must be able to perform these moves on every such pair.

Use one strongly connected component of the internal transition graph, keeping only its internal edges. A path crossing several components in this graph can depart each at most once. If any state lacks an edge on some old letter, there is a finite old string impossible from every state. Start with all states. From one survivor use strong connectivity to reach a missing transition and follow it by its missing letter. The set of possible endpoints strictly shrinks because each input has at most one successor. Repeat. If instead an output string is impossible, we also have a forbidden block.

In either case a progression-free accepting segment in the component has length at most $`O(n)+O(\rho^n)`$ for some $`\rho\lt D`$. For an old block use the queues with at least $n$ steps of the segment still to come. For a fresh block use those at least $n$ steps into the segment. Such queues avoid the block. Disjoint groups of its length $r$ give a bound $`D^r(D^r-1)^{\lfloor n/r\rfloor}`$ on their number. Multiply by the fixed control size and use absence of repeated records. This only counts records on the given segment.

Hence take a complete deterministic rule in the old letter for which **all** finite output words occur. Let $s,t$ denote its states and put

```math
M_y(s,t)=\#\{a:(s,a)\mapsto(y,t)\},\qquad
P=D^{-1}\sum_y M_y .
```

Use a strictly positive integer row vector $p$ with $`pP=p`$. One exists by irreducibility of the finite stochastic matrix and rational linear equations. For example, averaging successive distributions and taking a subsequential limit gives a stationary probability vector, necessarily strictly positive by reachability. Approximate the free variables in a rational parametrization by rationals and clear denominators.

Write $`M_w`$ for the product in reading order, $`f(w)=pM_w`$ and $`M_{\varnothing}=I`$. For a queue of length $n$ assign weight $`f(w)_s`$ to the unique outgoing edge of $`(s,w)`$. A record at least $n$ steps into the component has positive weight. Its entire queue was emitted on a path ending at that state.

## Finite dependence on the output suffix

Suppose for some fixed $r$,

```math
f(az)=f(z)\qquad\text{for all letters }a\text{ and all }|z|\ge r .
```

For $`n\gt r`$ the incoming weight at $`(t,zy)`$ equals

```math
\sum_{s,a:\,(s,a)\mapsto(y,t)}f(az)_s
=\sum_s f(z)_s M_y(s,t)=f(zy)_t .
```

This is a circulation. On a progression-free accepting segment even the first $n$ steps cannot be followed by a positive-weight record which still belongs to the component. In particular the segment length is $`O(n)`$. Pure copying and any permutation of the joint pair of control and old letter onto the pair of control and emitted letter satisfy the condition with constant weights. They can have full rank in the earlier test.

Finite dependence has a finite linear criterion. With $U$ the span of all $`(pM_a-p)M_z`$, compute the span first from the differences and close under right multiplication by the letter matrices. Put $`U_0=U`$ and $`U_{i+1}=\sum_y U_i M_y`$. This is the span for $`|z|\ge i+1`$, a descending sequence. If a dimension stays the same it has stabilized. Thus the condition holds for some $r$ iff the sequence vanishes by the dimension of the state space.

**Consequence.** For a single phase of this form to account for a fixed positive share of an unbounded sequence of eligible lengths without a progression, some component must be complete on old letters, realize all output words and fail finite dependence. Indeed, if $d$ is the total peak in bits, $`bn\le d`$ and $`m\ge2^{d-1}-1`$ at unit. A bounded number of the small segments proved above cannot account for that share. For a bounded number of such phases the same conclusion is necessary if they jointly cover a positive share. The remaining parts of a general two-head run need not have this form.

## Even persistent dependence has few exceptions

For the complete component realizing all output words, each $`M_w(s,t)`$ is at most one. Otherwise two different paths of the same length $r$ and output would go from $s$ to $t$. Write $q$ for the number of states in the component. From every state a path to $s$ of length less than $q$ exists.

Fix an arbitrary path length $N$. For each output word choose the lexicographically least input path among all presentations, with any fixed order of starting states first. No such path can use the larger of the two same-endpoint paths, even at an unaligned position, since replacing it would keep the starting state and output. From each state at least one input block of length $`q+r`$ forces that larger path, by taking the short route to $s$, using the prescribed input and filling the rest arbitrarily. Thus there are at most

```math
qD^{q+r}(D^{q+r}-1)^{\lfloor N/(q+r)\rfloor}
```

such paths, less than $`D^N`$ for large $N$. This contradicts full output support. The argument uses determinism in the old letters.

It follows that the products form a finite set and all $`f(z)`$ are bounded integer vectors. For uniform independent letters, the average of $`f(az)`$ over $a$ equals $`f(z)`$. Put $`E_j=D^{-j}\sum_{|z|=j}\lVert f(z)\rVert_2^2`$. Expanding the square gives

```math
E_{j+1}-E_j=D^{-j-1}\sum_{|z|=j}\sum_a
\lVert f(az)-f(z)\rVert_2^2 .
```

Call $z$ exceptional if at least one summand for it is positive. Since $`E_j`$ is bounded and every nonzero summand is at least one, the exceptional fractions are summable. The exceptional strings are recognized by tracking $`M_z`$, and every extension of a nonexceptional string is nonexceptional. From each reachable product a nonexceptional one must be reachable, since otherwise a whole cylinder of positive fraction would stay exceptional. A fixed number of additional letters therefore removes a fixed positive fraction of the exceptions at a time. This proves exponential decay. Conversely, if finite dependence fails, arbitrarily long exceptional strings exist and a repeated product along one of them gives a prefix and a nonempty period yielding exceptional strings under arbitrarily many repetitions.

At width $n$ only vertices $`(t,zy)`$ with exceptional $z$ can have unbalanced flow. The number of units of excess outgoing weight over all vertices is $`O(\eta^n)`$ for some $`1\le\eta\lt D`$, by the uniform bounds on the weights and on the number of incoming edges per vertex. Match incoming and outgoing units at each vertex as far as possible. This decomposes the edges with their integral weights into cycles and at most that many finite directed walks. Cycles are forbidden on the accepting segment. Every positive-weight vertex there has an outgoing edge on one of these walks. The argument bounds the **number** of walks and leaves the length of an individual walk uncontrolled.

In the four-letter rule after the header the state is the last nonzero letter. There are three states, with one outgoing edge per old letter, and every output is possible in each state. The matrix for the letter zero is $`M_0=I`$. A nonzero output sends all states to the corresponding state. Take $`p=(1,1,1)`$. Exactly the all-zero strings, including the empty string, are exceptional. Write $`z=0^{n-1}`$. The outgoing excess is three at $`(2,z2)`$ and one at $`(2,z0)`$. The incoming excess is three at $`(1,z1)`$ and one at $`(3,z3)`$. Indeed each queue $`az`$ with $`a\ne0`$ has weight three concentrated at state $a$, while the zero queue has one unit in each state. The three nonzero inputs at their respective states emit one, one and three, and the zero input from the three states emits zero, three and zero. Thus four units of excess suffice at every width, and the three units starting at the first record have exactly the same deterministic trajectory. This agrees with the explicit reduction to one cycle length and leaves its asymptotics open.

Run `python3 -B mass.py` here. [The check](mass.py) sums the flows for this example through width seven and checks exact balance through width nine on the binary rule that copies while remembering the last output.

This is a hand proof. The circulation test requires actual executable return edges, not only reachability on independent streams. The rule here validates each edge using exactly one old and one new letter.
