# A positive decrease forces some product to change its linear response

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate for a method obstruction on the [signed binary grid](../../../../MODEL.md#the-registered-test). Let $Z(x)$ decode the input. Call a factor a **fixed linear response** if it has the form

```math
                    f(x)=a\cdot x+F(Z(x)).                           \qquad (1)
```

Here $F$ is an arbitrary real function. Equivalently, on every pair of names of one array, the change in value is given by the same linear form on the changed bits. Every product has its own choices on each side. This permits the maximum possible rank of the joint responses.

**Claim.** For any $`\eta\gt0`$ there is no representation on all required and forbidden pairs

```math
          H(x,y)-\eta=\sum_i f_i(x)g_i(y),\qquad f_i,g_i\ge0          \qquad (2)
```

in which **both sides of every product** have fixed linear responses. This holds for unlimited finite width and arbitrary reals. It holds even if a positive amount depending on the two decoded arrays is subtracted in place of $`\eta`$. At zero decrease the usual $2N$ bit products work. The positive result here concerns a restriction on products. General positive-shift factorizations do exist.

For a lift, choose one preimage of every required corner. Consider valid affine readings $`H(\cdot,y)-\eta`$ and nonnegative multipliers of the physical inequalities that produce them by Farkas' lemma. Equations are free and vanish. A nonnegative constant per reading is one additional product. If both the physical slacks on the chosen preimages and the multipliers satisfy (1), this gives the impossible representation. A column-only constant can have **arbitrary** responses, since the functional below is nonnegative on every such term. This concerns the indicated Hamming readings. Other separating readings must be justified separately.

## First test on the actual strings

The [maximum-rank control](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/decision.md#what-varies-after-projection) survives. For width $w$ per field, on each edge the $w$ changes turning on the two equal bits at zero are independent. At unit value in a genuine clique change $(1,0)$ to $`(2^j,2^j-1)`$ on that edge for $`1\le j\lt w`$. Modulo the equal changes the new directions are triangular with nonzero leading term, by subtracting the negative digit vector from the positive one. Their total dimension is $d(2w-1)=N-d$, the entire decoder kernel. Every single-bit word is forbidden by a negative entry or a singleton cut. Their Hamming normals give the all-ones matrix minus twice the identity, invertible for $`N\gt2`$. Thus (2) itself needs no discount in rank. The obstruction below is about how **nonnegative** factors share those responses.

## Two signs and three names

Fix a clique of size $`r\ge3`$ and a distinguished internal edge. Outside the clique set both fields to zero. Choose any $`b\ge0`$ with $`b+3\le w`$ and use units of $`2^b`$. For the two required arrays put $4+s$ on every clique edge, $`s=\pm1`$. For the two forbidden arrays start the same way and reverse just the distinguished sign. All entries stay nonnegative.

Every uniform array is genuine, with zero loss on both the singleton consisting of one endpoint and the pair of endpoints. Decreasing the edge by two gives negative loss on the pair, whose coefficient is $(r-2)/r$. Increasing it by two gives negative loss on the singleton, whose coefficient is $-(r-2)/(r(r-1))$. These are exact signs for every depth. One may also replace the common four by **any** positive multiple of four fitting with the low digits, for example a growing power of two. This gives normalized gaps tending to zero.

On a clique edge of local sign $`\sigma`$, add four to the positive field of one of these three ordered pairs and multiply both fields by $`2^b`$.

```math
 \begin{aligned}
 +1&\quad (2,1),\ (1,0),\ (3,2),\\[0pt]
 -1&\quad (1,2),\ (2,3),\ (0,1).
 \end{aligned}
```

The two low digits on each field are complemented between signs at the same index. The choices of index $`j_e\in\{1,2,3\}`$ are independent on all clique edges $e$. The triple consisting of positive bit zero, positive bit one and the complement of negative bit one is all ones except at the indexed place for the positive sign. The negative sign complements it. Negative bit zero is the complement of positive bit zero. One negative name and one positive name can differ by a **single bit**, for example $(1,0)$ and $(1,2)$. Thus the control includes a genuine tie and strict violation at Hamming distance one.

## A bilinear test

Use the uniform sign and independent uniform indices on each side separately. Write $`\sigma_e`$ for the local sign on the relevant side. In particular it is balanced even on the reversed edge. For any function $f$ put

```math
 m_f=\mathbb E f,\qquad
 b_{fe}(j)=\mathbb E[\sigma_e f\mid j_e=j]-\mathbb E[\sigma_e f].
```

Define a linear functional on tables by its values on products,

```math
       \Phi(f\otimes g)=m_fm_g+
                 \frac38\sum_e\sum_{j=1}^3 b_{fe}(j)b_{ge}(j).         \qquad (3)
```

This is bilinear in arbitrary functions, so the value is independent of a decomposition. Equivalently use density $`1+\frac98\sum_e\sigma_e\tau_e(3\mathbf1_{j_e=k_e}-1)`$ relative to the independent row and column choices, where $`\tau,k`$ are column signs and indices. The density is signed.

The test only needs (1) on the indicated names. There the factors have the form

```math
                  f=A_s+\sum_e\sigma_e b_{fe}(j_e).
```

Indeed, the centered index dependence of each bit is a fixed triple times its local sign. The definition extracts those triples because the other indices are independent. The two constants $`A_s`$ may be arbitrary. If $f$ is nonnegative, minimize separately at each sign over all indices. Averaging the resulting inequalities gives

```math
 m_f\ge\frac12\sum_e D_{fe},\qquad
 D_{fe}=\max_j b_{fe}(j)-\min_j b_{fe}(j).
```

For two centered triples $u,v$ of ranges $D,E$,

```math
       3\left|\sum_j u_jv_j\right|\le 2DE.
```

Indeed $`\sum|u_j|\le4D/3`$, since one sign occurs at most once and the maximum absolute entry is at most $2D/3$. Subtract the midrange of $v$ without changing the pairing. Each remaining magnitude is at most $E/2$. Consequently (3) is nonnegative on every allowed product. This proof counts each product once across **all** varying edges. It also works for any number of extra nonnegative terms with one side depending only on the decoded array, since all contrasts on that side vanish.

On every varying bit, either orientation of its mismatch has value zero under (3). The two means are $1/2$, and the two contrasts on that edge are opposite centered triples, each a signed permutation of $(-2/3,1/3,1/3)$. Their squared norm is $2/3$. Other contrasts vanish. Hence the value is $1/4-(3/8)(2/3)=0$. Constant matching bits contribute zero too. But $`\Phi(\mathbf1)=1`$. This proves (2) impossible. On a decoded-only table the functional is just the independent mean, proving the stated extension.

## Checks and scope

Run `python3 -B contrast.py`. [The exact control](contrast.py) checks 2,916 pairs at three active edges including 72 Hamming neighbors, 32 scaled signs, and 15,625 triple bounds. [Contrast.lean](Contrast.lean) proves the triple estimate and midrange product bound, a mean implication and the zero on a bit. The five declarations use only `propext`, `Classical.choice` and `Quot.sound`. From the repository root run

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-sharing
export LEAN_PATH=$(python3 -B -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean")))')
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contrast.lean")
```

The restriction, assembly across signs and Farkas implication remain hand arguments. Compare [Chistikov et al., section 1](https://arxiv.org/pdf/1605.07061#page=2), [ICALP version](https://doi.org/10.4230/LIPIcs.ICALP.2016.103) for a prescribed factor space, and [Aubrun et al., v3, Theorem A](https://arxiv.org/pdf/1911.09663v3#page=4), [journal version](https://doi.org/10.1007/s00039-021-00565-5) for the general distinction between positivity on product functionals and a sum of positive products. Neither comparison supplies this particular table or test. Priority and independent review are open.
