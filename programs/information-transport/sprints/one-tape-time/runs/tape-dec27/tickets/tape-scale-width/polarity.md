# One reply language and two controls

The claim in [width.md](width.md) concerns the supervisor's **specified** distribution. Under a width bound on only one reply, a single oracle can defeat the motion conclusion for that distribution throughout the threshold range. The machine can even be deterministic and halt on every input.

## The equality constraints of the source

At every sufficiently large $n$ and allowable $S$, write $`\pi_{n,S}(p)`$ for the triple $`(x,y,c_u(x,y))`$ naming the bit at table position $p$ in [the source](width.md#rechecking-the-full-source). A binary word $T$ of length $N$ belongs to the support exactly if

```math
\pi_{n,S}(p)=\pi_{n,S}(p')\quad\Longrightarrow\quad T_p=T_{p'}
\qquad\text{for all }p,p'.
```

Necessity follows from copying. For sufficiency assign each used seed coordinate its common value and fill unused ones arbitrarily. The gate count places **every** such completion in YES.

Use one oracle across parameters. At length $`m=N+S`$ ignore the first $S$ bits and answer one iff the last $N$ bits violate the displayed condition. The length identifies the pair uniquely since $`n=\lfloor\log m\rfloor`$ for large $n$. Use constant zero at all other lengths, including the finitely many small cases excluded above.

* **Cheap one.** A layered program guesses a triple, waits for its first occurrence, stores the observed bit and accepts once another occurrence disagrees. Membership of a position in the guessed class is fixed by its layer and length. Width at most $`3tq+2`$ suffices, at most $m$ eventually since $`tq`$ is polynomial in $n$. The width bound for reply one therefore holds at every length up to $`N^2`$ with width at most $`N^2`$.
* **Expensive zero.** Across the cut after the padding and the first half of the table, every triple occurs in both halves. To see this, hold the top bit of $u$ fixed to pick the half. There are complete $f$-bit coefficient blocks below it, including the constant block in the low-to-high coefficient convention. Varying just the constant makes the outer value arbitrary for any fixed $x$. The low $j$ bits of that value can prescribe the inner constant with the rest zero, since $`j\le f`$ eventually. This reaches every $z$ at each $y$. Even if coefficients were taken in the reverse order, varying any full block works at nonzero $x$, which already gives $`\Omega(tq)`$ triples in both halves. With the stated convention, use the left halves and right halves of all $`2^{tq}`$ completions, fixing the padding to zeros. The zero relation on these pairs is the diagonal. No zero rectangle covers two diagonal entries. A zero program needs width at least $`2^{tq}`$ by cutting accepting paths there. Indeed $`tq\ge nk^3\ell`$ grows faster than $n$.

## One short accepting path on the entire law

Preinstall the unary padding length on the common tape, with a region to store the input. A fixed machine appends $S$ zeros, then appends and copies the table in input order with at most $`N+S+O(1)`$ work moves. It submits once. On reply zero it accepts immediately. On reply one it uses any exact total decision on the stored word. Such a fallback exists even by the common-preparation convention alone. A finite membership list can be placed beyond the storage region for comparison after submission. It is identical on all words of these parameters and irrelevant to the movement on the fast branch. For parameters outside the construction a common initial flag selects the exact fallback unconditionally.

Thus the machine gives the exact verdict everywhere, including YES tables outside the support. It reads no oracle information before the reply, and it uses only one query of length at most $`N^2`$. Every source sample gets the fast branch. Uniformly $`S=o(N)`$ and $`(S/n)^{1/3}\to\infty`$. Hence the exceptional mass in the proposed one-polarity extension would be **one** for all large $n$, for every fixed positive movement constant. Complement the oracle and reverse the reply test if the width guarantee is for zero instead. This example concerns this source, leaving other possible laws undecided.

One attempted repair would certify ones, allow arbitrary guesses of zero and appeal to monotonicity of acceptance under enlarging the oracle set. This machine is allowed to use negative replies freely. Even in a monotonicity argument, **repeated words** would need attention. Independent guesses could yield both replies on the same mixed word, so a suboracle realizing them need not exist. The [earlier positive reduction argument](../tape-scale-queries/polarity.md) at `69e938735126c4e58ee2eac0151020e14805ebc2` fixes one common retained set. Its premise is absent here.

## Dense control for the two-program theorem

For length $m$ large, let $`d=\lfloor\log(m/2)\rfloor`$. Take $`2^d`$ data bits first, then ignored padding and a final $d$-bit address. Reply with the indexed data bit. Each reply occurs on exactly half the words. For either reply, guess the index, check its data bit when encountered and verify the address bit by bit at the end. Width $`O(2^d)`$ suffices, even at most $m$ with a shared start and accepting sink. For short lengths use a constant oracle. Deterministic ordered evaluation needs at least $`2^{2^d}`$ states at the end of the data because a different suffix address can witness any difference of data vectors. Thus [the movement theorem](width.md#claim-and-quantifiers) applies to dense reply sets with exponentially many distinct deterministic continuations.

For a sparse warning, a program accepting just $`000,111`$ has a positive continuation for each individually observed bit at its position in $`010`$. It has no accepting path through those bits together. The same error with a long interrupted word would let different visits choose incompatible witnesses for a single submission.
