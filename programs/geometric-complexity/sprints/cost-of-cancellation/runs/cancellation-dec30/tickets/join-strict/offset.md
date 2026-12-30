# How much can the same comparison save at opposite offsets?

**A sufficient condition for arbitrary factors.** This argument uses [the original graph model](rays.md) and the [independent scalar sum bound, equation (2)](../full-reading/strict.md#how-to-charge-disjoint-gates) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`. No bound on either factor's surplus is assumed. It is a test of an individual graph and a necessary condition for a cheaper alternative.

Fix a homogeneous graph $A$ for $J(P,B)$, allowing a common addition $Q$ in the positive case. Write $`S(A)=\max_w s_A(w)`$. Take the two offset prices $`e_-=(0,0,-1)`$ and $`e_+=(0,0,1)`$. At each, freeze every strict test to its winning linear wire, retaining the tied tests on directional values. Use directions $`D_-(u,v)`$ and $`D_+(u,v)`$ given by any fixed linear maps with first block $u$ for the former and second block $v$ for the latter. For instance take $(u,v,0)$ in both. There is freedom in the unused inputs. Subtract the known linear offset from the second derivative output.

The two graphs now return $`h_P(u)`$ and $`h_B(v)`$, respectively, each with its own pulled-back exposed addition in the positive case. Their **sum** therefore computes the support of $`P\times B`$ with at most one arbitrary addition, even when the two choices of directions differ. No input ever has to reveal both answers in the original problem.

## Accounting for the extra graph

Let $c$ count indices strict at **both** offset prices. At least one such index exists. The first raw row with nonzero offset coefficient is strict at both, since all preceding values vanish at both prices. Without such a row the output on the offset line would be linear, whereas the join has positive width there, even after addition.

For each index $i$ tied at both prices, let $`f_i^\pm`$ be its two test differences in the directional graphs, functions on the same $(u,v)$ space. Let $M$ consist of these indices except those for which $`f_i^+=a_i f_i^-`$ identically for some nonzero real $`a_i`$. In particular two zero functions are excluded. Put

```math
\begin{aligned}
 b_G&=\#\{i\in M:f_i^+\not\equiv0,\ f_i^-\not\equiv0\},\\[0pt]
 b_S&=\max_{w=(u,v)}\min_{\sigma\in\{+,-\}}
          \#\{i\in M:f_i^\sigma(w)\ne0\}.
\end{aligned}
```

Use $`(S_*,G_*)=(S,G)`$ for the ordinary case and $`(S^+,G^+)`$ in the positive case. Then

```math
\begin{aligned}
 S(A)&\ge S_*(P)+S_*(B)+c-b_S,\\[0pt]
 G(A)&\ge\max\{G_*(P)+S_*(B),S_*(P)+G_*(B)\}+c-b_G .
\end{aligned}                                                       \qquad (11)
```

**Proof.** Construct the auxiliary graph for the sum in the original topological order. For proportional comparisons, a single positive part suffices for both by $`(-x)_+=x_+-x`$. Identically zero tests require none. Every original slot supplies at most one new maximum, except possibly the $`b_G`$ doubled slots, while the $c$ slots supply none. Hence the auxiliary graph has at most $`G(A)-c+b_G`$ maxima. The physical lower bound for a scalar sum gives the second line.

For strict cost fix $w$. At sufficiently small positive steps away from $`e_-`$ in direction $`D_-w`$, all old strict tests persist and every formerly tied test has exactly its directional strict status. For the $c$ jointly strict indices the auxiliary graph needs zero. At indices strict only at $`e_-`$ the surviving other test adds at most one, covered by the original strict test. At indices tied only at $`e_-`$ the surviving test has its directional status there. At a jointly tied index with proportional tests the auxiliary charge is at most the original one. The only possible extra charge is one per $`i\in M`$ with $`f_i^+(w)\ne0`$. The same argument starting at $`e_+`$ gives the other estimate. Take the **better single input** for this $w$. This bounds the strict count in the auxiliary graph by $`S(A)-c+b_S`$. Apply strict additivity to that graph. No step adds the strict counts on two inputs.

In particular, for an ordinary graph with $`b_S\le c-1`$ the requested strict lower bound holds. With $`b_G\le c-1`$ both requested physical lower bounds hold. A graph beating either bound must violate the corresponding test for **every** permitted choice of linear maps. A simple sufficient condition for zero defects is that every comparison tied at both rays has identical directional differences for the common directions $(u,v,0)$. This holds, for example, if the test of each such index only uses raw wires and earlier hinges also tied at both. Arbitrary reconvergence after a jointly strict ancestor requires separate analysis. The positive conclusions in (11) are lower bounds only. Joining two cheaper individually enlarged supports can change the switching surface.

## An offset can change many genuinely used tests

Use $`m=2^k`$ and the two-price [star](packing.md#sharp-examples-far-above-dimension) with value $`H=H_m`$. It is coordinatewise nondecreasing. Both modes are independently priced copies. Set

```math
\begin{aligned}
 a&=(t)_+,\quad \delta_i=u_i-v_i+t,\quad
 w_i=u_i+a-(\delta_i)_+=\min(u_i+a,v_i+a-t),\quad i=1,2,\\[0pt]
 p&=(-\max_i\delta_i)_+,\qquad q=(\min_i\delta_i)_+,\\[0pt]
 A&=\max\{a+H(w),\ \max(H(u)-p,\ t+H(v)-q)\}.
\end{aligned}                                                       \qquad (12)
```

This computes the exact join. If $`t\le0`$ the first entry is at most $H(u)$, and if $`t\ge0`$ it is at most $t+H(v)$. The other entries never overestimate. If $`p\gt0`$ then $w=u+a$ coordinatewise, so the first entry covers the unpenalized left value. If $`q\gt0`$ then $w=v+a-t$ coordinatewise, so it covers the unpenalized right value. At zero penalties the original values remain. This proves scalar equality on all inputs including ties. Original winning labels are determined by the two unpenalized values, **not** by the final syntactic branches.

Use one comparison for the maximum and minimum of the two $`\delta_i`$ together, obtaining their sum for free. At the two offset rays, $a$, both positive parts of $`\delta_i`$, the tests for $p,q$, and the last comparison are strict at both. The comparison of $`\delta_1,\delta_2`$ ties at both, as do all star tests. The two penalized entries agree at both rays. Thus $c=6$ for this implementation. Near either offset the first entry wins strictly. The directional computation of $H(w)$ receives precisely $u$ near $`e_-`$ and $v$ near $`e_+`$, regardless of the unused directions. Every one of its $k$ fold comparisons gives two nonzero functions of independent variables. For each comparison nonvanishing follows, for example, from a nonzero first coordinate with second coordinate zero. Such directions make all $k$ strict simultaneously on both copies. Hence $`b_G,b_S\ge k`$ for **every** permitted reparameterization.

There are $3k+8$ physical comparisons here, polynomially many wires in $k$ and coefficients with $O(k)$ bits. All $k$ shared fold tests lie on the sole winning branch near both rays and give the exact star derivatives there. This refutes an automatic small-defect premise on a supplied graph. The optimum is still $2k+1$ by (8) and (10). The example does not disprove additivity at the minimum. It shows why a test based solely on these two directional programs needs an argument about redesign.
