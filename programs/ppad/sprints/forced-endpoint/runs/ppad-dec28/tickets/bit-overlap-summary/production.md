# Attaining the address tradeoff

Use the [two-layer family](cuts.md#the-words-and-one-observable) and its [canonical printed names](print.md). All results concern genuine reciprocal proposals. The supplying algorithm has the complete explicit verifier. The local proposal receives a summary computed once from it and a local argument. Use old roles as separately priced oracles in the message comparison only.

## First clear the children

Within $D_0$ leave $`P_0`$ and pair $P_1$ with $N_0$. Within $D_1$ leave $P_2$ and pair $P_3$ with $N_1$. Call the left-over digits canonical. At an old word with a noncanonical child, switch the **first** such child by the indicated pair. It stays in the same set, is still first and has no descendants. This gives a reciprocal sign change for every such legal word. The digit itself tells which rule to use.

All remaining children are canonical. If all parent digits are $`P_0`$, disable the proposal. Otherwise switch the first non-$`P_0`$ parent $i$ between $P_1$ and $N_0$. The set $X$ changes by exactly $i$. Toggle $`P_0`$ and $P_2$ at **all** children in

```math
A_i=\{j:f(j)=i\}.
```

All updated children are canonical and legal, with positive sign. The first changed parent stays first and switching again restores all digits. The changed parent reverses sign. This proves reciprocity, including empty $A_i$ and arbitrary repetitions, and leaves precisely the genuine positive all-$`P_0`$ word. Output the full $w_x(v')$ for the new word $v'$. Give proposals on unused arguments arbitrary fixed defaults. At every bank pair return $b_w$ to $a_w$. These proposals satisfy the projection requirement, including when the unused bank projections are invalid.

The remaining issue is the **production** of $A_i$. Any proposed $d_i$-subset $T$, where $`d_i=|A_i|`$, can be tested with one role query. Form the mate just described using $T$ in place of $A_i$. On a legal starting word it is legal exactly when $T=A_i$. Indeed it has a wrong indicated child class precisely at positions of the symmetric difference. Each membership test therefore gives a definite bit without assuming coherent mixed answers.

## One child per parent

For a permutation partition the child indices into known consecutive buckets of size at most $H=h+1$. The scan sends for each $i$ the bucket of its child. A proposal knows at most $H$ candidates, can test all except the last and infer the last on all negative probes. If there is a single bucket, no address message is sent. The total number of bits is at most

```math
n\lceil\log_2\lceil n/H\rceil\rceil
\le n\max\{0,\log_2(n/H)\}+2n .
```

This proves the first upper bound in (1).

## Repeated parents

Send the degrees as $`1^{d_1}0\,1^{d_2}0\cdots1^{d_n}0`$, a total of $2n$ bits. For each $i$ rank $A_i$ lexicographically among the $d_i$-subsets of $[n]$, starting at zero. Send the quotient of its rank by $H$, rounded down. This requires

```math
\left\lceil\log_2\left\lceil\binom{n}{d_i}/H\right\rceil\right\rceil
\le 2+\max\{0,\log_2\binom{n}{d_i}-\log_2 H\}
```

bits per field, with zero bits possible. The decoder knows all field lengths from the degrees, and unused capacity is zero padded. In the addressed bucket of ranks test all but the last subset and otherwise use the last. This uses at most $h$ roles and identifies every affected child simultaneously.

For $d\ge1$ use $d!\ge(d/e)^d$ by integrating the natural logarithm. If $H\gt1$, put $a=\ln H$. Then

```math
\ln\binom nd-\ln H\le d\ln(n/a)+d(1+\ln(a/d)-a/d)
\le d\ln(n/a).
```

For polynomial $h$ and large $n$, the last right-hand side is nonnegative. Sum the positive parts, divide by $\ln 2$ and use $\sum_i d_i=n$. For $H=1$ send the original table directly. Since $\ln H$ and $\log_2(h+2)$ are comparable for $H\ge2$, this proves the other upper bound in (1). The degree list, field boundaries and empty buckets are all accounted for. This use of ranks is confined to the message comparison.

## Physical prices

For arbitrary repeats the ordinary implementation has minimum **$`\Theta(N)`$ physical gates** on this family for the given residual cap. Here a single DAG with binary AND, binary OR, unary NOT and free constants and fan-out produces both maps on the print and a local argument. Each gate counts once. All scans, embedded helpers and direct label generators are part of it. The price concerns producing proposals, with reciprocity and roles defining which pairs are accepted.

* **Upper bound.** Pass the table of parent addresses directly from the designated fields. Compute first positions by prefix tests. Encode the first nondefault parent's index from its one-hot indicator with $O(n\log(n+1))$ gates. Compare all addresses with this index in parallel, toggle the indicated children, and apply the fixed canonical encoder. Together this costs $O(n\log(n+1))$ gates on valid arguments, with an arbitrary total extension elsewhere. No role access is needed in either proposal. For this depth-two family legality of an arbitrary full name can also be checked by $O(n^2+N)$ gates, selecting the specified parent at each child by a multiplexer. If a complete accepted-edge test is desired, charge those checks and the constant number of proposal evaluations separately.
* **Lower bound.** A $g$-gate joint proposal circuit reads at most $2g$ distinct raw inputs at gate operands. Include wires copied directly to either output as well. Each proposal vector has width $m+c$ including tags and enable bits, with $c=O(1)$. At any successful print at least $2^m-R$ bank sinks have distinct accepted outputs, because their reverse proposals recover them. This exceeds $2^{m-1}$ for large $m$. Consequently at least $m$ coordinates must vary with the name and at most $c$ output coordinates can be fixed direct print wires. The same holds on the bank sources. See the [direct wire argument](../bit-matching-redesign/gates.md#counting-physical-gates-including-the-direct-output-wires) at `bb0b6b0f54540deccb537fb2a86407de253a87dc`. Pass the at most $2g+2c$ raw input bits used anywhere as the common message. The remaining computations need no role queries inside either proposal. By (1), $2g+2c\ge n\log_2 n-O(n)$. Even if there are $h$ free role probes in each proposal, the same cut through the paid wiring gives the corresponding message lower bound when no other print dependence is free. This conclusion permits complete redesign and unlimited reconvergence.
* **Intermediate message sizes.** The bucket constructions have polynomial-size encoders and proposal circuits for polynomial $h$. One explicit conservative bound is $O((h+1)n^6+N)$ gates. Compute the incidence matrix by $O(n^2\log(n+1))$ bit gates. Hardwire the binomial coefficients up to $n$, with $O(n)$ bits each. For ranking or unranking scan the $n$ possible elements and use the coefficient for the number of suffixes with the next fixed decision. Even a full table multiplexer for the two indices takes $O(n^3)$ gates per step. Addition, comparison and subtraction take $O(n)$ gates per step and division by $H$ takes $O(n^2)$ by bitwise long division. Ranking all lists costs $O(n^5)$, and padding and selecting fields by the degree prefix sums fit the larger bound. Unroll the at most $h+1$ unrankings and allow $O(n^2+N)$ gates per implemented role query. These prices include forming the entire queried name. Free role access is an information convention. The physical circuit accounts for every such gate.

## Which observations are being priced

The lower bound charges the number of bits **leaving** a full scan, even if the scan is unbounded. A physical wire from the print to a local computation is one of those bits. Reusing that wire any number of times is free. An implementation can pay the full linear-in-print cost on these inputs. The comparison neither rules out polynomial production on general inputs nor proves any superpolynomial lower bound for the separator.

For fixed $x$ every old answer set contains the same compiled all-$`P_0`$ word. Thus any Boolean question on one answer or on a tuple of independent old answers can be answered by evaluating the label on repeated copies of this word. This works for any adaptive history. Any separate dependence of the label on the private table has to cross the message or be obtained through the paid observations. If the rule must be implemented by one polynomial-size separator under the all-width hypothesis, use the [marked tuple layout](../bit-matching-redesign/hidden.md#construction-before-seeing-the-tests) with the full source, label and tuple metadata at a padded polynomial width. Check this family and regenerate the exact marked print, including padding. Use the repeated known answer there and the hypothesized separator elsewhere. All copying, validation, label evaluation and the fallback circuit have polynomial gate cost. The patched bit is attained, so the forced cases are respected with every mixed choice permitted by the promise. This comparison applies to transformations required to work for all legal completions on those calls. No claim is made about arbitrary new graphs delivered to an unpriced separator.

Revealing an entire predecessor or successor, a pointer inside a trace, or a test of just one child against an arbitrary vector of parent signs is outside the old-role budget. In particular a one-child test could read an arbitrary bit of that child's address by the right choice of signs. The cut proof needs (2) on the **whole** name. Uncharged tests of the constituent entries would change the model.
