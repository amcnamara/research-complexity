# A biased Fourier bound for the planted slice

**Candidate source transfer, conditional on HOST's restriction geometry.** At the [assigned weight and promises](fibers.md#target-and-two-errors), the monomial argument of [Chukhin, v1, sections 3–4](https://arxiv.org/pdf/2611.06231v1#page=12) can be adapted to rule out total signed literal count $n^A$ for every fixed $A$. It yields the leading exponent of [HOST's earlier cover result](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md) there. It uses a larger subset of the allowed losers, with up to $c$ missing witness entries. It requires neither a transfer of uniform correlation from another predicate nor a switching estimate for the live set.

## A restriction bound using one inclusion order

On $m$ bits draw a live set $`\Lambda`$ from any law with

```math
\Pr[T\subseteq\Lambda]\le q^t
\quad\text{for every } |T|=t,\qquad 1\le t\le m .
```

Write $`f_{\Lambda,z}`$ for the function of the live bits after assigning the exterior word $z$. Degree always means real multilinear degree, with constants assigned degree zero. Fill the exterior by independent bits of bias $`\rho\in(0,1)`$ conditional on the mask. For a fixed signed CNF $f$ of at most $M$ clauses, let $`H=\log_2(M+2)`$. We first claim

```math
\Pr[\deg f_{\Lambda,z}=t]
\ \le\ 4\left(\frac{C H q}{\rho(1-\rho)}\right)^t
\qquad (1)
```

for an absolute constant $C$. This is an **exact degree** test. A second step converts it to a test for degree at least $t$.

### Source and binomial moment

Use the orthonormal products $`\chi_J(x)=\prod_{i\in J}\big((x_i-\rho)/\sqrt{\rho(1-\rho)}\big)`$. Write $`a_J=\mathbb E_\rho[f\chi_J]`$. The primary input is [Chukhin, Lemma 3.3](https://arxiv.org/pdf/2611.06231v1#page=14), the biased form of [Tal, CCC 2017, Theorem 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.15/LIPIcs.CCC.2017.15.pdf#page=9). The lemma applies at depth **two** with at most $M+2$ gates, since [the circuit model in section 3.2](https://arxiv.org/pdf/2611.06231v1#page=12) allows signed literals and constants as inputs. Converting the exponential base and taking $C$ large enough gives

```math
\sum_{|J|\ge s}a_J^2\le 4r^s,\qquad r=\exp(-1/(CH)).
```

Thus, uniformly over bias,

```math
\sum_J a_J^2\binom{|J|}{t}
\le 4(CH)^t .
\qquad (2)
```

Indeed let $`D_{s,t}=\sum_{|J|\ge s}a_J^2\binom{|J|-s}{t}`$. At $t=0$ this is the given tail. Pascal's identity gives $`D_{s,t+1}=D_{s+1,t}+D_{s+1,t+1}`$. Backward induction from $s=m+1$ gives $`D_{s,t}\le 4r^s(CH)^t`$ for all $t$, since $`r(1+CH)\le CH`$ by $`\exp(u)\ge 1+u`$. Take $s=0$.

### Exact degree pays for a level

Fix the mask. The biased Fourier coefficient of the restricted function at $`T\subseteq\Lambda`$ is

```math
\sum_{J:\ J\cap\Lambda=T} a_J\chi_{J\setminus\Lambda}(z).
```

Within that sum the exterior supports are distinct. Orthogonality over $z$ gives

```math
\mathbb E_z \sum_{|T|=t,\ T\subseteq\Lambda}
   \widehat{f_{\Lambda,z}}_{\rho}(T)^2
 =\sum_{J:\ |J\cap\Lambda|=t} a_J^2.
\qquad (3)
```

After averaging over the mask this is at most $`q^t\sum_J a_J^2\binom{|J|}{t}`$ by a union bound over $t$-subsets of $J$. There is no independence assumption between live positions.

Every monomial coefficient of a Boolean function in the ordinary multilinear basis is an integer by inclusion and exclusion on its truth table. If the restricted degree is exactly $t$, at least one degree-$t$ coefficient has magnitude at least one. Substitute $`x_i=\rho+\sqrt{\rho(1-\rho)}\,\chi_{\{i\}}`$. There are no higher monomials, so that same support has biased Fourier coefficient of magnitude at least $`(\rho(1-\rho))^{t/2}`$. Comparing its square with (2)–(3) proves (1). For degree greater than $t$ the same argument at level $t$ could suffer cancellation.

### A prefix for each literal occurrence

Order the clauses and their literals before any draw. Include the CNF of all clauses strictly before a chosen clause, conjoined with the OR of a nonempty initial segment of that clause. There is one such formula per literal occurrence. Each has at most $M$ clauses.

Suppose the final restricted degree is at least $t$. Consider the first **completed** clause bringing the conjunction up to degree at least $t$. Let $A$ be the conjunction before it, of degree below $t$, and let $F_j$ be $A$ conjoined with the first $j$ literals ORed together in this clause. Under the restriction, $F_0=0$ and

```math
F_{j+1}=F_j+\ell_{j+1}(A-F_j)
```

on the Boolean cube, where the new literal $`\ell_{j+1}`$ is affine or constant. At the first $j+1$ reaching the threshold the right side has degree at most $t$, even after identifying repeated variables and multilinearizing. Hence this prefix has degree exactly $t$. This second scan within the clause avoids any overshoot. It also works for complementary literals. Identically false CNFs and empty conjunctions can be ignored for this degree test.

[Chukhin, Lemmas 4.1–4.3](https://arxiv.org/pdf/2611.06231v1#page=15) motivate the use of prefixes and monomials. The spanning estimate there takes a uniformly injected pattern and an independent product background. Here the image in the live set is sampled by polynomial evaluations and the exterior has a prescribed weight. We use the biased tail for each of our formulas, and account directly for **all** prefixes in the literal price. No uniformity of an injection or permutation invariance of the image is being assumed.

### Condition once on the exterior count

Let the target law after sampling the mask be uniform among exterior words with exactly $f_0$ ones, with $`0\lt f_0\lt m-d`$ for all possible live sizes $d$. For any fixed list of CNFs with at most $M$ clauses each, let $S$ be their **total** literal count. By (1) and the prefix argument,

```math
\Pr[\text{some restricted CNF has degree at least }t]
 \le 4S(m+1)^2
   \max_d \left(\frac{C H q}{\rho_d(1-\rho_d)}\right)^t ,
 \qquad \rho_d=\frac{f_0}{m-d}.
\qquad (4)
```

Indeed, for each $d$ apply (1) with bias $`\rho_d`$ to the **original mask law**, then keep only the event of size $d$. For each such mask, the binomial exterior count has a mode at $f_0$, by the adjacent probability ratio. The conditioning costs at most $m+1$. Sum over at most $m+1$ possible sizes and at most $S$ prefixes. Applying the inclusion bound to a mask already conditioned on its size would have required a new hypothesis.

## The assigned constant weight

Use the [fixed K3 seed and notation](fibers.md#target-and-two-errors) with any designated anchor $`m/32\le p\le m/16`$. In particular

```math
L=\log_2 n,\quad \ell=\log_2 L,\quad
\lambda=\log_2 m=\Theta(\ell),\quad \nu=\log_2\lambda,\quad
k=\Theta(\sqrt m),\quad c=\Theta(k/\lambda)=\Theta(L\sqrt\ell).
```

Take as premises the following parts of [HOST's construction](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live). No switching claim from that construction is used.

* The unconditioned polynomial image and an independent uniform $2k$-set $R$ form the live set by union. The inclusion bound holds at $t=c$ with $`q=3k/m`$. Use $`f_0=p-k`$ in (4).
* With probability $`1-o(1)`$ there is [a pool, a necessary set and a winning completion](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#an-accepting-path-must-read-many-positions). The pool $P$ consists of the exterior ones and $R$. Every seed-true subset of $`P\cup K`$ contains all of $K$, a live set of size at least a fixed positive fraction of $k$. The completion $`X\subseteq P\cup K`$ has size $p$, includes a witness $W$, and $`|R\setminus X|\ge k`$.

Here is the additional step for our promises. Take $c$ distinct $`v_i\in K`$ and $c$ distinct $`w_i\in R\setminus X`$, possible since $`c=o(k)`$. Write the corresponding live pairs as $`(x_i,1-x_i)`$ and keep everything else as in $X$. This gives a balanced cube at **one** weight, extending one exterior. The all-ones corner is $X$, pivotal since removing any $v_i$ makes it false. Every other corner lacks a necessary member of $K$, stays within $`P\cup K`$ and misses at most $c$ entries of $W$. These are all required losers since

```math
B=\left\lceil 2k/\log_2\ell\right\rceil
  +\left\lfloor L/\ell^6\right\rfloor,\qquad B/c\longrightarrow\infty .
```

An OR satisfying the promises must have some signed CNF accepting $X$. That very CNF rejects all other corners. It therefore computes the $c$-bit AND on this cube and has degree at least $c$ on the unrestricted live bits, since the pairing is affine and multilinearization cannot raise degree. This is where the additional losers are used. The corner condition would not follow from single exchanges alone.

### Price and errors

Discard empty clauses together with their entire CNFs. A constant-one term precludes separation on any good draw. Assume $`1\le S\le 2^{(1-\varepsilon)c\nu}`$ for fixed $`0\lt\varepsilon\lt1`$ and take $M=S$. Then $`H=O(c\nu)`$, $`\rho_d,1-\rho_d=\Omega(1)`$ uniformly, and

```math
\frac{C H q}{\rho_d(1-\rho_d)}
= O(\nu/\lambda)
```

because $`k^2=\Theta(m)`$. Thus at $t=c$ the base-two logarithm of the bound in (4) is at most

```math
(1-\varepsilon)c\nu + O(\lambda)
 -c\big(\nu-\log_2\nu-O(1)\big)
\longrightarrow-\infty .
```

This contradicts the good draw probability. Hence $`\log_2 S\gt(1-\varepsilon)c\nu=\omega(\log n)`$ for all sufficiently large lengths. At $`S\le n^A`$ the factor in (4) is even $`O_A(\ell^{-3/2})`$ before raising to the power $c$. For example, one such fixed CNF accepts the top and rejects all the other corners on a good draw with joint probability at most $`2^{-c((3/2)\nu-O_A(1))}`$. No clause width cutoff was used.

To see the exact tolerance to errors, fix all choices deterministically given a good draw. Let $a$ be the conditional probability that the OR misses the top. For each nonempty set $J$ of swapped pairs let $b_J$ be the conditional probability it accepts that loser. If the good draw probability is $g$, the left side of (4) is at least

```math
g\left(1-a-\sum_{\varnothing\ne J\subseteq[c]} b_J\right).
```

Consequently success on a constant fraction of **whole** cubes suffices. For a common per-loser error $b$ this union bound charges $`(2^c-1)b`$. Under the assigned promises the errors are zero, with full freedom off promise. This proof gives no constant-error pointwise statement. HOST gives a [separate distributional argument](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#a-distribution-common-to-all-the-formulas) using just one swap.

The factor in (4) agrees in its dependence on density with [the two query prices](masks.md#the-two-sign-prices), here for an entirely different reason. It is the inverse squared norm of a top monomial times the Fourier moment scale and the inclusion factor. At $`p/m=\delta`$ tending to zero with $`p/k\to\infty`$ the cost is $`O(H/(\delta k))`$. The bound at polynomial price would again be useful when $`\delta k/L\to\infty`$ given the same geometry there. No assertion about sparser layers or general rank tests follows.

## Reproduction and scope

[Fourier.lean](Fourier.lean) proves the finite identity (3) given orthogonality within each live support and proves the finite binomial moment implication (2) given the geometric tail and its rate inequality. All five declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. The external tail theorem, product basis facts, prefix argument, promise deduction and asymptotics are by hand. [fourier.py](fourier.py) checks every Boolean function on three bits, all eight masks and biases $1/4,1/2,3/4$, giving 24,576 level identities in rational arithmetic including level zero. It checks the top coefficient relation and all 262,144 ordered three-clause formulas of width two over signed literals and constants, reaching 458,898 positive degree thresholds. Run here with [the pinned setup](fibers.md#reproduction).

```sh
python3 -B fourier.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Fourier.lean")
```

This is a second candidate route under HOST's geometric premises. The [earlier result](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/result.md) addresses the stronger one-missing promise by switching. The Fourier calculation gives no independent review of that proof.
