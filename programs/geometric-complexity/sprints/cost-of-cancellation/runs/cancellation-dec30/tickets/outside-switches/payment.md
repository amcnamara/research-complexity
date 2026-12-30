# A dimension bound for small changes in payment

**COVER · author lemma.** This is a statement about signed differences of columns evaluated against nonnegative rows. It needs no bound on the entries of either factor. All logs are binary.

## 1. Grouping nonnegative rows

Take any finite list $`f_A\in\mathbb R^b_+`$ with $`b\ge1`$. Write $fu$ for the pairing and put

```math
     M(u)=\max_B|f_B u|,\qquad
     N_A(u)=\sum_{s=1}^b (f_A)_s |u_s| .
```

For every $`\eta\gt0`$ there is a partition into at most $`\binom{b+d}{d}\le 2^{2b}`$ classes, where $d$ is the row rank. For every ordered pair $`A,B`$ in one class and **every** signed $`u\in\mathbb R^b`$,

```math
                |f_B u|\le (d/\eta)N_A(u)+d^2\eta M(u).                \qquad (1)
```

The class label works for all $u$ simultaneously. In particular it does not encode a rounding of each individual entry of $`f_A`$.

**Proof.** The empty list and rank zero are immediate. Use the elementary barycentric spanner fact. In a spanning finite list in dimension $d$, choose a basis of largest absolute determinant. The coefficients of every list member in that basis have modulus at most one, by single-column replacement. This is [Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4).

Apply this first to the list in its span, using any fixed coordinates there. Let the columns of $`T\in\mathbb R^{b\times d}`$ be the chosen rows transposed. Then

```math
            f_A^\top=T x_A,\qquad \|x_A\|_\infty\le1,\qquad
            \|T^\top u\|_\infty\le M(u).
```

For $`\gamma\gt0`$ and each $A$ apply the fact again, now to the following $b+d$ forms on $`\mathbb R^d`$, writing $`T_s`$ for row $s$ of $T$.

```math
             \frac{T_s}{(f_A)_s+\gamma}\quad(1\le s\le b),
             \qquad \frac{e_i^\top}{\eta}\quad(1\le i\le d).
```

Keep only the **indices** of a maximizing basis. Take a sequence $`\gamma\downarrow0`$ on which all these finite labels are fixed, passing to a subsequence. Group by that label.

For $`A,B`$ of the same label solve for $`y\in\mathbb R^d`$ by imposing $`T_s y=0`$ on the selected first forms and $`y_i=(x_B)_i`$ on the selected coordinate forms. This system is nonsingular and independent of $`\gamma`$.

* In the system for $B$, each selected form on $`x_B-y`$ has modulus at most one, since $`T_s x_B=(f_B)_s\ge0`$. Hence every unselected form has modulus at most $d$. The coordinate forms give $`\|x_B-y\|_\infty\le d\eta`$.
* In the system for $A$, each selected form on $y$ has modulus at most $`1/\eta`$. All forms have modulus at most $`d/\eta`$. Taking the limit gives $`|(Ty)_s|\le (d/\eta)(f_A)_s`$ for every $s$, including the zeros.

Pair $Ty$ and $`T(x_B-y)`$ separately with $u$. The bounds on those pairings give (1). Only the second pairing uses $`M(u)`$, so large cancellations in other rows cause no difficulty.

## 2. Encoding integer readings

Let $`P,L`$ be positive integers. Use as indices **any subset** of the arrays $`A\in\{0,\ldots,2^L-1\}^P`$. For each index choose a nonnegative row as above. For each $A$ let $`V_A\subseteq\mathbb R^P`$ be a linear subspace. Suppose every $`\xi\in V_A`$ in the unit cube $`\|\xi\|_\infty\le1`$ admits a signed $u$ with

```math
         (f_B-f_A)u=(B-A)\cdot \xi\quad\text{for every index }B,\qquad
         N_A(u)\le\epsilon,\qquad
         \epsilon=\frac{1}{64 b^3 P\,2^L}.                              \qquad (2)
```

Even the choice of $u$ need not be linear. For any integer $`0\le h\le P`$ the number of indices with $`\dim V_A\ge h`$ is at most

```math
                          2^{2b+(P-h)L}.                                \qquad (3)
```

If the payment bound is zero replace $2b$ by $b$.

**Proof.** Apply (1) with $`\eta=1/(8b^2P\,2^L)`$. Since $`M(u)\le P(2^L-1)+\epsilon\le P\,2^L`$, for $B$ in the class of $A$ we have $`|f_B u|\le 1/4`$. Thus $`|(B-A)\cdot\xi|\le1/4+\epsilon\lt1/2`$ by the bound at $A$. For the zero version, group by the set of positive coordinates of the row. Every supported entry of $u$ on this set vanishes, so the pairing is zero throughout the class.

In each relevant class fix just **one** $A$ with dimension at least $h$. Pick an $h$-subspace there. On it choose $h$ pivot coordinates by applying the determinant fact to the coordinate functionals. They span the dual since the coordinates separate points. The dual basis vectors $`\xi_i`$ in the subspace have the identity on the pivots and all other entries of modulus at most one. This also works with the empty pivot set.

If $`B,B'`$ in the class agree off the pivots, each pivot difference is $`(B-B')\cdot\xi_i`$, an integer of modulus strictly less than one. Hence the two arrays coincide. Each class has at most $`2^{(P-h)L}`$ members. This proves (3).

In applications select a witness only for each array alleged to have a large space of cheap changes. The witness can depend on that array. It must give the crossed identities against the other selected rows. Under this quantifier order the fraction of all arrays admitting such witnesses is at most $`2^{2b-hL}`$. No distributional guarantee about a particular preselected array is needed.

## 3. Comparison

[Rothvoß, arXiv 1105.0036, pp. 5–7](https://arxiv.org/pdf/1105.0036#page=5) uses a maximum-volume subsystem and bounded rounding to encode binary polytopes with small lifts. Here a common basis controls signed responses and a second basis, chosen **per row**, interpolates between that row's weighted absolute norm and the common response bound. There is no integrality assumption on the underlying slack or the lift. Integrality is used only at the final pivot comparison. The determinant fact is classical. Priority on (1)–(3) is open.

## 4. Local checks

[Payment.lean](Payment.lean) checks the bounded-coefficient sum, the transfer inequality given the two interpolant bounds and pairing decomposition, integer pivot separation and the absolute payment budget for two columns. It assumes the linear algebra inputs. Each of the four declarations prints only `propext`, `Classical.choice` and `Quot.sound`.

[payment.py](payment.py) checks both changes of basis on three exact examples, including zeros, inverse scales and almost dependent columns. It compares the pole order and leading coefficient of normalized absolute minors as the positive regularizer goes to zero. Ties in the leading term also suffice here since the limiting replacement ratios are at most one. The program checks the resulting inequalities directly on 52 ordered pairs of distinct indices in a class and 8,424 signed readings, with 11 instances where the interpolant differs from the input. This is a finite test. The partition and dimension arguments above remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches
python3 -B "$t/payment.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Payment.lean")
```
