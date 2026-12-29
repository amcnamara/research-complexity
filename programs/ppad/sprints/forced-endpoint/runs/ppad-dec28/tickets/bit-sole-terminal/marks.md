# A mark cannot in general be made the only terminal by local probes

**Scope.** [The circuit comparison](terminal.md) concerns complete printed descriptions. This test examines a proposed way of importing a more general unique verification relation into that setting. A transformation can ask whether a named word is accepted. It can change the whole graph and is allowed arbitrary cycles. The conclusions are about **transformations with this access**, including nonuniform ones. They do not separate ordinary circuit classes.

In this model uniqueness by itself is insufficient. Even for one balanced bit of the sole accepted word, a sharp finite obstruction already appears with one input. A product bound handles simultaneous access to many inputs. It yields one Boolean oracle where the witness is unique on **every** input, yet even transformations with polynomial advice cannot represent its label this way. The target may even have multiple answers if they must all give the right label.

## The one-row test

One row has $M$ locations and exactly one marked location. A probe tests one cell. A fixed tag of the mark is wanted. No tag has more than $b$ preimages. A balanced bit has $b=M/2$ for even $M$, and the entire marked name has $b=1$. Each bit value has an unambiguous certificate on its side, namely the marked name. The input conveys no free information about the location.

Allow a deterministic transformation with $p$ probes of preprocessing, at most $q$ further probes per **whole proposal** $S(u)$ or $P(u)$, and at most $e$ for the label of an answer. Count every adaptive probe to the input, including any use through generated data. The graph is finite and fixed by the input. Its size and computation between probes are unrestricted. Width can depend on preprocessing. On a good row require a valid distinguished source and the desired label on every eligible endpoint. Requiring one other endpoint, constant red colour and its second physical bit as label is a special case. No correctness is required on the empty row.

Put $d=p+4q+e$. There are at most $b+d$ possible locations on which this transformation is good. Consequently success everywhere requires

```math
p+4q+e\ge M-b. \qquad (1)
```

**Proof.** Blank the row. Run preprocessing. Charge a failed-source certificate if the three source checks fail, using at most three proposal evaluations for those checks together. Otherwise at least one nonzero endpoint exists by finiteness. Fix any one of them for the argument. Certify it by four proposal evaluations and read its label. This choice can be made existentially, independently of the costs of locating an endpoint. We use a transcript for *one* of the two cases. There is no need to check source validity again in the endpoint case. Invalid syntax detected in preprocessing may use a failure certificate immediately. All off-promise procedures may be capped with defaults, preserving the specified good runs.

At most $d$ cells were inspected. Putting the mark anywhere else preserves every step of this transcript, by induction on adaptive replies. In the failure case no such row can be good. In the endpoint case the same endpoint and label persist, so at most $b$ other locations can be good. This proves (1). The same proof applies to any name tests with a label, at least one accepting name even on the blank row and at most $d$ probes per test, if goodness requires all accepted labels correct.

This is the use of totality. A verifier accepting only a marked location has no accepting name on the blank row. A graph can have an arbitrary number of endpoints there, or fail the source checks, and still supplies the needed transcript.

**Printing matters.** A materialized printout belongs in the preprocessing charge. If instead each output bit is generated separately by a tree of depth $a$, an entire $N$-bit print can be charged at most $Na$ probes plus shared preprocessing, without assuming that all bits are needed. Thus polynomially many printed bits at polynomial probe cost in $`\log M`$ cannot evade (1) for a balanced bit. This says nothing about the cost of inspecting a complete verifier circuit whose individual gates may carry extra information.

## The factor four is attained at locality two

Take $`4q\le M/2`$ and split $4q$ of the tag-one locations into four fixed disjoint groups of $q$ cells. Denote their nonempty indicators by $A,B,C,D$. Name the four-bit vertices $`s=0000`$, $L=1100$, $T=1001$, $X=1111$ and $Y=1110$. All four-bit constants in this table are words.

| Key | $S$ on the first two input bits | $P$ on the last two input bits |
| --- | --- | --- |
| $00$ | $L$ | $s$ |
| $01$ | $L$ | $0100$ if $D$, else $L$ |
| $10$ | $X$ if $A$, else $Y$ | $T$ if $B$, else $0001$ |
| $11$ | $1000$ if $C$, else $T$ | $T$ |

Each whole proposal consults at most one group. The print at $K=2$ has 101 bits in the [specified layout](../bit-prefix-loss/blocks.md#exact-layout). Only four entries of individual Boolean tables vary, one per group. Preprocessing and label cost are zero in the proposal model. Materializing the whole print uses at most $4q$ probes.

Every tail belongs to the range of $P$, contained in $`\{s,L,T,0100,0001\}`$. The two unnamed words there have successor $L$ with predecessor $s$. Directly the only edges are

* $`s\to L`$ always, with $P(s)=s$,
* $`L\to T`$ exactly when both $C,D$ vanish,
* $`T\to X`$ when $A$ holds, or $`T\to Y`$ when $A$ fails and $B$ holds.

On a singleton row at most one group is active. Without one, the terminal is $T$. With one, the terminal is $L$, $X$ or $Y$. There is always one nonzero endpoint and it is red. Its second bit is correct on exactly $M/2+4q$ positions. For $M=8q$ the four different changes to the two incident edges of $T$ attain equality in (1) on every row. There is no general conversion of this finite example to a cheap print when $M$ is exponential in the witness width.

## Many inputs and shared observations

Let a table have $r$ rows, each with one mark in $M$ possible columns, all using the same tag. For each requested row, tests can inspect **any** row. They may use completely different names, graph sizes and probe sets at different inputs. Fix the whole transformation, including all advice, before counting tables. Use the certificate bound $d$ per requested row as above.

Fix any set $J$ of $j$ rows and the marks in every other row. The number of completions good at every row of $J$ is at most

```math
(b+d)^j. \qquad (2)
```

**Proof.** For $j=0$ there is at most one table. Otherwise choose $`i\in J`$. Temporarily blank all rows of $J$ at once. Use the preceding certificate at $i$ on this partial table. The certificate either fails the source test or has a fixed label. Every good completion satisfies at least one of these conditions.

1. The mark at $i$ has that label. There are at most $b$ ways to fix this one row. For a failure certificate this case may be omitted.
2. Some queried blank cell becomes marked. There are at most $d$ choices of this cell, each fixing one entire row of $J$. It need not fix row $i$.

In each branch retain the correctness requirements on the $j-1$ rows still free. Apply induction and sum the upper bounds, even if they overlap. This proves (2). The conditioning never assumes independent correctness of different rows. Independent copies of the four-bit example attain (2) for the balanced tag and $d=4q$.

[Product.lean](Product.lean) proves this induction for arbitrary label types and a finite set of successful completions under the transcript implication. The construction of the transcript is the hand argument above.

## One oracle against nonuniform descriptions

There exists one Boolean oracle with the following properties.

* Each $n$-bit input $x$ has exactly one $n$-bit witness $w$ for $`n\ge1`$. One oracle bit verifies it. The wanted tag is its first bit.
* For all sufficiently large $n$, every deterministic transformation encoded in at most $`2^{n/4}`$ bits with certificate probe budget at most $`2^{n/4}`$ is good on a fraction at most $`1/2+2^{-3n/4}+2^{-n/4}`$ of the inputs of that length. Use any one fixed explicit description convention for the preprocessing, two proposal procedures and decoder. This includes nonuniform polynomial-size Boolean oracle circuits, with their wiring and advice. The result permits queries to other rows and lengths.

To see this, encode the oracle by one independent table at each length, using addresses $xw$ of even length $2n$. All other addresses have answer zero. Set $`r=M=2^n`$ and use independent uniform mark locations. Fix a length and everything outside its table, and fix one transformation. The outside replies are simply constants. Let $G$ be its number of good rows and $`\rho=(b+d)/M`$, with $b=M/2$. For $`t\ge0`$, expand the product of one plus $t$ times each goodness indicator. For a subset of $j$ rows, (2) bounds the probability that all of them are good by $`\rho^j`$, even after fixing the other rows. Hence

```math
\mathbb E(1+t)^G\le (1+t\rho)^r .
```

For $`0<\gamma\le1-\rho`$, take $t=\gamma$. Applying the nonnegative moment bound, $`\log(1+u)\le u`$ for $`u\ge0`$ and $`\log(1+\gamma)\ge\gamma-\gamma^2/2`$ gives

```math
\Pr[G\ge(\rho+\gamma)r]
\le \frac{(1+\gamma\rho)^r}{(1+\gamma)^{(\rho+\gamma)r}}
\le \exp(-r\gamma^2/2).
```

This uniform estimate also holds without fixing other lengths. With $`\gamma=2^{-n/4}`$ and the specified budgets, $`\rho\le1/2+2^{-3n/4}`$. At most $`2^{1+2^{n/4}}`$ strings describe transformations within the length budget. Their union bound times $`\exp(-2^{n/2}/2)`$ is summable over $n$, with tail less than one. Some oracle therefore satisfies all the assertions beyond a single threshold. The count is over all descriptions, so choosing advice after seeing the oracle cannot escape it.

For precision, fix total bounded procedures as in the one-row test. Description strings may be read by a fixed interpreter with explicit clocks, with default outputs on invalid syntax, timeout or excess probes. For a standard finite circuit encoding, even all possible query addresses at a given length form a finite set. The probability argument needs only finite conditioning on those other cells. Equivalently condition on the finitely many outside tables touched on any branch. If the transformations use only polynomial size and polynomially many probes, their description and verification budgets fit the displayed caps for all sufficiently large $n$.

**Consequence for the pairing.** Relative to this oracle the total unique witness relation cannot always be supplied with the [pairing of rejected words](terminal.md#which-unique-witnesses-suffice) by polynomial-size oracle circuits. If it could, the two directions, with zero as the special slot, would already be proposals of a graph with one terminal, and its label would be correct everywhere. The obstacle persists even after changing the witness format or adding auxiliary words if the proposed new presentation has a cheap correct label for every input. Likewise a reduction to an easy-root graph with the bit in a fixed physical prefix would give exactly such a label. This argument concerns representation and permits arbitrary computation between probes in the finite bound.

No oracle is supplied in the ordinary print model. The result rules out a general conversion that treats verification as membership probes, including a relativizing one of the bounded kind just defined. It does not refute an implication between ordinary nonuniform size hypotheses, nor does it decide what transformations could use the syntax of a particular verifier.

## Reproduction

[marks.py](marks.py) prints both maps, checks all edges at all sixteen switch settings and verifies that each whole proposal depends on at most one switch. The changing print positions, indexed from zero, are 51, 52, 62 and 63. For $M=16$ and three rows, $q=1,2$ give 1,728 and 4,096 good tables out of 4,096. The replay also enumerates all 110,592 triples of deterministic one-cell tests on three rows with four locations each. A test selects the cell and both possible replies. The maxima of simultaneous good tables by zero, one, two or three cross-row tests are 27, 18, 15 and 10. These finite examples check the constants. The general result uses the induction.

Run at the repository root with the pinned Lean 4.19.0 toolchain and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sole-terminal"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Product.lean")
python3 -B -Werror "$T/marks.py"
node graph/github_math.cjs "$T/marks.md"
```

The axiom report for `SoleProduct.bound` uses `propext`, `Classical.choice` and `Quot.sound`. The Boolean oracle argument, the product moment and the four-bit construction are hand proofs. See the [source and scope record](comparison.md) for prior work.
