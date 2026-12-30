# Independent images of the same vectors on one cut

**INTERSECT · simultaneous resampling.** Use [the fixed physical spaces and (1)–(5)](fixed.md) at `0ddacd13a310e9980dbc96c3a2fb8ea841e20469`. All hypotheses, including one section and arbitrary real coefficients, remain in force. The output before postcomposition has dimension $`d=m^2`$.

## Result

Fix any integer $`k\ge2`$ independent of $m$. Take $`r=\lfloor\rho d\rfloor`$ for a sufficiently small constant $`\rho\gt0`$ now also depending on $k$. We may choose the **same** maps $`Z_j,D`$ in (3) so that the following holds. Pick any $`j_*\in J`$ and keep its bank and word fixed at the anchor $o$. There is a pool of $`\exp(\Omega(\sqrt m))`$ completions with this prescription. Let the designer choose a minimal-support joint decoder at the anchor and at every completion in the pool, even coordinating the choices after seeing the entire pool. There is a subfamily $`\mathcal T`$ still of size $`\exp(\Omega(\sqrt m))`$ and **one cut** $`A\subseteq U`$ with the following properties.

* At each retained completion all but at most $`\epsilon p`$ labels in $J$ are cheap. The specified $`j_*`$ and a common set of $`\Omega(\sqrt m)`$ labels with mutually disjoint lists are cheap throughout.
* For every $`j\in J`$ and any at most $k$ distinct tests $`t_1,\ldots,t_h`$ from $`\mathcal T\cup\{o\}`$ cheap at $j$, the horizontal concatenation satisfies

```math
     \mathrm{rank}\,[\,V_A^{t_1} Z_j\ \cdots\ V_A^{t_h} Z_j\,]=hr .      \qquad (6)
```

In particular these are independent **images**, even though the $r$ inputs are identical physical vectors. The complementary images have opposite signs. At the anchor $`D V_A^o Z_j`$ is invertible for every $`j\in J`$. Normalize once as in (24) by this matrix. No subsequent change of physical vectors is needed. We can ensure $D$ also preserves rank $r$ at each single reading and at each pairwise difference in (6), by the choice below.

For any such pair $t,u$ one has, in particular,

```math
   \mathrm{rank}\big((V_A^t-V_A^u) Z_j\big)=r,\qquad
   (V^t-V^u)Z_j=0 .                                                      \qquad (7)
```

The full readings at the prescribed label agree on **every** one of its atoms. The change in (7) concerns a partial reading of residuals. It would be incorrect to charge $r$ new physical vectors for every completion. For example the vertical stack of all the left maps on this fixed input has rank exactly $r$.

## Foreign choices remove many positions

For $`i\in S_j`$ the retained word sets in (4) give at least $`\sigma\sqrt m`$ witnessing labels. At each the probability of hitting $i$ with a retained choice is at least $`\tau^2/(2B\sqrt m)`$. Exclude $`j_*`$ and any one more label, for instance $j$. For the remaining independent choices the sum of these probabilities lies between $`\lambda=\sigma\tau^2/(4B)\gt0`$ and $M$ for large $m$. We count only these retained hits. Each choice hits at most $`w=2C m^{3/2}/\eta`$ slots under this convention.

Fix a list $`Q\subseteq S_j`$ of size $l$. More generally, refresh each of the eligible labels independently with probability $`0\lt\theta\le1`$, and count only refreshed hits. The starting choices can be arbitrary. For $`\beta=\lambda/(4(1+M))`$ we have

```math
 \Pr[\text{fewer than }\beta\theta l\text{ distinct positions of }Q
              \text{ are hit}]\le\exp(-\lambda\theta l/(8w)).            \qquad (8)
```

To see this, expose the refreshes successively. Let $`X_a`$ be the count of previously unhit positions newly hit at step $a$ and $`\mu_a`$ its conditional mean. It is the sum of the fresh marginal probabilities over the positions still unhit. On the event in (8),

```math
           \sum_a\mu_a\ge\theta\lambda l-\theta M\beta\theta l
                        \ge3\theta\lambda l/4 .
```

Indeed removing a position costs at most $`\theta M`$ in future means. Since $`0\le X_a\le w`$, the chord bound $`e^{-x}\le1-x/2`$ on the unit interval gives $`\mathbb E[\exp((\mu_a/2-X_a)/w)\mid\text{past}]\le1`$. Multiply successively and use Markov's inequality. This proof uses no independence **between slots**.

If $t$ is cheap at $j$, take $`l=\lfloor ad\rfloor`$ positions $`Q_j^t`$ from a nonzero minor in (2). Their vectors $`v_i^t`$ and their coordinate functionals on $`W_j`$ are each independent. All belong to $`S_j\cap I(t)`$. At a refreshed test $u$ every removed position has $`v_i^u=0`$ for **every** decoder. Thus even with a fresh choice after the refresh, some partial difference has rank at least $`\beta\theta l`$ on $`W_j`$ outside the failure event of (8). Take exactly the removed positions. On $`E_j`$ the rank is at least $`\min(r,\lfloor\beta\theta l\rfloor)`$ by (3), imposing the finite conditions for differences at all tests, even expensive ones. For any fixed new decoder, (5) gives the corresponding random cut estimate with a factor four loss before truncating at $r$.

This gives a comparison with correlated changes of the anchor. When $`\theta\sqrt m`$ diverges, the conclusion on the difference holds with probability tending to one for one label. Its scale before truncation is $`\theta d`$. Refreshing all foreign labels with **one common coin** of bias $`\theta`$ has identical one-label refresh marginals. With probability at least $`1-\theta`$ one can keep the entire old decoder, giving zero difference on every cut. Independence of the refreshes matters.

## Selecting tests even after seeing the choices of supports

Take $`\theta=1`$ and $`\delta=a\beta^{k-1}/2`$. For all lists of size at least $`\delta d`$ the failure probability in (8) is at most $`\exp(-c\sqrt m)`$ for some fixed $`c\gt0`$. Sample $`N=\lfloor\exp(c\sqrt m/4)\rfloor`$ independent completions with the prescription at $`j_*`$. With probability tending to one, the following holds for **every** $j$ and $`Q\subseteq S_j`$ of size at least $`\delta d`$.

> All but $`m^2`$ of the completions remove at least a $`\beta`$ fraction of $Q$.

For a fixed list the failure probability is at most $`(N e^{-c\sqrt m})^{m^2}`$ by choosing the bad draws. There are at most $`p\,2^{Cd/\tau}`$ lists. The samples are distinct and different from the anchor with probability tending to one by the number $`2^{(m+1)(p-1)}`$ of possible completions. Each sample is cheap at $`j_*`$ and at all but at most $`\epsilon p`$ labels of $J$ with probability at least $`1-\epsilon^3-\epsilon^2`$ by (1) and Markov. With positive probability all the list bounds hold and at least half the samples meet these price conditions. Keep those samples.

We can retain a common set of labels from a single color. Write $`s`$ for the number of colors, with $`s\le C_1\sqrt m`$. In each sample at least $`(1-2\epsilon)p`$ labels are cheap. Classes of size below $`p/(4s)`$ account for at most $`p/4`$ labels. Some larger class has at least half its members cheap, since $`1-2\epsilon\gt3/4`$. Some one such class works for at least $`N/(2s)`$ samples. Choose $`\lfloor\gamma\sqrt m\rfloor`$ labels in it uniformly without replacement, where $`\gamma\gt0`$ is small enough that this is at most a quarter of the class size. The probability all are cheap on a given one of these samples is at least $`4^{-\gamma\sqrt m}`$. Taking $`\gamma`$ still smaller if necessary, averaging leaves $`N_1=\exp(\Omega(\sqrt m))`$ samples for one common choice. Use those as the pool. The absolute bound $`m^2`$ on bad completions per list is unchanged under deletion.

Now allow the simultaneous choices of decoders. For each cheap pair select $`Q_j^t`$ as above. For any tuple of at most $k$ fresh tests cheap at a label, we want each test to have at least $`\delta d`$ of its own selected positions unavailable in **all** other tests of the tuple. Start with the selected positions of that test. Intersect with the unavailable sets of the others in turn. If every step retains at least a $`\beta`$ fraction, the target follows by the definition of $`\delta`$. A first failure, given all choices so far, has at most $`m^2`$ possibilities for that next test. This counting works because the support at the starting test is already specified on the whole pool. Also require the selected positions of the anchor to survive this intersection with the unavailable sets of any up to $`k-1`$ fresh tests. We do not require the converse erasure by the anchor.

Thus among ordered tuples of $h$ distinct fresh tests, $`1\le h\le k`$, at most $`O_k(pm^2 N_1^{h-1})`$ violate any applicable requirement. For the fresh-test condition expose the starting member first and count over its possible indices in the tuple. For the anchor condition the start is fixed. Choose a uniform subfamily of size $`\lfloor N_1^{1/(2k)}\rfloor`$. The expected number of violations is $`O_k(pm^2 N_1^{-1/2})=o(1)`$. Fix a subfamily $`\mathcal T`$ with none.

## Independent images and one cut

We specify the generic choices before any completions. Take $`8kr\le\delta d/2`$ with $`r=\lfloor\rho d\rfloor`$. First take a generic $`8r`$-plane $`W'_j`$ inside each $`W_j`$. It retains independence of every set of at most $`8r`$ independent coordinate functionals and preserves the ranks needed for (3), truncated at $`8r`$. This uses the same finite product of minors as in (3). Within it choose the $r$ columns of $`Z_j`$ generically. In addition to (3), for each possible cut and tuple of decoders require preservation up to $r$ of the rank on $`W'_j`$ of one partial map **modulo the sum of the other partial images of** $`W'_j`$. These quotient maps are fixed before choosing $`Z_j`$, since they use the intermediate planes. The product argument applies again. Finally choose $D$ generically for (3) including differences.

Take a fair cut of $U$. Fix a tuple of fresh tests as selected above, a cheap label common to them and one member $t$. Condition on every coin outside its at least $`\delta d`$ positions unavailable to all the others. In particular the other partial images of $`W'_j`$ are fixed. Their sum has dimension at most $`8(k-1)r`$. Modulo that sum at least $`8r`$ of the independent decoder vectors on these private positions can still be selected independently. Their coordinate functionals are independent on $`W'_j`$. Apply (5) in this quotient, conditioning also on any unused coins in the private list. Except with probability $`2^{-\Omega(r)}`$ the rank is at least $r$, hence the $r$ selected columns remain independent in the quotient. Do this for each member. This proves independence across the tuple. To include the anchor now perform the quotient test for the anchor alone against the fresh tuple. Its private slots were required in that direction. The fresh images were already independent among themselves.

There are only $`O_k(p(|\mathcal T|+1)^k)`$ instances, including singletons. A union bound gives (6) on a common cut. Condition (3) and (6) give the remaining claims. All losses here are constant for any fixed $k$. This argument gives no common cut good for every response selected **after** seeing that cut. Nor can (6) at a fixed positive ratio $`r/d`$ extend beyond $`d/r`$ images in the same output space.
