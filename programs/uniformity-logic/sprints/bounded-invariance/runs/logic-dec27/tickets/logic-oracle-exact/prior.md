# A prior qualitative route and a simultaneous collapse

[Allender, *Limitations of the Upward Separation Technique* (1991)](https://doi.org/10.1007/BF02090390), [Theorem 1 and its construction, pp. 9–12 of the author copy](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9), gives an oracle collapsing double-exponential time while separating deterministic and nondeterministic single-exponential time. Use the paper's scales $`2^{O(2^m)}`$ for $`\mathrm{EE},\mathrm{NEE}`$ and $`2^{O(m)}`$ for $`\mathrm E,\mathrm{NE}`$, with binary input length $m$. Polynomial simulation overhead preserves these scales with charged oracle queries.

In that construction a padded correct-answer part of the oracle is well founded by length. At a diagonalization stage all its accessible answers can be represented by a short vector. The vector need not be independent of the part being diagonalized against. These ideas have clear precedent. The [proof here](exact.md) has many more accessible inclusive addresses than bits in its vector. Its compression uses the *single first time* for each reachable description.

## What follows already

For any oracle $B$ satisfying $`\mathrm{EE}^B=\mathrm{NEE}^B`$ and $`\mathrm E^B\ne\mathrm{NE}^B`$ there is a qualitative separation without the space requirement.

**Inclusive.** On a self-delimiting machine description followed by $j$ zeros, ask whether it accepts through $`2^{2^j}`$. This auxiliary binary language is in $`\mathrm{NEE}^B`$ by universal simulation, with explicit query costs. Hence one deterministic algorithm decides it in $`\mathrm{EE}^B`$. Given a unary bound $n$ choose the least nonnegative $j$ with $`2^{2^j}\ge n+2`$. The auxiliary input has length $`j+O_M(1)`$, and $`2^j\le 2\log_2(n+2)`$. Thus its deterministic cost is polynomial per fixed $M$. A no excludes acceptance through $n$. On yes, search the finite computation trees in increasing time until finding the first acceptance, then compare with $n$. The search terminates on this branch and costs a constant per fixed machine and oracle. This last argument is the one in [Chen and Flum, Proposition 6, pp. 8–9](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8) with the polarity reversed and a different coarse test. The constant obtained from this search has no supplied effective bound.

**Exact.** Pick a language in $`\mathrm{NE}^B\setminus\mathrm E^B`$ and a fixed nondeterministic decider with time at most $`2^{d(k+1)}`$ on all branches at input length $k$, for a fixed positive integer $d$. As in [Chen and Flum, Theorem 2 and Lemmas 4–5](https://shelah.logic.at/files/95653/953.pdf#page=277), give each binary word an exact accepting time. Here are details that preserve the access convention.

Use the [clock](exact.md#one-source-with-an-exact-clock) with width $`j=d(k+1)+1`$ for sufficiently large $k$. Require this form when choosing the width. During timed preparation guess $k$ bits $x$, initialize the input and work heads of the decider and prepare

```math
u=2^{j-1}+\mathrm{val}(x).
```

Run the uncompensated countdown, giving each tick two transitions. The first advances the clock, leaving the simulated tapes unchanged. The second simulates one step, including a query write or a reply if due, or idles after a halt. The clock step can enter the reply state when the simulated control calls for one. There are more than enough simulation slots since the countdown alone takes at least $2u$ ticks. In the last slot halt according to the saved result. There is no promise on work space here. With the setup and preparation of the clock, the time is exactly

```math
2j+3+(j+2)^{10}+2\big(4u-2\,\mathrm{popcount}(u)+j+1\big).
```

This time strictly increases with the value of $x$ within each length and across successive lengths, since the $u$ intervals are disjoint and increasing. It is computable in unary within $`2^{O(k)}`$ steps. A polynomial deterministic exact inspector on this one blank machine would put the chosen language in $`\mathrm E^B`$, after hardwiring finitely many small inputs.

These are deductions from earlier tools. The bare qualitative oracle distinction should carry no priority claim. Neither class statement provides the per-tape accounting or the frequency bound used in this ticket.

## One strengthened oracle retains both properties

One can also require **the recursive oracle of the separation to collapse double-exponential time**. The following is a variant of the construction, with all raw choices made anew. It makes the same unrestricted inclusive test easy, obeys the same lower bound on the very same blank program, and preserves the [target tradeoff](targets.md).

Use nonempty valid machine descriptions. Add one form of address in the unused prefix $10$. For each binary string $z$ of length $m$ store at

```math
10\,1^m0\,z\,0^{2^{2^m}}
```

the bit saying that one fixed universal nondeterministic oracle machine on $z$ accepts through $`2^{2^m}`$. It parses a self-delimiting program, a delimited padding field and an input, and faithfully simulates with polynomial overhead. The new address is longer than the simulated horizon. Thus both kinds of summary are defined jointly by the same length induction. All parties use this one modified oracle.

For a language in relative $`\mathrm{NEE}`$ choose a fixed all-branches time-bounded decider. By increasing the **constant** padding on its program, the universal simulation on an input of length $a$ fits within $`2^{2^m}`$ for $`m=a+O(1)`$. Indeed any fixed polynomial in $`2^{c2^a}`$ fits by adding a constant to $a$ in the upper exponent. There are no accepting paths on no instances, even with spare time. The padded address can be printed deterministically within $`2^{O(2^a)}`$, including generation of the zeros by a binary counter. This proves the collapse.

Recheck both bad events before choosing the table. With trial time $T$, the number of additional address bits needed is bounded by

```math
\sum_{m:\,2^{2^m}\le T}2^m \ \le\ 2\log_2 T .
```

Prepend these bits in a fixed order to the two threshold dictionaries, counting them **within** the old stream budget. Their number is known from the trial cap, so no header is needed. The simulated bits may be arbitrary. For any fixed stream only raw probes remain, so the counting estimate, finite support and recursive selection apply verbatim. In the first test the truthful length bound increases by at most $`4k^2`$ and still fits within $`N/4`$ for large $k$. In the second test this increase is again at most $`4k^2`$, absorbed by the existing $`O(k^2)`$ deficit. The positive grouping procedure uses only raw queries inside its targets. This proves the simultaneous version and explains why counting all accessible *addresses* would be too crude for the inclusive part alone.
