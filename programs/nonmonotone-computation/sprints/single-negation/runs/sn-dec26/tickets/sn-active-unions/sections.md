# Using the OR sections on enlarged inputs

Here is a second sufficient condition for [the active comparison (1)](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md#the-active-comparison). It concerns **maximal active negatives**, while (3) concerns extensions of minimal positives.

Fix an integer $`0\le d\le k`$ and a set $S$ of $`k-d`$ left positions. For each exact left set $p$ choose a set $`B_p`$ of right labels such that $`K(p,q)=[q\cap B_p\ne\varnothing]`$ for all exact $q$. These fixed sets specify wires. Define the positive bit

```math
 R_S(X,Y)= A(X\cup S,Y)\lor
  \bigvee_{\substack{u\subseteq [m]\setminus S\\ |u|=d}}
  \big([u\subseteq X]\land[Y\cap B_{S\cup u}\ne\varnothing]\big).
 \qquad (14)
```

One may also use the transposed test with right positions, using the other OR sections. On $D=1$ we have

```math
 R_S(X,Y)=A(X\cup S,Y)\lor f(X,Y). \qquad (15)
```

Only the case $`A(X\cup S,Y)=0`$ needs proof. Both words are then active, with the same answer since they are comparable and both $f$ and $G$ are increasing. There is some eligible $`u\subseteq X`$ since $`|X|\ge k`$. For each such $u$ the right hit in (14) is equivalent to acceptance of **some** $k$-subset of $Y$ with left set $`S\cup u`$. A hit can be filled to size $k$ inside $Y$. All exact pairs under the enlarged word have its answer by (2), proving (15). This use of the section avoids enumerating the entire other layer. The bit $`G(X\cup S,Y)`$ alone would have the opposite polarity on active words.

Choose a list of these tests, allowing the side and $d$ to vary. Then $`D\land\bigwedge_S R_S`$ computes $f$ **if and only if** every maximal active negative contains a listed $S$ on its specified side. Indeed an active negative survives a shift with $A$ still zero exactly when the shift gives another active negative, by positivity of $G$. At a maximal one this requires containment. Conversely every active negative extends to a maximal one and any shift contained there keeps $A$ zero at the smaller word. Equation (15) proves the claim, with empty conjunction one. Maximality here is in the product order on the active negatives.

Charge an independent copy of $A$ per test and implement the disjunctions by binary gates, including the right hits. Total price is at most

```math
 O\left(mk+\sum_S\left(a+1+(m+d+1)\binom{m-k+d}{d}\right)\right). \qquad (16)
```

Thus a constant bound on $d$ and a polynomial list suffice. Equivalently up to polynomial factors, a distribution on such shifts can give every maximal negative containment probability at least inverse polynomial $`\delta`$. Take $`\lceil(2m\ln 2+1)/\delta\rceil`$ independent samples. The probability of missing any of at most $`2^{2m}`$ words is at most $`e^{-1}`$. The converse uses the uniform distribution on a nonempty list. With no active negatives the empty list works.

[Earlier projection tests](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-labels/projection.md#what-may-be-projected) must preserve a hit for every enabled partner in a specified family to remain sound for the unmasked query. Here a test may accept at any word moved into $A$ by its shift. Containment is required only for **one** test per maximal negative, and only to force a rejection.

## Neither bounded condition implies the other

On each side let $`h_Z`$ indicate at least one good position, let $`h=h_X\lor h_Y`$ and let $G$ require at least $k$ bad positions on each side. In both controls $K=h$ at exact pairs, with a constant true section implemented by all positions. Prices are $O(mk)$ by binary prefix thresholds.

* **One shift suffices with unbounded insertion width.** Take $m=2k$ with $k$ good and $k$ bad positions per side. Set $`A=D\land h\land G`$. Then $`f=D\land h`$ and the only active negative consists of all bad labels on both sides. Use the single left set of all bad labels with $d=0$. Yet at the pair of all good sets every insertion of fewer than $2k$ labels leaves $A=0$. Taking the all-bad word for $W$ in (6) rules out success of the guard states at any such width. Exactly $2k$ words suffice in (3), by omitting one bad label at a time.
* **One guard-zero word suffices with exponentially many shifts required.** Take $m=3k$ with $k$ good and $2k$ bad per side. Write $`l=\lfloor k/2\rfloor`$ and use
  $`A=D\land\bigvee_{Z\in\{X,Y\}}([|Z|\gt k+l]\lor(h_Z\land[|Z|\gt k]))`$.
  Within $D$ the answer is $h$ or either size above $`k+l`$, since $G$ with a good hit forces surplus on the hit side. For any accepted exact pair one side has a good hit and is frozen on all $A$-zero extensions. Allow everything on the other side to obtain (3) with one word. The maximal active negatives are precisely the pairs of bad $`(k+l)`$-sets. Choose a pair uniformly. A fixed shift in either orientation with $`d\le c\le k`$ hits with probability at most $`((k+l)/(2k))^{k-c}\le(3/4)^{k-c}`$ by sampling without replacement. Hence (15) requires at least $`(4/3)^{k-c}`$ shifts in the conjunction.

Both total answers are small. These lower bounds concern only the stated constructions. [controls.py](controls.py) checks (15) in both orientations for all 50 relations with both OR section properties at $m=3,k=2$, for the mask of mixed words and its enlargement by all strict upper words inside $D$.
