# What can be packed across different hard products?

**PREFIX · circuit · candidate.** Fix one actual decision and one order of its NOT gates. On a common domain, the packing of the intervals certified by negative witnesses has an exact description. With minimizing positives it counts ordered windows that are still monotone-hard. With the highest winning positives it counts label changes beyond a single hardness threshold. Either interpretation gives a conversion back to a decision. It matters whether the upper endpoint is a negative witness or the preceding positive.

## Order, task and costs

Use [the sprint](../../../../SPRINT.md) and [counting test](../../../../CONTROL.md) with comparison fixed at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled four-regular split host, trees, requests, matching and first-core singleton charge precede all circuit choices. The $P=16v$ inputs are the star ports. Accept every superset of a coherent binary edge-address row and reject every subset of a common two-entry table word satisfying the charged vertex tests. The answer is deterministic, nonuniform and exact on both closures. Binary AND, binary OR and unary NOT each cost one physical gate including input complements and shared producers. Inputs, wires, fan-out, depth and constants are free. Use the original induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree premises for hard comparisons.

Let $`s=u+k\le P^8`$ be a full circuit with $u$ binary gates. Use one topological order and let $p(x)$ be the integer of its $k$ actual NOT inputs, high bit first. Put $`K=2^k`$, $`\ell=\log_2P`$, $`L=\log_2\ell`$. The word is weakly increasing in the input by the first differing bit. At every constant word $a$ there is a positive guard $`G_a`$ of cost at most $s$ that accepts above $a$, rejects below and returns the decision at equality. This follows by cutting the complements and folding the producers backwards, as in [the checked comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches). It works with arbitrary shared producers.

Start with the two full closures $X,Y$, with positive top $z$ the all-ones input. The same results apply to specified positive and negative sets below any one positive top $`z\in X`$, or to a logical domain with a positive top and a fixed substitution by constants and positive wires into the circuit. For the latter, $p$ includes the substitution, and all tests and hardness are on the logical inputs. Write $`\mu(A,B)`$ for minimum positive binary gate cost accepting $A$ and rejecting $B$. Constants give cost zero if either side is empty. Charge the block at a threshold $`B_0\ge s`$, normally $`P^8`$. Assume $`\mu(X,Y)\gt B_0`$.

Allow any path on a hard product of the specified kind. In a fresh block freeze the other blocks at their saved positives or tops. Let $A,B$ be the current positive and negative images, and $z'$ the current positive top. They lie in $X,Y$ respectively, $`z'\in A`$ and $`A\cup B`$ lies below $z'$. We have $`\mu(A,B)\gt B_0`$ since a cheaper test could be pulled back by wires and constants. A path may use another set of promises or another product than any other path. All comparisons use the same $p$.

For $`b=\max p(B)`$ choose a positive with label $`a\lt b`$. Such a choice exists by the guard. We distinguish

```math
 I=(a,b],\qquad I^+=(a,p(z')].
```

The sets are intervals of **integers**. $I$ is the certified part of the actual drop $`I^+`$. Either can be charged, but a packing of the smaller ones need not give a packing of the larger ones. At a common endpoint of two adjacent intervals just the interval ending there includes the point. One path has disjoint intervals of both types. Across arbitrary paths a packing of size $D$ gives $`K\ge D+1`$ without summing lengths of overlaps. For the numerical union one can always charge its cardinality, which may greatly exceed the packing size.

No independence between paths is assumed. For the exact converses below permit an arbitrary promised hard task as a single fresh block. This is legitimate on the full host by using identity wires and the specified subsets of its closures. Under a fixed positive top, set its zero bits to constants, pass the others as wires and restrict the logical promises accordingly. This preserves the hardness in both directions by projection and constant substitution. The resulting task has positive logical top. The upper bounds apply even if admissible products are further restricted. The converse needs the indicated tasks, and later we also place them inside long products.

## Minimum rule

Choose $`a=\min p(A)`$. Form an interval $(l,h]$ exactly when

```math
 \mu\big(X_{\ge l},Y_{\le h}\big)\gt B_0,\qquad
 X_{\ge l}=\{x\in X:p(x)\ge l\},\quad
 Y_{\le h}=\{y\in Y:p(y)\le h\}.                             \qquad (1)
```

Use $`0\le l\le h\lt K`$. There is no singleton-label hard window by $`G_l`$, so $`l\lt h`$. **The maximum packing of certified minimum intervals equals the maximum packing in (1).** Each actual interval is in (1) by inclusion. Conversely for any hard window take precisely the tasks in (1), which include the positive top because the positive set is nonempty. Their two actual extrema give a nonempty subinterval of the specified window. Shrinking preserves a disjoint packing. This also allows the top and upper endpoint to have very different labels.

Write this common number as $`D_{\min}`$. It equals one less than the fewest consecutive bins of labels for which

```math
 \mu\big(X_{\ge l},Y_{\le h}\big)\le B_0
       \quad\text{for each bin }[l,h].   \qquad (2)
```

Indeed take the smallest available right endpoint, delete all intervals containing it and repeat. The witnesses chosen are disjoint as every later left endpoint is at least the preceding chosen point. This proves equality between packing and minimum hitting size. A hit $c$ cuts just before label $c$. A bin violates (2) exactly when it contains an uncut hard window, by monotonicity of $`\mu`$ under inclusion. In particular (2) asks for separation even against the indicated tails across the bin edges.

## Highest winner or any winner

Write $`h_0`$ for the least $h$ with $`\mu(X,Y_{\le h})\gt B_0`$. There is a single positive test of cost at most $`B_0`$ accepting all $X$ and rejecting all $`Y_{\lt h_0}`$. It can be one if that negative set is empty. The following family uses **attained** labels.

```math
 b\in p(Y),\quad b\ge h_0,\qquad
 A(b)=\max\{p(x):x\in X,\ p(x)\lt b\},\qquad
 (A(b),b].                                                     \qquad (3)
```

Existence follows from $`G_b`$ and the definition of $`h_0`$. The exact packing number $`D_{\rm win}`$ for certified intervals, allowing any winner, equals the number of **distinct** $A(b)$ in (3). The same number is obtained by requiring the highest positive strictly below the negative maximum on its own task.

Indeed every actual $b$ satisfies $`b\ge h_0`$ by hardness. Its interval contains (3). Every (3) is realized by $`X,Y_{\le h_0}`$ with **just one additional negative** of label $b$ included. This is one common hard comparison with a varying probe. The greatest available winning label is exactly $A(b)$. If $`A(b_1)\lt A(b_2)`$ then $`b_1\le A(b_2)`$, since any smaller attained positive than $`b_1`$ is at most $`A(b_1)`$. Distinct left endpoints thus supply disjoint intervals, while intervals with the same left endpoint all use its successor. This proves the assertion including ties and arbitrary postselection. No condition that the additional negative itself carry the hardness would be valid in this experiment.

Equivalently, after ignoring negatives strictly below $`h_0`$, list signs in increasing order of label, **negative before positive at equality**. Count the changes from positive to negative. Each change is an interval in (3) and there is one per distinct left endpoint. Thus $`D_{\min}\le D_{\rm win}\le K-1`$. The difference between this and the unrestricted ordered-sign test is the one earlier filter, which may discard many alternations that were never negative maxima of hard tasks.

## Full positive drops

For completeness, in the full closures let $t$ run over positive tops with $`\mu(X_{\le t}^{\rm raw},Y_{\le t}^{\rm raw})\gt B_0`$. The superscript means coordinatewise restriction below the actual input $t$. Define $`b_t`$ as the largest negative label in that restriction. For the highest winner take $`a_t`$ to be the largest positive label there strictly below $`b_t`$. For the minimum rule instead use

```math
 a_t=\max\{l:\mu(X_{\le t}^{\rm raw}\cap X_{\ge l},Y_{\le t}^{\rm raw})\gt B_0\}.
```

The full-drop packing is exactly the packing of $`(a_t,p(t)]`$ for the respective rule. Any comparison at $t$ has a winning label at most $`a_t`$. In the minimum case the cut at $`a_t`$ supplies a task whose minimum must attain $`a_t`$ by maximality. In the other case take the entire restricted task. Both are realized by clamping. No claim about testing all these different restricted domains with one small circuit follows just from this hitting set. There may be exponentially many tops.

The computations in this note are existential choices of fixed tasks before each path starts. They use no oracle or extra input in the evaluated decision. They require no conditioning on a sampled path, hence pay zero bits for path conditioning. None of the choices says that a large packing occurs with substantial mass under any preassigned row law.
