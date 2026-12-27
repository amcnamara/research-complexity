# What a gate assembling genuine expressions must remember

**SUPPORT · circuit · candidate hand bounds.** Consider [the experiment](exposure.md#experiment) with $`r=H+d`$ and the [parity test notation](masks.md). For every sufficiently large $`P=16v`$ there is one admissible matrix and one law with the following simultaneous properties.

* For a circuit assembling a binary expression for $t$, the product of the physical gate count and the largest allowed menu of partial sums per gate must be exponential in $P$ for inverse polynomial advantage. This allows cancellations, fan-out and different choices at different occurrences of the same gate.
* Without labels, require that a near substitution dropping even one position of a supported positive cannot pass, as specified below. For polynomial circuit size, a fraction $`P^{-O(1)}`$ of positives cannot have accepting proofs with $`o(P^{3/2}/\sqrt{\lg P})`$ input occurrences.
* A monotone test with $`O(P^{11/2}\sqrt{\lg P})`$ binary gates has advantage at least one half. In fact every law on the same support has such a test. Its proof need only certify a **projected** total.

These bounds concern the costs of particular uses of witnesses. The second restriction on acceptance is stronger than rejecting the paired negatives. The last item demonstrates the importance of that distinction on the very same matrix.

## One matrix for both results

Let $`D=\lfloor r/32\rfloor`$. Fix balanced colors as in [the first mask construction](masks.md#one-list-of-checks), and any prescribed set $W$ of at most $`q/(8k)`$ positions. There is a matrix satisfying all of the following.

1. Every nonzero column relation has weight greater than $D$.
2. Each $`S_\lambda\cup W`$ together with the designated $`F,t`$ is independent. A uniform $`m_0`$-subset of the variables is dependent with probability at most $`1/(100k)`$, for $`m_0=\lfloor q(1/2-1/(4k))\rfloor`$.
3. The family $`\mathcal L`$ of positives with $`Z_X=X`$ has size at least $`2^{H-d}/(20(2H+1))`$.

Take the uniform law on $`\mathcal L`$. To prove existence, sample a uniform binary self-dual subspace $C$ of length $`2r`$, and take a row basis as the matrix, so its kernel is $C$. Write $e$ for all ones. Each such $C$ consists of even vectors and contains $e$. Equivalently it comes from a uniform Lagrangian, a totally isotropic subspace of half dimension, in the nondegenerate alternating space $`e^\perp/\langle e\rangle`$ of dimension $`2(r-1)`$. The correspondence is by full preimage. An alternating space of dimension $`2s`$ with nondegenerate form has a symplectic basis, by taking a nonzero vector, pairing it with a vector having product one and continuing on their orthogonal complement. Hence all nonzero vectors are equivalent. Counting the nonzero vectors of a Lagrangian gives membership probability $`(2^s-1)/(2^{2s}-1)=1/(2^s+1)`$.

For a given $H$-set $X$ of variable positions, the indicator $w$ of $`X\cup\{t\}`$ is even since $H$ is odd. It is neither zero nor $e$. Its membership probability in $C$ is $`1/(2^{r-1}+1)`$. Conditional on membership, take the further quotient

```math
 \langle e,w\rangle^\perp/\langle e,w\rangle
```

of dimension $`2(r-2)`$. Again the remaining Lagrangian is uniform by the preimage correspondence. To make $`X,F`$ independent it must avoid the image of the vectors in the numerator supported on $`X\cup F`$, apart from zero. Those vectors have even parity separately on $X$ and $F$, so their dimension is $`r-2`$. Projection is injective there, since $`e,w,e+w`$ all use outside positions.

A uniform Lagrangian in dimension $`2s`$ avoids any fixed $s$-space $U$ apart from zero with probability at least $`1/10`$. Indeed sample a uniform line first and then a uniform Lagrangian containing it. This is uniform overall by counting incidences. With probability at least $`1-2/(2^s+1)`$ the line is outside both $U$ and $`U^\perp`$. The intersection of $U$ with the orthogonal complement of the line then has dimension $`s-1`$ and projects injectively modulo the line. Continue in that quotient, where the completion is uniform. The product lower bound is at least

```math
 \frac13\cdot\frac35\cdot
 \left(1-\sum_{j\ge3}2/2^j\right)=\frac1{10}.
```

It follows by summing over $X$ that

```math
 \mathbb E|\mathcal L|\ \ge
 \frac{\binom{q}{H}}{10(2^{r-1}+1)}
 \ \ge\ \frac{2^{H-d}}{10(2H+1)} .
```

The last step uses $`q\ge2H`$ and the largest binomial coefficient of order $`2H`$. Here in the count only the two conditions $`w\in C`$ and independence of $`X,F`$ need be imposed before checking the other requirements on the matrix.

For (1), the failure probability is at most $`(2\mathrm e r/D)^D/(2^{r-1}+1)`$, by summing over nonempty small supports. The binomial sum bound follows by evaluating $`(1+x)^{2r}`$ at $`x=D/(2r)`$ and dividing by $`x^D`$. For any fixed set of $m\lt2r$ coordinates the dependence probability is at most $`2^m/(2^{r-1}+1)`$ by the same membership calculation. Each set in the first part of (2) has size at most $`q/2-3q/(8k)+k+d+1\le r-q/(4k)`$ eventually. The bound also applies to $`m_0`$. Take a union bound on the $k$ specified sets and apply Markov's inequality to the fraction of dependent $`m_0`$-sets. The combined failure probability of (1) or (2) is $`2^{-\Omega(P/\lg P)}`$. Since distinct $X$ give distinct $w$ in $C$, even on failure the count is at most $`2^r`$. Its contribution is smaller than half the lower expectation bound eventually. This proves (3) together with (1) and (2). The designated columns are independent, and $`D\gt q/100`$ eventually, as required by both mask tests.

For any set $B$ of $`b\le D`$ variable positions, projection of $C$ there is onto. Otherwise a nonzero vector supported there would annihilate $C$, hence belong to $C$ by self-duality. Thus

```math
 \Pr_{\mathcal L}[B\subseteq X]\le 2^{r-b}/|\mathcal L|
 \le 20(2H+1)2^{2d-b}. \qquad (1)
```

This diffuse law nevertheless satisfies (1) of [the mask test](masks.md#one-list-of-checks) with $`V=0,b=t`$. That proves the positive assertion.

## Partial sums with any physical reuse

Unfold an accepting circuit into a tree proof, keeping one successful child at OR and both at AND. A true constant contributes zero. For each occurrence of each gate, add the column labels of all input leaves in its subtree, counting repetitions modulo two. No constraints are placed on different uses of a gate beyond the following menu.

On positives being counted require **one** proof with root sum $t$ and every gate occurrence sum in a fixed menu for its physical gate, of size at most $L$ per gate. Other proofs may be arbitrary. If every syntactic proof gives the correct sum $t$, each usable gate has just one possible sum. Fix an occurrence in a successful context and substitute any proof for that gate there. All leaves can be true simultaneously on the all-ones word, and the agreed root sum determines the substituted sum. In particular the menu model includes addition at ANDs and matching exact sums at ORs.

For a proof on $`X\in\mathcal L`$, the set of odd-multiplicity leaves at the root is exactly $X$ by independence. Let $`b=\lfloor D/4\rfloor`$. There is some gate occurrence with between $b$ and $`2b-2`$ odd-multiplicity positions. Descend while a child has at least $b$. An OR passes its chosen child unchanged, an input contributes at most one, and at the stopping AND the symmetric difference of the child sets has size at most $`2b-2`$. Cancellation is harmless.

A fixed menu value can give at most one such set, since two different sets would differ by a nonempty relation of size at most $`4b-4\le D`$. For $s$ binary gates the probability of even **having** an accepting proof as above is therefore at most

```math
 s L\cdot 20(2H+1)2^{2d-b} \qquad (2)
```

by (1). If the hypothesis holds at each accepted positive, this bounds the score from above even without any restriction on negatives. The same conclusion holds if the hypothesis is required only on pairs giving a positive contribution. All sample choices and the menus can depend on the law.

## Without partial sums

Use an additional soundness condition on a positive $`X\in\mathcal L`$. Require

```math
 T(Y)=1,\quad |Y\setminus X|\le D/8
 \quad\Longrightarrow\quad X\subseteq Y. \qquad (3)
```

This holds, for example, if every accepted word of size at most $`H+D/8`$ contains a supported positive. More generally it suffices that it contain **some** expression for $t$ of length at least $`H-D/4`$. Indeed such an expression $Z$ differs from $X$ on at most $`2|Z\setminus X|+H-|Z|\le D/2`$ positions. If different, its symmetric difference with $X$ would be a nonempty short relation. Demanding merely that some possibly much shorter expression exist does not give this argument.

Count the accepted $X$ satisfying (3) with at least one tree proof using at most $L$ variable leaf occurrences. Count occurrences in the unfolding only to describe the restriction. **Size** always counts physical binary gates. Every proof on such an $X$ must mention every member of $X$ by (3). For $`H\le L\le D^2/64`$ put $`b=\lfloor D^2/(32L)\rfloor\ge2`$. Then the number counted is at most

```math
 \big(4(s+q+2)\big)^{\,\lceil 2L/b\rceil+2}. \qquad (4)
```

Here is a proof allowing all sharing. Pick one such tree per input. Break it into pieces, processing from leaves to root. Each time a connected remaining subtree has accumulated at least $`\lceil b/2\rceil`$ variable occurrences, cut it off and leave a hole for it in the parent. It has at most $b$ occurrences because the arity is at most two and the residual children were below the cut. Retain a final root piece if needed. Holes and constants count zero. This gives at most $`2L/b+1`$ pieces.

Record the ordered tree of pieces, with the physical gate, input or constant at each piece root. The children are ordered by the holes in that piece. Thus two equal records allow substituting **any** subset of pieces from one tree into the other. Each substituted piece has its own internal choices and exactly the right list of child labels at its holes. The parent only needs the root label of the piece. Internal gates may be used repeatedly with different proofs. A valid tree still proves acceptance on the union of the variable leaves. By recording a pair of parentheses per piece and one label there are at most $`(4(s+q+2))^j`$ records of size $j$. Summing gives (4) once injectivity is shown.

Suppose distinct $`X,X'`$ had the same record. They have equal size and differ by a relation, so $`|X\setminus X'|\gt D/2`$. Some variable $`i\in X\setminus X'`$ occurs at most $`2L/D`$ times in the proof for $X$. Substitute the corresponding pieces of the proof for $`X'`$ for **all** pieces containing such a leaf $i$ in the proof for $X$. The new proof omits $i$ and introduces at most $`2Lb/D\le D/16`$ positions outside $X$. Its leaf set contradicts (3). This proves injectivity.

In particular inverse polynomial mass under this restriction needs $`\lg(s+q+2)=\Omega(P^3/L^2)`$, since $`\lg|\mathcal L|=\Omega(P)`$. At polynomial size, all but an exponentially small fraction of the support must either fail the soundness or acceptance requirement or need at least $`cP^{3/2}/\sqrt{\lg P}`$ variable occurrences, with $c$ depending on the polynomial.

[Stasys Jukna's Boolean read-k model](https://arxiv.org/abs/2207.08701) requires a witnessing monomial of bounded individual multiplicity for each prime implicant. For the upward closure of $`\mathcal L`$, (3) holds and such multiplicity $u$ gives $`L\le uH`$ here. The proof uses only total multiplicity on the accepted positives counted, and it permits other behavior far from them. No priority claim is made. A separator in the assigned problem may freely accept near substitutions outside the negative closure, so (4) cannot be applied merely from success at that task. In particular the projected test has proofs with just $H$ occurrences and accepts a constant fraction. The bound forces failures of (3) for most of those accepted inputs.
