# The two compositions on the span of the distinguished path

[Printed costs](exchange.md) · [Prior affine observation](../bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) · [Checks](check_span.py)

Here the proposal probes may be completely adaptive and failures may have arbitrarily many endpoints. Instead we examine the **successful** targets. For a sublinear transformation a positive fraction of successful targets must have many independent nonlinear equations on the path in the sense below. The result uses the affine spans of the path vertices alone, even in the presence of other components.

## Short traces

Use the uniform distribution on ordered exchanges from [the graph family](exchange.md#two-controls-two-promised-tables), then choose the red deletion $J$ or blue completion $L$ with equal probability, a uniform filling, and the independent seed. Write $T$ for a positive integer. Then

```math
\Pr[\text{success and distinguished path length at most }T]
\le \frac12+\frac{2(p+2(T+1)q+e)}{w(n-2)}.\qquad (1)
```

The length counts arrows. For the larger promise, only the successes on this specific distribution are counted.

Indeed any **single** deterministic observation tree of budget $B$ in bits, fixed after the coins, has correct-report probability at most $`1/2+2B/(w(n-2))`$ on this distribution. Extend its answers off the promise as in [the exchange](exchange.md#printed-model-and-witness). On each control mark the rows of its one transcript with at least $w$ distinct address positions read. For a fixed ordered choice couple the first control to $J$, the second to $J$, and the first to $L$ by [adaptive replay](coupling.md#exact-replay-for-one-preselected-test). Each of the three couplings can stop just before the $w$-th distinct probe in any changed row. Join these couplings along shared marginals by conditional sampling. The graph of comparisons is a path.

If both control transcripts miss their respective monitored sets $S_f,S_g$, the two transcripts agree at $J$. Thus the first control's transcript also avoids marking the cut row $t$, since the second does. It agrees with the transcript at $L$ too. At most one report can then be correct. There are at most $B/w$ marks per control. The [four charges per mark](exchange.md#counting-the-three-applications) give a bound of $`4B/(w(n-2))`$ on the mean probability of any hit. This proves the stated report inequality after taking the fair choice of colour.

On success the source path ends at the unique other endpoint. The transcript through $T+1$ consecutive checks for an outgoing mutual edge from zero costs at most $`p+2(T+1)q`$. In each check the forward proposal and the reverse proposal at its value suffice. The last check detects the end if the length is at most $T$. The report there adds at most $e$ probes. Completing this one transcript by any fixed bit in all other cases proves (1). No endpoint is supplied. In particular a common constant bound on those path lengths suffices for linear observation cost. The argument is only about the cost of this bounded observation.

## Nonlinear equations on the two spans

Write the two target proposals as $S,P$. Over the binary field form

```math
F(x)=x+P(S(x)),\qquad G(x)=x+S(P(x)).
```

Their zero sets are the tails and heads respectively. On a successful target, the only tail that is not a head is the distinguished source, and the only head that is not a tail is the terminal. Suppose the coordinates of both $F,G$ have multilinear degree at most $D$, with $D\ge1$. Target locality $K'$ suffices for $`D=\max(1,(K')^2)`$ by substitution.

Let $A$ be the affine span of just the tails on the distinguished path, and $B$ the affine span of just the heads on that path. Define $r_A$ as the dimension of the span of the restricted functions $`F_i|_A`$ modulo affine functions on $A$. Define $r_B$ in the same way from $`G_i|_B`$. These are quantities attached to the target, with no assumption that the transformation computes them.

We claim for path length $l$,

```math
\log_2 l\le \min(\dim A,\dim B)
\le D(1+\min(r_A,r_B)).\qquad (2)
```

There are $l$ distinct tails and $l$ distinct heads on the path. For the upper bound on $`\dim A`$, choose $r_A$ of the restricted functions giving a basis modulo affine functions. Every other restricted function differs from a combination of these by an affine function. This difference vanishes on the path tails, hence on the whole span $A$. Thus the chosen functions $`f_1,\ldots,f_{r_A}`$ define all the tail conditions on $A$.

Choose a coordinate $g$ of $G$ equal to one at zero, which exists by source validity. Then on $A$,

```math
g(x)\prod_{j=1}^{r_A}(1+f_j(x))=[x=0].
```

Indeed the product selects precisely tails, and every tail besides zero is a head, including tails in unrelated components. Pull back by an affine parametrization of $A$. The left side has degree at most $`D(1+r_A)`$, whereas the singleton indicator on $`\dim A`$ bits has degree $`\dim A`$. For the latter fact, summing a lower-degree polynomial over the cube gives zero modulo two since each monomial omits some bit. Interchanging heads and tails and using the terminal gives the other bound. The argument also allows replacing $`D(1+r_A)`$ by the sum of the degrees of the chosen equations and $g$ after restriction, and likewise on $B$.

For fixed $D$ and $c$, the hypothesis $`\min(r_A,r_B)\le c`$ on all successful targets therefore implies $`p+4q+e=\Omega(N)`$ by (1). More quantitatively, if $`p+e+2^{D(c+1)}q=o(N)`$, then with probability at least $`1/6-o(1)`$ on the stated distribution the target succeeds and **both** ranks exceed $c$. This follows by subtracting (1) with $`T=2^{D(c+1)}`$ from the overall success probability, assuming $D$ applies on all successes. In this statement $c$ may be a growing nonnegative integer.

## Scope

[The earlier affine comparison](../bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) at `e886bccfe2551307b42ebbead0a37705e56fff2e` uses closure under threefold XOR for both compositions, even for the broader agreeing-endpoints promise. Here uniqueness gives a singleton on the span, allowing a degree count for just one of the two directions at a time. If both compositions are affine the path on a successful target has at most two edges. The argument leaves open the case of growing ranks at locality two. Even a linear observation cost is compatible with arbitrary polynomial-time preprocessing of the explicit description.

## Verification

[check_span.py](check_span.py) tests the algebraic step on spaces already in affine coordinates. It uses equations vanishing on an affine basis. It compares the whole system with a basis of equations and checks the degree bound for a singleton intersection. There are 32,802 small systems with 2,409 singleton intersections and 400 larger examples with changes of basis. These systems test the span argument. They need not be compositions of proposals. The transcript, substitution and dimension arguments are hand proofs.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_span.py
```
