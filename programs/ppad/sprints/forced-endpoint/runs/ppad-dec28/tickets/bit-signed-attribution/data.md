# An exact count, one face and a list give different guarantees

[Alternative obligation](../../../../../../OBLIGATIONS.md) · [Lean](Inventory.lean) · [Synthetic tests](fixtures.py)

The global unsigned count already has a classical interpretation. Here are scope tests for the [printed seam](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) and the [few-face comparison](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md). These deductions concern exact deterministic polynomial-time maps of gate lists. A class in the last column means **total languages mapping into the promise on every input**.

| Information in addition to the board promise | Equivalent promise decision | Total languages |
|---|---|---|
| Exact polynomially bounded number $F$ of full faces, with or without any one face | Read the tag of the unique active word | $`\mathrm{UP}\cap\mathrm{coUP}`$ |
| Only $`F\in\{1,5\}`$, with any one full face | A given default bit flipped if there is an active word, with at most one active word | $`\mathrm{P}^{\mathrm{UP}[1]}`$ |
| Only $`F\le5`$, with a **positive** full face | Same default and flip problem | $`\mathrm{P}^{\mathrm{UP}[1]}`$ |
| Complete explicit list of full face addresses | Evaluate their signs and add in time polynomial in the augmented input | $`\mathrm P`$ |

The first row already holds for fixed $`F=5`$, with a fixed positive face available. The next two rows use a single deterministic query to a fixed UP language, with the option to negate the reply. In the second row the value three is excluded. In the third row the given sign matters. No classification of the unrestricted $`F\le5`$ case with an arbitrary sign is inferred from those two rows. Equality of the first two **language classes** is equivalent to $`\mathrm{UP}=\mathrm{coUP}`$. Indeed one query contains UP and coUP, and under closure by complement the selected reply or its negation can be verified unambiguously on each side.

## Conventions

Use $`S=36m`$, $`W=tS`$, $`m\ge1`$, $`t\ge2`$ and $`0\le R\lt t`$. Split the rectangle $`[0,2W]\times[0,W]`$ into unit cells along the southwest to northeast diagonal. Assign a face to its cell. The right half starts at cell column $W$. All exterior labels are $2$ except at $`(W-1,0),(W,0)`$, labelled $`0,1`$. A full face has all three labels. Its sign is positive for a cyclic rotation of $012$ in counterclockwise order, negative otherwise. A charge is the sum of these signs. Write $d$ for right charge. The decision is $`[d\gt0]`$.

Only boxes of side $S$ in the fixed partition count. In either half all nonzero box charges agree in sign. Every box containing a full face has a nonzero box within Chebyshev distance $R$ in its own half. Consequently an occupied half has nonzero charge. Count every full face in $F$, including cancelling pairs.

The signed boundary rule in [Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) gives the charge as the number of $01$ edges minus $10$ edges on the counterclockwise boundary. Each internal edge cancels its reverse. Thus total charge is one. If $`F_+`$ and $`F_-`$ are the two sign counts,

```math
F=F_++F_-=1+2F_-,\qquad (\text{left charge},\text{right charge})=(1-d,d).
```

## Test one. Hide any exact count behind identical walls

Ikenmeyer and Pak give the Sperner count identity in [v1, §1.2(2), p. 5](https://arxiv.org/pdf/2204.13149v1#page=5) and discuss both directions of the counting correspondence in [§1.3(5), p. 8](https://arxiv.org/pdf/2204.13149v1#page=8). [Claim 8.2.1, p. 49](https://arxiv.org/pdf/2204.13149v1#page=49) gives the explicit circuit construction for SourceOrSink, using an additional detached arrow per accepting word. Their Sperner example has a triangular domain. The following rectangular realization keeps the entire set of box walls fixed.

Let $C$ be a circuit on $n$ bits and $`M=2^n`$. Set $`S=36M`$, $`t=2`$, $`R=0`$. Start with all interior labels $2$. The lower face of cell $`(W-1,0)`$ is positive. It is the sole full face and can be supplied. For each accepting index $i$ set $`y=4(i+1)`$ and change exactly two interior vertices,

```math
(W-5,y)\mapsto0,\qquad (W-4,y+1)\mapsto1.
```

They form a diagonal. The lower and upper triangles there have words $021$ and $012$. No other edge of type $01$ or $10$ is introduced, so this adds exactly one face of each sign. No changed vertex lies on any box perimeter. All faces lie in the same charged left box. Its only port is the exterior one. Every circuit therefore gives

```math
d=0,\qquad F=1+2\#C .
```

Counting negatives supplies a total $`\#\mathrm P`$ function on well-formed prints, taking zero on syntax errors. It computes $`(F-1)/2`$ even without agreement or coverage. Conversely the map above realizes $`\#C`$ **exactly** in that normalized count, including the zero case. This is a parsimonious reduction to the normalized count. The raw count has the displayed affine offset. The threshold stays constant. Even complete knowledge of the boundary labels and one original face cannot determine $F$ on these boards. The circuit description itself is available throughout the printed model.

## Test two. Knowing the exact count

If a promised count $k$ is given in binary with a fixed polynomial bound, guess $k$ canonical addresses in strictly increasing order. Check that all name full faces. Given $`F\le k`$ the list exists exactly at equality and is then unique. Verify signs by evaluating the labels. With $`F=k`$ this gives a single active word carrying the threshold as its tag. Fixed-length representations reject nonzero unused padding. An excessive advertised count can be capped by a syntax check. No face enumeration is required to **print** this verifier. A complete explicit list allows direct summation even if it is long compared with the circuit.

For the converse take a circuit with exactly one active word $i$ and tag $b$. Use the same blank rectangle as above. A seam slot $j$ has bottom height $`y=4(j+1)`$ and labels $`z,1-z`$ going up at $`x=W`$. The two full faces have words $`(2,z,1-z)`$ on the left and $`(z,2,1-z)`$ on the right. The contribution to $d$ is $`2z-1`$.

* When $`b=1`$ place two seam slots $`i,i+M`$ with $`z=1`$.
* When $`b=0`$ place seam slot $i$ with $`z=0`$ and the interior diagonal from test one at height $`4(i+M+1)`$.

Slots are separated by at least four in their starting heights, the largest used height is $`8M+1\lt S`$, and the diagonal is separate from the seam. All full faces besides the fixed positive one come from the listed edges. Thus $`F=5`$, $`d=3b-1`$ and $`1-d=2-3b`$. Only the two bottom boxes at the seam are occupied and both are charged. This works with at most three ports per box including the exterior. It does not establish a two-port construction.

For a total input language the unique word with tag gives UP witnesses on each side. Conversely tag the two disjoint unambiguous verifiers by side, with a unique encoding per accepting path. On every input exactly one word verifies. This proves the first row without asserting an unambiguous extension on malformed or overfull inputs.

## Test three. Knowing only the cap

Given one face, use its physical half as the default. When $`F=1`$ the default is correct. For a **positive** supplied face and $`F\le5`$, a wrong default requires the half containing it to have strictly negative charge by agreement and coverage. This takes at least two negatives there and at least two positives in the other half. Including the given positive costs five. This extends the [positive-face observation through three](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/small.md#what-three-faces-allow-on-a-long-side).

In either stated cap variant, activate a word exactly when it gives a sorted list of five full faces and the computed answer differs from the default. There is at most one such word on the promise. For $`F\in\{1,5\}`$ this works even with a supplied **negative** face.

Conversely start with a default bit $a$ and a circuit with zero or one active word. For $`a=0`$ use the blank board. For $`a=1`$ set $`(W,1)`$ to zero. The old lower face now has word $010$ and the upper face of $`(W,0)`$ has word $120$. This is the only full face. Supply the positive face of the chosen base. If word $i$ is active, insert slots $`i,i+M`$ with $`z=1-a`$. For $u$ active words, $`u\in\{0,1\}`$,

```math
F=1+4u,\qquad d=a+(2-4a)u,\qquad [d\gt0]=a\mathbin{\oplus}u.
```

At $`u=0`$ only the default half is occupied. At $`u=1`$ the charges are $`-1,2`$ in some order. Agreement and radius zero hold. The earlier [zero-versus-one example](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) gives the left default. Moving the base to the right allows a query whose answer is negated.

For a total language, existence of the flip word is a UP query by composition. In reverse, compute the two possible final outputs of a deterministic one-query machine without asking the query. Use the no-reply output as default. If the outputs differ, use the UP verifier on its query. If they coincide or no query is made, disable all words. This costs a uniform polynomial unrolling of clocked machines and works on every input.

## Encoding and coverage

Use the pinned seam format. Let $`\ell`$ denote binary length with $`\ell(0)=1`$, $`p=\ell(2W)=n+8`$, $`q=\ell(W)=n+7`$. With $i$ inputs and $g$ gates set $`w=\lceil\log_2(i+g+2)\rceil`$. Two constants, arbitrary binary truth tables, fixed-width earlier-wire indices, two outputs and unary input and gate counts cost

```math
B(i,g,2)=i+g+2+g(4+2w)+2w .
```

Add $`2(\ell(S)+\ell(t)+\ell(R))+3`$ bits of geometry to $`B(p+q,g,2)`$ and $`p+q+1`$ for a supplied face. A separate binary exact count can use $`2\ell(F)+1`$ further bits if needed.

For a source list of $f$ gates, all three constructions use $`g\le f+4p+5q+32`$. Obtain $j$ by subtracting one from the high $`q-2`$ bits of $y$ above its two low bits. A borrow chain costs at most $2q$ gates. Reject $`j\ge2M`$, including underflow, and require the second lowest bit of $y$ to vanish. Use the low $n$ bits of $j$ as the word, bit $n$ as the copy selector and the lowest bit of $y$ as the endpoint selector. One source circuit suffices. Compare $x$ with $`W,W-5,W-4`$ and $y$ with one. The four equalities and range test take at most $`3p+2q`$ gates. The remaining constant logic selects the seam, the diagonal or the base, with the diagonal using $`x=W-5`$ at the even height and $`W-4`$ at the odd height. Two-input conjunctions for the three choices and multiplexing the two output bits fit in 32 gates. The exterior overrides the circuit. The print has length $`O((f+n+1)\log(f+n+2))`$.

For verification in the opposite direction, one face uses three label evaluations and linear address work. With $k$ sorted candidates the cost is $`O(k(g+p+q+\log(k+1)))`$ gates including a signed accumulator, plus the input fields. Polynomial padding can retain the input length. A polynomial bound is needed to write a guessed list in this argument.

[fixtures.py](fixtures.py) checks 346 synthetic boards at widths zero through three. It compares direct labels with the address tests, enumerates possible full faces from the non-background vertices, checks every box perimeter and verifies the supplied face, counts and signs. [Inventory.lean](Inventory.lean) checks the sorted-list criterion, the five-face inequality, unsigned arithmetic and a Boolean singleton observation. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` or subsets. The geometric isolation, gate budgets and complexity implications are hand arguments.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-attribution
python3 -B "$d/fixtures.py"
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Inventory.lean")
```
