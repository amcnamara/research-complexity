# What interval certificates must pay on this face

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · restricted obstruction.** Work in the exact projected geometry (2)–(3) of [one face](face.md), at `f07d6d668`. I get a lower bound of

```math
                  \exp(\Omega(r^{1/3}\log r))                       \qquad (1)
```

for covering the data words by intervals with the following choices on each interval. The tests may adapt to the price, use different successful packed readings and mix choices freely across intervals.

* Capped mask moments as in [the cap lemma](../tp-escape-plane/hit.md) at `1bc52e44d`, **even with arbitrary sparse square bases** charged by distinct ordinary monomials used.
* Word squares chosen at this price, charged for a full degree list. With sparse word lists too the bound becomes $`\exp(\Omega((r\log r)^{1/3}))`$ on a second choice of parameters.
* The explicit small-subset lists from [SWITCH, (5)](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words), or the three tests of [the neighborhood proof](neighborhood.md#test-at-one-packed-prefix).

The precise rules are below. One unit per interval and each individual list size must be bounded by the budget. **No summation of list sizes is needed.** If intervals need cover only words of marginal sum at most two, respectively $`\exp(\Omega((r\log^2 r)^{1/3}))`$ and $`\exp(\Omega(r^{1/3}))`$ still hold. The certificate on an interval still proves that entire interval. These are costs of specified sign proofs. An arbitrary change on the two support lists need not expose these objects.

## A row on the actual face

Let $t$ grow as a power of $r$ strictly between one half and one, allowing fixed powers of $`\log r`$. Put $`q=\lfloor(r-1)/t\rfloor`$, $`N=2tq`$. Partition $N$ data labels $X$ into two banks of $t$ groups each of size $q$. Select a uniform bank. Independently from each of its groups take one uniform label. Use no anchors, and fill to $r$ with fillers. In (3) of the face proof this gives $`c=1`$, singles $`h_i=1/(2q)`$ on $X$, pairs $`z_{ij}=1/(2q^2)`$ between distinct groups in a bank, all other singles and pairs zero. Write $`w_*`$ for these projected readings.

At the center $u$ of the face proof all projected readings vanish. Mix in a small positive amount of the new law, small enough to preserve every strict gap to vertices outside $G$. Perturb further by an arbitrarily small generic full-support mixture. This gives a relatively open set of strict exposures with winners in $G$, positive $c$ and projected readings divided by $c$ within $`r^{-6}/2`$ of $`w_*`$ in maximum norm.

On **every** successful copy the terminal packed reading has $`c\gt0`$. On any initial block with nonzero projection, after division by its own $c$ the projected readings are within $`r^{-6}`$ of $`w_*`$. Indeed require each coordinate between the two corresponding multiples of $c$, and require $`c\ge0`$. After clearing denominators these are integer forms of polynomial one-norm, protected by [the initial block signs](wires.md#from-bits-to-an-increasing-circuit). If $`c=0`$ the entire projection is zero. This argument works even when the perturbation scale depends on the full geometry. All that follows permits **any** normalized reading in the larger box for each interval.

## Rules on one interval

For disjoint data sets $`U,E`$ cover the words $`U\cup W`$ with $`W\subseteq E`$, always including the two anchors implicitly. For the normalized reading put

```math
 C=1-\sum_{i\in U}h_i+\sum_{\{i,j\}\subseteq U}z_{ij},\qquad
 b_i=h_i-\sum_{j\in U}z_{ij},\qquad
 H(W)=C-\sum_{i\in W}b_i+\sum_{\{i,j\}\subseteq W}z_{ij}.
```

**Capped mask moments.** Take Boolean mask variables $`X_i`$ on $E$ and cap $s$. Use a linear form $L$ on multilinear polynomials with

```math
 L(1)\le C,\qquad L(X_i)\ge b_i,\qquad L(X_iX_j)\le z_{ij}\ (i\ne j),
 \qquad L\left(\sum_{i\in E}X_i\right)\le s L(1).
```

Only tested moments matter. Test $`L(f^2)\ge0`$ and $`L((s-\sum_i X_i)f^2)\ge0`$ for any families of real polynomials. **The square and cap tests alone** must imply for every such functional
$`L(g(\sum_{i\in W}X_i))\ge0`$ for all $`W\subseteq E`$, with $`g(j)=1-j+\binom j2`$. This is the uniform implication in the cap lemma. The cap test with $`f=1`$ can always be included. The scalar bounds involving $`C,b,z`$ transfer that guarantee to $H$. Count the union of monomials in the square bases, allowing arbitrary real combinations. A smaller number of arbitrary dense functions charged only by their dimension is a different question.

**Explicit lists.** Alternatively use nonnegative weights on all subsets of $E$ of size at most $s$, with the same mass, single and pair bounds, and count that list. Or use [tests 1–3](neighborhood.md#test-at-one-packed-prefix) with $C$ and demands $`(b_i)_+`$, requiring $`z\ge0`$ and $`0\le(b_i)_+\le C`$.

**Word squares.** Permit arbitrary real polynomials $`f_j`$ on the word indicators, depending on this reading, with $`\sum_j f_j(W)^2=H(W)`$ on the interval. A full degree list charges $`\sum_{i=0}^a\binom{|E|}i`$ for maximum multilinear degree $a$. In the sparse version count only distinct ordinary squarefree monomials in the bases. Complements are expanded. All square lists in this result count distinct monomials, even when a polynomial can be evaluated by a smaller circuit.

## Every small cover has a large interval

Use $`\eta=10^{-6}`$. Test the uniform layer of $`m_0=\lfloor q\log r\rfloor`$-subsets of $X$. For low marginal sum alone take $`m_0=3q`$, which gives marginal sum within $`3qr^{-6}`$ of $`3/2`$. An interval meeting this layer has $`U\subseteq X`$. Unless it satisfies

```math
               |U|\le\eta q,\qquad |X\setminus E|\le\eta^2 N,         \qquad (2)
```

the fraction covered is at most the larger of $`(m_0/N)^{\eta q}`$ and $`(1-\eta^2/2)^{m_0}`$ for large $r$. In the first case the sample must contain $U$. In the second with $U$ small, at least $`\eta^2N/2`$ positions are unavailable. Multiply successive sampling factors without replacement. Unless the interval count is already $`\exp(\Omega(m_0))`$, some successful interval satisfies (2).

In (2), $`1-\eta\le C\le1+\eta`$, and $`b_i\ge(1-2\eta)/(2q)`$ on $`X\cap E`$, by the pair bounds and the $`r^{-6}`$ errors. Thus $`\sum_{i\in X\cap E}b_i\ge0.9t`$. Summing over all of $E$ can reduce this by $`o(1)`$ since all other true readings are zero. Every explicit list or capped test requires $`s\ge t/2`$. The explicit list alone then costs $`\exp(\Omega(t\log(r/t)))`$.

Pair domination and small neighborhoods both fail. Between banks the pair entries are at most $`r^{-6}`$, and each remaining bank has total demand greater than $`C/2`$. The quadratic test would give a word square representation of base degree at most two. Indeed subtract the positive semidefinite demand term in test 3, leaving squares of linear forms and the displayed nonnegative univariate quadratic there. Any discarded negative demands give nonnegative singleton terms. Divide by $`C\gt0`$ and use $`x_i^2=x_i`$. This possibility is excluded below.

## A robust degree test

Here is the version of the symmetrization in [Kaniewski, Lee and de Wolf, Theorem 14](https://homepages.cwi.nl/~rdewolf/publ/qc/query_expectation-arxiv.pdf#page=9) that we need. They prove an exact square degree bound for $2g$ on the cube. See also the uniform error theorem of [Lee, Prakash, de Wolf and Yuen, Theorem 1.1](https://arxiv.org/pdf/1601.02311#page=3). We only require the following bounds on **layer means** $`H_j`$ of a sum of squares on $T$ Boolean variables:

```math
       0.99\le H_0\le 2,\qquad H_1,H_2\le 0.001,\qquad
       H_j\le 4(j+1)^2\quad(0\le j\le T).                            \qquad (3)
```

Then the maximum base degree is $`\Omega(\sqrt T)`$. Average the vector of roots on each layer and project onto its unit direction at zero. This gives values of a polynomial $`P(j)`$ of degree at most the maximum base degree, since a fixed degree $a$ monomial averages to $`\binom ja/\binom Ta`$. We have $`P(0)=\sqrt{H_0}`$ and $`|P(j)|\le\sqrt{H_j}`$ by the squared norm inequality for averages. Thus $`Q(j)=(P(j)-P(0))/j`$ is polynomial, bounded by six at integers $1$ through $T$, yet $`Q(2)-Q(1)\gt 0.4`$.

For an elementary check suppose $`\deg Q\le d_0`$ and $`1+256d_0^2\le T`$. Interpolate at $`1+256i^2`$ for $`0\le i\le d_0`$. At two, the absolute Lagrange coefficient for $`i\ge1`$ is at most

```math
 \frac1{256i^2}\prod_{1\le j\le d_0,\ j\ne i}\frac{j^2}{|j^2-i^2|}
 =\frac1{256i^2}\frac{2(d_0!)^2}{(d_0-i)!(d_0+i)!}\le\frac2{256i^2}.
```

Subtract $`Q(1)`$ before interpolation. The zero-index term vanishes, giving an absolute difference at most $`12\cdot4/256`$ by $`\sum_{i\ge1}i^{-2}\le2`$, impossible. This proves the degree test.

## Sparse mask lists

Write $`B=\lfloor t/2\rfloor`$ in this paragraph only. Restrict the mask variables to any $B$-subset $I$ of $`X\cap E`$ by setting all others to zero. If every surviving monomial has degree below $`a=\lfloor\sqrt B/32\rfloor`$, every tested square restricts to a square of base degree at most $a$. Indeed even for the cap multiplier use

```math
 (s-\sum_{i\in I}X_i)f^2
       =(s-B)f^2+\sum_{i\in I}((1-X_i)f)^2 .
```

On this cube $`g(\sum_{i\in I}X_i)`$ is outside the cone of sums of such squares for large $B$, by (3) and its proof. That cone is closed. In an orthonormal basis for the degree space under the uniform law the trace of a positive semidefinite Gram matrix equals the mean of the output. A convergent sequence of outputs thus has bounded Gram matrices and a converging subsequence. Separation gives a linear functional nonnegative on all these squares and negative on the target. Compose with restriction and use $`W=I`$. This violates the required uniform implication. The functional could also be normalized after arbitrarily small mixing with uniform expectation.

Thus **every** $I$ must retain a monomial of degree at least $a$. One monomial survives a uniform choice with probability at most $`(B/|X\cap E|)^a`$ if its degree is at least $a$. A union bound forces at least

```math
            \exp(\Omega(\sqrt t\log(r/t)))                           \qquad (4)
```

distinct monomials. This reasoning uses the entire mask implication, even when the list itself can depend on the row. It does not require a full degree basis.

## Word squares at one reading

In each bank discard groups meeting $U$, and those missing more than an $`\eta`$ fraction of their members in $E$. At most $`\eta q+2\eta t`$ groups per bank are lost by (2). Pair up $`T=\lfloor t/2\rfloor`$ remaining groups across the banks. One word variable now switches on both paired groups, restricted to labels in $E$. Use zero on the other optional labels. This is a Boolean substitution that does not increase multilinear degree.

For any $j$ active variables and either chosen bank the actual hit count under the reference law is $`J+K`$. Here $J$ is the number of hits in the $j$ groups, and $K$ counts hits in $U$. We have $`0\le J\le j`$, $`\Pr(J\ne j)\le j\eta`$, $`\mathbb E K\le\eta`$ and $`\mathbb E K(K-1)\le\eta^2`$ by independence across groups. For $`j=0`$ the loss is $C$. At $`j=1,2`$, the expected value of $`g(J)`$ is at most $`2\eta`$. By

```math
                  g(J+K)=g(J)+(J-1)K+\binom K2
```

the expected full loss there is at most $`3\eta+\eta^2/2`$. For general $j$ the upper bound $`1+j^2/2+j\eta+\eta^2/2`$ suffices. The change of reading in the box costs at most $`(k+k^2)r^{-6}`$ on **every** word. These estimates imply (3) for the entire substitution and for any further deletion of variables. They also permit absolute error $`10^{-4}`$ in the square outputs.

Full degree lists therefore cost at least (4). For sparse word lists keep a uniform subset of $`\lfloor T/2\rfloor`$ of the paired groups, assigning zero elsewhere. Each monomial which would have degree at least $`a'=\lfloor\sqrt{\lfloor T/2\rfloor}/32\rfloor`$ on the group variables survives with probability at most $`2^{-a'}`$. Cancellations can only remove monomials. As before every restriction must retain at least one, giving $`\exp(\Omega(\sqrt t))`$.

For the full cover, balance $`q\log r`$ against $`\sqrt t\log(r/t)`$ using $`t=\lfloor r^{2/3}\rfloor`$ to get (1). With sparse word lists balance against $`\sqrt t`$ using $`t=\lfloor(r\log r)^{2/3}\rfloor`$. For the low-mass cover balance $q$ instead, taking $`t=\lfloor(r/\log r)^{2/3}\rfloor`$ and $`t=\lfloor r^{2/3}\rfloor`$ respectively. All layer and group counts above apply to these choices.

## Limits

The interval count extends [the earlier counting argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/families.md). The [separate-lift result](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/leaves.md) uses different hypotheses to charge arbitrary linear lifts of certain individual tests. Here a cap of order $t$ still forces many monomials under a weaker demand on the size of intersections, even with real square coefficients. An arbitrary real lift of the **final binary test** need not provide this implication or expose these monomials.

There is even a short identity at the exact reference law if unrestricted word functions are allowed. At a fixed bank the count is a sum of independent Bernoulli variables with means given by group fractions selected. Its loss is determined by their first two elementary symmetric functions. Thus the reference law has a direct proof from independence. The interval obstructions concern particular certificates. They do not give a lower bound for the common cone, nor a way to reconstruct a certificate for an arbitrary nearby law.

## Original labels and the new upper bound

The [smaller full-grid construction](../tp-escape-plane/plane.md#one-test-on-a-mandatory-set-and-an-optional-set) at `5b2ad3079` gives the candidate upper bound $`\exp(O(r^{1/3}\log r))`$ on $B$. Its Boolean test, inserted into [the two-list payment](wires.md), gives that same order on $`\lambda`$ with the prescribed lift unchanged. Its earlier proof of the upper price does not use the present face. Here is the comparison with the **actual explicit capped lists** of that construction. It also covers a change in depth, caps, interval choices or sparse bases subject to the rules below.

Use one of the terminal packed arrays just constructed, divided by the integer $M$ of that proof. With $`R_0=r(r-1)`$ the projected constant $`c_0`$ is at least $`1/(R_0 M)`$ by positivity and integrality. Before normalization all three projected coordinates are multiplied by $`c_0`$. The accepted bit of the cited proof guarantees a moment witness at allowance

```math
            0\le\tau\le 3/(8 R_0 M(k+1)^2).
```

Now admit intervals on **all original labels**. For one covering an anchored word, its mandatory set $`U_0`$ consists of some data $U$ and zero to two anchors. Its optional set $`E_0`$ contains every missing anchor in the set $A$. Put $`E=E_0\cap D`$. The induced data interval is exactly $`U,E`$ as above. Merely covering all anchored words already forces an interval count of the stated order or (2). The same count works for intervals at different packed readings in the box with their own $`c_0`$ and allowance satisfying $`\tau/c_0\le 3/(8(k+1)^2)`$.

Let $L$ be the accepted witness on masks before restricting the interval. Write $`Z=\prod_{j\in A}(1-X_j)`$. Require the elementary consequences of the cap tested on $Z$, and of ordinary square tests through base degree three. These hold in the cited construction. For sparse lists one may allow all these low degree tests at polynomial cost. Then

```math
 \begin{aligned}
 0\le L(Z)&\le c_0 C+4\tau,\\[0pt]
 L(ZX_i)&\ge c_0 b_i-3\tau\quad(i\in E),\\[0pt]
 \sum_{i\in E} L(ZX_i)&\le s L(Z).
 \end{aligned}
```

Indeed expand $Z$ and use the mass upper bound, at most two singleton lower bounds and at most one pair upper bound. This adds the missing anchors to the original mandatory loss. For $`ZX_i`$ use one singleton lower bound, at most two pair upper bounds and nonnegativity of the possible triple. This adds the same anchors to the demand. Finally $`Z^2=Z`$ and the omitted singleton products are nonnegative squares. The cap gives the last inequality whether applied to $`E_0`$ or all labels. Even summing just over $`X\cap E`$ forces $`s\ge t/2`$ after division by $`c_0`$ since $`k\tau/c_0=o(1)`$. For the earlier explicit nonnegative subset lists take $`\tau=0`$ and ordinary expectation.

The cited construction uses the uniform capped implication on the full cube, hence on every test set $`I\subseteq X\cap E`$ in the sparse argument. The same lower bound applies if the cap and square tests are on only the optional labels and their uniform implication holds there. Consequently (1) matches the exponent of the new upper construction **at the level of these lists**. It is a lower bound on the interval and monomial inventory for such proofs. It is not a gate lower bound for the Boolean result of the tests. In particular no lower bound on actual physical terms follows unless a reverse simulation of this inventory from a common cone is proved.
