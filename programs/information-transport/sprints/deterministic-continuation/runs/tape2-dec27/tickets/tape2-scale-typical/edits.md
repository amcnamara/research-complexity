# The remaining cost test uses ordinary circuits with changed pins

Use [the fixed experiment](signals.md#fixed-experiment). Set

```math
f=X_A\land G_0,\qquad s=C(f)=2k+C(G_0),\qquad H=S-s=\Delta+1 .
```

Here $f$ is a table on **all** address variables other than $y$. The upper bound for $s$ attaches the selected inputs. For equality, restrict them high at the one marker, saving at least one gate each. Ignored inputs cannot lower cost because they can be fixed. All circuits below have binary AND and OR, unary NOT, free constants, free output selection and arbitrary reuse. A circuit may have gates that do not affect its ordinary output. Their prices are still paid.

## Local operations without an extra input

Start with any topologically ordered circuit $B$ for $f$ of size $`s+j`$, $`j\ge0`$. Include the output pin. In one operation change the source for **any nonempty group of pins** as in one row of the table. The symbol $a$ denotes one ordinary input, constant or gate wire, the same source for the entire group. Every gate used as a source must precede every gate receiving it. Groups of pins are disjoint. They are chosen on the original graph and rewired simultaneously. A gate's value in the changed graph is always recomputed using its **new** inputs.

| Ordinary source | Changed source | One-gate implementation when reintroducing $y$ |
|---|---|---|
| $a$ | $1$ | $`a\lor y`$ |
| $0$ | $a$ | $`a\land y`$ |
| $1$ | $0$ | $`\neg y`$ |

With $h$ operations charge **excess** $`j+h`$. Call a change supported if the changed output vanishes for every nonfinal $Z$. The new table at final $Z$ is observed in the ordinary address order over $`X,D_1,D_2,r_1,r_2,p`$. The two executions are evaluated on the **same** ordinary circuit. There is no prescribed behavior at internal gates and no $y$ in either execution.

**Exact price.** For any specified final table $w$, the minimum size of a circuit agreeing with $f$ at $y=0$ and with the supported extension of $w$ at $y=1$ is

```math
s + \min\{j+h : \text{a supported change as above produces }w\}. \qquad (4)
```

The upper bound uses the third column, once per group even if many pins are affected. The new gates fit before their consumers in topological order. Propagate constants at the end if constants are paid.

For the converse take a circuit on all the inputs, allowing unrestricted sharing. Remove **only** gates directly reading the primary input $y$. Keep the other gates in order, even ones left with constant pins or unused at $y=0$. Each removed gate has the following pair of sources after resolving the removed gates before it. The two columns of the pair concern $y=0$ and $y=1$.

* An AND reading $y$ is zero on the first side. On the second side look through its other input to an ordinary source, possibly a constant.
* An OR reading $y$ is one on the second side. On the first side follow its other input to an ordinary source.
* A NOT reading $y$ gives the pair $`(1,0)`$.

If the other input itself reads $y$, use its already resolved source for the relevant side. The primary $y$ has pair $`(0,1)`$, covering two identical arguments too. Every retained gate has itself as its source on both sides, even if its **value** may change. For each removed gate group its remaining uses into one operation, discarding empty groups or pairs with the same source. Include a removed output in this rule. The output cannot be the raw $y$ since $f$ is nonconstant. No retained gate has a pin driven directly by $y$.

Reading the first sources gives a circuit for $f$. Reading the second gives the changed circuit by induction over the retained gates. If $r$ gates were removed, then $`h\le r`$. The new charge plus $s$ is at most the old size. This proves (4). In particular it suffices to consider $`1\le h\le H`$, $`0\le j\le H-h`$ at the original budget. At least one operation is needed by the marker.

## Where many possibilities can remain

Here are two constraints on (4).

1. At most $2j$ ordinary gate pins are driven by constants. Every gate with such a pin can be removed by ordinary propagation, saving at least one gate. The output is nonconstant, so it cannot be a constant pin. In fact changing the output pin itself is impossible for a supported change since the only remaining option would set it to one everywhere. Thus only operations **forcing an existing source high** can change unboundedly many pins when $H$ is bounded. Retaining each consumer separately in that operation matters.
2. If $w$ uses $e$ essential spare inputs, then $`e\le\Delta`$. In an original circuit discard gates outside the output cone. Fix $y=0$, the selected inputs high and all spares to constants. The $`2k+1+e`$ indicated inputs each had a path to the output, by the marker and the definition of essentiality. To see the saving even with common readers, propagate constant **values** through the graph. Count the gates receiving a constant as $r$ and those receiving two as $b$. There are $`r+b`$ incoming constant pins. At least one pin receives each of the indicated primary inputs. Each of the $b$ gates is itself constant and supplies at least one more such pin since it had a path to the nonconstant output. These are distinct pins. Thus $`r\ge2k+1+e`$. All $r$ gates are bypassed or removed, leaving a circuit for $`G_0`$. This gives the bound without assuming that the spare inputs remain essential in any particular sequence of restrictions.

For example, if $H$ is bounded and every ordinary circuit in (4) has fan-out at most $`F`$, a **fixed** such graph contributes at most

```math
\big(3(n+S+2)2^{F+2j+1}+1\big)^H
```

possible tables. Include primary wires in the fan-out bound, excluding constants whose uses were counted separately. For each operation pick its row and possible source $a$, then a subset of that source's uses or of the constant pins. Allow empty choices for an upper bound. Thus with $`F=O(L)`$ even all the pin choices on one fixed graph give only polynomially many tables. This is no bound on the number of different graphs.

One sufficient sparsity test that allows arbitrarily many graphs is to count **ordinary terminal tables alone**, ignoring support at other addresses. For all circuits for $f$ of size at most $`s+H-1`$, allow at most $H$ groups of uses of a source to be forced high and at most $`2(H-1)`$ individual constant pins changed to any earlier source. A polynomial bound on the union of resulting tables at final $Z$ gives the same bound on $`Y_2`$. The [transfer](signals.md#consequences-for-the-actual-gap) then covers $`Y_1`$ outside the specified string exception. No bound on the number of circuits up to syntactic equivalence is needed. The support-free condition is sufficient only.

Conversely consider one ordinary circuit for $f$ of size $`s+j`$ with $`j+1\le H`$. Fix some uses of one source to be forced high, then vary whether to include each of $r$ other groups of uses of that **same** source. If the resulting tables are supported and distinct, this gives $`2^r`$ outcomes, each paying just one operation for the union. A fixed nonempty part is useful because leaving the whole graph unchanged violates support at the marker. This is a possible obstruction even at bounded saving. No such set of uses has been assumed for the selected cores.

## An adverse test for uniform growth of the saving

For **any** diverging target $`g(n)`$, there is joint mass $`2^{-o(SL)}`$ on which $`\Delta=o(g)`$, simultaneously for both public bits and every path. This rules out proving $`\Delta\ge g`$ with only a $`2^{-\Omega(SL)}`$ exception. It does not rule out a large saving on other events of the requested mass.

Choose an integer $`b\to\infty`$ with $`b\le a-1`$ and $`b=o(g)`$, for example the integer part of $`\min(\sqrt g,\sqrt a)`$. Require only that on the high subcube $`p_1=\cdots=p_b=1`$ the padded string equal $`E_0`$, the negated all-ones test. These are $`2^{a-b}`$ independent payload bits, so the event has mass $`2^{-2^{a-b}}=2^{-o(SL)}`$.

Start with a minimum circuit for $`G_0`$ for the actual selected predecessor. Feed $`p_i\lor y`$ to its first $b$ address pins and replace the next address input by

```math
\begin{cases}
p_{b+1}\land(\neg y\lor\bigwedge_{i=1}^b p_i),&\beta=0,\\[0pt]
p_{b+1}\land\neg y,&\beta=1 .
\end{cases}
```

Use the original input bits in these formulas. Finally AND the output with $`\neg y\lor(Z_1\land Z_2\land Z_3)`$. At $y=0$ all inputs are unchanged. At $y=1$ the guard and the zero region eliminate every earlier block. At final $Z$ the transformed address belongs to the high subcube. For public bit zero it is all ones exactly when the original address was all ones. For public bit one it is never all ones. The resulting circuit computes exactly $G$. The guard and attachment cost five gates including the shared $`\neg y`$. Together with $b$ ORs and at most $`b-1+2`$ further gates, this proves $`\Delta\le 2b+6`$. Neither the entire seed nor any fixed fraction of the payload has been prescribed.
