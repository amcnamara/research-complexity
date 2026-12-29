# Hiding an unused address through two batches

Consider any exact deterministic two-batch tree for the first bit of the unique other endpoint. One probe names a map, a vertex of the tree's choice, and one output bit. Charge the worst **total** on a promised path. There is no access to the printed records. Arity information can be public throughout. The truth tables are initially hidden.

We will obtain two [single-use inputs](wires.md) on which every reply agrees, assuming the budget

```math
Q=\left\lfloor\frac{n\log_2 n}{16H}\right\rfloor .
```

The first list cannot depend on the live labels. The second list can know those labels and all first replies. It suffices to handle a tree capped at $Q$ on **all** paths, by terminating on any history with no promised continuation and padding early stops with empty batches. This only defines a tree for counting. Neither its cost on the original off-promise inputs nor any labels there are premises.

## The difficulty created by the use bound

Both maps must use distinct names across their records. In particular a typical unconstrained sample of addresses with replacement is ineligible. Moreover, in an intact input **all** the live labels have to be assigned to the used addresses and none to the spare addresses. This correlates the two tables. Conditioning a product measure on all the required targets being live can cost a factor $`H^n`$, too large for the row estimate below.

We instead compare two laws on just $`(\gamma,Y)`$, where $Y$ consists of the **first** replies about $`\beta`$. A change to a spare address needs to agree only with the tests of $`\gamma`$ in the two lists. The selection of both lists is measurable from this pair and the fixed signs. The second replies about $`\beta`$ can be arbitrarily revealing, since the two final inputs will have exactly the same $`\beta`$.

## A row estimate used from the parent

Use [the simultaneous row estimate](../bit-unary-batches/cells.md) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb` with $`(r,d,T)=(1,1,2)`$. Fix a sufficiently large integer $`L\ge2`$ from that result and set $`|B|=Ln`$ and $`H=64L^2`$. These are constants in the ratios of widths, independent of $n$ and the tree. Take $n$ sufficiently large.

For independent uniform $`\gamma(i)\in B`$, consider at most $`\lfloor n\log_2 n/64\rfloor`$ arbitrary Boolean predicates of single rows in two batches. For each row $i$ its final cell $`K_i`$ is the set of all labels in $B$ giving its actual replies to all its tests in both lists. The estimate gives

```math
\Pr\left\{\exists D\subseteq B,\ |D|\le n,\quad
|\{i:K_i\subseteq D\}|\ge n/2\right\}\le e^{-5n}.
```

For clarity, this permits $D$ to be chosen from the hidden addresses themselves. Here is the argument behind that quantifier.

* On a fixed history the remaining row spaces are independent uniform cells. Fewer than $n/4$ final cells have size below $`\sqrt n`$ except with probability at most $`2^{n+n\log_2 n/64}n^{-n/8}`$, by counting transcripts and sets of thin rows.
* For larger cells keep their uniform probability vectors, setting a thin row to the zero vector. For a fixed set $D$ the next total mass on $D$ is a sum of independent variables in $[0,1]$ given the previous history, with expected sum at most its old mass. Once the next list is fixed, there are at most $`n(1+L\sqrt n)`$ possible row vectors across all rows, since the surviving subcells in each row are disjoint.
* From that pool take every sample of length $`k=\lceil n^{3/4}\rceil`$ and list the heaviest $n$ coordinates of each average. There are $`\exp(o(n))`$ listed sets. For any realization, sampling the actual rows with replacement gives expected squared Euclidean error at most $`1/(k\sqrt n)`$ in the average, by independence and the row norm bound. The expected sum of absolute errors is at most $`\sqrt{Ln/(k\sqrt n)}=o(1)`$. Some listed set therefore loses only $o(n)$ from the maximum total mass.
* Start with $`a_2=1/4`$ and choose $`0\lt a_{j-1}\lt a_j/2`$ successively small enough that $`(2e a_{j-1}/a_j)^{a_j/2}\le e^{-8}`$ for $`j=2,1`$. Require $`1/L\le a_0`$. If all old masses are at most $`a_{j-1}n`$, a fixed listed set has next mass at least $`a_j n/2`$ with probability at most $`e^{-8n}`$ by the exponential moment bound. A union over the list and the two first-failure times suffices. Each large confined row contributes one, so adding the thin rows gives the displayed estimate. The constants need not be practical.

## Choosing the live labels

On the first list only the $`S_{w_b}`$ probes test $`\beta(b)`$. Each supplied $r$ block is a mask on all of $Z$. Partition $Z$ separately at every $b$ by the answers to those masks. No partition depends on the signs. For any part $F$ of size at least $`\sqrt n`$ require

```math
|F\cap\{z_i:i\in C\}|\le 2|F|/H. \qquad (1)
```

Independent uniform signs meet all these requirements with positive probability. For a given part the live count $X$ is a sum of independent indicators, one per group, with mean $`\mu=|F|/H`$. Hence $`\mathbb E 2^X\le e^\mu`$ by multiplying the factors one plus the individual probabilities. The chance of exceeding $`2\mu`$ is at most $`\exp(-(2\ln2-1)\mu)`$. There are at most $`LHn^{3/2}`$ large parts. Fix a successful choice of signs. The entire live set is now fixed for both probability calculations. Queries on the private zero coordinates, and any first-list probes revealing signs, present no obstacle to (1).

## Two laws before the last replies

In both laws draw $`\gamma`$ with independent uniform entries in $B$. Let $`J=\gamma(C)`$.

* Under $`\mathbb P_0`$, draw every $`\beta(b)`$ independently and uniformly from $Z$, independent of $`\gamma`$.
* Under $`\mathbb P_1`$, conditional on $`\gamma`$, draw independent $`\beta(b)`$ values, uniform on the live labels for $`b\in J`$ and uniform on all labels otherwise.

For each realized first answer vector $Y$ on the $`\beta`$ rows, write $`F_b(Y)`$ for the part selected at $b$. These parts include unqueried rows, where the part is $Z$. With signs fixed the only remaining variable probes are Boolean tests of $`\gamma(i)`$ on live predecessor rows. Define the failure event

```math
A=\{\text{at least } n/2 \text{ rows }i\text{ satisfy } K_i\subseteq J\}.
```

Under $`\mathbb P_0`$, condition on $Y$. The $`\gamma`$ rows are still independent and uniform. The first tests of those rows are fixed, and the second tests depend only on their first replies and the conditioned data. Thus the row estimate applies, since $Q$ fits its budget. Taking $D=J$ and averaging gives $`\mathbb P_0(A)\le e^{-5n}`$. In particular, $A$ is determined by $`(\gamma,Y)`$. We never need the actual values of $`\beta`$ inside the parts to test $A$.

For any atom of this projected space of positive reference mass, the probability ratio is exactly

```math
\frac{\mathbb P_1(\gamma,Y)}{\mathbb P_0(\gamma,Y)}
=\prod_{b\in J}
  H\,\frac{|F_b(Y)\cap\{z_i:i\in C\}|}{|F_b(Y)|}. \qquad (2)
```

Indeed the unused rows have identical distributions, and each used row contributes the ratio of its two part probabilities. Repeated $`\gamma`$ values still contribute only once. There is no independence claim under the event of an intact cycle.

Let $T$ be the event that at least $`n/H`$ of the $`F_b(Y)`$ have size below $`\sqrt n`$. Under $`\mathbb P_0`$, a union over first replies and choices of $`\lceil n/H\rceil`$ rows gives

```math
\mathbb P_0(T)\le 2^{Q+Ln} n^{-n/(2H)}.
```

Each specified thin row has probability at most $`1/\sqrt n`$ for the prescribed part. This count uses only the fixed first list. On $T$ the ratio (2) is at most $`H^n`$. Outside $T$ it is at most $`2^n H^{n/H}\le4^n`$ by (1) and $`H\le2^H`$. Consequently

```math
\mathbb P_1(A)
\le 4^n e^{-5n}+H^n 2^{Q+Ln} n^{-n/(2H)}
\lt e^{-3n}. \qquad (3)
```

The exponent of $`n\ln n`$ in the second term is at most $`-7/(16H)`$. The factors exponential in $n$ have fixed bases.

## Simultaneously meeting the use and colour promises

Under $`\mathbb P_1`$ require the following event $E$.

1. A fixed core row goes to $`b_*`$, and the $n$ addresses are distinct. Its probability is at least $`(Ln)^{-1}2^{-(n-1)}`$, exposing the other entries successively.
2. On these addresses $`\delta\beta\gamma`$ is a single cycle through $C$. Conditional on the first requirement, the targets are independent uniform indices, so this costs a factor $`(n-1)!/n^n\ge e^{-n}/n`$. In particular the used $`\beta`$ values are now distinct and exhaust the live labels.
3. All unused $`\beta`$ values are distinct dead labels. Expose them in sequence. At every step at most $Ln$ labels are forbidden, counting the live labels and previous unused values. Each step succeeds with probability at least $`1-L/H`$. The total conditional probability is at least $`(1-L/H)^{Ln}\ge e^{-2L^2 n/H}=e^{-n/32}`$, using $`\ln(1-x)\ge-2x`$ for $`0\le x\le1/2`$.

Multiplying gives $`\mathbb P_1(E)\ge e^{-3n}`$ for large $n$. By (3) some input is in $`E\setminus A`$. Its two address tables are injections. Choose a row $i$ whose cell $`K_i`$ contains some $`b\notin J`$. The [one-record change](wires.md#the-change-of-one-record) from $`\gamma(i)`$ to $b$ gives the opposite unique endpoint colour at the same use bound. It preserves all first replies, hence the second list, and all second replies including every test about $`\beta`$. This contradicts exactness. Both final inputs are promised, although many draws in the counting argument are not.

The width is $`m=(L+2H)n`$. Zero padding of both outputs with all extra inputs ignored forces zero padding at both ends of every mutual edge and leaves the observations unchanged apart from fixed bits. Taking $`n=\lfloor m/(L+2H)\rfloor`$ proves the two-batch $`\Omega(m\log m)`$ bound for every sufficiently large width. One batch is included by allowing an empty second list.
