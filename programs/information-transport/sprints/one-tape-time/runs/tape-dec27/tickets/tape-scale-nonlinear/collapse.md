# When one cube-balanced test can be constant on all YES tails

Use [the original powers, circuit basis and fiber bound (1)](transfer.md). Call the full set of possible YES tails $`E`$. One can take either the tails on the zero-prefix slice or the projection of **all** length-$`N`$ YES tables onto their last quarter. Both choices obey the bounds below. Put

```math
b_*=\mu/(1-\mu)=4j+3 .
```

**Candidate sharp threshold for a particular failure.** The minimum possible maximum degree of the $`h`$ outputs of a polynomial map satisfying (1) and constant on $`E`$ is

```math
(b_*+o(1))S . \qquad (11)
```

Above this threshold by any fixed fraction of $`S`$, the map can take the value zero on all of $`E`$ and be exponentially close to uniform on the cube. With unrestricted degree it can even be exactly uniform. A one-test menu then lets the constant-zero positive word match on every YES donor for **every** law. Thus (4) and (5) of [the transfer](transfer.md) cannot follow from the cube condition alone at these degrees. A forced match with one positive word supplies no procedure deciding the source. The threshold in (11) concerns this constant-value mechanism. It is **not** claimed as the critical degree in the movement problem.

## How much of the cube is inside the source?

For every fixed $`0\lt\tau\lt b_*`$ and large $`n`$,

```math
\{z:\mathrm{wt}(z)\le (b_*-\tau)S\}\subseteq E,\qquad
\log |E|\le(\mu+o(1))Sn . \qquad (12)
```

The upper count follows by pruning the gate list to the output and recording a tree and at most $`S+1`$ other pins, as in [the previous count](../tape-scale-stream/cut.md#model) at `f8d6801feb03ac658231f08659784d708477d615`.

The inclusion agrees with the fixed-weight synthesis estimate of Lupanov (1965), reported by [Korshunov, §2.4, item 5, p. 126](https://www.mathnet.ru/eng/rm9459). At weight $`w=\Theta(S)`$ the ratio of $`\log\binom Nw`$ to its binary logarithm is asymptotic to $`w/b_*`$. Here is a direct check for the specified binary AND, OR and unary NOT gates, uniform in all weights $`w=O_j(S)`$. We count a circuit for **any** set of $`w`$ marked addresses among all $`N`$. For the slice mark the tail ones in their full addresses.

Split the $`n`$ address bits after an invertible binary linear change of coordinates into a row, a coarse column and remaining fine bits. The respective numbers of choices are

```math
R=2^{\lfloor\mu n-2\log n\rfloor},\qquad
C=2^{\lfloor(1-\mu)n-\log n\rfloor},\qquad
F=N/(RC)=\Theta(n^3).
```

The key is the row together with the first $`\lfloor(5/2)\log n\rfloor`$ bits of the coarse column. There are $`Q=\Theta(S\sqrt n)`$ keys. For a uniformly random invertible change any nonzero difference is uniform among nonzero vectors, so any pair collides on its key with probability $`(N/Q-1)/(N-1)\le1/Q`$. Choose a change with at most $`\binom w2/Q`$ colliding pairs. Remove **all** points in nonsingleton key classes. There are at most $`2\binom w2/Q=O_j(S/\sqrt n)`$ removed points. Each retained key now specifies at most one marked address.

1. Precompute row and coarse column equality tests at cost $`O(n(R+C))=o(S)`$. Also prepare the OR of column tests for **every** subset of at most $`b_*`$ coarse columns. Since $`b_*`$ is a fixed integer this costs $`O_j(C^{b_*})=O_j(S/n^{b_*})`$. In each row partition the retained columns into groups of at most $`b_*`$. Combine one prepared output per group by OR, mask by the row, and OR across rows. This uses at most $`w/b_*+O(R)`$ further gates. It tests retained row and coarse column pairs.
2. Store the fine bits of the unique retained address at each used key, arbitrarily elsewhere. This is $`O(\log n)`$ Boolean functions on $`m=\log Q=\Theta(n)`$ bits. Each needs $`O(2^m/m)`$ gates. For completeness use $`\lceil2\log m\rceil`$ column bits with the remaining bits as row. Precompute equality tests for both coordinates. Split the columns into groups of at most $`\lfloor m/2\rfloor`$, precomputing ORs of all subsets in each group. Preparation takes $`O(m\,2^m/m^2+\mathrm{poly}(m)2^{m/2})`$ gates. Each of $`O(2^m/m^2)`$ rows uses $`O(m)`$ gates to combine its selected groups, mask the row and join the result. Thus the entire fine table costs $`O(S\log n/\sqrt n)=o(S)`$. Require equality with those fine bits along with the pair test. For a passing pair the key selects precisely the same retained point. This excludes all spurious completions.
3. For removed points precompute indicators for the two address halves at cost $`O(n\sqrt N)=o(S)`$. Use one AND per point and OR them into the result for another $`o(S)`$ gates. The change of coordinates itself costs $`O(n^2)`$ gates.

Total size is at most $`w/b_*+o(S)`$, proving (12) with the exact integer budget. No searching for a circuit on a supplied table is needed in this support argument.

## Rank on a subset

For the $`m`$-dimensional cube write $`V(m,\ell)=\sum_{i=0}^{\min(m,\ell)}\binom mi`$. Let $`v_\ell(x)`$ list all squarefree monomials through degree $`\ell`$ evaluated at $`x`$, including the constant. For any subset $`C_0`$ of this cube,

```math
\mathop{\mathrm{rank}}\nolimits_{\mathbb F_2}\{v_\ell(x):x\in C_0\}
\ \ge\ 2^{-m}|C_0|V(m,\ell). \qquad (13)
```

At points of weight at most $`\ell`$ the square matrix of monomials is the subset-incidence matrix, triangular with unit diagonal in order of increasing size. Every translate of that ball still has independent evaluation rows because translating the variables acts invertibly on polynomials of degree at most $`\ell`$. Intersect with $`C_0`$ and average over all translations. This proves (13). It is a basic information-set argument for a binary Reed–Muller code.

In particular a polynomial constant on the ball in (12) and of degree at most its radius is constant on the cube. The same applies componentwise to a map. Since (1) excludes a constant tuple, this proves the lower bound in (11).

## A nearly uniform vector vanishing on the entire source

Take $`k=\lceil(b_*+\tau)S\rceil`$ for any fixed $`\tau\gt0`$. Since $`S=o(L)`$,

```math
\log V(L,k)\ge k\log(L/k)=
(\mu+\tau(1-\mu)+o(1))Sn .
```

Let $`\mathcal V`$ be the binary vector space of degree-at-most-$`k`$ multilinear polynomials vanishing on $`E`$. Declare $`x\sim y`$ if all members of $`\mathcal V`$ take the same value on the two inputs. An equivalence class containing $`x`$ has evaluation vectors in the span of $`v_k(x)`$ together with $`v_k(E)`$. Indeed the difference of any two such rows is orthogonal to the nullspace of the evaluation matrix on $`E`$. By (13) each class therefore has cube probability at most

```math
\Delta=\frac{|E|+1}{V(L,k)}\le2^{-\Omega_\tau(Sn)} . \qquad (14)
```

For $`P`$ uniform on $`\mathcal V`$, write $`B(P)=\mathbb E_x(-1)^{P(x)}`$ for its cube bias with sign. Expanding the square gives

```math
\mathbb E_P B(P)^2
=\mathbb E_{x,y}\mathbb E_P(-1)^{P(x)+P(y)}
=\Pr_{x,y}[x\sim y]\le\Delta . \qquad (15)
```

Here $`x,y`$ are independent uniform points. For inequivalent inputs, adding a separating member of $`\mathcal V`$ pairs the signs with their opposites.

Draw $`h`$ independent members of $`\mathcal V`$ as the outputs of $`F`$. Each nonempty parity of those polynomials is uniform on $`\mathcal V`$ by conditioning on all but one included summand. The expected sum of squared biases of the $`2^h-1`$ nonempty parities is at most $`(2^h-1)\Delta`$. Fix a tuple achieving at most this. Inverting as in (4) and applying Cauchy–Schwarz gives, simultaneously for every $`y`$,

```math
\left|\Pr[F(U)=y]-2^{-h}\right|
\le 2^{-h}(2^h-1)\sqrt{\Delta}\le\sqrt{\Delta}.
```

Since $`h=8sn=o(Sn)`$, this is exponentially smaller than $`2^{-h}`$, and the fiber cap (1) holds. All $`h`$ outputs vanish on the entire $`E`$. This proves (11), with a test independent even of which YES law is chosen. Its positions can be any $`h`$ distinct query coordinates. The argument uses no bound on the description length of a polynomial.

### A menu covering every exposed word

Fix just one list $`I`$ of $`h`$ query positions. Take the translates $`F\oplus v`$ for **all** $`v\in\pi_I(B)`$, where $`F`$ is the map just constructed and $`\pi_I`$ projects onto the list. Translation preserves both degree and (1). The menu has at most $`|B|\le2^{(\sigma+o(1))sn}\lt2^{sn}`$ entries. On every YES donor it covers every word whose projection there agrees with any positive word. This includes all positives and all [exposed words](choices.md#a-condition-on-entire-submitted-words), even exposed negatives. Every remaining word has a negative certificate of size $`h`$ on this very list.

Consequently a high-degree extension allowing unmatched calls with short certificates at their usual price would, for this menu, already have to handle **all** calls at any fixed proposed power saving. Indeed the total fee $`O(Rhn)`$ is then $`o(N)`$ by the bill, as in (18). The original event that every call matches can still omit these remaining calls. This comparison pinpoints a failure of the donor exclusion step without exhibiting a fast exact machine.

For exact balance at unrestricted degree, use $`m=h+\lceil\log |E|\rceil\lt L`$ arbitrary tail coordinates. The projection of $`E`$ contains at most $`2^{m-h}`$ strings. Place all of them in one cell labeled zero, fill that cell and partition the remainder into the other cells of equal size $`2^{m-h}`$. The cell label is an exactly uniform $`h`$-bit output under the uniform cube. Each component is a binary polynomial of degree at most $`m`$ by multilinear interpolation. This gives an exact version already at degree $`O(Sn)`$.

## A related obstruction for a single list of possible values

A weaker demand than constancy is that one fixed test have its value in a small set $`C_1`$ for every YES tail. Suppose $`F(E)\subseteq C_1`$ and (1) holds. For $`\ell k\le (b_*-\tau)S`$, any polynomial of degree at most $`\ell`$ that vanishes on $`F(E)`$ vanishes on the full image of $`F`$. Indeed its composition with $`F`$ has degree at most $`\ell k`$ after multilinearization, so (12) forces that composition to vanish identically. Hence the two evaluation matrices on the images have equal nullspaces. By (13) applied in dimension $`h`$, and since (1) forces at least $`2^{7sn}`$ distinct outputs,

```math
|C_1|\ \ge\ \mathop{\mathrm{rank}}\nolimits v_\ell(F(E))
\ \ge\ 2^{-sn} V(h,\ell). \qquad (16)
```

Take $`\ell=sn`$. By the binomial estimate from Stirling's formula the right side has log $`(8H_2(1/8)-1+o(1))sn\gt3sn`$. Even the entire enlarged positive-pattern list for **one** test in (5) has log at most $`(2+2\sigma+8H_2(1/256)+o(1))sn\lt3sn`$. So a single test of degree $`k\le (b_*-\tau)S/(sn)`$ cannot put every easy tail into that list. The conclusion here is existence of an escaping tail for each such test. It gives neither a common distribution nor simultaneous escape from all the tests of a menu.

For context, [Alon, Ben-Eliezer and Krivelevich, Theorem 1 and Lemma 1](https://www.math.tau.ac.il/~krivelev/biased.pdf) compare support size and fooling low-degree polynomials, using balanced polynomial subspaces. The calculation above imposes vanishing on a **prescribed** set and estimates one entire vector of outputs. [Moran and Rashtchian, v3, §2](https://arxiv.org/pdf/1511.08245v3#page=4) discuss the related Hilbert functions and shattering viewpoint. The direct translation average in (13) avoids needing a shattering theorem.
