# How many different guards do changing queries require?

The [direct conversion](transfer.md) can have locality one. A natural repair keeps ordinary positive tests of the current query and uses oracles for exceptions. Here is a positive result and a sharp limit for a particular way to share these tests. The limit concerns a simultaneous simulation of the call replies. Its conclusion is about the number of **distinct functions available as guards** with fixed descriptions of the form below. Each use on different data still has to be wired and paid for. There is no unrestricted circuit size lower bound here.

## When a menu suffices

Keep the notation of [the translation](transfer.md#test-space-and-costs). At site $i$ suppose a fixed list $`\mathcal S_i`$ of cell sets has this property on the actual negative traces. Whenever $`z_i(X)=1`$ and $`g(y_i(X))=0`$, some $`S\in\mathcal S_i`$ is wholly missing from $`y_i(X)`$. Use the ordinary guard

```math
G_i(y)=\bigwedge_{S\in\mathcal S_i}\bigvee_{e\in S}y_e .
```

Replace a reply by $`\widehat z_i\land G_i(\widehat y_i)`$. This never increases any wire on negatives, by induction through the original DAG. On any positive outside

```math
E=\{\pi:\exists i,\ h_i(\pi)=1,\ G_i(\pi)=0\}
```

it never decreases a wire. Indeed a successful original data tuple there equals $`\pi`$. Monotonicity suffices even if the new tuple is no longer a subgraph. A single oracle on $(E,V)$ ORed into the final answer gives a directed simulation for every interpretation. Incidence is at most one. The locality is $`\Pr[E]`$. If there are $M$ listed sets in total, each of size at least $s$, it is at most $`M\exp(-s/(2n))`$ by the pinned avoidance bound. The cost in nodes is at most

```math
N+2+A+q+2+\sum_i\sum_{S\in\mathcal S_i}(1+|S|).
```

Sharing may save gates where the actual wires coincide. Even if the missing sets are identified only from the negative traces, the lists are fixed before evaluation.

For instance if there are at most $M$ different deficient negative data boards across the whole repair, list their hole sets at every site. Use $s=w+1$. The locality bound uses $M$ just once because there is only one exceptional event per distinct set. The guard cost may use $qM$ entries. If instead each actual negative query is the intersection of $X$ with a member of a fixed menu of $M$ masks, list the hole sets of masks with more than $w-u$ holes, using $s=w-u+1$ when $`u\le w`$. The menu need not tell us **which** mask ran. This is a sufficient condition for a conversion without the conditional closure argument.

## A restriction on reuse

Choose

```math
k=\lfloor n^{1/16}\rfloor,\qquad L=\lceil128\ln n\rceil,\qquad
w=\lceil64kn\ln n\rceil .
```

Take sufficiently large $n$, so $`u=k(n+1-k)\le w\lt N-n`$. Partition the rows into successive blocks of $L$ rows, allowing a final shorter block. Write $B(i)$ for the block of row $i$. Define

```math
Y(x)_{ij}=\bigwedge_{r\in B(i)}x_{rj},
\qquad y^e_{ij}(x)=Y(x)_{ij}\lor(x_e\land x_{ij}) .
```

For each cell $e$ make one call on $`(y^e,1)`$. Blocks times columns supply the shared ANDs with at most $N$ gates, and all the tuples cost at most another $`2N^2`$ gates. These are positive subgraphs. At a permutation the answer is one exactly for $`e\in\pi`$. If enabled the data equal $`\pi`$, otherwise they miss the edges of every full block. At a negative, when $`e\in X`$ the data equal $X$ and the answer is one. When $`e\notin X`$ the data equal $Y(X)$.

Let $D(R)$ be the union of blocks touched by the missing row set $R$. The holes of $Y(X)$ are exactly $`D(R)\times([n]\setminus C)`$. With probability $`1-O(k^2 L/n)`$ the $k$ rows occupy distinct full blocks, by a union bound on pairs and the short block. Then $`kL(n+1-k)\gt w`$ and **every** disabled call must answer zero. The same traces arise if each enable uses the earlier reply $`H_*(x\land x_e,1)`$, with the AND taken coordinatewise. This costs $N$ additional calls and at most $`N^2`$ additional gates. The nonadaptive version already suffices.

### Precisely which conversions are tested

Assign each $e$ in advance to one of $m$ guards. The guard receives $`y^e`$ and common local oracle bits $o$ on the original board. First consider only these wires. [The extension below](#reading-the-original-board-as-well) allows the entire original board too. Its description has the form

```math
G_j(y,o)=\bigwedge_{\alpha}
\left(\bigvee_{f\in S_{j,\alpha}} y_f\ \lor\ F_{j,\alpha}(o)\right).
```

Here each $F$ can be any positive Boolean function of the oracle bits and constants. Assume at most $`n^a`$ clauses altogether for a fixed $a$. The same guard has the same description and oracle names at every site using it. It can be evaluated on distinct tuples, with actual shared subexpressions charged once and every other gate counted. All gates may have arbitrary fan-out. Counting different descriptions separately only weakens the lower bound. If two such descriptions are functionally identical, one can keep just one. A common guard is the case $m=1$.

Call a set $J$ of oracle indices sufficient for $`\pi`$ if each member is forced to one on $`\pi`$ and, with **only** those oracle bits one, all sites $`e\in\pi`$ output one on their actual tuples. Let $p$ be the fraction of positives admitting such a simultaneous certificate from a fixed list of $`\exp(o(\sqrt n))`$ sets. Let $`\beta`$ be the fraction of negatives on which **all** required zeros hold under the worst interpretation. These are directed comparisons, so an extra one on a positive or an extra zero on a negative is harmless. Let $`\mu`$ be union locality for the original uniform product of boards.

**Claim.** For every fixed $`\delta\in(0,1)`$,

```math
m\le (1-\delta)N/L
\quad\Longrightarrow\quad
p\beta\le\mu+o(1).
```

In particular at locality bounded away from one, an everywhere directed conversion with that list needs at least $(1-o(1))N/L$ distinct guards. The list condition includes [the supervisor's scale](https://github.com/amcnamara/research-complexity/blob/5855da740b7cc5701a59faf2398b93a0bc6822f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-060558-oracles.md#model-and-statement) of $`n^{n^{1/3}}`$ sets, since $`n^{1/3}\ln n=o(\sqrt n)`$. With polynomially many sources it follows, for example, from incidence $`d=o(\sqrt n/\ln n)`$ by listing sets of size at most $d$. The proof here is specific to the guard descriptions and the vector of replies. It does not invoke the supervisor's one-output lower bound.

**Attainment.** Use the $`n\lceil n/L\rceil`$ guards indexed by block and column. For $e=(i,j)$ take the OR of the data in column $j$ on $B(i)$. A successful positive supplies its own cell. If a negative must be zero, then $e$ is missing and that block column of $Y(X)$ is zero. This uses no oracle at all. Even charging separate copies takes at most $N(L-1)$ binary gates in addition to producing the tuples.

## Proof of the claim

### Few positions in any violated clause

With probability $1-o(1)$ over $X$, every clause whose ordinary disjunction vanishes on $Y(X)$ has

```math
|S_{j,\alpha}|\le hL n(\ln n)^2/k=o(n)
```

for a fixed integer $`h\gt2a+4`$. Indeed, if its rows touch at least $h$ blocks then $R$ must touch $h$ specified blocks. Naming a slot of the sample for each gives probability at most $`(2kL/n)^h`$ for large $n$. If its column projection has size at least $`n(\ln n)^2/k`$, all those columns must avoid $C$, of probability at most $`\exp(-(\ln n)^2(k-1)/k)`$. Sum both bounds over the clause list. On the remaining event a vanishing disjunction uses fewer than $h$ blocks and fewer than the displayed column count. This argument is independent of the oracle values. Call negatives satisfying this conclusion and the distinct full blocks condition typical.

### Many pairs force a conflict on a typical negative

Call cells equivalent when they have both the same row block and the same column. Within each guard group greedily pair off inequivalent cells until impossible. At most $L$ remain unpaired in each group. Under the bound on $m$ there are at least $`\delta N/2`$ disjoint pairs. Orient them arbitrarily as $(e,f)$, keeping each group assignment.

Here is a uniform fact about **any** collection of at least $`\eta N`$ disjoint oriented inequivalent pairs for a fixed $`\eta\gt0`$. With probability $1-o(1)$ a random negative separates some pair in the following sense,

```math
f\notin X,\qquad e\in Y(X).
```

At least half the pairs either cross row blocks or stay inside one block and differ in column. Restrict to that type. At least $`\eta n/4`$ rows contain at least $`\eta n/4`$ second cells $f$ of the retained pairs, since a single row contains at most $n$. Call those rows heavy.

* **Different blocks.** Take one such pair per heavy row. With probability $1-o(1)$ some heavy row belongs to $R$. For a particular heavy row conditioned in $R$, the chance its partner block is touched by another sampled row is at most $(k-1)L/(n-1)$. The chance the second cell's column belongs to $C$ is $(k-1)/n$. Summing over heavy rows with the initial probability $k/n$, the chance any selected representative fails is $`O(k^2 L/n)=o(1)`$. A successful representative gives the required pair.
* **One block, different columns.** Choose the first heavy row in $R$ when available, before sampling $C$. For its pairs write $`a_f`$ for the column of $f$ and $`b_e`$ for the column of $e$. The $`a_f`$ are distinct. Each $`b_e`$ occurs at most $L$ times, by disjointness inside the block. Thus $C$ misses every $`b_e`$ with probability at most $`\exp(-\eta(k-1)/(4L))`$. The probability some pair has both columns in $C$ is at most $n(k-1)(k-2)/(n(n-1))$. Both tend to zero. A hit on $`b_e`$ with $`a_f`$ absent suffices.

All bounds are uniform in the collection. In particular for **any** set of negatives of probability at least a fixed $`\gamma\gt0`$, all but $o(N)$ of the original pairs have some separating witness in that set. Otherwise a fixed positive fraction of pairs without any witness contradicts the uniform fact.

### A fixed oracle vector cannot serve many positives

Fix a proposed certificate $J$ and clamp the oracle bits to its indicator. Write $`\mathcal B_J`$ for the negatives counted by $`\beta`$ on which no member of $J$ is forced to zero. On these negatives the clamped vector is bounded above by the worst oracle answers, so the clamped guards still give all required zeros.

Assume $`\Pr[\mathcal B_J]\ge\gamma`$ for a fixed $`\gamma\gt0`$. We bound the mass of permutations for which the clamped guards give every required one, even ignoring whether $J$ is forced there. Expose a uniform permutation by sequentially reading whole rows and their partners. Maintain just the exposed pairs. Repeat the following experiment $`\lfloor\sqrt n\rfloor`$ times, stopping early on a demonstrated failure.

1. Before choosing the next row, restrict the witness set to typical negatives in $`\mathcal B_J`$ whose $D(R)$ avoids the already exposed rows. At most $`\sqrt n(1+kL)`$ rows will ever have been exposed. Each particular row belongs to $D(R)$ with probability at most $kL/n$, so this discards $o(1)$ total probability in addition to atypical negatives. The witness set still has measure at least $`\gamma/2`$. The uniform fact shows at least $`\delta N/4`$ paired cells $e$ have a separating witness there, for all sufficiently large $n$. Choose one such witness for each, using only the past record.
2. Pick a fresh row uniformly and read its partner. Conditional on the record, the cell is uniform on the remaining square. Exposed rows and columns remove at most $o(N)$ candidates, so with probability at least $`\delta/8`$ the new cell is one of the designated $e$. Otherwise proceed to the next trial.
3. In the designated case let $X$ be its witness, $f$ its paired cell. At site $f$ the clamped guard must be zero on $Y(X)$ since $`f\notin X`$ and the board is typical. Select a false clause. Its oracle part is zero, its raw support $S$ excludes $e$ since $`e\in Y(X)`$, and its rows are in $D(R)$. As $e$ uses the same guard, the required one at site $e$ on this permutation requires hitting $S$.
4. Expose all as yet unread rows of $D(R)$. No older exposed row could hit $S$, and the newly chosen pair $e$ cannot. The unexposed partners remain uniform without replacement. Thus the conditional probability of a hit is at most $`|S|/(n-o(n))=o(1)`$ by a union bound. If no hit occurs the positive simulation has failed.

The randomness of choosing the next fresh row is independent of the unknown partners. All selections and stopping decisions use only exposed information, so every compatible completion after a surviving record remains uniform. Each trial detects failure with conditional probability at least $`\delta/16`$ for large $n$. A permutation giving all required ones survives **every** choice of the fresh rows. Its total mass is therefore at most

```math
(1-\delta/16)^{\lfloor\sqrt n\rfloor}.
```

### Return to all interpretations

Choose one listed certificate for each of the positives counted by $p$. On a pair counted by $`p\beta`$ outside the oracle union, its negative is in $`\mathcal B_J`$ for that positive's choice $J$. Choices with $`\Pr[\mathcal B_J]\lt\gamma`$ contribute at most $`\gamma`$ in all by conditioning on the positive. The others contribute at most the list size times the exponential survival bound. Hence $`p\beta\le\mu+\gamma+o(1)`$. Taking the limit superior and then letting $`\gamma`$ decrease to zero proves the claim.

## Reading the original board as well

The same claim permits each guard to read **both** the original board and the query, with the same labelling at every invocation of that guard. In fact a preliminary reduction works for arbitrary positive guards on subgraphs, [the case raised in the second-hour comparison](https://github.com/amcnamara/research-complexity/blob/9687046cf0baa687077897e42de84dbf87fcba63/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-062058-hour-02.md).

Suppose a fixed guard $`D_j(x,y,o)`$ makes the directed comparisons on actual traces. One may include a separate control wire held at its actual value in the following argument. Take the diagonal

```math
G_j(y,o)=D_j(y,y,o).
```

The oracle bits are still functions of the **original** board. On a permutation where the original reply is one, $`y=\pi=x`$, so the test of every particular certificate is unchanged. On a negative, $`y\subseteq x`$ and monotonicity gives $`D_j(y,y,o)\le D_j(x,y,o)`$ for every oracle vector. Every required zero survives. In the other cases the desired inequality is automatic. Thus no loss of certificate coverage, negative success or locality occurs. This is an assertion about directed substitution on the actual tuples. Composing such substitutions uses the wire inequalities in topological order.

Apply the proof above to the diagonal guards whenever they admit the stated polynomial clause bound. In particular this works for positive CNFs with clauses containing both raw-board bits and query bits together with the oracle term. Union their two ordinary supports in each clause. No extra clauses or guard descriptions arise. If a shared computation on the original board of size $s$ is made separately data-dependent by this operation, up to $q$ copies of those $s$ gates may be needed at $q$ invocations. The guard count concerns distinct descriptions with named inputs. The execution cost also depends on the wiring of the tuples. The diagonal observation alone gives no clause bound for arbitrary circuits. With added cells both $`y=\pi`$ on a successful positive and $`y\subseteq X`$ on a negative can fail.

## Boundary of the test

This is a **local conversion requirement** on the actual query tuples. It is sufficient for composition by monotonicity, and it is stronger than getting a single final bit right. The example has only polynomially many calls and preprocessing gates. It need not be a cheap complete matching circuit. For each site, the projected bit $`x_e`$ is a valid directed substitute on the promise, since on a negative with $`x_e=1`$ the original answer is one. With fixed input names these are $N$ distinct projections. If a site receives its own enable wire in an extra input position at no charge for changing the selected cell, one projection suffices. That access is outside the fixed description comparison. The proof gives no lower bound on guards with arbitrary internal positive gates on the data, a different encoding of the query, or a scheme required to preserve only the final decision.
