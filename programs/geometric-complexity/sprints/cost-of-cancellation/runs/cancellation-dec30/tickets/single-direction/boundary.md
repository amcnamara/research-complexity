# A middle winner across the entire dividing slice

Use the [two-payment face](../finite-diameter/example.md) at `6f1ef588c3cd80fb4a1dee7e9e9d72e1b6391693`. With two selectors, two left labels and two right labels, put $L=127/128$, $A=L/2$, $P=5$. All four edge weights are $L$. At the first selector the two diagonal edges pay $y$ and $A+x$ to their respective left ends and the remainders to the right. The two cross edges pay the label in the second diagonal pair. At the other selector every edge pays its right end. The full rectangle is

```math
 w(x,y)=w_0+x d+y e,\qquad -A\le x\le A,\quad 0\le y\le L .
```

These three generating prices or directions are independent by their penalty and two different payment coordinates. Use dual coordinates $(c,t,u)$ for visible points, with evaluation $c+tx+uy$. Let $\ell,a,b$ have evaluations $1,x,y-A$ respectively. The old axial vector $d/2$ evaluates to $x$ since $`d\cdot w_0=d\cdot e=0`$ and $d\cdot d=2$. Take $a=d/2$ in the price span. Both $\ell$ and $b$ are perpendicular to $a$.

## What survives a change of rows

In [the balance identity (7)](../finite-diameter/balance.md) one fixes the row vectors. For each group the projected imbalance is the difference between the projected decomposition and its designated multiple of the row price. The total lifted vectors must agree. The sum of the ordinary target supports on all decomposition pieces is at most the box radius times the sum of the projected imbalance one-norms, and this condition is sufficient. On this rectangle the earlier example sends half of each of two virtual vectors to each of two groups. The reward is $L$ and the imbalances are $\pm\varepsilon d$. The prescribed rows force projected Euclidean diameter at least $L/(\sqrt{2}\varepsilon)$, attained by the segment with endpoints $\pm(A/\varepsilon)a$. Yet after changing rows the rectangle admits width four and zero addition by bilinear interpolation of the four corner slacks. This is why a large ratio for one encoding alone fails to establish a loss after redesign.

Here the [reduction](ends.md) does not require a limiting row span or a bound on those ratios. We test its more delicate issue by changing the additions.

## Both bounded ends can miss all tied optimizers

For $K\to\infty$ set $`v_K=Ka+\theta\ell`$ and use the convex hull of

```math
 v_K,\quad v_K+b,\quad -v_K,\quad 2L\ell ,
 \qquad \theta=0\ \text{or}\ \sqrt K .
```

The distance to the line through $`v_K`$ and zero stays bounded. Rank eight suffices on any net. Use the four ordinary corner factors and four more row entries giving the support minus each of the four evaluations. The four added column entries are fixed convex weights for the translation. In particular every losing translation is included.

For $\theta=0$ the entire slice $x=0$ chooses the fourth label uniquely. From both ends it is at unbounded depth. At each fixed $x\gt0$ only the first two can win eventually, and at each fixed $x\lt0$ only the third. Translating the end clusters by $`\mp v_K`$ leaves

```math
 Q_+=[0,b],\qquad Q_-=\{0\},\qquad
 h_{Q_+}=\max(0,y-A),\qquad h_{Q_-}=0 .
```

With $\theta=\sqrt K$ the middle band shifts to surround $x=-1/\sqrt K$. Now the first cluster wins at $x=0$ for large $K$, even though the limiting axis and translated clusters are unchanged. If the extreme of the first cluster is the second label, translating that cluster once more by $b$ gives the convention above.

Taking the convex hull of just the two translated clusters with a large finite separation cannot make the first branch win on all $x\gt0$ and the second on all $x\lt0$. Continuity would force their translated supports to agree at every $x=0$. Their difference there has a kink at $y=A$ that no affine translation cancels. This refutes that particular way to combine them.

## Outer polytopes with real slack on the opposite side

Let $C$ be the centered target in these three coordinates. Set $M$ to one plus the largest sum of ordinary corner slacks of any word. Define $`T_0`$ by four upper bounds of zero on corner evaluations and the lower bound $-M$ on their sum. It contains $C$ and is bounded by the spanning corner evaluations. Its support vanishes throughout the rectangle by corner interpolation and $0\in C$. Use

```math
 T_+=T_0+[0,b]+[-a,0],\qquad T_-=T_0+[0,a] .
```

Their respective excesses over the local additions are $\max(0,-x)$ and $\max(0,x)$. Both can be strictly loose off their own sides. The two branches of [equation (7)](ends.md) give

```math
 Q=T_0+[0,b]+[-a,a],\qquad T=T_0+T_0+[0,b]+[-a,a] .
```

Now both branches win throughout $x=0$, even at the kink. Each copy of $`T_0`$ costs five inequalities and each of the three segments costs two, for width $16\le 2\cdot8+2$. At each visible sum choose one decomposition into a word point, a point of $`T_0`$, a multiple of $b$ in its segment and $sa$ with $-1\le s\le1$. Use the word and the chosen point in the two copies of $`T_0`$ and split $s$ into its positive part minus its negative part. For either base point the column is the four corner slacks and the remaining slack of the cut. The row is the four interpolation weights followed by zero. For a segment $[0,v]$ at fraction $u$, use the column $(1-u,u)$ and row $(\max(0,w\cdot v),\max(0,-w\cdot v))$. The resulting column remains fixed even when every axial translation ties.

## Reproduction and coverage

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/single-direction
python3 -B "$d/rectangle.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ends.lean")
```

[Exact arithmetic](rectangle.py) tested all 64 words. For each of $K=256,16384$ it checked 170 distinct sums against 21 prices at fixed axis and 24 prices at tilted axis. For the combined table it checked 2,868 distinct visible sums against 25 prices, with 173 zero and 71,527 positive entries. In 192 cases an alternative decomposition gave a different candidate column and the replay retained the first. These are finite checks, including interior translations. The arguments above cover the whole face. The face is an adverse test for the proof, and supplies no bound for the rest of the box.

[Lean 4.19.0](Ends.lean) checked `sameContact` for the row-support compression, `exclude` for the depth threshold in (3), `oneCut` for (6), `deficit` for (8) and `commonColumns` for the functional identity using fixed columns and dual equations on both sides. Each `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`. The geometric premises, existence of limiting rows and columns, projection and duality, the power law and the example remain written mathematics.
