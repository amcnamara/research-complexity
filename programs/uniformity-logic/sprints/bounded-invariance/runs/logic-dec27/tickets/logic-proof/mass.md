# What exponential mass says about a translator

**Control for [the converse](proof.md).** One checked family rules out polynomial-time translation to a particular complete proof system, even allowing a full truth-table fallback. The obstruction already applies to proof **length** for that target. It places a necessary condition on any p-optimal target, which may use other proofs.

## Imported local result

Use the [simultaneous construction](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6` with the [independent internal check](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) at `b013d5cfb2037c12dfa4676bfb46210b08a179e0`. These are premises for this comparison only.

For $`n\ge512`$ one explicit unsatisfiable CNF $`F_n`$ has $`N=\Theta(n^3)`$ variables, three distinct variables per clause and four uses per variable. A proof here is a fixed list of weighted subcubes of the Boolean cube. Each subcube forces a specified clause violation and may refine it with further literals on the formula variables. The weighted sum of indicators must be one **on every assignment**. No slack, approximation or extension variables are allowed.

The family has an explicit integer list of degree at most 15 and $`O(n^4)`$ binary bits, constructible in polynomial time. When using the pointwise identity, Boolean or complement equation multiples vanish on evaluation. Strip them from the formal upper proof. For the lower bound merge identical cubes and write $S$ for support and $M$ for absolute coefficient sum. With $`q=\lfloor n/8\rfloor`$ the check gives

```math
 S\ge(4/3)^{q/(16\cdot1682)}
 \quad\text{or}\quad M\ge2^{\lfloor n/2\rfloor-q}.
```

For integer coefficients $`S\le M`$, so $`M\ge2^{\Omega(n)}`$ at unrestricted degree. An unmerged list of signed units must already have at least that many entries. This lower bound covers replacements of the entire list.

## Two total Cook–Reckhow producers

Fix the [same baseline](sparse.md) $G$ in both. Choose the fallback tautology $\tau$ with outer connective disjunction. On input $0x$ return $G(x)$. On the other branch require a framed CNF $F$ and an explicit list as above. A valid list yields the syntactic formula $\neg F$. On failure, including a malformed frame, return $\tau$. In $`D_{\rm bin}`$ allow signed binary integers. In $`D_{\rm unit}`$ allow only individually printed $`+1,-1`$. No repeat counts. The syntax for $F$ is injective, and the truth-table branch reads all distinct variables without simplifying the formula.

Both are onto by the common branch. A satisfying assignment would make every list entry vanish, so a valid identity certifies the stated tautology. To see the polynomial verification clock even at arbitrary degree, check the source and consistency of each cube. For a list $`(a_j,C_j)`$ on $v$ distinct variables, compute the integer

```math
 \sum_{j,k}a_j a_k |C_j\cap C_k|
 - 2\sum_j a_j |C_j|+2^v
 =
 \sum_{x\in\{0,1\}^v}
 \left(\sum_j a_j [x\in C_j]-1\right)^2 .
```

The left side uses at most quadratically many intersections. A conflict gives zero, otherwise a union of $r$ fixed coordinates gives $`2^{v-r}`$. All counts have at most $v+1$ bits. With $m$ entries and at most $w$ bits per signed weight, the sums use $`O(v+w+\log(m+2))`$ bits. Zero is equivalent to the required pointwise identity. Thus this is a polynomial-time certificate check, with no enumeration of the cube on the list branch.

## Transfer and its limit

Use exactly $`\neg F_n`$ in both systems. Writing the formula adds $`O(n^3\log n)`$ bits, so the binary proof still costs $`O(n^4)`$ with ordinary linear-size framing. A unit proof from the list branch costs $`2^{\Omega(n)}`$ bits. The $G$ branch can return this string only with at least $`2^N`$ explicit padding bits. The fallback has a different outer connective. Therefore no polynomial length simulation from $`D_{\rm bin}`$ into $`D_{\rm unit}`$ exists. In the other direction a translator can retain the baseline branch or rewrite each checked unit as a binary weight, using the default for malformed proofs.

Every p-optimal target would instead admit a polynomial-time construction of its proofs of $`\neg F_n`$ from $`1^n`$, by composing the binary construction with its translator. If these proofs had to expand into polynomially many legal integer cubes on this same CNF, **some coefficient** would have absolute value $`2^{\Omega(n)}`$. This follows by dividing minimum mass by the number of terms. In particular no expansion to polynomially many signed units works. A coefficient of exponential magnitude can have linear bit length. Even a simple disjoint union of the two systems admits a linear-time translation from each one by adding a tag. No extraction into the restricted unit system follows from p-optimality or path inspection.

[Braulov, Filmus and Smal, *Hitting is Nullstellensatz in disguise*](https://arxiv.org/pdf/2612.37676v1#page=13), preprint v1 of 22 December 2026, Theorems 3.4 and 4.1, already compare Signed and Weighted Hitting and credit the strictness to Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. The qualitative separation has prior attribution. The calculation above spells out the input, fallback, verification and extraction costs for the checked local family. It does not rely on the unavailable communication or claim priority.
