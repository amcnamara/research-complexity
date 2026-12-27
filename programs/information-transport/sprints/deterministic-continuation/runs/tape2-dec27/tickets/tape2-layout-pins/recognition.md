# What a direct one-sided rejection test would recognize

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** A test for a lower bound on partial cost need never check that the bound is attained. The [transport argument](transport.md) leaves that possibility open. There is a separate uniform consequence if a fast rejection is certified by few bits. It concerns recognizing hard truth tables, with no requirement to find the probes or to output even one hard table.

## Resource and conclusion

Use the [same parameters](geometry.md). Let $`R_n`$ be any uniformly polynomial-time predicate on full words of length $N$ such that

```math
R_n(x)=1\quad\Longrightarrow\quad x\notin Y ,
```

where $Y$ is the actual YES catalogue. We can take the predicate that a fixed blank-start exact machine rejects with $`P\le AN`$ moves through the penultimate advance and $`T\le NZ`$ subsequent moves. Round the cap constant up to a fixed integer if necessary. These clocks cover the proposed little-oh bound eventually. Simulation through both caps is polynomial in $N$ because a deterministic halt bounds successive stationary steps by a machine constant, as in [the crossing record](transport.md#the-coarse-crossing-record). A polynomial time bound on the simulation itself can be enforced. Use the fixed rational exponent and the ordinary permanent marker. An externally computed marker predicate is outside this premise.

A cylinder here is a partial assignment such that **every** completion belongs to $`R_n`$. For the clocked choice this includes the speed requirement. We get two versions.

1. **Any short cylinder.** Fix a positive integer $k$ and an integer $`a\gt8k`$. If $`R_n`$ contains a cylinder on at most $kZ$ positions, for each power of two $`D_*=2^d`$ with $`aZ\le D_*\lt 2aZ`$ there is a **uniform** polynomial-time predicate on strings of length $`D_*`$ accepting at least $`2^{D_*-kZ-2}`$ of them. Every accepted string has index circuit size at least $`S/2-\mathrm{poly}(n)`$ using the indicated $n$ in the single-length version below. No coordinates or values are supplied to this predicate.
2. **The actual literal cylinders.** Suppose $`R_n`$ contains all completions of the flipped assignments on $C$ for a fraction $`\alpha\gt0`$ of the $`2^B`$ source seeds. For $`a=65`$ there is the same index-cost conclusion with at least

```math
\alpha\,2^{D_*-8Z-O(n^2)}
```

accepted strings. This does not require $F$, the second set of addresses, the walk endpoints or the minimum extensions to be uniformly available. The input order and the cost of the two indexed reads are important.

For clarity about uniformity, the single-length predicate takes $n$ and the string. To have a single predicate of the string alone, try every $n$ with $`aZ\le D_*\lt 2aZ`$, accepting on any success. For every trial $`d=L+O(\log L)`$, $`N=D_*^{O_\mu(1)}`$ and $`S\gt D_* /(2aL)`$. Thus every accepted string costs at least $`(1/(4a)-o(1))D_*/d`$. The count supplied by any successful length is retained. In particular, if the second hypothesis holds for all sufficiently large $n$ with $`\alpha=2^{-o(Z)}`$, try just the **largest** $n$ with $`65Z\le D_*`$. Successive $Z$ have ratio $`2^\mu+o(1)`$. For every large $d$ the predicate then accepts at least $`2^{(1-8/65-o(1))D_*}`$ strings and every accepted string costs at least $`(2^{-\mu}/130-o(1))D_*/d`$. This is an exponential count. The guaranteed fraction can still be exponentially small.

## A family of indexed extensions

Take at most $t$ distinct binary keys with at most $n$ bits each and prescribed output bits. Choose a power of two $b$ with $`b\ge2t`$, $`b\le 2^n`$, and $`b\ge4`$. Use two maps from keys to $b$ slots, one for each of two arrays of $b$ bits. On a key return the XOR of the selected entries. We require a short common description of the maps independent of the number of keys.

Use two independent random polynomials over the field on $`2^n`$ elements, each with $`r=4\log b`$ independent uniform coefficients in a fixed polynomial basis. Pad distinct keys injectively and keep $`\log b`$ bits of each evaluation. On any set of up to $r$ keys the slot pairs are independent and uniform. Indeed the linear equations on the first coefficients have an invertible Vandermonde submatrix. The two maps together take $`2rn=O(n^2)`$ bits. Each can be evaluated by $`O(n^3)`$ AND, OR and NOT gates using Horner evaluation, binary convolution and fixed linear reduction. The interpreter can find a basis by enumerating monic polynomials of degree $n$ and testing divisors of degree at most $`n/2`$. This is polynomial in $N$. An irreducible modulus can be hardwired in the index circuit.

Make the slots the two vertex sets of a bipartite multigraph with one edge per key. For any **fixed** set of $`t'\le t`$ keys, at least one quarter of map descriptions yield a forest. Two parallel edges count as a cycle. For each even $`2\le j\le r`$ the probability of a cycle of length $j$ is at most $`2(t/b)^j`$. Order its distinct keys and choose an initial side. Consecutive edges need the same endpoint on alternating sides, including the closing match. These are $j$ independent equalities, since each individual slot variable occurs once. A longer cycle contains a path on $r$ distinct edges, needing only $`r-1`$ equalities. The union bound is at most

```math
2\sum_{j\ge2,\ j\ \mathrm{even}}2^{-j}+2b\,2^{-r}
=2/3+2/b^3\lt3/4.
```

For each forest, **every** assignment of the $`t'`$ edge bits has exactly $`2^{2b-t'}`$ vertex labellings. Choose one bit per component and propagate. Equivalently remove a leaf and pair the interpretations by toggling its bit. This uses the [classical forest assignment](https://staff.itee.uq.edu.au/havas/1992chm.pdf#page=2) for the [retrieval problem](https://arxiv.org/pdf/0803.3693#page=2). The map family above gives a direct limited-independence calculation for the exact sizes needed here. No random bits are used by the recognizing machine.

## First reduction

Let $t=kZ$ and let $b$ be the least power of two at least $`2t`$. Read the candidate table $y$ of length $`D_*`$ as two arrays followed by the map description and free padding. The fit follows from $`2b\lt8kZ`$ and $`n^2=o(Z)`$. Use each address of length $n$ as a key and produce the entire word $`X_y`$ by the two indexed reads and XOR. Run $`R_n(X_y)`$. The construction and test are deterministic and polynomial in $`D_*`$. They need no information about which assignments make the test fast.

If $`s(y)`$ is the minimum number of gates to index $y$ on $d$ bits, then

```math
s(X_y)\le 2s(y)+O(n^3).
```

For a fixed $y$, the map description is hardwired. The two array addresses are the slot indices with the appropriate bank bit and leading zeros. Even charging for constants and arithmetic on the address costs only polynomial overhead in $n$. Two separate copies of the indexer are charged. So a successful test implies the stated lower bound on $`s(y)`$. For the unknown cylinder, a fraction at least $`2^{-t'}/4`$ of all candidate tables satisfies it, by the forest count. Every one of those tables is accepted. Disjoint successful cylinders can be counted additively, including leaves of an adaptive decision tree with a short accepting path. This argument uses the original full-domain soundness of the rejection test.

## Using the two protected parts of the actual assignment

The reduced specification has additional structure from [the substitution walk](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md#saturate-a-partial-specification). At $e=0$ every intermediate assignment on the chosen $`8Z+1`$ pairs has form

```math
r_1\lor f(w,x)\lor \psi(r_2,w,x).
```

Here $f$ is the support already committed, with one bit per chosen pair. Between point additions $`\psi=0`$. At a point addition start with $`\psi=r_2`$, then compose on its input by the individual substitutions so far. The last substitution to one commits the point. At every intermediate step the composed term uses at most $`3(n-4)+O(1)`$ gates. This statement includes intermediate negations in a three-step negative literal. The full completion outside the prescribed pairs need not follow that formula.

Use a single set of $`t=8Z+1+B`$ keys. Tag the pair $`(w,x)`$ with zero for the first set, and the index $`\pi(w,x)`$ with one for the seed. Both fit in $n$ bits with fixed padding. Choose $b$ as before. Since $`2b\lt8t\le64.5Z+8`$, there is room at $`D_*\ge65Z`$ for the two banks and $`O(n^2)`$ extra bits. Besides the two maps, include a fixed-length encoding of the source field basis and order and of the short term $`\psi`$. Reject malformed descriptions or treat them by a fixed cheap convention. Each valid term has an explicit small circuit. The seed field arithmetic uses $`O_\mu(n^2)`$ gates. No claim about how to generate the source parameters or labels is needed.

For every full address select the key **before** making the two reads. Interpret their XOR as the $f$ bit in the first case, using the displayed formula, or the target bit in the second. Ignore $D$ and toggle just the last output using a conjunction on the address. This defines the whole ordinary input to the test. It still costs at most $`2s(y)+O_\mu(n^3)`$ gates. In particular there is no third lookup for the seed.

On each successful seed fix the actual short term, and prescribe the $`8Z+1`$ support bits and the $B$ seed bits. Every map and labelling meeting those prescriptions then produces a word agreeing with the specified wrong flip **on all of** $C$, including the last bit. The final pair belongs to the protected set. The rest of this synthetic word may differ arbitrarily from the chosen minimum extension. This is exactly where speed on the cylinder is used. A fraction at least $`2^{-t-O(n^2)}`$ of candidate tables works for each such seed. Distinct seeds give disjoint cases by the protected representatives in the designated region. Multiply by $`\alpha 2^B`$ to obtain the claim.

## Which assumptions matter?

**Lower-only dispatch.** A valid rule on arbitrary words is to require a disagreement of the two final-pair bits differing in $D$ and a lower bound of at least $S$ on the reduced assignment on $J$. A putative circuit of at most $S$ gates must then depend on $D$ and have a nonconstant lower restriction. Substitution of zero for $D$ saves a gate at the first reader, by [the source argument](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md#saturate-a-partial-specification). The rule is sound even if the partial cost is much larger. It gives no way of computing that bound cheaply. If a direct uniform test operates solely on $C$ including its timing, then fast successes on the actual wrong flips give fast successes on the corresponding cylinders. The same implication holds with the separately stated cost bound on every completion. Simply knowing that some projected assignment has this property does not supply the test.

**Timing may depend on other input.** All the displayed flips have odd parity since the original word consists of two copies along $D$. A machine can keep parity in control for free in work moves and deliberately delay on even inputs after reaching the marker. This keeps the same exact verdicts and all the displayed rejection costs. Yet every proper cylinder also contains an even input. Thus even agreement of verdicts throughout a cylinder cannot substitute for the timing premise. This is a transformation of a putative fast machine. It does not exhibit such a machine.

**Some extra observations can be included.** Suppose the speed guarantee holds only after also fixing at most $`u=\lfloor S/n^2\rfloor`$ linear observations of all input bits over the binary field, consistently with the prescribed values. This includes the single parity guard. On the unrestricted coordinates choose a column basis of the matrix of observations. For any word agreeing on the pins, its discrepancy from the required observations is in the span of these columns by consistency. Toggle a subset of at most $u$ unpinned positions to remove it. Include a padded list of these addresses and flags in the candidate table. The interpreter simply toggles as directed and tests, without knowing the observations. This costs $`O(nu)=o(S)`$ additional gates and bits. For each qualifying table prefix some choice of the extra bits works. The log count loses at most $`O(nu)`$, with a further $o(S)$ loss in the gate lower bound. This tests the reach of the obstruction beyond literal adaptive probe rules.

**If there is no cylinder speed guarantee.** A weaker conclusion applies to every uniform machine fast on the displayed words alone. On a valid reduced-arity circuit description of size at most $S$, expand it ignoring $D$, flip the last entry and simulate the clocked test. This is a polynomial-time predicate in description length using padded $`O(Z)`$ descriptions and the length parameter. It accepts descriptions for at least $`\alpha 2^B`$ distinct reduced tables if that fraction of specified rejections is fast. Each such accepted table has cost $`\gt S-O(n)`$, since otherwise a single-address toggle would fit. This certifies near-minimality of the encoded computation. There is no lower bound here on the cost of indexing the description itself. The [multi-region consequence](transport.md) still applies on the actual one-head machine.

## Verification and limits

[Forest.lean](Forest.lean) proves the exact labelling count given a leaf-removal order and an enumeration of vertex assignments invariant under each single-bit flip. The two printed axiom lists use `propext`, and `Quot.sound` for the count. [forest.py](forest.py) checks 264 acyclic examples, ten cyclic obstructions and three parallel-edge controls, six finite forest proportions, 23 probability margins, 10,016 intermediate substitution values and 448 parity edits. The field maps, probability estimate, reductions and asymptotic cost calculations remain hand arguments.

The reduction is a consequence for efficient **recognition**. It does not construct an accepted hard table, prove that recognizing one is impossible, or turn an external marker into a free ordinary computation.
