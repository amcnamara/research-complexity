# Allowing one AND before reweighting

[The raw-bit escape](escape.md) changes the information at the decision. Here is a different example in which **every bit needed is already on the two lists**. Add five entries per side to the construction in [weights.md](weights.md). For these enlarged lists the same lower bounds survive all successful independent convex reweightings. Closing the first list under just one specified binary AND permits a cheap reweighting and an ordinary binned decision. This comparison counts the cost of producing the selected entries.

## The five entries

Keep the hypothesis, graph, ordered laws, outside lists, $T$, $`\epsilon`$, middle membership bit $F$, and weight cuts $`E,G`$ of [the reweighting argument](weights.md#middle-inputs-that-constrain-the-weights). Add three independent control bits in unused pairs, with all eight values available at each earlier data or calibration choice on both copies. The old data fields ignore these bits. Recompute $h$ including the three pairs. The previous proofs work verbatim at that weight. New pairs can be ignored in the old encoding checks. On the middle layer read one port per new pair as a Boolean bit and use its deletion literal as the opposite sign. Thus even a malformed pair gives a definite control value on that layer.

Use first bits $`a,b',c,d,e`$ in this order. At the middle weight use the following pairs of vectors for $F=0,1$.

* Two controls give the zero vector for zero and either $11000$ or $00111$ for one.
* Six controls give a vector with exactly one of the first two positions and exactly two of the last three for zero, and all ones for one. Use all six choices.

For each control the vector only increases with $F$. Implement each coordinate by selecting its lower value OR the AND of $F$ with its upper value, using the control literals. Clip by $`G\lor(E\land\cdot)`$. This gives five positive tests on the full cube with joint size $`O(P^3)`$ including $F$ and deletion literals. On the second side add two copies of $E$ and three of $G$. These are fixed on the middle layer. The original uniform lists had total signed advantage at least $`512T\epsilon/4`$ before division by length, on each sign. Appending five entries changes this total by at most five. Thus their new uniform means have signed advantage at least $`\epsilon/8`$ for large orders. All individual price bounds are unchanged.

## Why independent weights still fail

In the first reweighted score let $`\lambda`$ be the mass of the old middle slots and $`\beta`$ the mass of the five new entries. The old outside contribution is constant at the middle weight. Assume strict separation by the first score on the calibration inputs, as forced by either sufficient condition in [the original lower bound](weights.md). Compare positive and negative calibration words using different independent distributions of the new controls. For positives choose the first two controls with probabilities $2/5,3/5$. For negatives choose the other six uniformly. Expected vectors are

```math
(2/5,2/5,3/5,3/5,3/5),\qquad
(1/2,1/2,2/3,2/3,2/3).
```

Every coordinate favors negatives by at least $1/15$. With the same old calibration pattern on both signs and a uniform replacement start, the old middle slots give an expected advantage of exactly $`\lambda\epsilon`$. Hence

```math
\beta\lt15\lambda\epsilon,\qquad \lambda\gt0. \qquad (17)
```

For **each** pair of old calibration choices the same averaging of just the new controls shows strict separation by the old middle scores alone. Consequently their normalized weights still satisfy (9) through (13). On a data word the added contribution divided by $`\lambda`$ lies between zero and $`15\epsilon`$. Use the old pivot, namely the constant outside contribution plus $`\lambda/2`$. The loss of at most $`15\epsilon`$ cannot spoil the pairwise conflict in (14), since

```math
1/(128M)-51\epsilon-1/(128M^2)\gt0 .
```

The single-table extremes there also survive, with pre-error distance at least $1/4$ and error at most $`(6+14+1+15)\epsilon`$. Fix the same new control on the two tables at the data word. The second vector is still identical on paired copies. The previous union count with five more entries applies without any asymptotic change. Thus **one** enlarged pair of lists still forces $`\Omega_b(PM^2s)`$ gates for the retained first outputs, adjacent comparison or actual index under their respective hypotheses. In particular the expensive leaf conclusion allows arbitrary processing of the entire second vector.

## What the extra AND buys

Offer $`a\land b'`$ as an additional choice in the first convex combination. Use the following scores, with means of the original outside quarters as in [the full witness](decision.md#putting-the-hard-score-inside-a-full-witness).

```math
\begin{aligned}
4p_+&=(u_0\lor E)+(u_0\land G)+2(3(a\land b')+c+d+e)/6,\\[0pt]
4q_+&=(v_0\lor E)+(v_0\land G)+2(5E+7G)/12 .
\end{aligned}\qquad (18)
```

At middle weight the first new term before doubling is at least $1/2$ on positives and at most $1/3$ on negatives. The second is $5/12$. After scaling, the signed advantage is at least $1/24$. Below and above that layer both new means are respectively zero and one, so the outside guarantee yields $`1/(32M)`$. All these conclusions hold on the full closures including malformed controls. Only one new listed feature is used. Sorting, thresholding and selecting are still paid for.

Use $32M$ bins as in [the score comparison](escape.md). Clearing the constant denominators in (18) needs $`O(T)`$ repetitions per list. The second index depends only on the old second vector in this enlarged example. Both scores together, the thresholds and the answer cost

```math
g+O(P^3+PM^2\log^2 P)
```

with $`32M-1`$ parallel or $`\log_2 M+5`$ adaptive NOTs, where $g$ is the joint price of the two original outside lists before clipping. Zero weight is permitted on all expensive middle entries. The five selected producers are charged even if another implementation could simplify them. With the [explicit outside lists](escape.md#a-concrete-cost-separation-at-the-eighth-power) for $`M=2^{\lceil\log_2(P+1)\rceil}`$ this is $`O(P^4)`$, versus $`\Omega_b(P^{b+3})`$ without the additional choice. The AND restriction concerns the features available **before** defining the score. Both models allow arbitrary internal gates to realize their required outputs. Thus this is a distinction between two specifications of the decision, with no general circuit lower bound implied.

[Feature.lean](Feature.lean) checks the five-bit threshold on all patterns and the two elementary inequalities for (17) after clearing denominators. The proof above covers real weights directly. [The finite tests](checks.py) check all eight ordered control pairs, both expectation vectors and the threshold. The asymptotic argument remains a hand proof.
