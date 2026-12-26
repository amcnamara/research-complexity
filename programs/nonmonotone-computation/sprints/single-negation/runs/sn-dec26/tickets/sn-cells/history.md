# Reusing earlier answers in later branches

This extends [(1)](statement.md#quantitative-claim) and the [port result](ports.md) from parallel signals to a sequence. The trials for different signals need not agree. Keeping the earlier answers as formal variables during every merge resolves this issue under two explicit order conditions.

## Endpoint conditions

Let the raw input be $y$. At a stage let $`h(y)`$ be the vector of earlier answers on $y$, including any earlier positive stages. Write the new answer as

```math
H(y)=K(y,h(y)),\qquad
K(y,v)=B_{T(y)}(y,v),
```

where $`B_0,B_1`$ are positive in both sets of inputs and $T$ is one of the tests in the preceding results. The threshold here is independent of $v$. We extend this below. Use a fixed topological order and a positive final circuit on the raw input and the answers. Positive gates may be shared throughout. The only order conditions we need beyond positivity of the branches are that for each stage, whenever $`y\le z`$,

```math
H(y)\le K(z,h(y)),\qquad
K(y,h(z))\le H(z).
\qquad (24)
```

These compare evaluations at the two actual endpoint histories. They hold if the stage is increasing in its raw arguments for every fixed attainable history. In particular total increasing calls on independent arguments suffice. Since $K$ is increasing in $v$, the first inequality implies $`H(y)\le H(z)`$ by induction on the stage.

The converse to the fixed-history sufficient condition fails. Take raw bits $`(a,b)`$, history $`v=b`$, and $`K((a,b),v)=b\lor(v\land\neg a)`$. The answer is $b$. A one persists under increasing $b$, and a zero at the upper word forces both its history and the lower value of $b$ to be zero. Thus both tests pass. At history one and $`b=0`$ the function falls as $a$ rises.

Even increasing answers at every stage alone do not imply (24). With history $`v=a`$, use $`v\lor\neg a`$ for a constant-one answer violating the first inequality, or $`v\land\neg a`$ for a constant-zero answer violating the second. The latter can incorrectly give one when a history from above is plugged into a trial from below. This diagnoses a failed inference. The constant answers themselves have trivial positive circuits.

## The same cost with reuse

Use common lower and upper representations $`\ell(x),r(x)`$ of the original input $x$. Keep $v$ as an independent vector of input wires while building a positive substitute $`Z(x,v)`$ on any face. For all $x$ on this face maintain both bounds

```math
\begin{aligned}
y\le\ell(x)&\ \Longrightarrow\ H(y)\le Z(x,h(y)),\\[0pt]
r(x)\le z&\ \Longrightarrow\ Z(x,h(z))\le H(z).
\end{aligned}
\qquad (25)
```

At a leaf we supply a trial $`m(x)`$ between the two representations on which the test has been frozen. The wire computes $`K(m(x),v)`$ for every $v$. Apply (24) to $`y\le m(x)`$ and $`m(x)\le z`$.

For a split use the same positive merge $`Z_0\lor(x_i\land Z_1)`$ as before. The zero child has $`x_i`$ wired to zero throughout its trial, leaving $v$ independent. At one the lower bound comes from the one child. For the upper bound, **both** children work at the same history $`h(z)`$, since $`r(x^{i=0})\le r(x)\le z`$. This explains why we maintain bounds against every outside word.

Only after completing all merges, plug in the previously constructed positive answers $`\widehat h(x)`$. By induction they lie between $`h(\ell(x))`$ and $`h(r(x))`$ coordinatewise. Positivity in $v$ and (25) now give

```math
H(\ell(x))\le Z(x,\widehat h(x))\le H(r(x)).
```

Thus the outer comparison still recovers the original answer exactly. [Equation (1)](statement.md#quantitative-claim) still holds using each stage's branch bound with formal earlier wires given as inputs. Fan-out of a previously constructed answer costs nothing.

The joint bounds [(10)](price.md#2-a-bound-for-a-joint-positive-dag) and [(23)](ports.md#keeping-the-joint-price) also hold. Cut every switched output, exposing it as a formal input wherever used. Copy the resulting joint positive DAG once per required face and filling, as in those proofs. **Every** copy uses the same completed earlier answers as its formal inputs. In the dependency graph a path from a switched answer to another switched answer through a copy and its merges strictly increases the stage number. No cycle is introduced. Pure positive side outputs can be taken at the lower representation with those same answer inputs. Positivity gives their bounds. Thus the shared cost counts full positive copies only for the already specified faces and fillings, and one set of merges per signal. This extends the conditional near-square lower bound to these sequences.

## A few unrestricted inputs to the comparison

Allow a stage to read $`e_j`$ specified earlier answer wires in the test itself. Write $`v_J`$ for these coordinates. For each possible setting $p$ of them, $`T_p(y)`$ must be an allowed test. Use the same bounds on port certificates across all the fixed settings if using [the port version](ports.md). In this extension require $`K(y,v)=B_{T_{v_J}(y)}(y,v)`$ itself to be increasing in $v$ for each $y$, in addition to (24). This is automatic for a total increasing call on independent inputs. The branches are still positive.

For every setting $p$, build a trial tree with $`v_J`$ set to $p$ in both branches and test, retaining the other history wires as formal inputs. Apply the lower comparison in (25) only at words with $`h(y)_J=p`$. Apply the upper comparison whenever $`p\le h(z)_J`$. For the lower comparison at a leaf the overwriting of the history makes no change. For the upper comparison it decreases that history, so by monotonicity in $v$ the trial result is at most $`K(m(x),h(z))\le H(z)`$. The two qualified bounds survive the same merges as before because the outside word never changes. Call the result $`Z_p`$.

Use the positive expression

```math
Z(x,v)=\bigvee_{p\le v_J} Z_p(x,v).
```

It satisfies (25) without qualifications. The matching setting supplies the lower bound. Every included setting respects the upper bound. Recursively split the settings by a bit of $`v_J`$ and take the OR of the zero side with that bit AND the one side. This uses $`2(2^{e_j}-1)`$ gates beyond the leaves. The expected total cost bound from (1), with positive outer cost $c$, becomes

```math
S_0(f)\le c+\sum_j\left(2^{e_j+1}(u_j+2)+2(2^{e_j}-1)\right).
\qquad (26)
```

Indeed we have a separate estimate for each fixed test, with common random choices throughout. The resulting answer is exact for every input at a single choice of cost no larger than the expectation. This estimate charges copies per setting and per signal. We claim the joint estimates above only when the comparisons are independent of history.

**Consequence for majority.** A universal polynomial construction via a sequence of total increasing raw-majority calls would already imply polynomial positive deletion under the following restrictions. All positive encoders, branch computations, thresholds and outer gates are charged, and the number of calls is polynomial. In each call allow copies of $`O(\log(s+2))`$ distinct unrestricted wires produced by positive circuits on raw inputs and earlier answers, where $s$ is the supplied source size. The remaining ports must be positive functions of raw inputs alone obeying the [common certificate product bound](ports.md#statement). Make each unrestricted port an earlier positive stage and then treat its value as an exceptional input to that call. A positive stage satisfies (24) and can use a constant test. Reuse the same exceptional variable at all copies of one wire. Duplication is positive. The independent totality of each majority call guarantees (24) and monotonicity in the exceptional bits, even when some settings never occur. Applying (26) to the polynomially enlarged source in [the aspect ratio construction](ports.md#choosing-the-aspect-ratio-after-seeing-the-circuit) gives the implication. Conversely a positive rewrite needs no calls.

This argument does not handle arbitrarily many history-dependent ports at polynomial cost. Even passing through all the original inputs as earlier answers can leave a later arbitrary majority on those inputs when they are treated as independent history wires. The claims concern structural representations. They do not supply a comparison of the unrestricted worst costs solely via their numerical sizes.

## Mixing the guard settings at different ports

In the [supervisor's control](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md) suppose $`f(y)=k(E(y,G(y)))`$, where $k$ is a total increasing majority call and $E$ a positive encoder. Keep the two original frozen branches $`A\le B`$. For **any** positive vector $P$ with $`E(y,0)\le P(y)\le E(y,1)`$ we have

```math
f=A\lor(B\land k(P)).
\qquad (27)
```

Indeed on the disagreement set a true point has $`G=0`$, so the lower endpoint already gives one. A false point there has $`G=1`$, so the upper endpoint already gives zero. Elsewhere the frozen branches agree. Without these branches the conclusion can fail. For the constant-zero source with $`A=B=G=0`$, let $`E(y,u)=u`$ and $k$ be the identity. Choosing $`P=1`$ gives the wrong answer before clipping.

In particular one may take **either** setting of the guard independently at each output port. Two copies of the encoder suffice, even with arbitrary original sharing. This can reduce the certificate sizes. For example a port of the form $`u\land g(y)`$ can use zero and another of the form $`u\lor j(y)`$ can use one, regardless of the complexity of $g,j$. The choice is made as part of the circuit design. If the resulting ports meet the hypotheses above, (27) gives a representation to which the substitution argument applies. This consequence needs no excess bound. It concerns a universal hypothesis applied also on substituted inputs. The [bounded-excess test](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md#setup-and-price) directly supplies a positive answer on the individual instance under its own hypotheses.

There is also a version for many maps. Let $S$ denote the disagreement set on $N$ inputs. Take the maximal false words of $f$ that belong to $S$. For each nonempty subset of these words suppose one can choose a total increasing call $`k(P)`$ which accepts **every** true word in $S$ and rejects at least a fraction $`0\lt\theta\le1`$ of the selected false words. For example the lower port inequality above suffices on true words there, and the upper inequality need hold only on the selected fraction. Use a uniform polynomial charge per call and common certificate bounds for the family, allowing the stated logarithmic exceptions. Greedily retain at most

```math
m=\left\lceil(N\ln 2+1)/\theta\right\rceil
```

calls. There are at most $`2^N(1-\theta)^m\lt1`$ remaining maximal false words. Every disagreement false word extends to a maximal false word still in disagreement since $B$ stays one. By monotonicity the conjunction of the retained answers rejects it. The conjunction still accepts every disagreement true word. Clip as in (27), using the two frozen copies and at most $`m+2`$ additional gates, with empty conjunction equal to one.

Thus even this uniform density premise with inverse polynomial $`\theta`$ would imply polynomial positive deletion. For the implication take the enlarged instance from [the port proof](ports.md#choosing-the-aspect-ratio-after-seeing-the-circuit), where $N$ is polynomial in the original size. Select the calls before choosing the shape, and include both frozen copies and all retained calls in the cost. This uses the supervisor's covering argument once. The test for usefulness of each call here is its port structure after the independent settings, in place of bounding the excess at all its high false words.
