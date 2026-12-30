# A cubic tradeoff after mixing all nonlinear readings

**Author result.** Use [the full supported identity (1)](fibers.md), $`N=m^2`$, $D=3m(3m+1)/2$, $`L=\Theta(\log m)`$. At **each fixed endpoint**, even after combining the signed products of each raw cell and allowing arbitrary mixing across all cells, a solution at counting width must have $`\Omega(NL)`$ independent row functions **modulo all affine functions**. At one endpoint, limiting this dimension to $`o(NL/\ln L)`$ forces width at least $`(1-o(1))m^3`$. This allows considerably more than $N$ independent nonlinear corrections. No such limit on the dimension has been proved for general competitors.

Both conclusions include both samples, complete resampling, arbitrary pooling, every internal product of the [recursive payment](residual.md) at `22c5e0ac5f705d2d6ef28aabac0b106db92bdf53`, and arbitrary new signed values on both sides within the given permissions. In particular no odd maps have to be prescribed. The cost of any one position is counted just once.

## Dimensions and precise statements

Fix a column tuple $B$ and the fiber $C$ through it of the sampled bits and total parity. At cell $i$ let

```math
 R_i(A)=\sum_{\ell\text{ raw at }i} v_\ell(B)u_\ell(A),\qquad
 b_i=\dim\sum_{A\in C}\mathrm{im}\,R_i(A).
```

Include raw balance products. Thus $`R_i`$ vanishes on agreement at $i$, and $`b_i`$ is bounded by the number of raw slots actually active at the column in its allowed orientation. Let $`H_B`$ be the dimension of the span of **all rows of all** $`A\mapsto R_i(A)`$ as functions on $C$ with values in the dual of the input space, **in the quotient by the affine functions** of the raw cells. This is bounded by the corresponding dimension for all active input readings. Both measures are invariant under basis changes inside a raw group. The quotient dimension takes the span only once. If the same nonlinear function is used a thousand times it can add at most one.

Use arbitrary raw multiplicities. For the other permissions we allow either of the following.

1. An arbitrary common binary linear signature of rank at most $`256(N/L)\ln L`$, including parity, with the remaining products silent on its fibers except for $o(N)$ additional positions. This includes any two pooled lists with the prescribed number of samples and no gate readings.
2. The actual tree construction of [the all-residual estimate (31)–(32)](residual.md), allowing every signed position and again $o(N)$ extra positions. We will restrict some test pairs by its enlarged signature. The dimensions just defined always use the **original** fiber.

Here are the two tradeoffs for any fixed $`\epsilon,\delta\in(0,1)`$ and sufficiently large $m$.

* If at least $`\epsilon N`$ cells have $`b_i\le (1-\delta)m`$, then

```math
                     H_B=\Omega_{\epsilon,\delta}(NL/\ln L).                        \qquad (33)
```

* If at least $`\epsilon N`$ cells have $`b_i\le \kappa L^2`$, with $`\kappa\gt0`$ a sufficiently small constant depending only on $`\epsilon`$, then

```math
                     H_B=\Omega_\epsilon(NL).                          \qquad (34)
```

The transposed assertions hold with a fixed input tuple, transposing each contribution and interchanging the endpoints. Do not sum the two widths. In particular $`H_B=o(NL/\ln L)`$ at just one column implies the stated cubic cost by summing the $`b_i`$. If it holds at every column uniformly, use a column tuple and its complement. The raw orientations are disjoint, forcing at least $`(2-o(1))m^3`$ positions. This leading term is attainable with free odd maps by the $m$ raw scalar directions per orientation per cell described after [(4)](fibers.md). The original two lists have $`b_i\le2L+1`$, so (34) applies. More generally $`H_B=o(NL)`$ implies $`r=\Omega(NL^2)`$, by taking $`\epsilon=1/2`$.

In particular a bound on the **rank of all nonlinear corrections together**, even after arbitrary linear combinations with affine corrections, can suffice for a width separation. Earlier [(3)](fibers.md) bounds a span of output vectors of dimension at most $N$. [(5)](fibers.md) sums dimensions separately over groups. [(15)–(16)](mixing.md) mix the rows but give only order $N$ on the full probe space here.

## One endpoint and three differences

We give the common argument first. Use a signature as above, enlarged when handling gates. At any stage release a set $I$ of raw cells. Work on the slice $`C'_I`$ of this signature fiber with cells outside $I$ fixed at $B$. Denote the joint quotient dimension on the slice by $h(I)$, and that of one group by $`q_i(I)`$. Thus $`h(I)\le H_B`$. Freezing cell $i$ at $`B_i`$ kills every row of that group. Since restriction preserves affine functions and maps the joint row span onto the new one, rank-nullity gives

```math
                    h(I\setminus\{i\})\le h(I)-q_i(I).                \qquad (35)
```

We will repeatedly find a large $`q_i(I)`$ and freeze that cell. This counts independent functions even when the group spans overlap.

Let $a$ bound the rank of the signature used for testing, so $`a\le256(N/L)\ln L`$. In $I$ exclude the union of the supports of all signature checks of weight at most three **after restriction to $I$**. This union has size at most $3a$ by the short basis argument in [the proof of (2)](fibers.md#evaluating-a-missing-neighbor). On $`C'_I`$ any affine row vanishing on agreement at a nonexcluded bit $i$ is a constant row times the indicator of disagreement there. Indeed after translating $B$ to zero, use the constant and the one-bit characters. On further fixing $i$ to zero the only new character equality can be the constant with bit $i$. Any other would give a check of weight at most three involving $i$. Distinct characters are independent.

Find binary changes $E,F$ supported on nonexcluded cells in $I$ with zero signature. Identify supports with bit masks. Apply the simultaneous identity at $B$ to $`E,F,E\oplus F`$ with coefficients $1,1,-1$, respectively. At $`P=E\cap F`$ the target has entries twice the signed bit flips, and everywhere else zero, before repetition on the right. In particular

```math
 m\,\mathrm{rank}_{\mathbb F_2} P\ \le\ \sum_{i\in P} b_i+\sum_{i\in (E\cup F)\setminus P} q_i(I)+e .                      \qquad (36)
```

Indeed divide the target by two before reducing its entries modulo two. At $`i\in P`$ the **same output space at $B$** contains both images. Outside $P$ the three-term linear test kills any affine combination of the rows of that group, by the indicator property. Hence its resulting row rank is at most $`q_i(I)`$. There is no charge for unaffected cells. Here $e$ is the rank allowance for the combination of all other terms. Either sum three individual rank bounds or count the dimension of one common exceptional column space. The argument uses actual pairs. No identity at a virtual tuple is assumed.

## Two disjoint pivot sets give (33)

First suppose that there are no gate terms. Start $I$ with the $`\epsilon N`$ cheap cells, rounding up. Until half have been frozen, the nonexcluded set has at least $`\epsilon N/3`$ cells eventually. Choose a basis of the signature columns there and delete it. Choose a second basis of the columns remaining and delete that too. Each has at most $a$ cells. Every remaining column is spanned by **each** basis, even if their ranks differ.

The remaining cells contain a matching $P$ of size at least $`\epsilon m/8`$. Indeed they number at least $`\epsilon N/4`$, and a maximal matching covers them by its incident rows and columns, using at most $2m$ cells per matching edge. Extend the indicator of $P$ to a zero-signature change $E$ by using the first basis. Extend it to $F$ using the second. Their intersection is exactly $P$, of binary rank $`|P|`$. Thus (36) gives

```math
               \delta m|P|-e\le 2a\max_{i\in I} q_i(I).
```

Here $e=o(N)$. With $a=0$ the test itself is impossible, so we can take a positive upper bound on $a$. This gives a cell with $`q_i(I)=\Omega_{\epsilon,\delta}(L/\ln L)`$ at each step. Sum (35) over a positive fraction of $N$ steps.

### Keep the gate cost small even for a prescribed cheap set

With gates open we need the same argument with a small common exceptional space, since $2a$ can exceed the short weight in (31). In the [component marking argument](residual.md#find-many-cells-together-without-paying-for-all-components), replace the allowance $N/8$ by $`\eta N`$ with $`\eta=\epsilon\delta/256`$. This changes only constants. Choose the tail depth so its allowance is at most $`\eta N/4`$, do the same for the return sums and extra positions for large $m$, and choose the marking probability to give expected marked cost at most $`\eta N/8`$. The marked cost is at most $`\eta N/2`$ with probability at least $3/4$.

Thin each eligible cell independently further to make **every** inclusion probability exactly $`\beta=\lambda^F`$, where here $F$ is the fixed incidence bound in that proof. Namely, conditional on eligibility retain it with probability $`\beta/\lambda^{|D_i|}`$. The covariance bound there still holds, since disjoint incidence sets still give independent decisions. The variance on a row or column is $`o(m^2)`$ and on any prescribed set of cells is $`O(N(1+2F K_0^{J+1}))=o(N^2)`$. Thus with probability tending to one at least $`3\beta\epsilon N/4`$ cheap cells are selected, and only $o(m)$ rows and columns have more than $`2\beta m`$ selected cells. For the last assertion use the second moment bound per line and Markov on the number of such lines. Fix an outcome also meeting the cost bound, and discard those lines. At least $`\beta\epsilon N/2`$ cheap cells remain.

Use these as the initial $I$. Until half are frozen, after exclusions and both pivot deletions at least $`\beta\epsilon N/8`$ cells remain for large $m$. Each matching edge now covers at most $`4\beta m`$ cells. Hence $`|P|\ge\epsilon m/32`$ **independently of $`\beta`$**, and $`e\le\eta N`$. This leaves a positive fraction of $N$ in the preceding inequality. Summing (35) again proves (33).

## Two short changes with a small intersection of high rank

To remove the logarithmic loss in (33) for the counting payment, we prove the following fact. The set $S$ may already reflect the choice of one endpoint, all its readings, earlier freezes and the excluded cells.

**Intersection lemma.** For any set $S$ of $`n\ge\alpha N`$ cells, with $`\alpha\in(0,1)`$ fixed, and any binary linear signature of rank at most $`256(N/L)\ln L`$, there exist zero-signature $E,F$ supported in $S$ such that

```math
 \begin{aligned}
      |E|+|F|&=O_\alpha(N/L),\\[0pt]
      |E\cap F|&=O_\alpha(N/L^2),\\[0pt]
      \mathrm{rank}_{\mathbb F_2}(E\cap F)&\gt\alpha m/2^{20}.
 \end{aligned}                                                       \qquad (37)
```

The proof first finds many cells on which sparse random bits still have high conditional entropy after revealing their signature. It chooses one spread-out difference on those cells. Only then does it use the entropy of the random bits **on that particular difference** to find the second pair.

### Conditional entropy on every subset of good cells

Write $H$ for the binary signature map and $`\mathcal E`$ for entropy in nats. Take independent bits $X$ on $S$ with probability $`p=65536/(\alpha L)`$ of a one, for sufficiently large $m$. Set other bits to zero. Write $`h(p)=-p\ln p-(1-p)\ln(1-p)`$. In any fixed order, the chain rule gives

```math
 \sum_{i\in S}\left(h(p)-\mathcal E(X_i\mid HX,X_{\lt i})\right)
           =\mathcal E(HX)\le a\ln2\lt n h(p)/100 .
```

Indeed $`nh(p)\ge65536(N/L)(\ln L-O_\alpha(1))`$. All summands are nonnegative. Let $G$ consist of the cells with conditional entropy at least $0.9h(p)$ in this chain. Then $`g=|G|\ge0.9n`$. For **every** $`T\subseteq G`$, applying the chain rule again and conditioning on fewer earlier bits yields

```math
                   \mathcal E(X_T\mid HX)\ge0.9|T|h(p).              \qquad (38)
```

### A difference dispersed among rows and columns

Put $`s=\lfloor pg\rfloor`$, $`j=\lfloor\alpha m/2^{20}\rfloor`$. Take all words of weight $s$ in $G$. Discard those with more than $s/64$ ones in any union of $j$ rows and $j$ columns. Such a region covers a fraction at most $`2jm/g\le 2^{-18}`$ of $G$. In sampling without replacement use a union bound on the indices of $`\lceil s/64\rceil`$ draws. The discarded fraction is at most

```math
            4^m(64\mathrm e\,2^{-18})^{s/64}=o(1).
```

The remaining words include two with the same signature and Hamming distance at least $s/2$. Otherwise each class fits in one ball of radius $s/2$, implying

```math
     (g/s)^s/2\ \le\ 2^a\sum_{k\le s/2}\binom gk
                   \le 2^a(2\mathrm e g/s)^{s/2}.
```

This contradicts $`a\ln2\lt0.02s\ln(g/s)`$ eventually. Take $E$ to be the difference. Its support $T$ has size $t$ between $s/2$ and $2s$, and each of those regions meets it in at most $`s/32\le t/16`$ cells.

### A second difference, seen only on the first one

Call $X$ typical when it has at most $2pn$ ones overall, at most $2pt$ on $T$, and at most $pt/4$ on $T$ in each union of $j$ rows and $j$ columns. The atypical probability $`\xi`$ is $`\exp(-\Omega(pt))`$. Indeed the first two binomial tails are bounded by the exponential moment at base two. For the last use a union bound over $`\lceil pt/4\rceil`$ successes and the regions, giving at most $`4^m(\mathrm e/4)^{pt/4}`$. Here $`pt=\Omega_\alpha(N/L^2)`$ grows faster than $m$.

Suppose every two typical words with the same signature differ on $T$ by binary rank at most $j$, with the restriction filled out by zeros elsewhere. For each signature that occurs among typical words, fix one as reference. To specify another **projection on $T$**, record the row and column sets of an invertible minor of maximum size in its projected difference from the reference. Also record the ones of the new projection in the union of those rows and columns. The union is contained in a region of the type tested above, so has at most $pt/4$ such ones. The recorded rows and columns of the difference determine it, since the minor columns span and the minor rows recover the coefficients. This includes the zero difference. Thus the number of typical projections per signature is at most

```math
     4^m\sum_{k\le pt/4}\binom tk\le4^m(4\mathrm e/p)^{pt/4}.
```

Reveal a typicality bit and use this bound on typical projections and the full $t$ bits otherwise. This gives

```math
     \mathcal E(X_T\mid HX)
         \le \ln2+m\ln4+(pt/4)\ln(4\mathrm e/p)+\xi t\ln2
         \le (1/4+o(1))pt\ln(1/p),
```

contradicting (38). Hence there are two such typical words whose difference $F$ has rank above $j$ when restricted to $T$. It has weight at most $4pn$, with $`|E\cap F|\le4pt\le8p^2n`$. This proves (37).

### Apply the lemma after every freeze

Start with $`\epsilon N`$ cheap cells as in (34). Until half are frozen, take the nonexcluded cells in the remaining $I$ as $S$, with $`\alpha=\epsilon/3`$. Apply (37) for the test signature. The allowance $e$ in (36) is $o(N)$. With gates this follows from (31) for all three changes, since its proof works for **any fixed constant** times $N/L$ in place of $`2\lceil1024N/L\rceil`$.

Take $`\kappa`$ small enough that $`8(65536/\alpha)^2\kappa\le\alpha/2^{22}`$. Then the intersection costs at most $`\alpha N/2^{22}`$ by the explicit bound on $`|E\cap F|`$, while the left side of (36) exceeds $`\alpha N/2^{20}`$. The remaining $`O_\epsilon(N/L)`$ cells must include one with $`q_i(I)=\Omega_\epsilon(L)`$. Summing (35) proves (34).

**Scope.** Each comparison uses a single numerical payment and a single assignment of signed coefficients at the fixed column against all three inputs. The result controls the least dimension even after any replacement yielding a full solution with the stated permissions. It does not require any particular representation of the individual readings. The [zero-sum example (29)](padding.md) cautions against interpreting large dimensions of a proposed assignment as an existence result. A transfer to arbitrary payments would require a reason why the competitor admits these permissions and a bound on the joint quotient dimension, or a different argument charging that dimension as extra cost.
