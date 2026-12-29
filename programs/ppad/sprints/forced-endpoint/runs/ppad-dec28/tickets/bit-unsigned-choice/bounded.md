# Extension to a supplied bound on the number of members

The proof needs a short list of masks isolating each potential target. Here is one way to extend the [same rule](choice.md) to a printed predicate with between one and $K$ members, given positive $K$ in unary or a fixed polynomial bound on the input length. There is still one deterministic bit test at a proposed member. No list of members or separate uniqueness guarantee for a particular mask is supplied.

Assume $`m\ge1`$. Put $D=4mK$. For each modulus $`1\le d\le D`$ and each residue $`0\le r\lt d`$, try the mask $`u\bmod d=r`$ on the integer represented by the word. As before also require original membership and inequality to the observer.

**Isolation.** Fix an actual target $y$. The product $B$ of the positive absolute differences between $y$ and each other member, with empty product one, satisfies $`1\le B\lt 2^{mK}`$. If every modulus identified $y$ with another member, then every $d$ would divide $B$. This would force the least common multiple of the first $D$ integers to divide $B$. But

```math
\mathop{\mathrm{lcm}}\nolimits(1,\ldots,D)
\ \ge\ \binom{D}{D/2}\ \ge\ 2^{D/2}.
```

For the first inequality the binomial coefficient divides that least common multiple. For each prime $`\ell`$, count multiples of the successive powers $`\ell^j`$ in the factorials. The difference $`\lfloor D/\ell^j\rfloor-2\lfloor (D/2)/\ell^j\rfloor`$ is zero or one and vanishes past $D$. The sum is at most the exponent in the least common multiple. For the second inequality, each ratio $(D/2+i)/i$ for $`1\le i\le D/2`$ is at least two. The contradiction proves that a tried residue class isolates $y$.

Hence every pair has a direct discovery in one direction. Explore from the given member up to $K$ words, returning zero if another appears. The same [terminal component rule](Terminal.lean) picks exactly one on every nonempty set up to that bound. There are no positives on the empty set and no total requirement above the cap. This is still local verification of a proposed word. It does not produce an initial member.

**Cost.** There are $D(D+1)/2$ masks. A comparison to a fixed residue can be built by scanning the bits, doubling the running remainder, adding the next bit and subtracting $d$ when needed. This uses $`O(m\log(D+2))`$ additional Boolean gates and references per mask. In [the clock calculation](cost.md) take $A=L+m+K+2$ so $`B_0`$ still covers each inner code. Replace the $12m$ role and mask runs by at most $KD(D+1)$. In particular the total direct pick count is at most

```math
K D(D+1)(16m^2+18m^3).
```

Allow $`KD(D+1)(32m+2+36m^2)`$ additional direct membership checks including rechecking every retained discovery. Include the initial test once. Nested costs per predicate are unchanged with the increased $A$. Storing edges, comparing names, maintaining the queue and checking paths all take polynomial time in $K,m,D$. For instance a bound including those scans is $`O((K+D+m+1)^9(B_1^2+T(B_1)))`$ by the same printing and simulation estimates. This gives a uniform clock even outside the size promise. No bound polynomial in just the bit length of a binary $K$ is claimed.

## A conditional consequence for accepting paths

With the ordinary triple test, this gives $`\mathrm{FewP}=\mathrm{UP}`$. More generally the same premise relative to a shared oracle $O$ gives

```math
\mathrm{FewP}^{O}=\mathrm{UP}^{O}.
```

Fix a nondeterministic polynomial time machine with a polynomial bound $K$ on its number of accepting paths on each input, taking $`K\ge1`$. On the given input print a predicate for a single accepting path. Use an ordered choice at every branch, a unique encoding of each choice, and a fixed padding rule after halt and at deterministic steps. Reject all noncanonical encodings. Deterministic verification simulates that path, including the same oracle, in polynomial time and can be printed as in [the clock calculation](cost.md). The resulting words are in bijection with the accepting paths. The new machine guesses the fixed-width word exactly once per possibility and accepts just when the deterministic test above selects it. A nonmember of the language has no accepting path. A member has exactly one. The reverse inclusion follows from the bound of one.

The premise concerns *all* printed predicates with the indicated pick promise. The derived equality concerns decision languages. Nothing here establishes the premise or an unconditional collapse. In particular [Beigel's relativized path hierarchy](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html) gives an oracle separating the two path classes. At that oracle the required primitive cannot exist. That oracle therefore cannot be a separation satisfying this ticket's premise.
