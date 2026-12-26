# Realizing families of actual terminals with one supplier

Assume [the supplier and fixed K3 premises](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/patch.md#model-and-fixed-seed), including all-length ordinary polynomial size for K3. In the original examples the positive terminal was fixed. Here an entire family of minimal true images can be installed without a separate gate list per image. This is useful when testing the numerical condition on actual executions. The construction uses ordinary membership via the all-length premise, and positive gates on the physical inputs. It does not assert the existence of a large family in a particular restricted context.

## Normalization at a chosen size

Write $`r=\Theta(L)`$, $`s=r-1`$. Choose **any one** $`l\in[\lceil k/2\rceil,k]`$, put $`a_*=m-l`$, $`u_*=a_*+1`$, and fix any false pool $Q$, meaning $`h(Q)=0`$. The desired behavior at input address $`u_*`$ is full retention, output address $`a_*`$ and identity head on both

* **every** inclusion-minimal true word of size $l$, and
* **every** subset of $Q$ of size $`l+s`$.

The behavior on the true words also holds at address $`a_*`$. Keep the old supplier $`Z,a,P`$, with $`P_i=P(x,u,i)`$, and define the positive bit

```math
 C=P(x,u,[|Z|+a\gt m+s]).
```

At a required false test $C$ vanishes since the overflow bit is at most the ideal bit. At a true test with $`C=0`$, the old ideal bit must be one without overflow. Thus $`P_1=1`$, $`h(Z)=1`$ and $`|Z|+a\ge m`$.

Let $`h_{\lt l}`$ be the increasing predicate of containing a true word of size below $l$. Existence of that word has a polynomial ordinary test on parameters $x$ by [the all-length argument](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts), applying it to the ordinary seed restriction. Take a positive $U$ agreeing with $`h_{\lt l}`$ on weights $`l-1,l`$, zero below, one above. A width-one [short interval](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#dense-weight-intervals-from-short-positive-witnesses) suffices. In particular no positive circuit for $`h_{\lt l}`$ on every weight is assumed.

Use the permission

```math
 B=[u\ge a_*+2]\lor([x\not\subseteq Q]\land U(x)).
```

The second bracket testing an outside one is positive. At all required true inputs $B$ holds except possibly at size $l$ with a minimal true word. Indeed below $`l-1`$ the address suffices, at $`l-1`$ and at nonminimal weight $l$ the short predicate holds, and above $l$ the upper clip holds. A true word always has an outside one. At a minimal true $l$-set with either of the specified addresses $B$ is zero. At a marked false terminal it is also zero.

Use one further positive bit $E$ which on total $`|x|+u=m+r`$ recognizes $`x\subseteq Q,\ |x|=l+s,\ u=u_*`$ and is zero below that total. To implement any ordinary predicate in this manner on a total $t$, supply for the negative of each individual word or unary-address bit the threshold that the **other** bits sum to at least $t$. At total $t$ these are exact complements. Dualize the ordinary circuit on those signs, then AND with reaching $t$. The result away from the promised total need only be positive.

With unary numbers, masking by a bit below means bitwise AND. Maxima and minima are bitwise OR and AND. Form

```math
 \begin{aligned}
 Z'&=Z\cup((C\lor E)x),\\[0pt]
 A'&=\max\{a,\ C\min(u,m+s),\ (C\lor E)a_*\},\\[0pt]
 a'&=\max\{\min(A',a_*),\ B A'\},\\[0pt]
 P'(x,u,b)&=b\land(P_1\lor E).
 \end{aligned}
 \qquad (1)
```

On a true test $`P_1=1`$. With $`C=1`$ full retention works since $`A'\ge u`$ and the cap, if active, is at the required address. With $`C=0`$ the old true retained word and sufficient address persist unless the cap applies. In that case minimality forces $`Z=x`$ and $`a\ge m-l`$, so the cap is sufficient. On an upper false test with $`E=0`$ retention is unchanged, the address only decreases, and replacing the head by $`b\land P_1`$ only decreases it. With $`E=1`$ the retained word is false and its sum is exactly $`m+s`$, giving the required rejection and identity replay.

At a minimal true $l$-set and its required address $`a_*`$ either case just proved gives full retention, address exactly $`a_*`$ and identity head. At $`u_*`$ positivity preserves retention and the lower bound on the address. The cap still applies and $`P_1`$ remains one. Thus (1) has both required replay properties for all the indicated words.

## Attaching dense starts

Let $F$ be a fixed set of terminal positions. Fix inside $`Q\setminus F`$ the following mutually disjoint positions.

* A coding area $R$ with a group of $`r+1`$ positions for each of the two signs of each of $b$ bits. Use $`b=l\lceil\log_2(m+1)\rceil`$ bits for a list of positions. Write $`w=(r+1)b`$, so $`|R|=2w`$.
* A set $D$ of $`w+1`$ positions.
* A stock to supply a fixed filler $`A_p`$ of size $`p-l-w`$ at each of the chosen starts $p$. The fillers may overlap for different starts.

Take any range of starts with $`p\gt l+w`$ for which this fits. At the given seed $`w=O(L^2\ell^{5/2})=o(m)`$, even $`o(m/\lambda)`$ for $`\lambda=\log_2\log_2m`$. Thus a fixed positive density of spare positions suffices for a dense interval of starts. Use the following roots at $`u=m-p`$.

| Root | Word | Terminal |
|---|---|---|
| Low | $`V\cup A_p\cup R(V)`$ | Any minimal true $`V\subseteq F`$ of size $l$ |
| High | $`J\cup A_p\cup D`$ | Any $`J\subseteq F\cap Q`$ of size $`l+s`$ |

Here $`R(V)`$ uses all repetitions of the corresponding sign of every bit of the sorted list of $V$. Both words have the required truth and weights $`p,p+r`$. These are ordinary input positions at the root, with no side information sent to a projection test.

For every bit use the AND of its $`r+1`$ repetitions for each sign. Form a positive low branch test $T$ by requiring all of the following.

1. At least one sign of every bit passes.
2. $`u+|x\setminus R|+w\ge m`$.
3. On those signs, the list gives a valid $l$-set $`v\subseteq F`$ with $`h(v)=1`$ and $`v\subseteq x`$.

Use ordinary gates dualized on the list data for validity, the ordinary seed value and both signs of membership of each position. The last containment needs only positive raw input bits. On any row of total at most $`m+r`$ passing the first two tests, **both** signs can never pass for any bit. That would require $`w+r+1`$ code ones and total at least $`m+r+1`$. Therefore $T$ cannot hold on any required false input. $T$ holds on all displayed low roots. When active return $`x\cap v`$ with the constant address $`a_*`$ and identity head. Intersecting the decoded membership bits with $x$ keeps retention legal off promise too.

For the high branch $H$ use the upper-total construction for $`x\subseteq Q`$, $`u\lt a_*`$, $`|x\cap F|=l+s`$. Its masked outputs are $`x\cap F`$, $`a_*`$, identity. Use the following mask on all outputs of (1),

```math
 ([x\not\subseteq Q]\lor[u\ge a_*])\land\space
 \big([|x|+u\ge m+1]\lor[\neg T]_{m}\big),
 \qquad (2)
```

where the last test is the exact-total construction for the complement of $T$ at total $m$. Combine the three masked outputs by OR.

At a true required input the first factor of (2) holds. Exactly one of the original normalized branch and the new low branch applies. $H$ vanishes. When $T$ applies, the retained true set has sum $m$ with its address. On an upper false test $T$ is absent. If $H$ applies, (2) is off and the new false sum is $`m+s`$. Otherwise (1) or the zero head suffices. Unary outputs are nested and the head is positive in the supplied child on the whole cube.

At either displayed root only its indicated branch applies. At the resulting terminal input $`u_*`$ no code is present and $H$ is absent. Both factors in (2) hold. Equation (1) repeats the terminal indefinitely. The same holds in the common query and the fresh replay. At the first step the loss is $`p-l`$ or $`p-l+1`$ and the output address increases by $`p-l`$. On the dense starts this is the first large loss. All heads are identity. The retained totals with the successor address are $`m+1,m+r`$. Thus the [two guarded replays](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#from-the-original-classes-to-a-second-terminal) remain undecided, $`X=Y`$ is the root and $`R_{\rm query}=F_{\rm end}=T_{\rm end}=U_{\rm end}=V_{\rm term}`$ is the terminal in both traces. On the positive side it is already minimal. The separate endpoint addresses at the root coincide.

## Price and scope

Let $S$ be the old price, and $`S_h`$ the ordinary seed price. One quantified block on an ordinary predicate of size plus input length $`S_0`$ costs $`O((S_0+1)^{2A+2})`$ via the all-length graph restriction. Thus for (1) one may take $`S_0=O(S_h+(m+1)^2)`$ and multiply this block cost by a fixed polynomial in $m$ for the width-one test. All other masks and signs cost a fixed polynomial in $`m+r`$ plus a constant number of copies of the old supplier and ordinary seed circuit. The exact-total complement in (2) uses a further copy of $T$ on both signs. All list comparisons, masks, indices, counters and output bits are included. In particular the number of terminal choices and the number of starts do **not** multiply the supplier price. The same circuit is valid on arbitrary local inputs.

This construction can be used to test numeric conditions on $V$. The new root has deliberate extra physical information. A positive test seeing the filler can distinguish the sampled roots directly by testing presence in $R$. No hardness conclusion about more general positive tests follows.


[Replay.lean](Replay.lean) checks capping, totals, the low cases, absence of forced acceptance at an upper test, restoration at minimality, exclusion of conflicting code bits and root arithmetic. [replay.py](replay.py) checks the indicated formulas on a small increasing function with two listed minimal triples and a smaller minimal pair, using one bit for the two triples. It tests three old suppliers, with forced acceptance, an oversized address and a deletion respectively. Grouping by counts gives 28,224 false and 14,784 true cases representing 1,572,864 mandatory tests, plus 102 root replays. It tests the promises and displayed rows. Positivity of the gates, behavior elsewhere and the asymptotic construction are hand proofs.
