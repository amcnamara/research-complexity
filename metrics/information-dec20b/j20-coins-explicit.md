# Uniform generation under triple transitivity

**COINS · j20-coins-explicit · 20 December 2026.** The [projective separation](j20-coins-primitive.md) at `f4c225555` holds with a **uniform polynomial-time specification, probability evaluator and interactive generator**. No advice or random design is needed. This replaces the earlier $`2^{o(n)}`$-bit public parity table. The one-way lower bound still applies to unbounded computation, arbitrary independent private and shared randomness and unrestricted report redesign. Thus even when computing one answer is efficient, the timing of the question can change the communication rate.

## The same experiment

Use the projective length sequence from the parent. For primes $s$, put

```math
k=s+1,\quad e=\left\lfloor\frac{3k}{8\log_2 s}\right\rfloor,\quad n=s^e+1,\quad B=\left\lfloor 2^{23k/64}\right\rfloor .
```

Consider positive $e$ tending to infinity. Sites are the projective line over $`\mathbb F_{s^e}`$ and $G$ is its fractional linear group, sharply transitive on ordered triples of distinct points. The $`N=\binom n3/\binom k3`$ edges are images of the prime subline. Each triple is in exactly one edge. In particular $`\log_2 n=(3/8+o(1))k`$ and $`\log_2 N=(9/8+o(1))k`$.

Alice sees independent uniform binary words $X,D$ of length $n$. Bob sees a fair iid independent reveal mask $A$ and $`W_A`$, where $W$ is $X$ crossed independently with probability $`q=2^{-2048}`$. The reference report has this positive memoryless channel and independent fair tags $C$. For a mask $a$ take the set of edges with at most $`k/32`$ reveals. Use a special overflow index if its size exceeds $B$. Otherwise take its orbit under $G$. Let $`J(a)`$ be the following fixed-length encoding.

Order the sites and edges deterministically. Give the edges IDs from one through $N$. For each placement under $G$ sort the IDs of the active edges. Take the lexicographically first sorted list, then pad with zeros to $B$ slots. Prefix a zero flag, using a one flag followed by zeros for overflow. Encode each slot in $`\lceil\log_2(N+1)\rceil`$ bits. Treat the result as a nonnegative integer, using the first list entry as the lowest slot. This is injective on the nonoverflow orbits and has length

```math
h=1+B\lceil\log_2(N+1)\rceil=o(n).
```

Write $`D^*`$ for the least word in the orbit of $D$ in the same site order, with word order specified by the integer having site zero as low bit. The modified target density conditional on the input, relative to the reference, is

```math
1+\tfrac12(-1)^{\sum_i C_i+f(D^*,J(\widehat A))} .\qquad (1)
```

Here $`\widehat A`$ is the reported mask. Both arguments of $f$ are invariant, and summing away any extra bit cancels the perturbation. Every proper report projection of every row is exactly its product reference, and the reference has TV one quarter from (1). Bob sends $`J(A)`$, Alice returns $`f(D^*,J(A))`$, and Bob keeps his actual observation. He generates the first $`n-1`$ tags uniformly and sets the remaining tag to match the parity with probability three quarters and oppose it otherwise. This produces (1) exactly with $h$ worst feedback bits, one forward bit, no seed and a fixed number of private fair bits.

## First test with advice

The [parent rank argument](j20-coins-primitive.md#law-representation-and-cost) needs independence of only $n$ table entries at once. Take a binary extension of dimension the least power of two at least $`\max(n,h)`$. Embed the indices as distinct field elements. Evaluate a random polynomial of degree less than $n$ with independent uniform coefficients at the chosen index and take the first $n$ coordinates as its parity vector. At any $n$ distinct points the evaluation map is bijective by the polynomial root bound, so the vectors there are independent uniform. There are at most $`2^{n^2/4}`$ binary subspaces of dimension at most $`n/4`$ by listing generators. The probability that some $n$ entries lie in one of them is at most

```math
2^{n^2/4+hn-3n^2/4}=2^{-n^2/2+o(n^2)}.
```

Hence polynomial advice suffices, but this argument alone gives no uniform choice of the successful coefficients. We instead change the answer function and prove exactly the list bound used by the geometric argument.

## Uniform answer from powers

Let $r$ be the largest power of two at most $`n/2`$, so $`r\gt n/4`$. Read the first $`2r`$ bits of a word $d$ as two vectors $u,v$ of length $r$. In a fixed binary basis of $`\mathbb F_{2^r}`$ use the first as a field element and define

```math
f(d,j)=\langle\mathrm{bin}(u^j),v\rangle_{\mathbb F_2},\qquad 0\le j\lt2^h,\qquad u^0=1 .\qquad (2)
```

This is [Alon, Goldreich, Håstad and Peralta, 25 September 1997 version, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10). Their bias guarantee applies to a **uniform raw word**. Both canonicalization and the message change that law. The following argument handles the entire change by relative entropy.

Let $P$ denote uniform measure on raw words of length $n$. Any nonempty product of distinct signs $`(-1)^{f(d,j)}`$ has absolute expectation under $P$ at most $`\delta=2^{h-r}`$. Indeed the sum of the corresponding distinct monomials is a nonzero polynomial of degree less than $`2^h`$. Unless $u$ is a root, averaging over $v$ gives zero. For an arbitrary list of $n$ distinct indices and arbitrary preferred signs, write $`s_j(d)`$ for these signs times the answer signs. Thus $`s_j=1`$ means agreement. For $`0\lt a\le1/16`$ form the positive test

```math
T(d)=\prod_j(1+a s_j(d)),\qquad \mathbb E_P T\le 1+\delta(1+a)^n\le2 .\qquad (3)
```

Expand over subsets and use the bias estimate only on the nonempty terms. The last inequality holds for all large lengths because $`\log_2(17/16)\lt3/32`$, $`r\gt n/4`$ and $`h=o(n)`$. The estimate holds separately for every list and every choice of signs.

### Bounding the posterior list

Fix $`0\lt\epsilon\lt1/2`$. For a posterior law $Q$ on words, list all indices for which some answer has probability greater than $`1/2+\epsilon`$. If at least $n$ are listed, use $n$ of them in (3) with the corresponding preferred signs and $`a=\min(\epsilon/2,1/16)`$. Using natural logarithms here,

```math
D_{\mathrm{KL}}(Q\Vert P)\ge \mathbb E_Q\ln T-\ln\mathbb E_P T \ge n(2a\epsilon-2a^2)-\ln2\ge na\epsilon-\ln2 .\qquad (4)
```

The first inequality is nonnegative divergence to the normalized law proportional to $`TP`$. For the second use $`\ln(1+z)\ge z-2z^2`$ for $`|z|\le1/2`$ and $`\mathbb E_Q s_j\ge2\epsilon`$. This step does not assume any independence of signs under the posterior.

For a one-way code with message $M$ of worst length $`o(n)`$ and independent shared seed $U$, let $`F=(W,U,M)`$ and take $`Q=\mathcal L(D^*\mid F)`$. Entropies in the next display are in bits. Each canonical fiber has size at most $`|G|`$, and $D$ is independent uniform given $`W,U`$. Hence

```math
\mathbb E_F D_{\mathrm{KL}}(Q\Vert P)=(\ln2)(n-H(D^*\mid F)) \le(\ln2)(\log_2|G|+H(M\mid U))=o(n).
```

By (4), the probability that the posterior list has at least $n$ entries tends to zero. The test is chosen after fixing a record. No union over lists is required.

### Applying the geometric converse

For completeness, the [parent factorial moment estimate (3)](j20-coins-primitive.md#a-sparse-prediction-cannot-cover-the-blanks) uses only this list size. Given $F$, the actual mask is still independent fair. Put $`\mu=N2^{-k}`$, $`t=\lfloor k/4\rfloor`$. With high probability there are at least $`3\mu/4`$ truly blank edges. The chance that **any** placement of a listed nonoverflow orbit contains at least $`\mu/4`$ of them, when fewer than $n$ entries are listed, is at most $`n|G|2^{-tk/4}=o(1)`$. This uses that $t$ distinct edges cover at least $`kt-t(t-1)`$ sites.

Use [the same report test](j20-coins-primitive.md#the-input-report-test) with parity (2). Require no overflow and check each edge outside the reported active family. If there are $v$ reveals, allow at most $`v/32`$ errors on that edge. The first two requirements depend on $X$ and the reported mask and labels alone. Their target probability tends to one, since (1) does not change that marginal. Under any one-way redesign the parent's missing-label estimate forces the reported family to contain at least $`\mu/2`$ truly blank edges except with vanishing probability on these requirements. That estimate uses the posterior of $X$ given $F$, the fresh crossovers and sublinear message entropy. It places no condition on the tag function. Thus passing with a listed index has probability tending to zero.

Given $F$, the mask and Bob's tape, the proposed parity and index are fixed and the posterior of $`D^*`$ is unchanged. Off the list the required equality has probability at most $`1/2+\epsilon`$. The three requirements together have probability $`3/4-o(1)`$ under (1), and at most $`1/2+\epsilon+o(1)`$ under any sublinear one-way code. Taking $`\epsilon\downarrow0`$ gives the sharp TV lower limit of one quarter.

## Uniform operations and checks

All operations below take polynomial time in $n$ in the bit model. The parent comparison was about message lengths. Here the target and generating operations are explicitly priced as well.

1. Given the length, find the prime base and degree of $`n-1`$ by trial division, checking $`s^{8e}\le2^{3k}\lt s^{8(e+1)}`$. Compute $B$ by an integer 64th root of $`2^{23k}`$. This recognizes the family without logarithm rounding.
2. Find a monic irreducible polynomial of degree $e$ over the prime field by testing monic divisors through degree $`\lfloor e/2\rfloor`$. Such a polynomial exists by the finite field theorem. The search has $`s^e=n-1`$ candidates and at most $`e s^{e/2}`$ divisors per candidate. Enumerate the invertible two by two matrices, deduplicate their site permutations and form the subline images. There are fewer than $`n^4`$ matrices. Thus sorting, applying the group, testing activation and minimizing both orbit descriptions all have polynomial cost.
3. For (2), binary fields of dimension a power of two need no polynomial search. Start with $`\mathbb F_2`$ and $`c=1`$ outside the image of $`x\mapsto x^2+x`$. Adjoin a root $z$ of $`z^2+z+c`$, irreducible by the invariant. Set the new constant to $`cz`$. If $`(u+vz)^2+(u+vz)=cz`$ then comparing the coefficients of $z$ would give $`v^2+v=c`$ in the old field, impossible. With the concatenated basis the constant is always the highest bit. A multiplication at dimension $`2l`$ takes at most five multiplications at dimension $l$ and linear bit work. Repeated squaring computes $`u^j`$ using $`O(h)`$ multiplications even though $j$ can be exponentially large in $h$. The same construction supplies the field in the advice test.
4. Evaluating (1) takes the above operations and one parity. For a valid report with $v$ reveals and $w$ mismatches, its exact conditional mass is

```math
\frac{c_0(2^{2048}-1)^{v-w}}{2^{2n+1+2048v}}, \qquad c_0=3\ \text{on matching parity},\qquad c_0=1\ \text{otherwise}.
```

The rational has linear bit length. The observation law itself can be sampled with each crossover triggered by 2048 fair bits all zero. The feedback algorithm uses no random choice of table or public randomness.

[Python](j20-coins-explicit.py) implements length recognition, both field constructions for the uniform rule, group generation, sparse indices, answer evaluation, exact masses and conditional generation given Bob's actual observation. Tests include 278 binary tower inputs, all 255 nonempty products on eight answer indices, 256 signed product tests, 737280 transports on an auxiliary ten-site projective instance and 4096 tag samples there. These test the identities at small sizes, independently of the asymptotic inequalities. [Lean](j20-coins-explicit.lean) checks the product expansion estimate in (3) from the nonempty bias hypothesis and the scalar log bound in (4) using `propext`, `Classical.choice` and `Quot.sound`. The geometric transfer, field and probability arguments and complexity accounting are handwritten. The primary powering result supplies the raw uniform bias estimate. Local comparison included the orbit and table tests in [the parent](j20-coins-primitive.md) and the [earlier parity construction](j20-coins-parity.md). This does not settle full permutation symmetry or an exact iid report target. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-explicit.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-explicit.lean)
```
