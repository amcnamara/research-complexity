# How much ordinary space does the witness use?

The [main diagonal](short.md#diagonal-and-recursion) uses $`h=L(N)^2`$ at the requested cap. It can also separate the original restricted test from one with **another explicit polylogarithmic space test**.

## Two bounded workspaces

The template $`M_i`$ stores $`h^2`$ labels of $16h+1$ bits, with a constant number of counters and scratch tapes. The indices for loops fit in $`O(h)`$ bits. The prefix for column $i$ can be emitted by fixed control. Hence the ordinary space through acceptance, including the final idle loop, is at most $`C h^3`$ per tape for an absolute positive integer $C$. Time for the graph work is polynomial in $h$.

In the main construction impose a second ordinary limit $`c L(t)^6`$ on the hard side while keeping **the same** word limit $`c L(t)^2`$. This side still has no polynomial-per-description inspector. Indeed a hypothetical inspector can be wrapped by a program ignoring the incoming coefficient and using the fixed $`c_*=\max\{C,40\}`$. The enumeration tries this wrapper in its own column on $`(M_i,40)`$. Every timely no forces a clique admitting a run at $N$ within the new limits for $`c_*`$. If there are no planted cliques in that column its source never accepts. These are the only correctness requirements in the diagonal. On its fixed template the wrapper costs only the inspector's time plus linear copying overhead.

For a tighter comparison make a separate oracle by using the following scale at every trial, still with the common query function $`L^2`$. Let $g$ be any total computable nonnegative integer function unbounded on the naturals, and put

```math
h=\min\{L(N)^2,\ L(N)\lfloor g(N)^{1/3}\rfloor\}.
```

For every stage the search for $`h\ge jL(N)`$ past the previous cap terminates. At that scale the graph still fits by $N$. The restricted summaries depend only on $`(M,c,n)`$ and the original resource tests. The hard-side upper summaries in the proof can still store the ordinary unrestricted bit. They cannot see the new block below $T$. The stability and replay arguments are unchanged. When a mark is forced at $N$ the template uses at most $`C L(N)^3 g(N)`$ cells per tape. Acceptance at $N$ still qualifies at every larger tested horizon since only the **actual** time enters the test.

Consequently, even the hard side with ordinary ceiling $`c L(t)^3 g(t)`$ has no polynomial-per-description inspector in this variant. To ensure nested resource bounds everywhere, take $`g\ge1`$. For example take $`g(t)=\lceil\log_2(L(t)+1)\rceil^3`$. The time obstruction then has order $`2^{\Theta(L(N)\log L(N))}`$ at the chosen $N$ in place of $`2^{L(N)^2}`$. This comparison does not locate an optimal ordinary-space exponent.

## A uniform unary consequence

There is also an ordinary oracle-language version of the obstruction. At the **main** oracle for the ticket consider the following language on unary strings. Reject length zero. Decode the positive length as $`r=2^i(2n+1)`$ and ask whether any block in column $i$ with
```math
\max\{i,8\}\le h\le L(n)^2
```
contains a transversal clique. The language has a nondeterministic polynomial-time machine using $`O(L(r)^6)`$ ordinary cells and $`O(L(r)^2)`$-bit questions, with deterministic writing after guessing the labels. The input scan and decoding can use binary counters. It is outside $`\mathrm P^A`$ even with unrestricted query lengths and workspace for the polynomial-time decider.

To see this, wrap a supposed deterministic decider into a program that extracts $i$ from the template $`M_i`$ and forms this unary input at the supplied bound $n$. Use injective templates with an explicit column prefix. Computing $r$ and writing the input take polynomial time in $n+2$ on this fixed column. At the wrapper's own index, any timely no at a tested $`n\ge N`$ plants a clique in a block with $`h=L(N)^2\le L(n)^2`$. This would falsify the preserved no. Thus that column has only colorable or empty blocks and all its answers must be no. The repeated lower bounds contradict a polynomial clock. Correctness on other descriptions is immaterial to this wrapper argument.

This yields $`\mathrm P^A\ne\mathrm{NP}^A`$ for the **combined** set. It is consistent with the [equality at the separately tagged background](controls.md#why-the-ordinary-implications-stop).

## A variant that makes the smaller unary class easy

The construction can additionally put every unary language with a simultaneous nondeterministic polynomial clock and $`O(L(r)^2)`$ ordinary space in $`\mathrm P^A`$. Use the same charged oracle interface. Even longer query words up to the running time may be allowed on this smaller-space side.

For this variant add one type of summary header with a machine code, the unary input length $r$ in binary, a positive coefficient $c$ and a horizon $`n\ge r`$ in binary. Its bit concerns acceptance by $n$ on $`1^r`$, with ordinary cells bounded by $`cL(n)^2`$ on each tape and no further word bound. Use a read-only input with endmarkers. Charge address length exactly as for the restricted summaries, increasing the machine constant to include the input head position among $r+2$ positions. All types have disjoint headers with the same header-size padding. The number of accessible addresses remains below $T$ in total. The same boundary construction now records the input head as well, so the program width remains at most $`2^{h^2}`$. The same freezing and diagonal arguments apply, including the hard unary language just proved.

For each smaller-space language choose its fixed machine and coefficient and take a polynomial horizon dominating its clock and $r$. The summary test uses enough cells for every genuine accepting path and cannot create a spurious accepting path of that machine. A single polynomial-length query decides it. This variant is a statement about unary input languages at another recursive oracle. The main construction needs only the two blank inspection problems.
