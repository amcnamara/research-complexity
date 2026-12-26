# A direct list can need linear span

At normalized weighted span one, a **single** ordinary multislice on a repeated list of the raw inputs can need span linear in their number. This holds for rational weights in $`[1,2)`$. Arbitrarily large lists and arbitrary increasing tables are allowed. The auxiliary signals of [the conversion](span.md) make a difference.

Throughout, the difference of the scores of **any rejected word minus any accepted word** is at most the span. This necessary inequality uses only the two endpoint conditions. Constant input positions cancel from every comparison.

## Nine bits

Give four bits $X_1,\ldots,X_4$ weight $3/2$ each and five bits $Y_1,\ldots,Y_5$ weight one each. Accept if the score exceeds four or the word contains one of $X_1X_2$, $X_3X_4$, $Y_1Y_2Y_3$. The rule is increasing with flexible band $`[3,4]`$. All bits matter. The first seven have the three displayed minimal witnesses. Either of the last two can be dropped from $X_1X_3Y_4Y_5$ to change the answer.

Suppose a single repeated list had span at most one. The integer multiplicity of every bit is at least one by essentiality.

* Fix any $Y_j$. Average the two rejected words $X_1X_3Y_j$ and $X_2X_4Y_j$ against the two accepted pairs $X_1X_2$ and $X_3X_4$. The $X$ contributions cancel. Thus each $Y_j$ has multiplicity at most one and hence exactly one.
* The rejected word $Y_2Y_3Y_4Y_5$ costs four. Each accepted pair therefore costs at least three. The accepted word $Y_1Y_2Y_3$ costs three. Each crossed pair with one index from each accepted pair, together with any one $Y_j$, is rejected. Thus each crossed pair costs at most three.
* Partitioning the four $X$ bits into pairs always gives the same total cost. The accepted partition costs at least six and each crossed partition costs at most six. All six pairs must cost exactly three. This forces all four multiplicities to equal $3/2$.

Doubling the original weights and endpoints realizes span two. To define a monotone gate on even the inconsistent copies, take the increasing closure of the encoded accepting words and add mandatory overflow. The first part stays above the lower endpoint, and on consistent words the repeated encoding reflects the original order.

## A family on $3n+5$ bits

Take $`n\ge4`$. There are $n$ data bits of weights $`w_i=1+i/n`$ for $`0\le i\lt n`$, $`2n+1`$ unit anchor bits, and four unit selector bits. Put $a=2n+2$. Accept when the total exceeds $a+1$, or when it reaches $a$ and the selectors include pair 12 or pair 34. This is an increasing rule with span one.

For data support $S$, choose any $`\ell(S)`$ anchors and any two selectors, where

```math
W(S)=\sum_{i\in S}w_i,\qquad \ell(S)=2n-\lfloor W(S)\rfloor.
```

The anchor count lies between zero and $2n$. The original total is $`a+\{W(S)\}`$, where braces give the fractional part. Selector choices 12 and 34 accept, while 13 and 24 reject. At empty support the latter two choices still reject after adding the one remaining anchor, at the inclusive upper endpoint. Every bit is essential. Any data bit, selector or anchor can be present in one of these accepted words and its removal drops the score below $a$.

**Claim.** Suppose a single ordinary multislice represents this rule on repeated raw positions and $P$ additional positions carrying any precomputed bits. Retain at least $2n+1$ raw anchor positions in total, counting multiplicities. This is automatic when $P=0$. Then the integer span $d$ satisfies

```math
d+P\ge n/32 .
```

Consequently a direct list alone can require $`\Omega(r)`$ span on $r$ signals. The trivial full table gives span $r$. At constant final span, the linear number of additional positions in [the construction](span.md#keep-one-position-per-signal) is also optimal in order when retaining the raw anchors. This counts positions, including copies. It gives no lower bound on the number of gates computing those positions. Dropping all raw wires and supplying the answer as one precomputed bit would violate the anchor hypothesis.

**Proof.** Put $B=d+P$. The difference of raw scores on any rejected and accepted words, in that order, is at most $B$, since the other positions change the difference by at most $P$. Let $`b\ge1`$ be the mean multiplicity among the $2n+1$ anchors. Write $v_i$ for the integer multiplicities of the data bits.

Compare a rejected word at support $S$ with an accepted one at support $T$. On each side average over the two indicated selector choices and uniformly over anchor subsets of the prescribed size. Each selector appears half the time on each side. The expected anchor cost is $b$ times the prescribed size. Use empty supports and the extra anchor on the rejected side first, giving $`b\le B`$. Then use the unmodified counts for all pairs of supports, giving

```math
C(S)-C(T)\le B,\qquad C(S)=\sum_{i\in S}v_i+b\ell(S).
```

With $`e_i=v_i-bw_i`$, the expression for $C(S)$ equals $`2nb+\sum_{i\in S}e_i+b\{W(S)\}`$. Taking the nonnegative errors in $S$ and negative errors in $T$ shows

```math
\sum_i |e_i|\le B+b\le 2B.
```

If $`b\ge n/4`$ the claim follows. Otherwise put $`t=\lceil n/(4b)\rceil`$. Then $`t\le n/2`$ and $`1/4\le bt/n\le1/2`$. For $`0\le i\lt n-t`$, the difference $`e_{i+t}-e_i`$ is an integer minus $bt/n$, so $`|e_{i+t}|+|e_i|\ge1/4`$. Summing counts each absolute error at most twice. Therefore $`2\sum_i|e_i|\ge(n-t)/4\ge n/8`$, proving the claim.

## Checks

[Obstruction.lean](Obstruction.lean) proves `IntegralSpan.oscillation` and `IntegralSpan.linear` from the two averaged inequalities and $`b\ge1`$. Construction of the rule, essentiality, averaging, the auxiliary-position allowance and the nine-bit proof are hand arguments. [obstruction.py](obstruction.py) tests all 512 nine-bit words (396 accept) and the necessary score differences for 19,683 multiplicity vectors with entries from one through three. For 39 vectors the selected inequalities give a gap of exactly two. The unlimited-multiplicity result uses the proof above. The script also tests 442,880 words modulo anchor symmetry at $`n\in\{4,5,8,10\}`$ and 2,250 coefficient examples through $n=1024$, of which 1,167 use the shifted pairs.

The two Lean files import the same modules. Both passed with `--trust=0` and warnings as errors in [the first environment](span.md#replay-from-the-repository-root) and again using an existing Lean 4.19.0 setup pinned to [Mathlib c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). Each of the five displayed declarations uses only `propext`, `Classical.choice` and `Quot.sound`. With that second setup already built, replay from the repository root as follows.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity"
python3 -B "$ticket/span.py"
python3 -B "$ticket/obstruction.py"
cd ../math
for file in Span Obstruction; do
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file.lean"
done
```
