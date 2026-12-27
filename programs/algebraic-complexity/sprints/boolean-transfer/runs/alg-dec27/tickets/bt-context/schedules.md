# Why merging equal restrictions still costs exponentially many gates

The [two-bank example and split and join rules](proof.md) at `1189897e9d8c1f29aee0ac37f2553ba099d65e91` give a stronger comparison than counting the original requests. **Even the best choice of extra splits on that presentation cannot make storing every distinct row cheap.**

## Model and statement

Fix the same source DAG for each odd $n\ge3$. Allow any schedule from the proof, including splitting at sums, fixing variables outside the immediate overlap, and choosing different orders at different states. Call a circuit a table for the schedule if, for each reached $(v,S)$, every distinct function $`F_v|_{S=\alpha}`$ occurs on some wire. As before, regard a row as a function on the common cube, ignoring assigned variables. Equal functions may use the same wire anywhere. Count binary gates and allow free inputs, constants and fan-out. We do not even require disjoint products in the table circuit for the lower bound.

Write $m=(n+1)/2$ and $k=\lceil m^2/n\rceil$. For **every** such schedule some one state has at least

```math
 2^k-1 \quad\text{distinct rows other than inputs and constants.}
```

Thus the table requires at least that many gates. In contrast, the linear combinations in the proof recover the same root with $O(n^3)$ disjoint-product gates. The difference is the requirement to provide every row as an individual wire. Equality tests, free routing and changing where to split do not remove that requirement.

## Proof

Follow one path in the schedule from the root down the $X$ branch to $H$. At each split stay at the same gate with one more bit fixed. At joins take these edges.

1. From $U_n$ take the product $x_n T_{n-1}$ and then $T_{n-1}$.
2. From each $T_i$ for $1\le i\le n-1$ take $x_i U_i$, then $U_i$, then $x_i T_{i-1}$ and $T_{i-1}$.
3. From $T_0=tH$ take $H$.

Every visited gate contains the whole scope of $H$, so a fixed bit of $X,Y,Z$ stays fixed. Joining the update products requires fixing the corresponding $x_i$. In particular all of $X$ is fixed on arrival at $H$. The number of fixed vertex bits starts at zero and increases in steps of at most one.

For **each gate on this path** and any matching index $j$, there is a restriction of just the selectors and $t$ giving $P_j$, with all vertex bits left free. At the root use $X=0$, $Y=e_j$, $t=1$. For any register, for $H$ and for $tH$, the same setting works since the $X$ updates are identities. At $x_i T_{i-1}$ take $X=e_i$, $Y=e_i+e_j$, $t=1$. At $x_i U_i$ take the same banks and $t=0$. In both cases earlier updates are identities, $H=P_j$ and the multiplying selector is one. All bank sums here are over $`\mathbb F_2`$.

**Case 1.** A state on the path has exactly $m$ vertex bits fixed. Among the $m^2$ pairs crossing that cut, some matching contains at least $k$. Use the restriction just proved for that gate and matching. Keep $k$ such edges and set both endpoints of every other edge of that matching to zero. These settings restrict some rows and some columns of the truth table. The surviving rows, indexed by the subset $D$ of crossing edges whose fixed-side endpoint is one, are

```math
 \prod_{e\in D}(1+z_{b(e)}),
```

where $b(e)$ is the free-side endpoint. The rows differ already on singleton inputs. Each nonempty $D$ gives a nonconstant function equal to one on the zero input. No constant or input wire can restrict to that function. Thus at least $2^k-1$ distinct non-input rows were required before restriction.

**Case 2.** Fewer than $m$ vertex bits are fixed on reaching $H$. Set every bit of $Y$ and the fixed vertex bits to zero, varying all of $X$ on the row side. Each perfect matching still has an edge with both endpoints free, because each fixed vertex can touch only one of its $m$ edges. Its quadratic monomial occurs in the restricted $P_i$ and in no other matching polynomial. The resulting subset sums therefore give $2^n$ distinct rows, each nonzero sum of degree at least two. Multilinearity makes these degree and distinctness tests valid on the cube. This gives at least $2^n-1\ge 2^k-1$ non-input rows.

Each such row needs the output of a binary gate. This proves the claim even with sharing across states. The splitting rules are essential. The argument does not charge a procedure that can skip successor states, answer just some assignments or retain linear combinations instead of separate outputs. Allowing a different source circuit also destroys the separation, since the compiled disjoint-product circuit can join at empty sets throughout.

## Small complete check

For $n=3$ the [replay](replay.py) minimizes the peak number of distinct non-input rows over all legal schedules starting at the source root. Let $h(v,S)$ count them using full truth tables. For a leaf return zero. Otherwise take the minimum of the following available continuation costs.

* For each allowed split, use the successor's optimum.
* For an allowed join, use the larger of the two child optima.

Return the maximum of this minimum and $h(v,S)$. This recurrence is exact for the peak because the state graph is acyclic and one minimizing rule per state serves all users. It does not compute the total gate optimum. The $42{,}051$ reachable states give peak **7** against the general lower bound **3**. No tight exponent is asserted.
