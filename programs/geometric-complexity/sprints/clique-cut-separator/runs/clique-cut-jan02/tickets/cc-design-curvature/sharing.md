# How much of a strict loss can shared outside matrices keep?

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [exact arithmetic](shared.py) · [prediction inequalities](Shared.lean)

Here all outside matrices can have **unlimited rank**. Sharing still has a cost if one choice of weights must work throughout an outside section, as in the [original tree](../cc-design-bundle/tree.md). There is a matching construction on the test sections. The crucial quantity is how much of each strict loss stays in the outside comparison. Any remainder needs its own proof.

## A family of full outside sections on one genuine input

Take either genuine ternary input in [the rank test](rank.md). Fix **any** group $G$, chosen after seeing the input, with $g$ to $`2^{d-1}`$ options. Use $n$ lines meeting it once with centers at distances greater than six, where $`n\ge g/(dV_6)`$ by the packing there. For each line through its color $A$ center other than the chosen line, switch the color $C$ point on. Start with just the $A$ options selected, all markers selected and no fillers.

Now all three bits on each chosen line are completely free. Every other line hits once or twice regardless of the settings. Lines through the center have an opposite pair away from it. Other lines through the chosen $B$ point keep the original $A,C$ bits since a point neighboring both $A,B$ on the chosen line has to be on it. Lines through the chosen $C$ point away from the center retain opposite $A,B$ bits. Remaining lines have opposite $A,B$ bits too. The changes in distinct balls do not interact.

Write $`x_i`$ for the one inside bit on line $i$ and $`y_i`$ for its pair of outside bits. Fix every other bit as above. Scale losses by $`W/(1-\rho)`$ as in [the mixed difference](rank.md#the-mixed-difference-left-after-projection). Then on **all** these choices

```math
     F_x(y)=\sum_{i=1}^n d_i\,\mathbf1[y_i=(x_i,x_i)]+e(x,y),
     \quad d_i=3^{j(i)}\ge1,\quad
     0\le e(x,y)\le\epsilon=\frac{W\rho s^2}{1-\rho}.               \qquad (1)
```

Here $j(i)$ is the direction of line $i$. Each full hit and each miss costs one on its mask. Every test still has mean in $(7/5,8/5)$ for large $s$, by the dominance of the marker patterns. The error vanishes at $`\rho=0`$ and is $`O(s^{-9})`$ otherwise. For fixed $x$ its *menu* consists of the product of the three zero-cost settings in each line of the unperturbed array. A single strict test at $i$ takes $`y_i=(x_i,x_i)`$, all other pairs $(1,0)$.

## Payment and price

Let $L$ arbitrary real quadratic records $`f_j(y)`$ be nonnegative on all these outside choices. Their coefficients include the effect of fixed outside bits. They can be signed, except for the requirement on the values. For every served $x$ require one choice of weights

```math
    w_j\ge0,\qquad Q_x(y)=\sum_j w_j f_j(y)\le F_x(y)
                        \quad\text{for every } y .                 \qquad (2)
```

The weights may depend on the full inside assignment. They need not sum to one. One may instead require the upper comparison only on the menu for the counting bound. Requiring every outside choice provides the lower comparison on actual strict tests as well.

Write $`\beta_{ji}`$ for the coefficient of the product of the two bits of $`y_i`$ in $`f_j`$, and $q$ for the dimension of the span of the vectors $`\beta_j`$. A library of $a$ matrices with arbitrary linear combinations added to a common outside pair array gives $`q\le a+1`$, regardless of the ranks of those matrices. Sharing only one final pair array gives $`q\le1`$. The record **keeps** line $i$ at $x$ if $`Q_x`$ reads at least $1/2$ on its single strict test. Otherwise the proof that (2) holds must pay more than $`d_i-1/2`$ there through the difference, at least half the original unit contribution.

Put $`\mathcal B(m,u)=\sum_{i=0}^{\min(m,u)}\binom mi`$ and $`u=\min(q+1,L)`$. For uniform $x$ the fraction that can be served keeping at least $`k_0`$ lines satisfies

```math
   \Pr[\text{served and keeps at least } k_0]
       \le 2^{-k_0}\mathcal B(L,u)\mathcal B(2n,u).                 \qquad (3)
```

This includes the positive perturbation for all sufficiently large $s$. At exact ties the stronger bound is $`2^{-k_0}\mathcal B(L,q)`$. Thus for a constant fraction of lines on an inverse-polynomial fraction of inputs $x$, when $n$ grows as a fixed positive power of $s$ up to logarithms, quasipolynomial $L$ requires $`q\ge n/(\log s)^{O(1)}`$. For $`1\le q=o(n)`$ and $`k_0=\Omega(n)`$ the bound implies $`L\ge q\,2^{\Omega(n/q)}`$ in this regime. Indeed $`u\log_2(2\mathrm e n/u)=o(n)`$ and $`\mathcal B(L,u)\le(\mathrm e L/u)^u`$. A zero span cannot keep a line once the error is small.

## Why an active record predicts bits

For one record $f$ write $`\mu(x)`$ for its uniform menu mean. Nonnegativity is essential. Define

```math
    r_x(y)= f(y)-\sum_i \beta_i\,\mathbf1[y_i=(x_i,x_i)].
```

Each subtracted indicator has mixed coefficient one. Thus $`r_x`$ is affine in each two-bit block separately and has total degree at most two. It equals $f$ on the menu. We claim

```math
                    |r_x(y)|\le 60 n^2\mu(x)\quad\text{for every }y. \qquad (4)
```

Let $`r_I`$ be the mean of $`r_x`$ over the menu choices of all blocks outside $I$, keeping the arguments on $I$ free. For $`|I|\le2`$ its menu values lie between zero and $`3^{|I|}\mu(x)`$ by averaging. The fourth corner of an affine function of two bits is a signed sum of the other three. Thus the absolute bounds everywhere are $`9\mu(x)`$ for one block and $`81\mu(x)`$ for two. Since each term involves at most two blocks,

```math
       r_x=\sum_{i\lt j}r_{\{i,j\}}-(n-2)\sum_i r_{\{i\}}
                 +\frac{(n-1)(n-2)}2 r_{\varnothing}.
```

This holds termwise by averaging variables the term does not use. The absolute bounds imply (4), also at $n=1$. No norm bound on the coefficients of the record was used.

Fix one preferred string $`x^*`$ minimizing this mean for the record. If $`x^*_i\ne x_i`$, the single strict test at $i$ for $x$ belongs to the menu for $`x^*`$. Using (4) at both strings gives

```math
      |\beta_i|\le 120 n^2\mu(x)\quad\text{whenever }x^*_i\ne x_i.  \qquad (5)
```

At exact ties, every record used with positive weight in (2) has mean zero. By (4) it reads **exactly** as the sum of its indicated strict-corner payments with coefficients $`\beta_i\ge0`$. Any coordinate with nonzero coefficient forces the preferred bit. Choose a basis of the active coefficient vectors from those records. Every kept coordinate is in the union of their supports, and that entire union has its bits fixed by the chosen records. This proves the stronger exact bound by choosing at most $q$ indices and counting the possible strings.
## Allowing small positive readings

For the mixture in (2) let $`b_i=\sum_j w_j\beta_{ji}`$ and $`\mu=\sum_j w_j\mu_j(x)\le\epsilon`$. By (4) every kept line has $`b_i\gt1/4`$ for large $s$. Preserve $b$ and $`\mu`$ together by a nonnegative combination of at most $u$ of the same vectors $`(\beta_j,\mu_j(x))`$. To see this, use a linear dependence whenever there are more than $q+1$ positive terms. Orient it with at least one positive component and subtract the largest multiple leaving the weights nonnegative. This drops a term. No claim that the new list is a valid comparison elsewhere is needed for the count.

For the reduced weights $`\lambda_j`$ write $`\sigma_{ji}=2x^*_{ji}-1`$ using each record's fixed preferred string. Whenever $`b_i\gt1/4`$, (5) implies

```math
  (2x_i-1)\sum_j\lambda_j\beta_{ji}\sigma_{ji}
        \ \ge\ b_i-240 n^2\mu\ \gt\ 0 .                          \qquad (6)
```

Every wrong prediction costs at most twice the bound in (5). Thus we can read the bits on the entire set $`b_i\gt1/4`$ using the signs of $2n$ affine expressions in at most $u$ unknown weights. These expressions are fixed by the selected indices alone. If there is equality at the threshold on other coordinates, shrink all weights slightly first, retaining every strict high coordinate. Perturb into a full-dimensional sign region without changing their predictions or the threshold set, ignoring identically zero expressions. This count may allow all real weights.

There are at most $`\mathcal B(2n,u)`$ regions. Each new hyperplane cuts at most as many old regions as are induced on that hyperplane by the earlier ones, giving the binomial bound by induction on number and dimension. Each pattern keeping at least $`k_0`$ lines fixes at least $`k_0`$ bits. Summing over the $`\mathcal B(L,u)`$ index choices proves (3).

## Changing the partition per test

For this refinement use the marking distribution in [the paired construction](rank.md#extract-paired-flips). At each used center choose a uniform line, perform the free-triple modification above, and choose its bits uniformly among the six nonconstant triples. No inside role has to be guessed. For a fixed $G$, count the packed lines whose center is used with the designated line. The events are independent with mean count at least $`M=g/(4d^2 V_3 V_6)`$. The probability that fewer than $M/2$ survive is at most $`\exp(-M/8)`$. Indeed the mean of $`2^{-n}`$ for their count $n$ is at most $`\exp(-M/2)`$, so Markov gives the assertion.

Condition on the active locations and all other bits. The inside bits on these lines are independent and fair and the other two are uniform menu choices. All outside settings on them still give (1). Apply (3) to any comparison that requires the same weights throughout that menu and safety throughout the section. In particular, for each of $P$ possible groups with at most $L$ records and span at most $q$ per group, the combined probability of keeping at least fraction $`\gamma`$ of its active packed lines for some group is at most

```math
       P\left(\exp(-M/8)+
              2^{-\gamma M/2}\mathcal B(L,u)\mathcal B(2s,u)\right).
```

Each served section is counted in full. The original choice between the sections can even depend on the outside bits. This conclusion concerns the specified active lines. It needs a paid coverage argument if applied after a screen that may remove their other settings.

## Attained order on these sections

Partition $n$ positions into $q$ blocks of sizes differing by at most one, $`1\le q\le n`$. For each block $D$ store the $`2^{|D|}`$ records

```math
              f_{D,v}(y)=\sum_{i\in D} d_i\mathbf1[y_i=(v_i,v_i)] .
```

Their entire quadratic array depends only on $D$. At $x$ use the record with $`v=x|_D`$ from every block. The sum gives the first term of (1) exactly and the remaining uniform loss is separately safe. This uses $`L\le q\,2^{\lceil n/q\rceil}`$ and $q$ independent arrays. Each record is a sum of nonnegative two-bit products. The coefficient tables and selector have size polynomial in $s$ and $L$ on this restricted section. No projection of the full input or choice of a hidden law follows from this restricted calculation.

[shared.py](shared.py) checks all 13,824 configurations on three free lines with every choice of roles, including 5,832 ties. It tests (4) 53,248 times and checks all 64 predictions for four positions with exact block records and small dense square perturbations. [Shared.lean](Shared.lean) checks the fourth-corner estimate, the disagreement calculation, the weighted prediction in (6) and a remainder estimate. These supporting lemmas do not formalize the interpolation identity, the counting or the whole result.

In particular a shared change wiping out all outside pairs is allowed. It leaves the proof of essentially every strict loss to the difference. A zero right side alone gives no certificate of that difference at an actual signed input.
