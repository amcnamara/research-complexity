# A limitation of the signed comparison at small erasure rates

**Candidate.** The factor bound on small projections permits a polynomial upper bound on the strength of **every diagonal Walsh kernel on the given laws**. This holds on an instance with exponentially rare acceptance even under a word-dependent choice of erased positions. It applies even if the rectangle test is imposed **only on rejected columns**. The instance itself requires exponential formula size by a different choice of row law. This separates a proof obstruction from a small formula.

## Precise claim

Write $x$ for a sign word of length $N$, $J$ for a set of erased positions, $`L=[N]\setminus J`$ and $y$ for the signs on $L$. At a star the two rails are both on. Let $`\pi`$ be uniform on masks of size $h$ followed by independent fair signs on $L$. Rows have law $`\nu`$ with support $E$. For a set of columns $B$, allow **any** real numbers $`w_{J,S}`$ and put

```math
T(x,J,y)=\sum_{S\subseteq L} w_{J,S}x_S y_S,\qquad
x_S=\prod_{i\in S}x_i,\qquad y_S=\prod_{i\in S}y_i .
```

This includes the [MERGE kernel](../lift-completion/kernel.md) at `410de1ec66438bdaa7aee8272edc8a611e67811c`, arbitrary cutoffs, and all kernels depending on the mask and the word of agreements and disagreements there. Use product integration, with $`T(U,V)`$ denoting the integral over $`U\times V`$. Let $D$ be the smallest number for which

```math
 |T(U,V)| \le D\sqrt{\nu(U)\pi(V)}
 \qquad (1)
```

whenever $`V\subseteq B`$ and for some $`i,a`$ every $`x\in U`$ has $`x_i=a`$ and every column in $V$ has $`i\in L`$ and $`y_i=-a`$. This includes arbitrary subsets on both sides of a legal rail. A partition into $s$ such rectangles implies $`|T(E,B)|\le D\sqrt{s\pi(B)}`$. The following bound limits this particular comparison, including its version with a spectral norm in place of $D$.

For all fixed $`0\lt\delta\le10^{-9}`$, $`0\lt\eta\le10^{-6}`$, $`C\gt 1`$ and sufficiently large $N$, put $`K=\lfloor\delta N\rfloor`$ and $`h=\lfloor\eta N\rfloor`$. There exists a row law such that

* on every $`j\le K`$ positions each pattern has mass at most $`C2^{-j}`$,
* the monotone formula accepting exactly when some word of $E$ is offered has acceptance at most $`2^{-0.8N}`$ even when **up to** $h$ stars can be chosen after seeing the full uniform word,
* for its rejected columns $B$ and **all** the kernels above,

```math
                  |T(E,B)|\le N^{O(1)}D . \qquad (2)
```

No restriction on the sign, magnitude or normalization of the weights is needed. In particular a lower bound on signed rejection bounded away from zero and an exponentially small bound in (1) cannot hold together. Ordinary rejection probability tends to one.

The proof constructs row subsets having large sums of squared character means in carefully chosen families. The families connect the empty set to a large collection of sets by single-coordinate changes. Test (1) bounds the changes in the coefficients along this connection. A much smaller uniform sample controls the variation around the mean coefficient in each mask by a separate argument. Constant coefficients contribute exactly zero on rejection.

## The block measures

In two disjoint halves of the positions, each of length at least $`\lfloor N/2\rfloor`$, use alternating scales $`b=1,2,4,\ldots,b_*`$ where $`b_*`$ is the largest power of two at most $`N/(2\cdot10^6)`$. Thus $`b_*\gt N/(4\cdot10^6)`$. At scale $b$ use $`100b`$ disjoint blocks of length $`w=\lfloor N/(200b)\rfloor\ge10000`$ in the designated half, ignoring unused bits. Only adjacent scales need to occupy disjoint positions.

Take $`0\lt\theta\lt\pi/2`$ with $`\sin^2\theta=15/w`$ and write $`u=\cos\theta`$. On a block put the following density relative to uniform signs, with $s$ their sum,

```math
 f=1+\frac23(\sin(\theta s)+\cos(\theta s)-u^w).
```

It has mean one by expanding $`\prod_i(u+\mathrm i x_i\sin\theta)`$. It lies between zero and two, since $`u^w\le e^{-7.5}`$ and the sum of the sine and cosine has magnitude at most $`\sqrt 2`$. Fixing an arbitrary fraction $a$ of a block leaves conditional density at most

```math
 1+\tfrac23(\sqrt2\,e^{-7.5(1-a)}+e^{-7.5})
 \le 1+0.001+a
```

by convexity between the endpoints. The squared mean of a character on $`j\gt 0`$ specified positions in this law equals

```math
 p_j(w)=\frac49(15/w)^j(1-15/w)^{w-j},\qquad p_0(w)=1 .\qquad (3)
```

Indeed the real and imaginary parts alternate with parity. The nonzero means at **both** parities will pay for intermediate steps.

For each $b$ let $`P_b`$ use the product of these densities at scales $`b,2b`$ if $`b\lt b_*`$ and just $b$ otherwise. This is a separate probability law for each $b$. Use uniform bits elsewhere. Its density on any $K$ or fewer positions is at most $`e^{0.31 b}`$. Indeed the logarithm is at most $`0.001(300b)+K/\lfloor N/(400b)\rfloor\le0.31b`$ by the preceding bound. The full density is at most $`2^{300 b}\le 2^{0.00015N}`$.

A block is good for $J$ if at least $`0.99w`$ of its bits survive. At least $`99b`$ blocks at each scale are good since $`h/(0.01w)\le400\eta\cdot100b\lt b`$. For $m$ surviving positions in a good block,

```math
 \binom m{15}p_{15}(w)\gt 1/40,\qquad
 \binom mj p_j(w)\gt 10^{-8}\quad(0\le j\le 15).
 \qquad (4)
```

In fact $`m-14\ge0.988w`$ and $`(1-15/w)^w\ge\exp(-15/(1-15/w))\ge e^{-15.03}`$. Thus for $`1\le j\le15`$ the lower bound $`(4/9)e^{-15.03}(0.988\cdot15)^j/j!`$ suffices. [Checks of constants and small paths](paths.py) accompany the estimates.

## Finite samples, supports and masks

Take one background sample of $`M_0=\lceil 2^{10^{-7}N}\rceil`$ independent uniform words and, independently, $`M_1=\lceil 2^{0.1N}\rceil`$ independent samples from each $`P_b`$, meaning $`M_1`$ words per scale. Write $`U_0,U_b`$ for the respective lists. For large $N$ fix an outcome with all the following properties.

1. Every background pattern probability through order $K$ is within relative error $`2^{-10^{-8}N}`$ of uniform. The multiplicative Chernoff bound applies since even the smallest mean count times the squared relative tolerance is exponentially large.
2. On every other list all pattern probabilities and all sign-character means differ from the corresponding population values by at most $`2^{-0.01N}`$. This follows by the bounded independent sample estimate of Hoeffding. Both union bounds cost at most $`O(\log N)4^N`$ tests.
3. All words are distinct, and any two different unordered pairs of distinct words have products differing in more than $h$ positions. In fact forbid products of two or four distinct sample indices having at most $h$ minus signs. Conditional on the others, the last word has density at most $`2^{0.00015N}`$. The probability per test is at most $`2^{(0.00015+H_2(\eta)-1)N}`$, where $`H_2`$ is binary entropy. The list union has at most $`2^{0.11N}`$ indices, so a union bound suffices.

Set $`E=U_0\cup\bigcup_b U_b`$. Give the uniform law on each $`U_b`$ weight

```math
 \lambda_b=\frac{\min(1,C-1)}{4m_*}\, e^{-0.4b},
 \qquad m_* = 1+\log_2 b_* ,
```

and give the uniform law on $`U_0`$ the remaining weight, at least $`3/4`$. The pattern bound follows from properties 1 and 2 and the $`e^{0.31 b}`$ estimate. In detail the ratio to uniform is at most $`1+o(1)+\min(1,C-1)/4`$. Use the disjunction of the conjunctions specifying the $N$ rails of each member of $E$, with binary gates. For any fixed mask its acceptance fraction is at most $`|E|2^{-(N-h)}\le 2^{-0.8N}`$. A word that can be made accepted by choosing the stars has Hamming distance at most $h$ from $E$, so the same estimate holds using $`|E|2^{(H_2(\eta)-1)N}`$.

Consider a character on at most $`3b`$ active blocks of $`P_b`$ with at most 15 selected positions per active block. Its population magnitude is at least $`(2^{-13}(N/(100b))^{-7.5})^{3b}\gt 2^{-0.001N}`$ by (3). For the last inequality maximize $`3b(13+7.5\log_2(N/(100b)))`$ at $`N/(2\cdot10^6)`$. Thus the empirical squared mean is at least one quarter of the product of (3). All these sets have size at most $`45b\le0.001N`$. The constants leave room for the relative estimate despite the use of absolute sampling error.

## Estimates from rejected columns only

Throughout the rest of the proof, $`P(N)`$ denotes a polynomial upper bound that may increase at each use. All masks have $`n=N-h`$ surviving signs. Put

```math
 g_{J,i}(S)=w_{J,S}-w_{J,S\cup\{i\}},
 \qquad i\in L,\quad S\subseteq L\setminus\{i\}.
```

On the opposite rail $`y_i=-x_i`$ the kernel is exactly $`\sum_S g_{J,i}(S)x_S y_S`$. For any row set $U$ on which $`x_i=a`$ integrate over these rows and set the resulting column function to zero off $B$ and off $`i\in L,y_i=-a`$. Its squared norm under $`\pi`$ is at most $`P(N)D^2\nu(U)`$. Indeed for any subset of columns its absolute integral is at most $`D\sqrt{\nu(U)\pi(V)}`$ by (1), restricting the subset to that domain. On $M$ equiprobable columns its $j$-th largest absolute entry is at most $`D\sqrt{2M\nu(U)/j}`$ by taking the more frequent sign in the first $j$ entries. Sum the squares and use $`M\le4^N`$.

**Control of the full gradient.** Apply this to singletons $`x\in U_0`$, dividing by the squared atom mass. In the sign variables $`z=x_{L\setminus\{i\}}y_{L\setminus\{i\}}`$, define $`G_{J,i}(z)=\sum_S g_{J,i}(S)z_S`$. This function is common to all these rows. For each $`J,i,z`$ under consideration the difference word on $L$ has a minus at $i$. If the corresponding column for $x$ is accepted, some other word of $E$ realizes this difference with $x$. By property 3 at most **one unordered pair** can do so, hence at most two background rows give acceptance. Average the singleton estimates uniformly over $`U_0`$, retaining at least $`1-2/M_0`$ of every squared entry. Allow the factor two for fixing the sign of $`y_i`$. Parseval on the other live signs and summation over $i$ give

```math
 \mathbb E_J\sum_{i\in L,S\subseteq L\setminus\{i\}} g_{J,i}(S)^2
 \le P(N) M_0 D^2 .\qquad (5)
```

Define $`c_J=2^{-n}\sum_{S\subseteq L}w_{J,S}`$. The unnormalized sum of $`(w_{J,S}-c_J)^2`$ over $S$ is at most the sum of squared edge differences in (5) for that mask. Expand the weights in characters of the subset indicator bits. Each nonconstant coefficient contributes at least twice as much to the edge sum as to the centered sum.

**The stronger estimate on block characters.** Write $`m_b(S)=\mathbb E_{x\in U_b} x_S`$. We have

```math
 \mathbb E_J\sum_{\substack{i\in L,\ S\subseteq L\setminus\{i\}\\[0pt]|S|\le0.001N}}
       g_{J,i}(S)^2 m_b(S)^2
 \le P(N) D^2/\lambda_b .\qquad (6)
```

For each sign $a$ take the integral over $`U_b\cap\{x_i=a\}`$ divided by $`\lambda_b`$, evaluated at $`i\in L,y_i=-a`$. As a function of the other signs this has coefficients $`g_{J,i}(S)\mathbb E_{U_b}[\mathbf1_{x_i=a}x_S]`$. Its rejected part has squared norm at most $`P(N)D^2/\lambda_b`$ averaged over masks with the indicator $`i\in L`$ as above. The full squared norm, summed over $i$ and averaged over masks, is at most the right side of (5) by Parseval. For each mask the accepted fraction even on the opposite rail is at most $`2\cdot2^{-0.8N}`$. Cauchy–Schwarz bounds each squared coefficient of the accepted part by this fraction times the full squared norm at that mask. There are at most $`2^{H_2(0.001)N}`$ coefficients of interest per $i$. This absorbs even $`M_0`$ from (5). Add the accepted and rejected parts and the two signs, using the square of a sum bound, to get (6). No assumption on the kernel on the accepted columns was made.

## Connecting the empty set to the mean coefficient

For each mask fix the first $`99b`$ good blocks at each scale $b$. A random set $`A_b`$ selects $b$ blocks uniformly among them, and 15 surviving positions uniformly and independently in each selected block. Use independent choices for different scales. The following paths lie in the lattice of subsets of $L$.

* Begin at the empty set and insert $`A_1`$.
* Go from $`A_b`$ to $`A_{2b}`$ by inserting $`A_{2b}`$ and then deleting $`A_b`$, through their disjoint union. Choose a uniform order of the selected blocks for each insertion or deletion, and a uniform order within each. Finish at $`A_{b_*}`$.

A path has $`O(N)`$ steps. For a step let $S$ denote the **smaller** endpoint and $i$ the coordinate changed. During a move between $b$ and $`2b`$, for every mask the probability of each such pair obeys

```math
 \Pr_{\rm path}[S,i\mid J]\le P(N)\lambda_b\,m_b(S)^2 .
 \qquad (7)
```

Indeed in the scale being changed, say $r$, the $t$ completed blocks at the smaller endpoint are uniform among the $`99r`$, with $`0\le t\le r`$. For deletions this follows by viewing the order in reverse. Ignoring $i$ can only increase the probability. Divide the mass of a specified configuration by the product of (3) on it. For the complete blocks the ratio is at most

```math
 \frac{40^t}{\binom{99r}{t}}\le (40/99)^t
```

by (4) and the elementary binomial bound, including $`t=0`$. One partial block costs at most $`10^8`$ by (4), ignoring the saving from its location. The unchanged scale has all its selected blocks present, at least $b$ of them. The ratio over both scales is therefore at most $`10^8(40/99)^b`$. The empirical factor four and $`1/\lambda_b`$ cost only a polynomial after this saving, since $`e^{0.4}40/99\lt 1`$. This proves (7). The initial insertion at $`b=1`$ only omits a constant saving.

By (6) and (7) each squared change averaged over masks and paths is at most $`P(N)D^2`$. The total squared change obeys the same type of estimate by Cauchy–Schwarz along the path. At its end, the maximum mass of a particular set is at most $`1/\binom{99b_*}{b_*}\le99^{-b_*}`$. This absorbs $`M_0`$ in (5) since $`b_*\gt N/(4\cdot10^6)`$. Using the centered sum bound following (5) proves

```math
 \mathbb E_J |w_{J,\varnothing}-c_J|^2\le P(N)D^2 .\qquad (8)
```

The [finite weighted path inequality](Bridge.lean) checks the combination of edge congestion, endpoint mass and the two energies used in this step.

## Return to the signed integral

Subtract $`c_J`$ from every coefficient for its mask. This changes the kernel by $`c_J\prod_{i\in L}(1+x_i y_i)`$, identically zero on $`E\times B`$. Call the remainder $`T'`$. Its integral over all rows and columns is $`\mathbb E_J(w_{J,\varnothing}-c_J)`$, bounded in magnitude by $`P(N)D`$ by (8). Its full squared norm is at most $`P(N)M_0D^2`$ by Parseval in the live signs at each fixed row and the centered estimate from (5). Its absolute integral over accepted columns is therefore at most $`P(N)\sqrt{2^{-0.8N}M_0}D`$. Subtraction proves (2).

This conclusion applies to the actual rejected domain. It does not treat exponentially small **ordinary** acceptance as exponentially small **signed** error. The argument works on the uniform fixed-size masks even when the assumed acceptance condition was imposed with word-dependent masks. It gives no result for a test with an arbitrary nonuniform mask law or an arbitrary matrix on row-column pairs.

## Scope

The obstruction concerns the supplied law and diagonal kernels only. The uniform law on $`U_0`$ alone has exponentially accurate projections. The [separate comparison](comparison.md) gives the exponential formula bound on this same support using that sublaw. In fact it works after discarding the other words as positives. The union still has exponentially rare acceptance. Thus replacing the law, changing the witness away from diagonal kernels, and proving a formula lower bound by other means remain genuine alternatives. In particular this construction does not give a small formula or a small shared circuit.
