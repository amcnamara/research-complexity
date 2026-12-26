# A false-layer obstruction with adaptive genuine tests

Keep (8)–(16), including the ordinary polynomial HC premise for any proposed upper bound. Here is a single explicit population at each sufficiently large order on which the surviving mean is **smaller than every inverse polynomial** for the class below. It works even at $`\beta=V^{-1+\epsilon}`$ for any fixed $`0\lt\epsilon\lt1`$, with parameters as in (12). No order of choices between the redesigns and the samples is changed.

## One population and the restriction on the proposal

Take $`n=\lfloor v^\alpha\rfloor`$, $`m=2n`$. Define $f$ on paired flags $`y_{i,z}`$ to ask whether one can choose $`t_i\in\{0,1\}`$ with $`y_{i,t_i}=1`$ for each $i$ and even parity of $t$. Use the two-state recurrence starting at $`(1,0)`$, copying the two states through the zero flag and crossing them through the one flag, then taking the two destination ORs. This is increasing, size $`O(n)`$. Take $U$ to contain exactly the one-hot encodings of all even strings. Its weight is $`b=n`$. In [the construction](population.md#the-old-population) we may equivalently use a part per transition with records for incoming state and chosen bit. Match adjacent states, require initial and final state zero, and make both choices with bit $z$ activate the same flag for that bit. The skip forbids both activating records. The proof is the same. Use this transition version for definiteness.

The wiring restriction below concerns only the **second computation** $F$, with all actual ordinary answers gone. Require a polynomial-size representation on the comparison inputs as depth $H$ of unbounded fan-in AND and OR above the following modules. Even negations in this auxiliary depth description are allowed after pushing them to the leaves. Include the replacement logic, assembly, guards and bypasses in this bound. Original binary circuit size including all tests remains polynomial. There is no depth bound inside actual ordinary HC calls.

* Arbitrary functions on at most $s_0$ fixed physical **data positions** per module, both signs, unbounded overlap between modules. Inside such a module the depth is arbitrary.
* Positive raw tests on **any** number of positions with polynomial ambiguity in the following sense. Write acceptance as a union of conjunctions of required raw signs. There need only be polynomially many distinct terms satisfied by each genuine input, with common bounds. The total set of terms can be exponential. This includes arbitrary ordinary functions of any fixed set if guarded by availability of every chosen sign. It also includes adaptive deterministic branching on genuine readings, stopping a path if its required sign is absent. Indeed each genuine word has at most one accepting path. A node with continuations $`Q_1,Q_0`$ costs at most three gates via $`(p_i\land Q_1)\lor (z_i\land Q_0)`$ on raw signs $`p_i,z_i`$. Pay all gates and signs. Polynomially many alternate paths per genuine word are also allowed.
* Nondata rails, constants and arbitrary already paid signals **constant as the parity string varies for each fixed seed**, including over opposite parity. Examples are total positive and negative counts and the number of groups above threshold, with any whole-weight tests based on them. Binary prefix banks cost at most $`O(N^2)`$ per full count. They can be used inside the preceding modules as advice, with their ambiguity bound required on all genuine words for each frozen advice value separately. Local group counts also fit the first class whenever $`D\le s_0`$.

The auxiliary representation can agree just on all $`W(y(t))`$ for one-hot inputs for both parities. It must be fixed before the seed. Arbitrary feedback through positive gates into the adaptive queries is allowed only to the extent that the resulting $F$ still has such a representation. A probe that branches on the **absence** of a sign is not provided by the positive branching rule.

For an integer $`1\le u\le n`$ assume

```math
 \frac{u s_0}{rD}=O(\log v),
 \qquad
 \frac{u}{(C\log v)^{H+4}}\longrightarrow\infty
 \quad\text{for every fixed }C\gt0 .
 \qquad (19)
```

In particular fixed $H$ allows $`s_0\le rD/(\log v)^{H+6}`$ using $`u=\lceil(\log v)^{H+6}\rceil`$. For $`0\lt\zeta\lt\theta\le\alpha`$, take $`u=\lfloor v^\theta\rfloor`$. This allows $`s_0=O(rD\log v/v^\theta)`$ and $`H\le(\theta-\zeta)\log_2 v/\log_2\log_2 v`$.

## Why the genuine reads disappear

Suppose along a subsequence the mean is at least $`\delta=N^{-C_1}`$. Use (16) with the given bound on missing signs. The expected value of $F$ on the even comparisons is at least $`3\delta/4`$ eventually. It vanishes on every odd comparison by (14) and the marked completion. Keep the first $u$ bits free and fix the others uniformly. Conditional on them, draw the free bits uniformly on the parity class completing the string to even. This gives the original uniform even string, independently of the seed.

For a module of the second kind, give a hypothetical genuine word all the variable live positives at once, preserve the fixed positive coordinates, and restore every complementary rail. It dominates the entire comparison family on raw inputs. Keep all frozen advice separately. Every term that can contribute anywhere is satisfied at this one word, so at most polynomially many contribute. Each becomes a conjunction of literals of the $u$ free bits or a constant. Indeed live negatives are blank throughout. This gives a depth-two representation at polynomial cost even if the original adaptive paths had unbounded length. A complemented module uses the dual representation.

For the first kind, before the permutation the $2u$ distinguished slot edges for these flags have pairwise disjoint endpoints in the first $`n_0`$ positions. Thus they form an ordered uniform matching there, with independent uniform physical switches among the $D$ sites of each group. A fixed module must see a switch to vary with its flag. For any prescribed $a_0$ switches the probability it sees all of them is at most $`(C_2s_0/(rD))^{a_0}`$. Reveal just those edges and positions successively. There are always $`\Omega(r)`$ possible edges left since $`u=o(v)`$. This calculation is **before** freezing the encoding, the advice values or any success. The supports are fixed. Hence the probability of seeing at least $`a_0`$ switches is at most

```math
 \binom{2u}{a_0}\left(\frac{C_2s_0}{rD}\right)^{a_0}
 \le \left(\frac{2e C_2u s_0}{a_0 rD}\right)^{a_0}.
 \qquad (20)
```

Take $`a_0=\lceil C_3\log v\rceil`$ with sufficiently large fixed $`C_3`$. By (19) the union over all modules has probability at most $`\delta/4`$. On every other seed the arbitrary local functions on these switches have truth-table DNFs of size polynomial in $v$, depth at most two.

Fix a good seed and outside bits retaining mean at least $`\delta/2`$ on the designated parity. The resulting depth at most $`H+2`$ computation is zero on the opposite parity. OR together $`\lceil 2(u+1)/\delta\rceil`$ translations by fixed even vectors under bitwise XOR. Uniform independent translations miss any one desired input with probability at most $`e^{-u-1}`$. A union bound fixes translations covering the entire class. They merely exchange input literals. This gives exact parity or its complement at depth at most $`H+3`$ and polynomial size in $v$.

For clarity, [Rossman, Theorem 6.1 and proof](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6) give the following weaker sufficient form for a depth $d_0$ AND/OR circuit of size $S_0$ on literals. Under independent restriction leaving each bit free with probability $`(C_4\log_2(2S_0))^{-(d_0+1)}`$, fixing others fairly, the probability of remaining nonconstant is at most $`e^{-1}`$ for an absolute sufficiently large $`C_4`$. This follows by taking decision-tree threshold one and restricting further if needed. Depth one can also be padded. The explicit constants in the proof permit growing depth. For either parity this probability is the probability at least one bit survives, tending to one by (19). This contradiction proves the claimed failure.

## A positive control on exactly this population

The population itself admits a deep positive redesign with **unit** survival. This checks the scope of the obstruction.

Use only group high bits for old edges. Require at least $d$ positive positions per group and all prescribed high dummies, leaving at most $`a+g`$ old highs at $q$. Require at least $`a-T_0`$ old highs outside the encoding pairs, where $`T_0`$ is the number of pairs. In each encoded bit require some orientation present on all $`g+1`$ repeated pairs. On a passing genuine upper input at most one orientation per bit is possible, since a second would cost $`g+1`$ extra highs. Demand an image in range for every vertex and at least one preimage for each target. With unique bits this is a permutation. All are positive tests on the two orientations. Route the old edges according to this permutation, requiring all fixed present template edges outside the code. Test the OR of the slots for each flag. In each marker row require all flags except possibly one. Use the positive two-state recurrence on the data flags, allowing either choice when both flags are high.

Every passing upper graph contains the required clique by filling the parts. Every low lift passes, including under arbitrary data-negative erasures. Binary routing costs $`O(v^4)`$ by enumerating ordered image pairs for each edge, with vertex equalities shared. Prefix counts and orientation tests, row ORs over omissions, transitions and assembly are covered by $`O(rD^2+r^2+v^4)`$ in total. All false layouts at $q$ are rejected, including malformed encodings. No conclusion on arbitrary populations follows from this control. In particular the earlier contradiction charges the depth **after** replacing ordinary replies and permits arbitrarily deep individual genuine tests.

## Closer to the faithful boundary for fixed depth

For fixed $H$ and $`s_0\le rD/(\log v)^{H+6}`$ the negative test even works when

```math
 \frac{\log(\beta dr)}{\sqrt{\log v}}\longrightarrow\infty .
 \qquad (21)
```

Indeed set $`z=\lfloor\min(v^{1/2},(\beta dr)^{1/3})\rfloor`$. Use $z$ in place of $`v^\alpha`$ in the population and the parity length, keeping $`c=\lfloor g/2\rfloor`$ and $`h\le c/2`$. The vertex and tag counts still fit. In (15) the first exponent has magnitude $`\Omega(\beta dr/z^2)`$ and the second is even larger in magnitude, both dominating $`\log v`$. In (16) one has $`(c-h)\log B=\omega(\log v)`$. The matching argument still leaves $`u=\lceil(\log v)^{H+6}\rceil\le z`$ bits. This proves the obstruction at (21), for instance at $`\beta=V^{-1}\exp((\log V)^{2/3})`$. Here the chosen population can depend on the rate. This last test alone makes no polynomial-price assertion in the smaller length $z$. The gap down to the sufficient $`\beta dr=O(\log N)`$ in (5) remains.
