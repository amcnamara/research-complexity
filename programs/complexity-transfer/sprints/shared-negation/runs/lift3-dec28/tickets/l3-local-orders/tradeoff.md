# The private reply and formula size tradeoff

**PRODUCT · circuit · candidate.** On a pair of [residual laws](placement.md#laws-with-one-hidden-failure) fixed before the observations, a tradeoff in $`k+\log_2 F`$ has threshold $`2\ell`$ up to $`O(L)`$, for $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Here $k$ counts arbitrary one-sided replies and $F$ bounds the number of leaves of a formula of global comparisons **per ordinary reply**. The two counts, all final regional answers, overlapping queries, changing cuts, the whole earlier history and arbitrary sharing of producers are allowed. There is one coupling per protocol. The obstruction concerns the information available in the stated measurements. It gives no lower bound on unrestricted physical circuits.

## Allowed measurements

Use [the observation game](orders.md#the-observation-game). In the following tradeoff the depth after the counts is at most $`r+k`$, with $r$ public queries and $k$ private bits as separate path bounds. The same limits apply if public and private nodes are interleaved in any order. At a public node ask an increasing bit $H$ on the two masks. Bounds for this node apply separately to its two restrictions to the **entire** hypothetical arrays at the two fixed ranks, including the arrays of the other sign. It suffices to have $`H(x(z))\le H(y(z))`$ on this whole domain in place of global monotonicity for the obstruction.

After fixing the common padding permutation, outside data and hidden index, permit on each rank any De Morgan formula with at most $F$ leaves. Each leaf can be an arbitrary adaptive decision of depth $J$ using the following primitives.

* Real polynomial thresholds of degree less than $d$ on all raw positions, including ordinary signed real comparisons, and computations of degree less than $d$ modulo two.
* More generally, threshold comparisons of real linear combinations of up to $`(P+1)^d`$ Boolean features each missing any one whole column of the exceptional array. Include the constant among the features. Columns may differ from feature to feature.

A formula on the raw ports of the indicated kind works automatically for **all** choices of the outside data. Integer comparisons with the same budget from [the character expansion](cylinders.md#exact-indicators) also work. Negations within these descriptions are permitted. They are properties of a measurement on the installed data. They do not waive the physical cost or positivity requirements of a test used to deduce a coupling from the full price. Repeated leaves are counted. Different nodes can use unrelated formulas. A single ordinary one-bit reply on each side also suffices to compare a long integer sum to a common threshold. Repeated comparisons with thresholds chosen from earlier answers are charged one public node each.

A private node may compute **any** bit of one word, also when neither side has a small formula for that bit. It can influence every later choice. It does not have to match the other side. This includes an arbitrary signed test localized at a single count by setting it to zero below and one above that count. Across ranks $R$ and $`R+g`$, this always has ordered answers, with at most one nonconstant answer. The same holds if the arbitrary part lies on at most $g$ consecutive ranks with the same clipping. Such an observation may be counted as one private bit. Counts of raw coordinates and their reversals on fixed ranks can also be used by public comparisons under the stated hypothetical order. Private messages outside genuine ordered measurements are steering information only. They cannot be postprocessed freely into a rejection.

## One pair against the entire class

Take any integer $`1\le g\le cP`$ as in [the placement](placement.md#what-is-installed). Choices of all the other parameters below are independent of $g$. For every sufficiently large host order, set

```math
 d=2+\lfloor L\rfloor,\quad M=\lceil\ell\rceil,\quad
 r\le\lceil\ell^2\rceil,\quad J\le\lceil\ell\rceil,\quad
 k+\log_2 F\le 2\ell-22L . \qquad (15)
```

There is one pair of laws such that **for every** such protocol some coupling has actual count increase exactly $g$ almost surely, and every public record matches except on mass at most $`\exp(-\Omega(\ell^2))`$ in total. Consequently all the actual observations are ordered except on at most that same mass. The result even allows exposing a preselected half of the rows as in the placement. This is simultaneous over the nodes reached in a protocol. It applies to a fixed list and every increasing event of that list with the counts. The matched records are the two hypothetical answers together. The actual answers themselves need only be ordered.

**Proof.** Use $`b=\lceil\ell^2\rceil`$ in [the approximation bound (8)](formulas.md#conditional-selection). The number $n$ of rows per segment is $`\Theta(P/(\ell L))`$ and $`4^d=O(\ell^2)`$. Even after the half exposure the available $`\log(1/\delta')`$ is $`\Omega(P/(\ell^3L))`$ by [the corner estimate (12)](cylinders.md#a-cancellation-bound). A leaf costs $`\log(2B)=O(Jd\ell)=O(\ell^2 L)`$ in [the formula estimate](formulas.md#a-size-bound-for-either-reply), by (13) and the decision path sum. Hence (11) is at most

```math
 O\big(\ell^2\ell^2(P/\ell^{11})\,\ell\,(\ell^2 L)\big)
 =O(P L/\ell^4)=o(P/(\ell^3 L)).
```

Thus (8) with the small exposure error proves (15). No assumption of a common coupling for different protocols enters this calculation.

### Comparisons of logarithmic degree

For a separate polynomial scaling fix $`0\lt\eta\le1`$, once. Use

```math
 \begin{aligned}
 d&=1+\lfloor\eta\ell/8\rfloor,\qquad M=\lfloor P^{\eta/16}\rfloor,\\[0pt]
 r&\le P^{\eta/16},\qquad J\le P^{\eta/32},\qquad
 k+\log_2 F\le (2-\eta)\ell . \qquad (16)
 \end{aligned}
```

The same conclusion holds with error $`\exp(-\Omega(P^{\eta/16}))`$. Indeed $`n=\Theta(P^{1-\eta/16}/\ell)`$ and $`4^d=O(P^{\eta/4})`$, giving $`\log(1/\delta')=\Omega(P^{1-5\eta/16}/\ell)`$. With $`b=\lceil P^{\eta/16}\rceil`$ and $`\log(2B)=O(P^{\eta/32}\ell^2)`$, (11) is

```math
 O(P^{1-11\eta/32}\ell^3)=o(P^{1-5\eta/16}/\ell).
```

This version permits any fixed degree eventually, and also degrees growing proportionally to $`\ell`$. For instance $`\eta=1/2`$ allows $`\lfloor\ell\rfloor`$ private replies and $`\lfloor\sqrt P\rfloor`$ formula leaves per public reply, with polynomially many public queries and growing threshold degree. At (15) the same private depth permits up to $`\lfloor P/\ell^{22}\rfloor`$ leaves. Without private replies the two respective bounds on leaves become $`P^{3/2}`$ and $`P^2/\ell^{22}`$, taking integer parts.

These statements include trees of $`\lfloor\ell\rfloor`$ total depth with room for the joint positive producer in [the physical bound (2)](orders.md#the-observation-game). They hold even beyond that depth as information restrictions. We make no claim that all trees with superlogarithmically many steps, all real comparisons or all events on their histories have a size $`P^5`$ positive implementation. The obstruction still applies on intersecting with **any** such implementation budget and at every fixed polynomial degree.

## A nearly matching escape on the very same laws

Write $`N=Mn=\Theta(P/d)`$. In any actual pair the parity of the $N$ row products is even on the first word and odd on the second. This holds even if the two selected indices and outside data are coupled differently. Pad the list with zero products to the next power of two. For $`0\le h\le\lceil\log_2 N\rceil`$, do $h$ rounds of halving. At each round learn from **each** input the parity of the products in the first half of the current list. This uses two private bits. Realize them by two increasing measurements, clipping the desired parity to weight $R$ for the first and $`R+g`$ for the second. Continue in that first half if its parities differ and otherwise in the second. The chosen interval always has different parities. Its length is $`s_0=2^{\lceil\log_2 N\rceil-h}`$.

Now ask as public measurements the parity on the surviving interval and its opposite. These are positive circuits on the raw physical inputs. For one row, AND its chosen literal ports for the product and OR its opposite ports for the complementary product. Each of these is a **degree-one threshold**. Combine two parities by the two mixed terms for odd and the two same-bit terms for even, reusing both polarities. All gates are positive even on malformed inputs. On either hypothetical rank the resulting bits agree with the stated parities. On an actual pair one of the two questions must give $`(1,0)`$. Unfolding each final measurement to a formula takes $`s_0^2`$ leaves by a factor of four per level. Hence failure is certain with

```math
 k=2h,\qquad F=s_0^2,\qquad k+\log_2 F=2\lceil\log_2 N\rceil . \qquad (17)
```

This realizes the full tradeoff to within $`O(L)`$ in (15), or $`O(L)`$ of $`2\ell`$ from the escape side in (16). One unused private bit accommodates odd budgets. In particular even tests localized to one weight, useless for direct rejection across this gap, let the next public question depend on arbitrary signed data.

All the dyadic parity measurements together have an $`O(P)`$ positive producer by sharing both outputs throughout the binary tree. Clipping one such output $B$ to a count $a$ uses $`[|z|\ge a+1]\lor([|z|\ge a]\land B)`$ and one shared $`O(P^2)`$ count table. This is valid off the promise by monotonicity of $B$. Charge the clipped nodes as ordinary increasing measurements in (2). At the two specified counts one answer is fixed at each, so at most two branches can occur. Even retaining all three formal branches and terminating immediately on impossible replies, the two observations per round have $`O(4^h)`$ total reachable histories through round $h$, with only a constant factor extra for dead children. Stop without further questions at all other ordered count pairs. Thus the whole escape meets (2) at $`P^5`$. It has no NOT cost on these two supports.

There is a second cheap escape if the degree restriction is raised to $d$. The **sum** of all row products has that degree. Learn its value for the two words by binary searching a common threshold. At a differing comparison also ask the reverse comparison, realized positively using the sum of the opposite product bits on the literal ports. Thus one comparison fails order at the first difference. A positive threshold table on the row bits and another on their opposites cost $`O(P^2)`$ together. The count values must differ by parity. This takes $`O(\ell)`$ public questions with one threshold leaf per reply and no private bits. The comparison threshold at each step depends on the earlier answers.

Finally, exposing either of two complementary half arrays in the single-segment variant preserves the estimate. Matching **both** sets of entries in the same coupling would force identical arrays and is impossible for the opposite signs. Asking each entry by its two opposite raw literal ports forces just this equality on an ordered pair. A single segment uses $`M=1`$ and only increases $n$ in the proof. For an even row count one may drop the last row if needed. This gives an explicit incompatibility of the two grants of simultaneous observations. It does not assert that all those separate raw questions fit inside the stipulated small $r$.

## Where the mean test first fails

Write $`t_{\rm obs}`$ for the supremum of advantages of increasing events on any one eligible **fixed list** of increasing queries, with the counts, in the indicated tradeoff. Also allow the signed clipped queries within their private budget. Each ordered coupling bounds the advantage of every such event by its total exceptional mass. Raw probes belong to the class and constant events are allowed. In particular

```math
 0\le t_{\rm obs}\le\exp(-\Omega(\ell^2)),\qquad
 \Delta+P t_{\rm obs}=g+o(1) \qquad (18)
```

at (15), with the stronger exponential in (16). For every adaptive tree in the class its best ordered matching has the same small failure guarantee. With $`g=1`$, or any $`g=o(W)`$, these observations cannot force the required price at **any** diverging $`W=O(\ell)`$ by the rejected-mass or count-rise criterion. This includes $`\sqrt\ell`$ and $`\ell`$. With $g$ proportional to $`\ell`$, they survive logarithmic total **restricted** price. For logarithmic **full** price the [earlier hidden-piece control](orders.md#what-would-suffice) instead has a logarithmic count increase, already sufficient for the mean test at a small logarithmic width.

The obstruction persists for dispersed raw prices. With a uniform padding permutation, write $`c_i'=t_{\rm obs}+\mathbb E_\nu y_i-\mathbb E_\mu x_i`$. All prices are nonnegative by the raw probes. Each spare port in the pool has price $`t_{\rm obs}+g/A`$. Each other position has price at most $`2t_{\rm obs}`$, since it is fixed or a literal with a physical opposite literal on the same data. To see this for a data-dependent tuple, use the alternative tuple for that predecessor. Its bit equals one minus this bit on both ranks. Thus the largest price is $`O(g/P)`$ and the largest normalized price is $`O(1/P)`$. Dispersion of these restricted prices alone cannot recover the missing shift.

The first failed premise for these two-rank laws as a full counterexample is the identification of $`t_{\rm obs}`$ with $`t=\delta_{P^5}`$. Even the $`h=0`$ producer in (17) tests even parity with $`O(P)`$ physical gates, yielding $`t=1`$ and $`\Delta+Pt=g+P`$. This calculation rules out a proof that relies on the restricted coupling tests alone to certify a large count shift or a large restricted price on every law pair. A procedure may first use the **full** small-price hypothesis to exclude these laws. A structural use of that hypothesis, or richer measurements on the remaining pairs, is exactly what is missing. Neither an unrestricted improvement nor a lower bound on the full mean test follows.
