# A short common list of third-label functions cannot certify all matchings

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author barrier in [the direct edge problem](order.md#1-prices-and-contacts). This tests one proposed extension of [the fixed split](split.md) and [the sparse exceptions](exceptions.md), without making any split. It applies already to one copy per sign and arbitrary locations of the opposite pairs.

Use a polytope $R$ on the physical edges. Denote a point's triangle reading by $`q(ijk)=q_{ij}+q_{ik}+q_{jk}`$ and the maximum by $`h_{ijk}`$. Make two hypotheses.

1. For every matching $P$ covering all but at most one label, some $`q^P\in R`$ attains the maximum on **every** triple containing a matched edge.
2. There is one vector $`u_i\in\mathbb R^d`$ per label, with $`l(u_i)=1`$ for one common linear functional $l$. For every $P$ as above, at the same point there are linear forms $`f_{ij}=f_{ji}`$, allowed to depend on $P$, with
```math
         h_{ijk}-q^P(ijk)
              = f_{ij}(u_k)+f_{jk}(u_i)+f_{ik}(u_j),\qquad
                     f_{ij}(u_k)\ge0 .                               \qquad (1)
```
Both requirements in (1) are only on physically distinct $`i,j,k`$. In particular there need be no nonnegative extension to repeated labels. A constant coordinate can be appended at a cost of one in $d$.

**Theorem.** If $`N\ge20d^3+10`$, some such point attains every pure maximum on its matched labels. In particular

```math
                         H(R)\ge \binom{N-1}3 .
```

Use a different free bit at each label to count these contacts. The conclusion is also valid with the second hypothesis imposed just on the single matching selected in the proof from the feature vectors alone.

For example a proposed lift might certify every pure upper bound by three lists of inequality slacks, charging each pair in the triangle and using the third label only through the same $d$ nonnegative multiplier functions. This would give (1) by fixing a preimage of $`q^P`$, even with arbitrary hidden variables. With one inequality per pair and function, plus a possible constant, this design would charge order $`N^2d`$ inequalities. It needs $`d=\Omega(N^{1/3})`$ to avoid the theorem. The dimension conclusion assumes neither a given number of inequalities nor nonnegative coefficients of the forms on the entire vector space. A lift of size $`O(N^2\log N)`$ need not admit (1).

## 1. Pure heights are forced

For disjoint pairs $`a=ij,b=kt`$ put

```math
          D_{ab}=(h_{ijk}+h_{ijt}-h_{ikt}-h_{jkt})/2.
```

At a matching using both, this is $`q^P_{ij}-q^P_{kt}`$. Thus $D$ is antisymmetric and $`D_{ab}+D_{bc}=D_{ac}`$ for three mutually disjoint pairs. Each such set extends to a matching as required. There is an edge array $p$ with $`p_a-p_b=D_{ab}`$ on disjoint pairs. Fix a reference pair $o$ and set $`p_a=D_{ac}+D_{co}`$ with any $c$ disjoint from $a,o$. To compare two choices, use another pair disjoint from all four and the displayed identity. The desired difference follows using the same $c$ for $a,b$.

The residual heights $`h_{ijk}-p(ijk)`$ now have zero differences $D$. On four labels the three partitions into pairs imply all four residual heights are the same, by adding the equalities in pairs. Single-label substitutions connect all triples. Absorb the resulting constant into the edge array by adding a third of it everywhere.

Thus the pure deficits are triangle sums of $`s=p-q^P`$. All matched edges have the same entry $`-c`$, by the same differences. With $`i'`$ denoting a mate,

```math
              s_{ij}+s_{i'j}=c \quad (j\ne i,i').                    \qquad (2)
```

The scalar can depend on $P$. On three matched pairs the sum of the eight triangle deficits selecting one endpoint of each equals $`12c`$. Since all deficits are nonnegative, **it suffices to force $c=0$**.

## 2. A skew form from the off-diagonal conditions

We select labels using only the vectors. First arrange six disjoint bases of a common remaining span $V$. Greedily take bases of the current span from the available labels until six are available, or the unused labels fail to span. In the latter case discard at most five bases and restart at lower dimension. This costs at most $`5d^2`$ labels. The abundance assumption and $`l(u_i)=1`$ ensure success. Keep the labels outside the six bases as a pool. In particular they lie in $V$. All subsequent forms can be restricted to $V$.

Assume (1) for a matching to be specified. Set $`g_{ij}=f_{ij}-s_{ij}l`$. The cyclic sum of the $g$ evaluations on any distinct triple is zero. On the pool this implies

```math
      g_{ij}(v)=F_i(u_j,v)+F_j(u_i,v)\qquad (i\ne j,\ v\in V)         \qquad (3)
```

for skew bilinear forms $`F_i`$. We supply the argument since the cyclic sums do not cover diagonal entries.

Use the first basis, with labels $b$. For each $i$ outside it define a bilinear form $`G_i`$ by $`G_i(v,u_b)=-g_{ib}(v)`$. The cyclic condition at $`i,j,b`$ gives (3) with $G$ in place of $F$, first on this basis and hence on all of $V$. Write $`S_i`$ for the symmetric part of $`G_i`$. The other cyclic conditions give

```math
             S_i(u_j,u_k)+S_j(u_i,u_k)+S_k(u_i,u_j)=0
```

on distinct labels outside the first basis. Use labels $j,k$ of the second and third bases respectively. This determines $`S_i`$ linearly in $`u_i`$ for every $i$ outside the first three bases. Write $`S_i(v,w)=T(u_i,v,w)`$ with $T$ trilinear. The last three bases show $T$ is symmetric in its last two slots and has zero cyclic sum everywhere, by multilinearity. Now put

```math
          F_i(v,w)=G_i(v,w)-S_i(v,w)
                     +\frac{T(v,u_i,w)-T(w,u_i,v)}{3}.
```

These forms are skew. The last terms for two labels $`i,j`$ in (3) sum to $`-T(v,u_i,u_j)`$, exactly the sum of the removed symmetric contributions. This proves (3) throughout the pool.

## 3. Symmetry at the matched labels

Use only matched labels inside the pool whose mates also lie there. On any tight triple each of its three terms in (1) is zero. For the matched pair $`i,i'`$, this gives $`f_{ii'}=0`$ on $V$ by testing the first of the six bases outside the pool. Define

```math
      H_i(v)=F_i(u_{i'},v),\qquad
      z_i=(u_i,u_i\wedge u_{i'}),\qquad \bar v=(v,0).
```

The vectors $`z_i`$ are in $`Z=V\oplus\bigwedge^2 V`$. Here a skew form acts on $`v\wedge w`$ by evaluation on $`v,w`$. Equation (3) and the matched pair value give

```math
       H_i+H_{i'}=c l,\qquad H_i(u_{i'})=0,\qquad H_i(u_i)=c .         \qquad (4)
```

For two nonmates $i,j$, evaluate $`f_{ij}`$ at $`u_{i'}`$ and $`u_{j'}`$. Both values are zero. Subtracting and using skew symmetry gives

```math
       H_i(u_j)+F_i(u_j,u_{j'})
                    = H_j(u_i)+F_j(u_i,u_{i'}).                      \qquad (5)
```

This also holds for mates, with both sides $c$ by (4).

Define $`A_i(v,\xi)=H_i(v)+F_i(\xi)`$ on $Z$. Equation (5) says $`A_i(z_j)=A_j(z_i)`$. Consequently there is a symmetric bilinear form $B$ on $`\mathrm{span}\{z_i\}`$ with $`B(z_i,z)=A_i(z)`$ there. Indeed a relation on the first arguments evaluates to zero against every second generator by symmetry. Extend $B$ arbitrarily as a symmetric form on $Z$. We will use $`B(z_i,\bar v)=H_i(v)`$ **only when** $`\bar v`$ belongs to the original span.

## 4. Choosing disjoint pairs before any forms are given

For any fixed vectors indexed by ordered pairs in a pool, repeatedly select one outside the span already selected and remove both its labels. Stop when all vectors on remaining distinct labels belong to the span. This uses at most the ambient dimension in pairs, with no assumptions on the vectors. At each stage include all pairs selected in the actual matching. They persist through the later stages.

1. Apply this rule to $`u_i+u_j`$ in $V$. For every remaining label $i$, $`\bar u_i`$ belongs to the span in section 3 because $`z_j+z_{j'}=\overline{u_j+u_{j'}}`$ for selected pairs and any vector on three remaining labels is half the sum of two pair sums minus half the third.
2. Apply the rule on the remaining labels to the ordered tensors
```math
           (u_i,u_i\wedge u_j)\otimes\bar u_j\quad\text{in }Z\otimes\bar V .
```
Every selected tensor evaluates to zero under $B$, since the actual mates have $`H_i(u_j)=0`$ and section 3 applies by stage 1. Thus $B$ is zero on all these tensors of distinct remaining labels, irrespective of their future matching.
3. Apply the first rule again to pair sums among the survivors. Take a surviving label $a$ and match it to another survivor. Extend everything to a matching of all but at most one physical label.

These choices precede all uses of (1). They are possible since after the basis discards they use at most $`2d+d(d+\binom d2)`$ pairs before the last choice, with more than three labels left.

By stage 3, $`u_a`$ is a linear combination of the sums chosen in that stage. This writes it as a linear combination of vectors on labels different from $a$ that were present after stage 2. Stage 2 with second label $a$, followed by linearity in the first, gives

```math
            B(\bar u_a,\bar u_a)=0 ,
```

since $`u_a\wedge u_a=0`$. But on every stage 3 pair $`i,i'`$ we have

```math
           B(\overline{u_i+u_{i'}},\bar u_a)
                      =(H_i+H_{i'})(u_a)=c .
```

The coefficients of the combination of sums add to $`1/2`$ by applying $l$. Hence the same diagonal value is $`c/2`$, as needed. This proves the theorem.

In particular the exact table that is zero on triples containing a matched edge and one elsewhere also needs $`d=\Omega(N^{1/3})`$ in (1). Take $`s_{ij}=1/3-\mathbf 1_{\{ij\in P\}}`$ in the argument. Then $`c=2/3`$ for every matching. The theorem for a general body also allowed these positive entries to change. It does not apply to unrestricted factors using all three labels jointly, different feature spaces for different pairs, or designs in which the winner changes within the tight simplex.
