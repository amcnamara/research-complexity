# Certifying bits while keeping each output on its own tree leaf

RANK · `cr-support` · 26 December 2026 UTC · Local lemma and adverse controls

Fix a stochastic matrix $K$ on finite nonempty input and output sets. Discard columns that are zero everywhere. Write $q$ for the number of inputs. Suppose two rows have different supports. We need two properties of a bit encoded over several uses of $K$.

1. We can pin a **specific output word** identifying either bit, at equal positive cost for the two bits.
2. When the outputs are free, a fair hidden bit induces a uniform gap in the largest squared singular value of the probability-root matrix across **every** physical split of the informative sites. The gap also holds for two copies of the bit with independent channel uses.

The two tests use different observations. A decoder that simply reports a bit or an erasure can destroy the resource bound.

## One encoder for all channels

Order the inputs once. For bit zero emit the pairs $`(x_0,x_i)`$ in order for $`1\le i\lt q`$. For bit one reverse **each** pair. This takes $`2(q-1)`$ physical letters. For an aligned word the pairs with $`K_{x_i}=K_{x_0}`$ give independent output coordinates with a distribution independent of all encoded bits. These coordinates can be fixed by a partition into individual observed values. No tree contraction needs to sum out a random variable. Let $R$ count the remaining positions per bit.

Some pair has unequal row supports, since identical support with the reference is transitive. In this pair call the rows $A,B$ in whichever order gives $`A(y)=a\gt0=B(y)`$. Choose $z$ with $`B(z)=b\gt0`$. For input order $`(A,B)`$ use the observation $`(y,z)`$, and for $`(B,A)`$ use $`(z,y)`$. The matching probabilities are $`ab`$, and both cross probabilities are zero, even if $`A(z)\gt0`$. On each other retained pair choose one attainable output per input and permute those two outputs along with the inputs. Thus for the product conditional laws $`Q_0,Q_1`$ on the $R$ sites there are words $`c_0,c_1`$ and a number $`p\gt0`$ such that

```math
 Q_i(c_j)=p\,\mathbf1_{i=j},\qquad
 p=ab\prod_{\text{other retained pairs}} \Pr(\text{chosen observation}\mid\text{bit zero}).
 \qquad (1)
```

In particular $`2\le R\le2(q-1)`$. Pinning any prescribed sequence of $m$ encoded bits by its observed words isolates exactly that clean sequence and multiplies its probability, or its unnormalized instrument map, by $`p^m`$. Impossible clean sequences remain impossible.

## Free outputs and a split

Put $`t=\min_{i:K_{x_i}\ne K_{x_0}}\mathrm{TV}(K_{x_i},K_{x_0})\gt0`$. Consider $`(Q_0+Q_1)/2`$ or $`(Q_0\otimes Q_0+Q_1\otimes Q_1)/2`$. At a nontrivial split of these $R$ or $`2R`$ sites, let $B$ denote the matrix of entrywise square roots of their joint probabilities. Then

```math
 \|B\|_{\rm op}^2\le 1-\kappa,\qquad \kappa=t^4/4.
 \qquad (2)
```

Choose one site on each side. On each chosen site keep the indicator of those letters more probable at bit zero than at bit one. This gives two success probabilities $`u,v`$ on the first side and $`w,z`$ on the second, in bit order, with $`u-v,w-z\ge t`$. The two outputs are independent given the bit, including when they come from the same pair. The determinant of the resulting two-by-two probability table is its covariance $`(u-v)(w-z)/4`$.

Such grouping can only increase the probability-root operator norm. Indeed replace the test vectors by their entrywise absolute values and use Cauchy–Schwarz inside each rectangle. Each group contributes its vector norm, and the matrix of block Frobenius norms is precisely the grouped root. Both grouped vectors still have norm one.

Write the grouped root entries in row order as $`a,b,c,d`$ with success first. Then $`(ad-bc)(ad+bc)\ge t^2/4`$ and $`ad+bc\le1/2`$ by unit squared Frobenius norm. Its two squared singular values sum to one and their product is at least $`t^4/4`$. The smaller value is at least the product. This proves (2). Independent groups multiply these squared-norm bounds because rearranging rows and columns gives a tensor product.

## Why both tests are needed

* **One-sided miss.** The two rows over letters zero and one are $`(1-a,a)`$ and $`(1,0)`$. For $`0\lt a\lt1`$ they overlap. Reversing their order gives (1) with $`p=a`$ and (2) with $`t=a`$. All-zero output is ambiguous for every number of uses. No zero-error decoder on all outcomes is assumed.
* **Visible erasure.** Each input survives with probability $`1-e`$ and otherwise reports the same erasure mark. For binary inputs and $`e\lt1`$, take both visible outputs for $`p=(1-e)^2`$, $`t=1-e`$. At $`e=1`$ only the erasure column remains.
* **Positive uniform replacement.** Every attainable output has positive probability at either input. Some physical splits can still pass (2), but no finite observation isolates a codeword. The detector in (1) fails even at arbitrarily small fixed positive replacement.
* **Rank inflation.** Take a uniform product proposal on two letters at each site. Keeping either $`yz`$ or $`zy`$ in each of $m$ pairs leaves a scaled permutation across first versus second positions, with rank $`2^m`$ for every assignment of nonzero phases. The initial amplitude was constant of rank one. Restricting to a *union* of certifying words before testing splits would charge a potentially exponential factor to the proposal. In the application, address pins fix one word. Payload tests use (2) until whole slots are routed.

The channel condition itself is classical. [Bunte and Lapidoth, introduction](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2012-1.pdf#page=1) credit Forney for the positive zero-undetected-error rate when an output is reachable from only some inputs. [Bunte, Lapidoth and Samorodnitsky, equation (4)](https://arxiv.org/pdf/1309.4930#page=1) distinguish a Sperner code from a zero-error code. Here the calculation pays the full probability of particular words and controls a separate resource on the original observed coordinates. No feedback, coding theorem or reliable long-block decoder enters (1) or (2).

## Reproduction and limits

[Support.lean](Support.lean) checks the two products on the distinguishing pair and the grouped estimate from the four conditional probabilities and singular-value identities. Lean 4.19.0 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound` for both theorems. Use the checkout toolchain with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` on `LEAN_PATH`. The grouping inequality and the tree application are hand arguments.

Run `python3.13 -B channels.py` with NumPy. [The test](channels.py) used all 125 channels with three binary-output rows on a quarter grid, then five ternary-output cases. Of 130 channels, 100 had differing supports. Exact rational checks covered the bit certificates and their 6,400 six-bit products. Numerical singular-value checks passed at all 9,494 splits up to complement for the singleton and copied factors. The two matching parities covered 32,894 splits of four encoded bits at widths two and four. There were 7,236 phase and length checks. The rank-inflation control passed up to seven pairs. These finite tests do not verify the asymptotic separation.
