# Removing shared signed computations without losing any weight

**PRODUCT · circuit · candidate structural bound.** On the [entire linear-data test](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7` there is a simultaneous simplification of **any** monotone band decision. It retains the exact embedded demand with its free data, path and padding variables, even at the literal gate cap. It gives a gate obstruction for an attempt to share the [terminal signed computations](states.md) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047` by changing their representation. It also explains which part of those computations can be dropped.

Use the fixed physical interval $`[a,a+d]`$, $`w=d+1`$, $`1\le d=O(\ell)`$, and (1) there. Write $\Omega$ for the $`M=m+p+N`$ free coordinates of this restriction and $`k=a-D`$ for the lower weight on them. In particular $`k+2d\le M`$. Every legal word has at least $d$ ones and at least $d$ zeros **among its neutral padding positions**. The answer $`f(x)\land B(y)`$ is independent of those positions. The restriction is inside the remaining promise for the reviewed pair. Use only the geometry and projection for this argument.

## A physical simplification and its consequence

Consider any binary monotone circuit of $s$ gates for this one decision. For a $d$-set $T$ of **data** positions, call its matched inputs the following pairs on the two endpoint layers, with all choices of $X$ allowed.

```math
 X,\ X\cup T,\qquad X\subseteq\Omega\setminus T,\quad |X|=k. \qquad (6)
```

For example, after clearing the positions $T$, both of these inputs have remaining rank $k$. The last state of the signed recursion can compute a nonconstant bit in both signs here, using that rank. We allow any other representation, including a different one for every $T$.

A set of physical signals is an **antichain** on (6) if no two of its value vectors there are strictly ordered coordinatewise. Equality is permitted. This includes two complementary wires on (6), any collection of such pairs, any one-hot code and any fixed-weight code. For two wires it suffices that at least one be high at every lower endpoint and at most one high at every upper endpoint of (6). Monotonicity then gives exactly one at both. More generally any information from such an interface can be used with either polarity on its range. Conversely if a positive decoder can recover every transmitted bit in both signs, the range must be an antichain. We ask for **no** independence of the $T$ positions or correctness off (6).

Fix an arbitrary catalogue $\mathcal C$ of subsets of the physical signals, including raw inputs if desired. There is one simultaneous constant substitution into the circuit with the following properties.

1. **Full preservation.** The substituted circuit is still correct on (1) with the very same band and all the same inputs. It has no more gates. The substituted values may be wrong on actual in-band evaluations of the old internal wires.
2. **Removal.** For all but at most $`|\mathcal C|`$ choices of $T$, every member of the catalogue that is an antichain on (6) has all its signals fixed by the substitution. This holds at once for all such members and all uses, even if nested. No choices of accepting or rejecting proofs enter the conclusion.

In particular for each nonexceptional $T$, expose the raw calculation back from the answer, stopping at **any** such sets of signals. Count remaining gates once, keeping every route that bypasses the stopped wires. The minimum size of the **original embedded decision** is at most that count. The same substitution works for all these exposures, however different their locations. In a minimum circuit, allowing a nonconstant antichain from the catalogue on each of a family of masks requires a different member per mask. If a wire is made constant we can remove its producing gate. No raw input is constant on a full (6) at the stated interior sizes.

For the catalogue of all subsets of at most $j$ signals, including arbitrary rewiring with free fan-out, the exceptional fraction is at most

```math
 \frac{\sum_{i\le j}\binom{s+M+2}i}{\binom md}
 \ \le\ \frac{(s+M+3)^j}{(m/d)^d} . \qquad (7)
```

At $`s\le P^b`$, fixed $`b\ge1`$, this tends to zero for $`j\le(1-\eta)d/b`$ and fixed $`\eta\gt0`$. In particular with $`j=2`$, if even one nonconstant pair of complementary physical signals is needed on each (6), then

```math
 s+M+3\ \ge\ (m/d)^{d/2}.
```

When $`d\to\infty`$ this exceeds every fixed degree even along a subsequence. This includes the halfway and logarithmic widths at $P^8$. The same conclusion holds if each mask has to use at least one useful signed pair purely to lower the gate count below what is required after all such pairs are cut. The full preservation statement applies without any such architectural requirement.

## Why two masks force constancy

Let $z$ be the monotone vector at the same physical signals. Suppose its range is an antichain on (6) for $T$ and separately for a distinct $d$-set $F$. No common codebook is required. On each matched pair $z$ has equal values. On the lower layer outside $T$, comparable values of $z$ must agree, even for incomparable inputs.

Take a $k$-set $S$ outside both masks. Every lower $T$-input $X$ contained in $`S\cup F`$ satisfies

```math
 z(X)\le z(S\cup F)=z(S),\qquad z(X)=z(S).
```

Here the final equality uses only that $X$ and $S$ are lower $T$-inputs. For two outside $k$-sets differing by one exchange, adjoin a single position of $`F\setminus T`$ to their intersection. The resulting $X$ works for both. Every two outside $k$-sets are connected by exchanges, so the outside value is constant. Every lower $T$-input has the displayed form for some $S$, since one can extend $`X\setminus F`$ outside both to cardinality $k$. This fixes all values on (6) for $T$. Interchanging the masks proves it for $F$ with the same constant. Thus any one member of the catalogue can have a **nonconstant** antichain for at most one mask. This proves the exception count.

## Why constants suffice in the original circuit

Pin every signal that is constant on all matched endpoints for at least one mask to its value there. Two such domains have a common lower word by $`k+2d\le M`$, so no pins disagree. Each pin $c$ on an old signal $z$ obeys

```math
 z(X)\le c\le z(Y)
 \quad\text{for every }|X|=k,\ |Y|=k+d,
```

including words **outside** its matched endpoints. Indeed $X$ is contained in an upper endpoint of its mask, by extending $`X\setminus T`$ outside $T$ and adjoining $T$. Also $Y$ contains a lower endpoint by choosing $k$ elements of $`Y\setminus T`$.

Topological induction now says that on every lower word the new values dominate the old, and on every upper word they are dominated by the old. At a pin just use the displayed inequalities on the **old** wire. Else apply the positive gate to the new predecessors. So every lower positive still passes and every upper negative still fails. For any other legal positive erase enough of its padding ones to reach the lower layer. For a negative add enough padding ones to reach the upper layer. Both edits preserve the required sign. Monotonicity of the new circuit proves full preservation on the original word. No edit, mask choice, reconstruction of the padding, comparison of signed encodings or rank circuit has to be implemented.

[TwoMasks.lean](TwoMasks.lean) verifies the exchange, collapse and pin lemmas including arbitrary finite ground sets and preordered vector values, given equality on matched pairs and local flatness on the lower slice. The DAG induction, physical interpretation, catalogue count and asymptotics are by hand.

## What this says about a construction

At the terminal level of the cleared-set recursion, take the data weight cut via (1), keeping the outside count live. On (6) all outside changes are compensated by that count. For $`i\notin T`$, the two signals

```math
 x_i,\qquad [|X_{\rm raw}\setminus(T\cup\{i\})|\ge k]
```

are complementary on the matched inputs, where $`X_{\rm raw}`$ is the set of enabled free bits before clearing anything. The count uses all free coordinates. The first rail varies on the lower inputs. Reusing one signed terminal for each $T$ with arbitrary new variable names, auxiliary features or positive gates is therefore subject to (7) whenever **any** nonconstant exact complementary pair is still required per mask. Even a collection of signals jointly interpreted as a short antichain is covered. This is a direct obstruction to compressing the uniform rank computation at the last level, including designs where the same positive rails have many different partners.

The weaker requirements relevant to the decision are asymmetric. It may suffice to pass lower **positives** avoiding $T$ and fail upper **negatives** containing $T$, with no requirement of an exact signed value on the other endpoints. The decision itself meets these implications for every mask at once. They do not justify the antichain premise. On (6) with $T$ in neutral positions, a correct output even has equal values along every matched pair and can still vary across the slice. The two-valued range of that single output is ordered. Equality on matched pairs alone would invalidate the exchange proof. On the two-class threshold and the small-data controls in [the state calculation](states.md#costs-and-adverse-tests) one computes the bit without separate signed copies for all large masks. On the programmable restriction of [the comparison test](comparisons.md#escape-and-scope-of-the-lower-test) the routing gate choices give the decision with the same freedom.

For comparison, [Lift2's omission test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-windows/omissions.md#what-is-counted) at `c060812c806717c8acbca153a2de1d39121b3dfc` charges a weaker one-sided neighboring-input guarantee **with** functional independence of omitted bits. [Projected equation signs](../l3-coupled-windows/entries.md) at `85e695ffa6f0d166946bb62737eaeb487b90b001` have a prescribed interpretation. [The marker test](../l3-changing-layers/markers.md) at `071e1b2bc23137569f30eac8b329044dc811bd4e` tracks parity prediction with one-sided substitutions. Here the interface may encode anything, at the price of exact local antichains. The removal leaves the original interval and permits arbitrary direct raw access. It gives neither a lower bound for every such raw continuation nor a construction of one at growing width.
