# Independent check of the adjacent-budget reduction

Work on the full Boolean cube with one increasing bit. Size counts all binary AND and OR gates and every unary NOT, even on inputs. Constants, inputs, wires, reuse and depth are free. Write $`S_j`$ for minimum total size at an allowance of $j$ NOTs. All choices are nonuniform.

## Two ways to resolve inconsistent inputs

Fix any size $s$ source on $n$ bits with exactly $`k+d`$ NOTs. Cut the outputs of the first $k$ NOTs in topological order and use independent inputs $`y_i`$ in their place at **all** uses. Keep their incoming wires $`G_i(x,y_{\lt i})`$. These are positive in the enlarged inputs. Write $Y$ for the residual output, which can decrease away from the realized histories. Consider

```math
C=\bigvee_{i=1}^k(G_i\land y_i),\qquad
D=\bigwedge_{i=1}^k(G_i\lor y_i).
```

A conflict raises $C$. An omitted pair, with neither wire true, lowers $D$. These two tests are increasing. At $`C=0,D=1`$, every proposed output is the complement of the corresponding guard. Topological induction identifies the unique genuine history at each $x$ and gives $`Y=f(x)`$ there.

Either of the following is a single total increasing extension. Make the choice once, independently of the receiver budget.

```math
H_+=C\lor(D\land Y),\qquad H_-=D\land(C\lor Y).
```

A fall in the first requires $`C=0`$ at the upper point and $`D=1`$ at the lower. A fall in the second requires $`D=1`$ at the lower and $`C=0`$ at the upper. In each case both points are genuine, contrary to monotonicity of $f$. The two choices disagree when there are both errors. For $`k=0`$ simply use $`H=f`$.

Retaining the cut DAG costs $`s-k`$. For positive $k$ each test costs $`2k-1`$ binary gates, followed by two binary gates. Thus $`S_d(H)\le s+3k`$ on exactly $`n+k`$ input coordinates. For any $`j\ge0`$ compute all true prefix outputs once, using their original ancestor DAG. This uses the $k$ prefix NOTs and at most the $`s-k-d`$ original binary gates. Connect these and $x$ to any optimal $j$-budget implementation of the same $H$. Its independent input behavior includes these words. This gives

```math
S_{k+j}(f)\le s-d+S_j(H).
```

There are no charges per consumer or for selecting among receivers. The argument includes $`d=0`$, dead gates and overlapping ancestry. It makes no assumption about how a new circuit realizes $H$.

### Why there are just two rules on these three bits

Require a fixed Boolean function of $`(C,D,Y)`$ that copies $Y$ on genuine words and works for every source. In particular, set the first two guards to constants one and zero. Then $`(C,D)=(y_1,y_2)`$. An additional raw bit taking values zero and one lets us test **every** ordered pair of these states with arbitrary specified suffix answers, subject only to ordered answers when both states are genuine. Complete the values on the genuine line to any increasing pair extending the specifications and fill the remaining entries freely. An unrestricted finite Boolean suffix realizes this table. This test uses the universal range of $d$.

Every rule must return zero at $`(0,0)`$ by comparison with a genuine zero above it. At $`(1,1)`$ it must return one by comparison with a genuine one below it. At $`(1,0)`$ compare two such states with either ordering of residual answers. The output must be independent of the residual. This leaves exactly the two rules above. [Rules.lean](Rules.lean) verifies necessity and sufficiency of these rules for the ordered pairs. Rules that also inspect the individual guards may make other choices.

[adverse.py](adverse.py) checks a reconvergent circuit with raw bits $`x,z`$ and the cut variables $`u,v`$.

```math
u=\neg x,\qquad v=\neg(u\lor z),\qquad
Y=(z\lor v)\land\neg((u\land z)\lor(x\land u\land v)).
```

The ten-gate source computes $x$. On independent inputs in order $`(x,z,u,v)`$, $`D\land Y`$ falls from $1001$ to $1011$. The rule $`C\lor Y`$ falls from $0100$ to $0110$. Both errors occur at $0101$. The script also exhausts two cuts with one and two raw bits, arbitrary increasing guard truth tables and an arbitrary suffix increasing on the genuine graph. For distinct ordered words the two suffix entries can be completed independently off the graph. This checks 3,456 and 2,949,120 completions respectively through their two-point projections. Exactly two of the 64 rules copying the genuine answer survive.

## A finite bound at every padded length

Let $`L(N)`$ be the greatest positive size of an increasing bit on exactly $N$ inputs satisfying $`S_1\le N`$. Constants ensure nonemptiness. The set of functions at fixed length is finite, and positive circuits exist by taking the upward closure of true words. Set $`L(0)=0`$. Adding ignored inputs preserves every minimum exactly. In one direction reuse the circuit. In the other set the added inputs to zero in any redesign.

A connected output cone with $b$ binary gates and $t$ unary gates has at most $`b+1`$ input or constant nodes. Its $`2b+t`$ incoming arcs must connect the nodes, even when some arcs are parallel. Prune unused gates before applying the count. Outside raw coordinates can be fixed and restored for free. Hence when $`S_q\le s`$, all positive costs are bounded by the maximum over up to $`s+1`$ raw bits, independently of $q$. Thus the nonempty integer ranges defining $`W(s)`$ and $`A(s)`$ have maxima even over all lengths.

The following estimates directly connect those maxima to the exact-length question.

```math
W(s)=\max\{s,L(s)\},\qquad
W(s)\le A(s)\le s+L(N)\quad(N\ge4s).
```

* The conjunction of $`s+1`$ inputs has positive cost $s$ by the same cone count. Every candidate for $`L(s)`$ is eligible for $`W(s)`$. In the other direction, a positive implementation of size at most $s$ suffices whenever available. Otherwise a one-NOT source of size at most $s$ has at most $`s-1`$ binary gates and can be put on $s$ inputs.
* Choose $`q=1`$ for the first inequality. For the second, take a size at most $s$ source at budget $`q\ge1`$. If after pruning it uses fewer than $q$ NOTs it already meets the target. This includes $`q\gt s`$ and $`s=0`$. Otherwise it uses exactly $q$ NOTs and has at most $`s-q+1`$ raw inputs after compression. Apply the extension with $`k=q-1,d=1`$. It needs at most $s$ input coordinates and at most $`s+3(q-1)\le4s-3`$ gates. Pad to **any** $`N\ge4s`$. Recovery costs at most $`s-1+L(N)`$ on the original inputs.

Setting $`N=4s`$ proves the requested bound because $`L(4s)\le W(4s)`$. The argument uses a single reduction and does not iterate a polynomial loss.

## Separate quantifiers for upper and lower bounds

Round the fixed source exponent up to an integer $`u\ge1`$. Write $`p(n)=4n^u`$. If $`F(n)=A(n^u)`$, or if $`F(n)`$ is the adjacent cost of any one family with eventual source size at most $`n^u`$, the finite bound gives

```math
F(n)\le n^u+L(N)\qquad(n\text{ sufficiently large},\ N\ge p(n)).
```

This is `Step` in [Padding.lean](Padding.lean). For $`n\ge4`$ and $`N\le p(n+1)`$, we have $`N\le n^{2u+1}`$ by $`n+1\le n^2`$. For every nonnegative integer $b$ this gives

```math
n^u+N^b\le n^{e(u,b)},\qquad e(u,b)=1+\max\{u,(2u+1)b\}.
```

**Uniform upper bound.** Absorb a fixed polynomial for $`L(N)`$ into $`N^b`$ eventually. Take $`N=p(n)`$ and $`F(n)=A(n^u)`$. The displayed exponent and the threshold are independent of the budget and function. The converse takes source exponent one and budget one.

**One fixed family for either lower bound.** At every length $N$ choose the lexicographically first truth table attaining $`L(N)`$. This defines a single nonuniform family, independent of $b$, with $`S_1\le N`$. If $`F(n)\gt n^{e(u,b)}`$ at a sufficiently large $n$, then $`L(N)\gt N^b`$ throughout $`p(n)\le N\lt p(n+1)`$.

* Infinitely many such $n$ give unbounded lengths already at the left endpoints. This allows arbitrarily sparse hard lengths.
* If the source inequality holds eventually for the given exponent, those intervals cover every length from one threshold onward. The threshold may depend on $b$. No gap between padded lengths remains.

The conclusions for integer powers imply the same statements for fixed real powers by rounding up. These are existence implications. No efficient method for finding the maximizing tables is needed.

## Replay

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent
python3 -B "$d/adverse.py"
for f in Rules.lean Padding.lean
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f") || exit 1
done
```

The two files check the Boolean correction criterion and the arithmetic implication from `Step`, including interval coverage and both orders of length quantifiers. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. These checks leave the DAG and maximum arguments above as hand proofs.
