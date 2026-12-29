# Linear checks that prevent splicing

GEOMETRY · 29 December 2026 UTC · [Read problem](thinning.md#precise-statement) · [Lean](Guard.lean) · [Finite controls](guards.py)

Two-parent copying has a strong limitation in this model. It is possible to block **every** new accepted word made by copying individual auxiliary bits from two accepted words, even allowing arbitrary public changes and a linear number of auxiliary edits. This costs only linear extra witness length and linear extra ports. The construction can be attached to **any** proposed short verifier, preserving the group-sum class. Used alone it admits every incorrect report with freshly chosen extra bits. This is a counterexample to a method of deriving a width bound. It gives no short sound certificate of reads.

## What is being protected

Pack all high and low names, table bits, reports and existing auxiliary bits into a message of $`n=\Theta(pw)`$ bits for the target budget. Auxiliary bits include claimed selector pins if any. Choose a binary linear map $E$ once at each length. Supply $`E(x)`$ as additional bits. Test membership and equality of systematic coordinates to the message $x$. Demand the original test as well, if present. Each accepting assignment has exactly one accepting extension, even on malformed inputs. Rejection is preserved under every extension. The original circuit pays for every connection as before.

At fixed $h$ and selector each public pin on the true test is constant or a function of a single group, including both reports at each used address. Hence taking any linear combination of the message preserves the required XOR form. Include constants in an arbitrary group. The functions for one group may depend arbitrarily on the bit position. No verification step computes a general linear encoding. Its **local equations** must be checked at the stated cost on the actual pins. All layouts here are nonuniform by length, fixed before $h$. There are no random verifier bits or error probabilities.

## A systematic core with local checks

Take $`N=2n`$ coordinates. Allocate four incidences per coordinate and eight per check on $n$ checks. Choose a uniform bijection of the two sets of incidences. Each check requires even parity and all occurrences are charged, including possible repetitions.

With positive probability every nonzero solution has weight at least $`\delta N`$ for $`\delta=1/2048`$ and large $n$. Indeed the $`4t`$ incidences of any word of weight $t$ satisfying all checks must go to at most $`2t`$ checks. For $`1\le t\le\delta N`$ the probability that such a word exists is at most

```math
 \binom{N}{t}\binom{N/2}{2t}
       \left(\frac{4t}{N}\right)^{4t}
 \le (16 e^3 t/N)^t .
```

For a fixed destination set this uses sampling without replacement. Sum up to $`\sqrt N`$ using a geometric sum with ratio $`16e^3/\sqrt N`$, and above it using the tail with ratio $`16e^3\delta\lt1`$. The sum tends to zero.

Fix a good incidence pattern. The solution space has dimension at least $n$. Choose coordinate projections forming a basis of its dual, assign the first $n$ coordinates of that information set to the message and constrain all surplus information coordinates to zero. This is a systematic linear core $`C(x)`$ with exactly one word per message. All $N$ core pins are auxiliary, including the $n$ copies. Test message equality and the zero conditions. Each check has bounded arity and uses a constant number of signed AND and OR ports by its truth table. There are $`O(n)`$ checks.

## No two-parent copy even with edits

Append $`Q=\lceil128n/\delta^2\rceil`$ further bits, each the XOR of two core pins. Check every equation separately. Some fixed list of pairs works simultaneously for all words so that

```math
 |\{i:E(u)_i=E(v)_i=1\}|\ge \delta n
 \quad\text{for all nonzero }u,v . \qquad (1)
```

To see this, sample each pair independently with replacement from the core. If the supports of the two core words already intersect in at least $`\delta N/2`$ places there is nothing to show. Otherwise each exclusive part has size at least $`\delta N/2`$. Hitting one of each has probability at least $`\delta^2/2`$ and makes both appended bits one. The mean number is at least $`64n`$. The probability of less than half that mean is at most $`e^{-8n}`$, enough to union bound over $`2^{2n}`$ pairs of messages. Choose the layout once. The total is still $`O(n)`$ additional pins and ports at constant extra depth, charging the last conjunction and all fan-out.

Let $a$ and $b$ be two parents and $x$ any message different from both. Apply (1) to $`x+a`$ and $`x+b`$. Every position in that intersection has $`E(x)`$ different from **both** supplied parents. Thus even if fewer than $`\delta n`$ extension positions may be set freely, all other positions copied bitwise from either parent cannot give an accepted extension for $x$. This includes copying an arbitrary part of the verifier graph, with full freedom on the original pins. If the original pins stay identical to one parent, uniqueness of extension forces its full word. The Lean lemma `twoParents` handles an arbitrary set of editable positions whose complement always meets the intersection.

## A growing number of parents on specified tests

For three parents, the bitwise conclusion fails for any binary linear encoding with at least two independent messages. The sum of three distinct messages is a fourth one. Each bit of its encoding equals the corresponding bit of at least one parent, by `threeParents`. This assertion concerns the code equations. Additional original checks may reject the fourth word.

There is an obstruction to a stronger copying rule that asks **all** inputs of one specified test to come from the same parent, allowing a different parent for every test. Fix an integer $`D\ge1`$. Put $`s=\lfloor\log_2\log_2 p\rfloor`$, $`r=s^D`$, $`K=\lfloor\delta r\rfloor`$. Add $`16n`$ parity pins on fixed windows of $r$ distinct core coordinates. Each parity check is evaluated by a depth-$`O(D)`$ tree of arity at most $s$, using a direct truth table per node and an equality to its pin. The nodes are internal gates. The added port cost is $`O(n r s 2^s)=p\log^{O(1)}p`$ with length $`O(pw)`$ including the core. One can append these windows alongside (1).

Choose the windows independently and uniformly. For a fixed message $x$ and at most $K$ parents all different from $x$, the probability a window agrees on the whole core tuple with **some** parent is at most

```math
 K(1-\delta)^r\le e^{-\delta r/2}
```

for large $p$. Each difference has at least $`\delta N`$ coordinates. With $`Q'=16n`$ windows, the probability at least half match is at most $`2^{Q'}e^{-\delta r Q'/4}`$. Union over $`2^{n(K+1)}`$ choices by padding a nonempty parent list by repetitions. The product tends to zero. Thus for some layout, more than half the windows of any new codeword disagree with **every** parent in their whole input tuple. This rules out the specified copying rule even when half the windows are excused. It does not require differences at all sites in a window. It gives no such assertion for freely combining pieces of an individual test, copying just its Boolean output or resynthesizing the verifier.

## A false report passing the checks

Use $`b=4`$, $`p=16`$ and, in each half, names

```math
 (0,4,8,12,1,5,9,13).
```

Start with a zero table. The second parent changes just table location zero to one. The third parent keeps the table zero and exchanges zero and one in the first half. Give each parent the correct reports. The coordinatewise sum of the three true inputs has the changed table and the exchanged names. It still has the reports from the second parent, so **two reports are wrong** at rows zero and four. Both requests at every used address are present. The sum of their three extensions passes all linear checks by linearity. Even just flipping a single report and providing a fresh extension passes these checks. With a real read test attached, its soundness must come from further constraints.

[The finite test](guards.py) uses an eight-bit core on a nibble with the other-three parity per data bit. It exhausts ordered triples for pair checks and ordered quadruples for triple windows. It uses all pairs at the fixed sixteen-read size to demonstrate the false report. This finite list has quadratic size and is separate from the asymptotic sampling proof. The attached longer tests use [the recoded histories](prefix.md) and a prescribed list of windows. They compare freshly encoded changed requests with obsolete histories and false reports. Extending a false history consistently preserves the base rejection exactly.

## Comparison

Sparse checks with linear distance are classical, as in Gallager, [1962, p. 21](https://luca-giuzzi.unibs.it/Research/Coding/Files/Gallager.pdf#page=1). The intersecting support property is classical too, as in Cohen and Lempel, [1985, p. 35](https://www.sciencedirect.com/science/article/pii/0012365X85901906), and Borello, Schmid and Scotti, [6 June 2024, Definition 1.3, p. 3](https://arxiv.org/pdf/2406.04034v1#page=3), [journal edition](https://doi.org/10.1016/j.jcta.2025.106023). The counting proofs above include the extra requirements of linear overlap or whole-window separation, a sparse verifiable description, preservation of the exact group sums, and unique extensions at a physical port budget. No priority claim for coding results is intended.
