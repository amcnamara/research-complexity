# How much freedom remains in an individual-point path?

Use the [first and second residuals](masks.md#the-two-residuals). Here every saturation step follows the [original full point rule](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation). The field coefficients start at the low end, so in the leading-zero data region all constant polynomials are present. Put $`q=2^{\lfloor(\log_2(\epsilon SL/8))/2\rfloor}`$ and $`\ell=\lceil\log_2 L\rceil`$.

**Upper control.** There is a single ordered path per length and parameter choice, used for all rows and both experiments. Use the first strict crossing of $c$ for each core on that path. For independent uniform $U,u$ and any $`r\ge0`$,

```math
\Pr_{U,u}\!\left[\max_{\beta,A}\log_2 |Y_1|\gt
64 S\ell+O(S)+r\right]\le 2^{-r}. \qquad (8)
```

The same bound controls the second residual by injection. The hidden term here is a fixed upper allowance independent of the row and $r$. One can take $`r=S\ell`$ to get a subexponential bound in $SL$, or $`r=\delta SL`$ to make the exception exponentially small in $SL$. Neither gives a polynomial list. The exceptional set is on **pairs** $`(U,u)`$. Consequently, outside mass $`2^{-r/2}`$ of seeds, the bad fraction of strings is at most $`2^{-r/2}`$ by Markov. This does not cover every string on those seeds.

## Keep a readable table through the first crossing

In the region $`Z=10\ldots`$ at $y=0$, begin at $`r_1\lor F`$ with $F$ zero, exactly as in SOURCE. Choose

```math
J=SL-m-q^2-64S\ell.
```

This is positive and $`\Theta_\epsilon(SL)`$ eventually. For any word $T$ of $J$ bits, first fill its one positions individually on the **last** $J$ addresses of the $`Z=100\ldots`$ subregion, on the remaining $`d-3+a`$ variables. This subregion has $`N/(8R)\gg SL`$ addresses. Build points by the original substitutions with all $`d-2+a`$ literals. At a completed point the table $F$ contains whatever part of $T$ has been installed. During a point it is ORed with one partial conjunction, possibly with an unfinished negation or OR at the current literal, at cost $O(n)$.

No step here can reach $c$. To see the margin explicitly, for any of the three lookup lengths $`B=m,q^2,J`$ choose $`w=2^{\lceil\log_2 L^2\rceil}`$ columns and groups of width at most $`v=L-4\ell`$. The [grouped lookup](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation) precomputes column subset ORs and selects the necessary row contributions. All leading zeros are free to specify. A test for belonging to the final padded address range and glue for the partial term cost $O(n)$. The lookup bound per table is

```math
\begin{aligned}
\lceil B/w\rceil(\lceil w/v\rceil+1)+\lceil w/v\rceil 2^v+
O(B/w+w+n)
&\le B/v+O(S/L)\\[0pt]
&\le B/L+(4+o(1))S\ell/L .
\end{aligned}
```

Here $`w=\Theta(L^2)`$, $`B\le SL`$ and $`2^v\le S/L^4`$. The field computation costs $`O_\mu(n^2)=o(S/L)`$. Adding the three bounds gives at most $`S-(52-o(1))S\ell/L`$, below $`c=S-2k-1`$ uniformly in $k$. This is a bound on minimum size at every intermediate stage. No optimal circuit for an earlier stage has to be retained.

Now fill a fixed hard function on $`Z=101\ldots`$ one point at a time. By counting, some function on the $`d-3+a`$ remaining bits has cost greater than $S$. Choose one before the seed, row and machine. The final core restricts to it at $`y=r_1=0`$ in that subregion. So there must be a first strict crossing and its predecessor costs exactly $c$.

For these later points **always append the positive third bit of** $Z$ **first**. Immediately after $`r_1\gets r_1\lor r_2`$, setting $`r_1=r_2=0`$ reads the old table. From the next step the active term has a factor equal to that third bit. Later substitutions into $`r_2`$, including the temporary negations, leave the factor intact. Thus $T$ is still readable at $`r_1=r_2=0`$ throughout, including the predecessor. In particular for every fixed $`(U,u,\beta)`$ there are at least $`2^J`$ distinct **literal first-crossing cores** as the path varies.

## Count prefixes before selecting the path

Fix $\beta$. The prefix determines $A$ by testing each $X$ coordinate at the marker. With all $X$ high it determines $U$ by the constant polynomials, $u$ from the earlier copy with $`D_1=0`$, and $T$ by the protected read above. Thus the sets of completed words for distinct $`(U,u,A,T)`$ are disjoint. Every YES filling counts once, including all unlisted ones.

The [depth-first count](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) bounds the entire YES universe by $`2^{SL+O(S)}`$. In an output cone of $j$ gates, at least $`j-1`$ of at most $2j$ child slots first discover a gate. They require no index. At most $`j+1`$ indexed references remain at $`\log_2(S+n+2)+O(1)`$ bits each. Operations and discovery flags take $O(j)$ bits. Direct outputs and summing over $`j\le S`$ fit the allowance.

For **any** fixed rule choosing exact cores without the table $T$, disjointness over $`(U,u,A)`$ already gives

```math
\mathbb E_{U,u}\left[\sum_{\beta,A}|Y_1|\right]
\le 2^{SL-m-q^2+O(S)} .
```

For the paths above average also over $T$. The logarithm of the right side drops by $J$ because of joint disjointness. The factor two for the two experiments is absorbed. Hence there exists one choice of $T$ with expectation at most $`2^{64S\ell+O(S)}`$. Fix it, then take the maximum inside the sum and apply Markov to obtain (8). This selection is an existence argument with no efficient rule asserted. No description of the order or the selected predecessor goes to the decider.

[order.py](order.py) checks 8,192 individual substitutions and 4,096 reads in the separated regions of a toy instance, including unfinished negative literals. It also checks 36 integer lookup and timing margins. The asymptotic synthesis, counting and selection are hand proofs. The order here is separate from the [rare large example](payload.md#many-wrong-strings-even-with-a-common-final-block).
