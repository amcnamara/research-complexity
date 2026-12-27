# A sufficient verification bound for a genuine blank source

Use [U](obstruction.md) for the proposed implication at all oracles for all polynomial-time unary radii satisfying packing. The ordinary complexity assumption below works in the **opposite** direction from the [conditional counterexample](conditional.md).

**Transfer.** Work on binary inputs with ordinary multitape machines. If for some fixed integer $`c\ge1`$ one has

```math
\mathrm E=\bigcup_{h\ge1}\mathrm{DTIME}(2^{hN})
\ \subseteq\ \mathrm{NTIME}(2^{cN}),
```

where $N$ is input length, then U holds. In particular **any** counterexample under the ticket's hypotheses would give, for every $c$, an ordinary language in $`\mathrm E`$ outside $`\mathrm{NTIME}(2^{cN})`$. The exponent on the right must be the same for all languages on the left. No such inclusion or separation is assumed as a fact.

More locally, the reduction uses this premise for **one bit predicate** built from the particular radius and $c$. Its verifiers must be ordinary, with all branches time bounded. No oracle for the complexity assumption is supplied to any party.

## Forming a schedule

Take any radius under consideration. List disjoint windows by the [earliest right endpoint rule](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/packing.md#exact-numerical-meaning). Starting after zero, choose a positive center with left endpoint strictly greater than the last right endpoint, minimizing the new right endpoint, then the center. Index by $`j=0,1,\ldots`$, writing $`l_j,c_j,r_j`$ for left endpoint, center and right endpoint. The integer inequalities give $`l_v\ge r_u+v-u`$ whenever $`v\gt u`$.

The first $p$ choices are polynomially bounded in $p+2$. Indeed take a sufficiently large dyadic $`m=\mathrm{poly}(p+2)`$ with $`m^\eta\ge p+2`$. In a disjoint packing with centers in $`[m,m^{2d}]`$ at most two intervals can protrude across the ends. Greedy choice finishes each step no later than the corresponding interval of the remaining ordered list, by induction. Scanning increasing right endpoints and testing all centers up to each endpoint therefore takes polynomial time on unary $p$. No packing constants are needed for this algorithm.

Put $`b=8(c+1)`$, $a=b+3$ and define

```math
J_t=(t+2)^a,\quad H(t)=r_{J_t},\quad
u_n=J_n+\left\lfloor\frac{J_{n+1}-J_n}{2}\right\rfloor,\quad
Q(n)=c_{u_n}.
```

All are polynomially bounded and polynomial-time computable on unary input. With $`g_n=\lfloor(J_{n+1}-J_n)/2\rfloor`$,

```math
H(n)+g_n\le Q(n)-s(Q(n)),\qquad
Q(n)+s(Q(n))+g_n\le H(n+1).
```

The difference of powers gives $`g_n\ge\lfloor(n+2)^{a-1}/2\rfloor`$. These margins will pay for all timing errors. The inspector can compute $Q(n)$ directly. Using the same enumeration inside the source could exhaust the intended time.

## Obtaining the target within the margin

Write $L$ for the bit length of $t+1$. Choose a fixed positive integer $h$ such that $`H(t)\lt 2^{h L}`$ for every $t$. It exists by polynomial boundedness. Use the language of triples $`(t,j,\beta)`$ saying bit $j$ of $H(t)$ is $`\beta`$, including leading zeros through width $`w=hL`$. Use $`0\le j\lt w`$ and $`\beta\in\{0,1\}`$. Encode $t+1$ by $L$ ones, a zero and its $L$ binary digits, followed by the binary digits of $j+1$ and the requested bit. Reject ill-formed inputs. Thus
```math
N\le 2L+O(\log(L+1))+O_h(1)\le 4\log_2(t+2)+O_h(1).
```
The deterministic unary enumeration shows membership in $`\mathrm E`$, since expanding $t$ costs at most exponential time in $N$ and the polynomial is fixed. Under the stated premise a single nondeterministic machine checks either proposed bit value in $`O(2^{cN})`$ time. In particular verifying a zero uses the same language. No closure of nondeterminism under complement is needed.

Construct a single blank source $P(M)$ independently of $n$.

1. Simulate each source transition in two steps, keeping a unary count on an additional tape. Hardwire the finite transitions. Use the original query step and reply step, with the same clearing and reset, and never use a reply for counting. Redirect acceptance, including initial acceptance after initialization, to the following routine. Only such branches can eventually accept.
2. Convert the unary $t$ to binary and prepare the $w$ bit positions. Guess the bits one by one, requiring an accepting verification of each guess. Keep the resulting bits. Preserve the original tapes without using them further. Use fresh tracks for the verifier, resetting between runs by tracking visited prefixes and clearing them back to the origin. For example, maintain a visited flag per work cell and an origin flag on parallel tapes, marking each visited cell. Rewind, clear out to the first unmarked cell, then rewind again. The verifier tapes start blank except for the supplied encoded input.
3. Run the wait below on the certified value and accept.

Conversion and counter setup take $`O_h((t+2)^2)`$ steps with simple scans. Each verifier run including reset costs at most $`O_h((t+2)^{4c})`$ up to fixed machine constants and polynomial work in $L$ for formatting. Fixed alphabets can be implemented by a fixed number of parallel tracks with constant overhead. There are $w=O_h(L)$ invocations. The total time before waiting is $`O((t+2)^b)`$ with an exponent independent of the degree of unary enumeration. The constants may depend on the fixed radius, verifier and choice of $c$. They are independent of $M$ because its transitions are hardwired and the counting step is separate. Enlarging the description and producing its transition list are charged to the inspector as a computable cost in $M$.

Every branch reaching the wait holds the true $H(t)$. At least one such extension exists for each simulated acceptance, by concatenating successful witnesses. There is no need to synchronize every branch at the exact same cost.

## Paying for an actual wait

Place $`v=\lfloor H(t)/4\rfloor`$ in $w$ bits, least significant first at cells one through $w$, flanked by blanks, with the head on cell one. Count initialization and the shift by two bits as part of setup. Use a separate tape with the ordinary blank and two bit symbols.

To decrement a positive value with $z$ trailing zeros, change each of those zeros to one moving right, change the first one to zero moving left, pass the $z$ low bits moving left, and on the initial blank move right into the start state. This costs $2z+2$ steps. If the rightward scan reaches blank, the old value was zero. That scan and the accepting transition cost $w+1$ steps. All other heads stay still during the wait.

Each decrement changes the number of one bits by $z-1$. Telescoping until zero gives total trailing-zero count $`v-\mathrm{popcount}(v)`$. Thus the exact wait is

```math
4v-2\mathrm{popcount}(v)+w+1.
```

Its deviation from $H(t)$ is at most $w+3$. In particular no step is spent trying to precompute the running time of the verifier. For some fixed integer $C$ every accepting extension of an acceptance at $t$ finishes in the band

```math
[H(t)-C(t+2)^b,\ H(t)+C(t+2)^b].
```

## One exterior call

For all sufficiently large $n$, $`g_n\gt C(n+3)^b`$. If $`t_M\le n`$, an accepting extension of the earliest original branch finishes by $`H(n)+C(n+2)^b\lt Q(n)-s(Q(n))`$. If $`t_M\gt n`$, for every simulated acceptance at $`t\ge n+1`$ use the gap at $t-1$ to get

```math
H(t)-C(t+2)^b\gt Q(t-1)+s(Q(t-1))\ge Q(n)+s(Q(n)).
```

The final inequality follows from the ordering of the selected windows. An empty source stays empty. Thus whenever the new source accepts, its first time is strictly exterior on the required side. The new description does not depend on $n$.

Parse malformed inputs directly. Use bounded search for $n$ below the fixed threshold, including zero. The cost there has a total computable bound in $M$ by explicit finite enumeration even over possible oracle replies. Otherwise construct the description, write the unary bound $Q(n)$ and run the given inspector once on $`(P(M),1^{Q(n)})`$. The preparation cost is bounded by a computable function of $M$ times a fixed polynomial in $n+2$. The call costs at most

```math
(Q(n)+|P(M)|+2)^{f(P(M))}.
```

All bounds, including fixed polynomial simulation overhead if needed, fit $`(n+2+|M|)^{g(M)}`$ for a total computable exponent, by composition with $f$ and absorption of the computable coefficients. The inspector need not run $f$. The existence argument can hardwire constants and the particular verifier for the given $s,c$. It makes no claim to extract those uniformly from arbitrary promised radius programs. This completes the transfer.

The same proof works unconditionally for an individual radius whenever the displayed bit predicate has the stated fast verifier for some $c$ with the associated choices of $b,a$. Conversely, if U fails at a radius, these particular bit predicates witness all the asserted nondeterministic time lower bounds, one predicate for each $c$.
