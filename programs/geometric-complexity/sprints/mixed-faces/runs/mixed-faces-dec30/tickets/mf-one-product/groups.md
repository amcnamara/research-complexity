# Charging a whole group of factors at once

**Author result for [faces](../../../../../../OBLIGATIONS.md).** Continue [the one-product reduction](product.md) at `fc6a7e9680a3b7717bbcb89d72cb18fce681d139` and [the basis bound](basis.md) at `25891bb870e5fe6e1bd26f7b11b52e6cb829e096`. Even when the expansion of each factor is very long, the space containing those directions may itself live on few words. We can count the support of that space just once per incident slot. The argument permits arbitrary internal changes of basis.

## 1. A cubic regime with dense expansions

Use exactly (1), including a single section before all tests, $p=m$, real lifts and exact mixed faces including all mixtures. At a test and label with $`s\lt d/32`$ take any retained list $J$ in (13), where $`d=m^2`$. The support densities of the retained products $`f_i g_i`$ are $`\alpha_i,\beta_i`$ on the separate banks. We may even discard up to $d/8$ more slots, putting their outputs in the lost space $H$, so $`\dim H\le d/4`$.

On the left take **any** independent list of functions spanning all the $`f_i`$, possibly with extra directions. Partition this list into groups $G$. Let $`\rho_G`$ be the density of the union of supports of the functions in the group. Equivalently this is the support density of their entire span. Write $`D_i`$ for the groups used with at least one nonzero coefficient by $`f_i`$. Then

```math
             \sum_{i\in J}\sum_{G\in D_i}(\rho_G+\beta_i)
                      \ \ge\ \frac{d-2\dim H}{10}.                    \qquad (22)
```

The other bank separately obeys the transposed inequality. Denote the left side divided by $s$ by $`A_X`$, with $`A_Y`$ for the transpose. These quantities depend on the chosen lists and partitions.

Suppose on a fixed positive fraction of test and label pairs either $`s\ge d/32`$ or some permitted list, bank and partition have $`A_X\le A`$ or $`A_Y\le A`$, where $`A\ge1`$. Then (22) gives $`s\ge d/(32A)`$ on that fraction. By [the physical width average (4)](product.md#consequences-for-width),

```math
                         b=\Omega(pm^2/A).                            \qquad (23)
```

For example, suppose on one bank the factors fall into groups with spans in direct sum, and the union density in each group is at most $K$ times the density of each member. A basis within each group gives $`A_X\le K`$ on that bank. Identical supports within a group allow $K=1$, even with arbitrary values on that support. Overlap between supports of different groups is allowed if their **function spaces** are independent. More generally, each expansion can use up to $L$ groups each of density at most $`K\alpha_i`$, giving $`A_X\le KL`$. For bounded $K,L$ this gives cubic order at balance, without any bound on the dimension of a group. The partition and even the bank may depend on the pair. A preassigned direct sum works on every sublist.

At width $`b\le Cpm^{3/2}`$ for fixed $C$ and large $m$, more than half the pairs have $`s\le2Cm^{3/2}`$. On each such pair **every** permitted grouping on either bank must have ratio at least $`\sqrt m/(40C)`$. The [worked family](example.md) has large basis lengths on both banks yet fails this test.

## 2. Signed combinations and the dimension loss

Use the word maps $`p(x),q(y)`$ and projection $`\pi`$ of (13). Let $V$ be the right vector space of dimension $m$. For any left subspace $S$ write

```math
      r(S)=\dim\pi(S\otimes V),\qquad
      K_0=\{z:\pi(z\otimes V)=0\}.
```

Here $`\pi(z\otimes V)`$ denotes the image as the right vector varies. Take any finite collections $G$ of real linear functionals on left-word functions. Each group supplies left vectors and touches slots as follows.

```math
 S_G=\mathrm{span}\{\xi(p):\xi\in G\},\qquad
 I_G=\{i\in J:\xi(f_i)\ne0\text{ for some }\xi\in G\}.
```

For each $x$ choose any subfamily $`P(x)`$ such that

```math
                   p(x)\in K_0+\sum_{G\in P(x)} S_G.                   \qquad (24)
```

Put $`\rho_G=\Pr_x[G\in P(x)]`$ under the uniform law. This includes the setup of §1. Use the dual coordinates in each group, extended to the full function space, and activate each group on its union of supports. By (18) the residual vector after the expansion tensors with every $`q(y)`$ into $H$, hence belongs to $`K_0`$. Also $`i\in I_G`$ exactly when $`G\in D_i`$. The general statement (24) allows overlapping collections of signed combinations and only needs coverage of the word vectors modulo $`K_0`$.

Applying each functional to (13) shows $`\pi(S_G\otimes V)`$ is contained in the span of the outputs at $`I_G`$, since the $`q(y)`$ span $V$. Thus $`r(S_G)\le |I_G|`$. Call a group good if it contains in $`S_G`$ some vector $z$ with $`r(\mathrm{span}\{z\})\ge m/2`$. Combining its functionals to give that vector shows $`y\mapsto\pi(z\otimes q(y))`$ lies in the vector-valued span of the $`g_i`$ for $`i\in I_G`$. By the [entropy bound (17)](basis.md#2-why-each-basis-is-expensive),

```math
                  m/2\le\sum_{i\in I_G}\phi(\beta_i)
                      \quad\text{for every good group}.              \qquad (25)
```

Let $B$ be the sum of $`K_0`$ and all the other groups' spaces. Choose a basis from their union. Each basis vector loses at least $m/2$ dimensions in the projection of its tensor product with $V$, and the lost subspaces are independent in $H$. Hence $`m\dim B/2\le\dim H`$. The same basis gives $`r(B)\le m\dim B/2\le\dim H`$.

Record just the pattern $P$ of **good** groups activated at $x$. All words with that pattern have images in $`S=B+\sum_{G\in P}S_G`$. Crucially, the loss in output dimension is paid once for this sum. We have

```math
 m\dim S-\dim H\le r(S)\le r(B)+\sum_{G\in P}r(S_G)
                         \le\dim H+\sum_{G\in P}r(S_G).
```

Since $`p(x)`$ is a translate of $x$, at most $`2^{\dim S}`$ words can give the pattern. Add the bits of entropy in the pattern and the conditional entropy in the words. Multiplying by $m$ and applying (25) gives

```math
 \begin{aligned}
 d-2\dim H
 &\le \sum_{G\ {\rm good}}\big(\rho_G r(S_G)+mH_2(\rho_G)\big)\\[0pt]
 &\le \sum_G\left(\rho_G\min\{|I_G|,m\dim S_G\}
                  +2H_2(\rho_G)\sum_{i\in I_G}\phi(\beta_i)\right).    \qquad (26)
 \end{aligned}
```

For $`0\le t\le1`$, $`H_2(t)\le\phi(t)\le3\sqrt t`$, by continuity at zero and maximizing $`\sqrt t\log_2(2e/t)`$ at $2/e$. Thus $`2H_2(\rho_G)\phi(\beta_i)\le9(\rho_G+\beta_i)`$. This proves (22) with the sum over $`i\in I_G`$ in the general setting.

For singleton groups use $`r(S_G)\le m`$ and (25) on the first line of (26). This recovers (16) for $`\dim H\le d/8`$, using $`H_2(\rho_G)+\rho_G\le\phi(\rho_G)`$. The gain from (22) comes from counting many directions on one common support without charging its entropy repeatedly.

## 3. What remains

The one-product hypothesis supplies no immediate small upper bound for the minimum of (22). For instance, taking every point evaluation separately usually gives a very large sum of the partner densities. Taking one group of all evaluations may instead make its union density one, charging every retained product a full unit. An improvement at the sampled order would follow from finding, at a cheap pair, a family satisfying (24) at total cost $`o(m^2)`$. Both projections, signed combinations, the actual functions, and the freedom to discard slots can be used in looking for such a family. No such universal choice or admissible subcubic lift is established here.
