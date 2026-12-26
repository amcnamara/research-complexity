# Positive tests at a shifted matching weight

For any **fixed** $C$, one can allow $`C\log N`$ extra flags on active yes words and still obtain the [logarithmic drift](hall.md), at a sufficiently large fixed polynomial price. The required price exponent can be taken independent of $C$, by decreasing the constant in the drift. There is also a quantitative extension at larger slack. This does not assume a positive upper bound on arbitrary logarithmic bands in the middle of a dense cube.

## A circuit for an arbitrary lower cutoff

Let a subcubic bipartite host have $h$ rows on one shore, $h$ columns on the other, and one flag per host edge. Write $w$ for flag weight. For integers $`l\ge0,d\ge1`$, there is one positive binary circuit that accepts every perfect matching yes input with $`w\ge h+l`$ and rejects every no input with $`w\le h+l+d`$. Its size is at most
```math
(h+2)^{c_0} 2^{c_1 d\log_2(2+l/d)} \qquad (6)
```
for absolute constants. Consequently one also gets exact agreement on all $`d+1`$ layers starting at $`h+l`$. The argument applies to any increasing predicate of polynomial **ordinary** size on constant-width rows that requires at least one present bit per row. Constants may depend on that width and size exponent. For bipartite perfect matching the ordinary polynomial bound is classical, for example via [Hopcroft and Karp](https://doi.org/10.1137/0202019) and the nonuniform circuit simulation of polynomial time. We use just the ordinary circuit bound.

Directly charging all $`h+l+d`$ present flags in a sparse-window bound can be expensive. The new step below allows the first present flag in each row to be **unknown** and free of that charge. There are two kinds of ambiguity. We first resolve the uncertainty inside rows given signs of partial counts. Then we eliminate the negative count inputs. The latter step is a circuit version of the public color memory in [the sparse protocol](https://github.com/amcnamara/research-complexity/blob/efdd66423cd8cb3116d5beb979471a0c4153a591/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md).

### Resolving row choices with signed lower counts

Assume for now that every row is nonempty. For each row $i$ let $`X_i`$ be its set of present flag positions, padded to a three-element universe by constant zeros. In this step allow both polarities of a supplied count $`1\le p_i\le |X_i|`$, as well as the **positive** raw flags. We construct an auxiliary positive circuit with these two guarantees.

* On yes inputs with $`p_i=|X_i|`$ in every row, it accepts.
* On no inputs with $`\sum_i(|X_i|-p_i)\le d`$, it rejects.

There is no need to tell the circuit the exceptional rows. In row $i$ use the eight possible subset names $U$. Its permission for $U$ is
```math
[p_i=|U|]\ \land\ \bigwedge_{j\in U}x_{ij}.
```
One permitted choice survives in every row. If equality holds in the count bound for that row it has a unique choice. On a no input at most $d$ rows have more than one possible choice.

Fix a family of maps of the rows to $`2d`$ colors such that every set of at most $d$ rows is colored injectively by some map. At most $`(h+1)2^d`$ maps suffice. A random map succeeds on a fixed set with probability at least $`2^{-d}`$ by sequential exposure, and a union bound over at most $`2^h`$ sets gives existence.

For each map enumerate the $`8^{2d}`$ vectors of prescribed bitwise exclusive ORs of the three-bit subset names, one sum per color. For one such vector keep an option only if it participates in a permitted tuple with the prescribed sum on its color. These supports use only AND and OR on options. For each omitted row, start with only state zero possible, and combine the other rows of its color in turn. For each new state take the OR over the eight incoming states of the conjunction with the option needed for that transition. Test the needed state for each option of the omitted row. Empty color classes can require sum zero.

Demand a nonempty surviving set at every row. For each raw flag generate two indicators, by OR over surviving options respectively containing and omitting it. Feed these into a two-polarity copy of the ordinary circuit. Each binary gate uses its own operation for the true indicator and the dual operation for the false one. NOT interchanges wires. Use the true output together with the guards. Take the OR over prescribed sums and the AND over maps.

On a yes input with exact counts use the true subset choices, giving both correct indicators everywhere for the corresponding sums of **each** map. On a no input choose a map separating the ambiguous rows. Within each color all other choices are forced, so at most one option in the ambiguous row can pass the sum check. Nonempty surviving sets therefore give a single subword of the actual input. It is still a no by monotonicity. This holds for every vector of prescribed sums of that map, proving rejection. All circuits are positive on their indicated wires. No input parity gate is used. The cost is $`2^{O(d)}(h+2)^{O(1)}`$.

### Eliminating the negative count inputs

Require nonempty rows by a positive guard on the final output. Introduce the $`2h`$ threshold bits
```math
T_{i,j}=[|X_i|\ge j],\qquad j=2,3 .
```
When the guard holds, the number of true bits here is $`w-h`$. We call these bits tokens. Their price is linear in the host size. Put $`b=l+d`$, $`m=\lceil 2b^2/d\rceil`$. Use a list of maps of the tokens to $m$ colors such that any at most $b$ tokens are separated by one map. For a fixed set a random map succeeds with probability at least
```math
\prod_{j=0}^{b-1}(1-j/m)\ge \exp(-b(b-1)/m)\ge\exp(-d)
```
using $`1-z\ge\exp(-2z)`$ for $`0\le z\le1/2`$. Thus $`\lceil(2h+1)\exp(d)\rceil`$ maps suffice by a union bound. These maps are independent of the preceding row maps.

Fix one token map. Use a DAG with states indexed by sets $C$ of at most $d$ colors, computed in order of decreasing cardinality. Each state has one output and must meet the following implications on inputs with nonempty rows.

* Accept if the input is yes, at least $l$ tokens are true and **none** of the colors in $C$ occurs on a true token.
* Reject if the input is no, at most $b$ tokens are true, their colors are distinct and **every** color in $C$ occurs on a true token.

At this state omit all tokens with colors in $C$. Put $`p_i`$ equal to one plus the number of remaining true tokens in row $i$. With both signs of the remaining tokens one obtains both polarities of the count tests by constant-size circuits. Thus the auxiliary row circuit works on both promised sides. Counts are exact on the first side. On the second, exactly $`|C|`$ tokens have been omitted, even if two were omitted in one row.

Only the **negative** remaining token inputs are missing. The row circuit is increasing in all its input wires when these signs are treated as independent. It suffices to replace each negative wire by an upper bound on the accepting side and a lower bound on the rejecting side.

* At $`|C|=d`$, replace $`\neg T`$ by the threshold for at least $l$ true **other** remaining tokens. On the accepting side if $T$ is false at least $l$ others are true. On the rejecting side if $T$ is true there are at most $`b-d-1=l-1`$ others. This also works for $`l=0`$.
* Otherwise let $a$ be the color of $T$. Replace $`\neg T`$ by the OR of all other tokens of color $a$ and the previously computed state for $`C\cup\{a\}`$. On the accepting side when $T$ is false, either that color occurs elsewhere or the larger state accepts. On the rejecting side when $T$ is true, no other token has that color high, and the larger state rejects.

This proves both state assertions by induction, without testing the promises. Use the empty state and take the AND over token maps. Every promised yes passes each map. Each promised no with nonempty rows has a map injective on its true tokens and is rejected. A no with an empty row fails the initial guard.

There are at most $`\sum_{i=0}^d\binom mi\le(\mathrm e m/d)^d`$ states per map. Every reference to an already computed state is free fan-out. Per state one copy of the row construction and polynomially many other gates suffice. These estimates give (6), without a hidden exponent depending on $l$ or $d$. Neither map family is sampled at evaluation. Both may be fixed nonuniformly.

## Consequence for the native chain

Take any fixed $`A\gt c_0`$ with enough constant headroom to absorb the factor $`(h+2)^{c_0}`$ at $`h\le N`$. For a cutoff $`0\le L\le N`$ suppose
```math
(N+2)^{c_0}2^{c_1d\log_2(2+L/d)}\le\lfloor N^A\rfloor . \qquad (7)
```
For a component as in [the edge account](hall.md) use $`m_0`$ for its number of flags. For $`-d\le a\le h+L`$, (6) at $`l=\max(0,a-h)`$ gives
```math
\Pr[|Y|\ge a]\le\Pr[|Z|\ge a+d+1]+\epsilon .
```
For $`a\lt h`$ we have used that all yes inputs have weight at least $h$. For other starts through $`m_0`$ use the unshifted inequality from the ordinary positive weight threshold, included in the price by enlarging $`c_0`$ if necessary.

Here is the precise summation, avoiding a charge on heavy tails. For every $`1\le t\le m_0+d+1`$ with $`t\le h+L+d+1`$ use the inequality with $`a=t-d-1`$. Beyond this range use the unshifted inequality at $t$. The shifted comparisons count each yes word of weight at most $`h+L`$ at least $`d+1`$ additional times, and every other word at least its original number of times. The no side sums to its mean. Thus
```math
\mathbb E|Z|-\mathbb E|Y|\ge (d+1)\Pr[|Y|\le h+L]-(m_0+d+1)\epsilon .
```
In particular no upper bound is required on the slack of the remaining mass. Paying for extra occurrences and intervening links as in (4)–(5), with $`\rho`$ the probability of slack at most $L$ over a uniform forward pair, its index and its yes word, gives
```math
K\big((d+1)\rho-(2N+d+1)\epsilon\big)\le N . \qquad (8)
```

At $`J\ge1`$ and $`L=C\log_2 N`$, choose $`d=\lfloor\delta\log_2 N\rfloor`$ with $`\delta\gt0`$ sufficiently small depending on $A,C$. This is possible since $`\delta\log_2(2+2C/\delta)\to0`$. If $`\rho`$ stays bounded below by a positive constant we obtain $`K=O_{A,C,\rho}(N/\log N)`$. Thus an escape by a diverging factor requires slack divided by $`\log N`$ tending to infinity **in probability**, not merely in expectation.

More generally write $`R=\log_2 N`$, $`u=\log_2(2+L/R)`$. For $`u=o(R)`$, use $`d=\lfloor\delta R/u\rfloor`$. Then $`\log_2(2+L/d)\le u+\log_2(1+2u/\delta)`$ eventually, so small fixed $`\delta`$ suffices. This gives $`K=O_{A,\rho}(Nu/R)`$ at fixed positive mass. For slack bounded by a fixed power of the logarithm on that mass the loss is at most a factor of order $`\log\log N`$. At polynomial slack (6) does not supply a logarithmic shift.
