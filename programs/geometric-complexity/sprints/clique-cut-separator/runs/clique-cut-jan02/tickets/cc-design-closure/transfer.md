# Recovering a deletion rule inside the positive slice

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [scalar test](switches.md) · [Lean steps](Disclosure.lean) · [exact checks](switches.py)

**Claim.** On a subfamily of the [positive fixed-singleton images](../../reports/2027-01-02-proper.md), a single safe symmetric update already gives a safe symmetric update for the original arbitrary genuine pair array. The implication iterates to every depth before stopping. It permits nonlinear real rules and any number of states. No conditional state has to be genuine. The first transition is obtained by polynomially many affine operations and a common scaling. A functional rule must therefore supply much more than a law on all the proper subsets of positions.

Use the [parent implication and notation](frames.md#parent-implication). At each node require (1) there and cut safety of every positive child. This includes a shared proof that establishes safety by induction. Splitting is allowed when the aggregated children for each reveal satisfy (1). All calculations with children in this note use those averages. For multiple levels one can pool a mixture of expandable states again. For a label $i$, average their children with weights proportional to the mixture weights times their respective $`h_i`$. Singleton equations, common triples and safety are preserved by linearity. Apply this through any common guaranteed depth. A proof with different early terminals need only obey the result through the transitions it supplies.

## Grouped images

Fix the [proper report](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc`. Temporarily denote its old mask size by $n_0$, with $`3n_0`$ data labels, $`m=3n_0+2`$ mate pairs and large mask size $R=2m$. Its old inputs here are genuine mixtures with one option per group of a partition of some data labels into $`n_0`$ groups. Unused data never occur. Include the two controls as two more singleton groups. There are at least four groups. For each option $a$ write $`a^+,a^-`$ for the distinguished endpoint and its mate. A transversal includes all markers, no filler and endpoint $`a^+`$ exactly when $`x_a=1`$, taking the mate otherwise. Fix unused bits to zero.

At the root and after every prefix, evaluate the loss after reinserting all previously deleted labels. Its restriction to transversals is a multilinear quadratic

```math
 P(x)=M-\sum_a b_a x_a+\sum_{a\lt j} y_{aj}x_a x_j .                   \qquad (1)
```

At the root the report's equation (1) gives the expectation of $`g(\sum_{a\text{ chosen}} x_a)`$ times $M$. Here $M$ is the old total mask mass times $E/A$ using the report's constants. Thus $b,y$ are the old singleton and pair masses with the same scaling, including the controls. We use the report's full affine map, including filler adjustments. This is one identity in the observed pairs, independent of any hidden law.

**Inherited restrictions.** Every positive node has $`P\ge0`$ and inherits every root zero, since the parent polynomial is the positive weighted average of the reinserted child polynomials. The following readings suffice.

* Selecting one full group, optionally together with any part of one other group, gives zero.
* Write $u,v$ for the two controls. The readings at $u,v,uv$ give $`b_u=b_v=y_{uv}=M`$. Throughout, a list as an argument selects just those options.
* For data $a$, the readings at $ua,va$ give $`y_{ua}=y_{va}=b_a`$. Now $`P(uva)=b_a`$ and $`P(a)=M-b_a`$. For distinct data $a,j$, $`P(uaj)=y_{aj}`$, which is zero within a group.

Consequently $`0\le b_a\le M`$, $`y_{aj}\ge0`$, and for each group $G$ and option $`j\notin G`$,

```math
 \sum_{a\in G} b_a=M,\qquad \sum_{a\in G}y_{aj}=b_j .                 \qquad (2)
```

Use the readings on $G$ and $`G\cup\{j\}`$. A profile of mass zero vanishes identically. If $`b_a=M`$, then $`y_{aj}=b_j`$ outside its group by nonnegativity, the zero means of the other members and (2). No positivity of a covariance matrix or higher extension is used.

## Recovering a transition

Take a fresh data group, option $a$, and write $`P^+,P^-`$ for the reinserted polynomials after revealing $`a^+,a^-`$ respectively. Use zero polynomials on absent branches. Denote the **current physical** remaining singleton probabilities by $`h_+,h_-`$ for these labels. They differ from the extracted $b$.

1. **A minus reveal gives the zero polynomial.** At the empty selection the transversal contains the revealed mate. The loss is a nonnegative sum of pairs among the other labels after reinsertion of earlier labels. If a term were positive, select a whole group avoiding the group of $a$ and those of its two endpoints. This changes neither the hit nor that term, contradicting the inherited tie. Thus $`M^-=0`$. For a plus reveal use the same argument at selection $a$ alone. Adding another whole group is still a tie. Hence $`b^+_a=M^+`$.
2. **The mates reproduce the mixed difference.** For any option $j$ of another fresh group, including an untouched control, $`y_{aj}`$ equals the signed sum of physical pairs

```math
 z_{a^+j^+}-z_{a^+j^-}-z_{a^-j^+}+z_{a^-j^-}.
```

   No previously reinserted label occurs in these four entries. Form $`h_+y^+_{aj}+h_-y^-_{aj}`$. Entries incident to the label just reinserted reproduce the corresponding parent pairs by the singleton equation. The two occurrences of $`t_{a^+a^-j^+}`$ cancel by symmetry, as do those for $`j^-`$. Thus this sum equals $`y_{aj}`$, with **no** division by the number of remaining slots. Taking $j$ to be a control and then any fresh outside option gives

```math
 h_+ M^+=b_a,\qquad h_+ b^+_j=y_{aj}.                                \qquad (3)
```

3. **The safe child supplies the triple.** For $j,k$ in distinct other fresh groups,

```math
 h_+ y^+_{jk}= t_{a^+j^+k^+}.                                        \qquad (4)
```

   Indeed $`P^+(ajk)=y^+_{jk}`$ by (2), and $`P^+(aj)=P^+(ak)=0`$. In the hit sum at $ajk$ each pair lacking $`j^+`$ survives at $ak$ and hence vanishes. Similarly it must contain $`k^+`$. This proves (4) even for a zero extracted mass. With splitting, all the equalities are for the averaged child. Zeros pass separately to every positive summand by nonnegativity.

Divide the parent profile by $`M\gt0`$. For each $`b_a\gt0`$, (3) supplies a positive physical branch and a positive child profile. Restrict this profile to the other groups and divide by $`M^+`$. The resulting means are $`y_{aj}/b_a`$. Their pair entries multiplied by $`b_a/M`$ are exactly (4) divided by $M$, symmetric in all three options. The conditional profile is safe on every cut of the remaining options by (1), setting the removed group and controls to zero. Any zero pair coefficient survives as zero in every positive child, by the positive average and nonnegativity of each such coefficient. These arguments iterate with the same two controls. There is no assumption that two orders of reaching a longer prefix agree.

For a pure input the same proof works without allocating groups to unused options. Make each active datum a singleton group. To cover *all* its unused options at once one may partition them arbitrarily among the active groups, since each old mask still picks exactly one option in each group. This observation will also apply to inputs with several competing descriptions of their groups.

## Arbitrary original arrays by positions

Start with the [registered grid](../../../../MODEL.md) of size $r$ on $k=3r$ labels. Choose $`n_0=2r^2`$. Make $r$ groups each with $k$ options $`(p,i)`$, where $p$ is a position and $i$ an original label. Add $`n_0-r`$ deterministic singleton groups. They fit in $`3n_0`$ data labels. Leave unused labels at zero. For signed $Y$ write $`D_i=\sum_{j\ne i}Y_{ij}`$, $`H=2\sum_{i\lt j}Y_{ij}`$. Use these integer pair masses before the proper map.

| Entries | Mass |
|---|---|
| Two options with different positions and different labels | $`Y_{ij}`$ |
| Option $`(p,i)`$ and a deterministic label | $`D_i`$ |
| Two deterministic labels | $H$ |
| Others | Zero |

The resulting singleton masses are $`D_i`$ per option and $H$ per deterministic label, by summing the rows. Total mask mass is $H$. A genuine input gives these data by uniformly ordering each mask and multiplying its mass by $`r(r-1)`$. An original negative entry remains a negative entry. The cut taking every copy of the labels in $S$, without padding, has homogeneous loss

```math
 H-r\sum_{i\in S}D_i+r(r-1)Y(E(S)).
```

This is exactly $`r(r-1)`$ times the original homogeneous loss. The proper report then preserves violations and genuineness including zero. An old free corner imposes no condition on this composition. We need no converse for free inputs of the position map.

For positive original mass, ignore the deterministic groups and controls when reading (1). Unite the options of each original label across the remaining position groups, summing means and summing pairs between the corresponding unions. Repeated original labels across positions have zero joint coefficient, a property inherited at every child. With $s$ remaining position groups, (2) therefore gives normalized total $s$ and row sums $`(s-1)h_i`$ for the united profile. Any ordinary cut is read by selecting all its remaining copies. At the root the projection gives the original normalized array.

To reveal an original label $i$, choose among its positive options $a$ proportionally to $`b_a`$. Discard the used position and unite remaining labels in each child. All other copies of $i$ have zero mean there. By (3) the averaged singleton equation is exactly the required original one. By (4) the common triple for distinct labels $i,j,k$ is the sum of the physical triples of their plus endpoints in **distinct** positions divided by $M$. This is symmetric. Same-position pairs vanish by the group rules. Thus all positive reveals have safe children with a common triple. A pooled child remains expandable as explained above. This gives a projection of the whole recursion, with no claim that explicitly expanding the mixtures is cheap.

**Cost and limits.** Each input half maps separately by copying and summing, with $`O(w+\log r)`$ bits per nonzero field at the intermediate step. Here $w$ is the original width. This fits the intermediate width for sufficiently large $r$. For the next step use the [pinned unsigned construction](../../reports/2027-01-02-proper.md#physical-costs-and-verification) on both halves. Its linear combinations, center and all constants are computable in polynomial bit time. The intermediate and final label counts are $`O(r^2)`$, widths polynomial in $r$, directly by the model's integer powers. Conservatively for maximum width $W$ and largest label count $K$ one can form the two affine maps with $`O(K^4(W+\log K)^2)`$ schoolbook gates using nonnegative partial sums and separate signs. Add two bounds per original bit, at most four inequalities per AND, NOT equations and output identification. Coefficients are bounded integers and addresses have logarithmic length in that count. Thus a single restricted separator with those corner promises would transfer with polynomial overhead.

For a rule *outputting* the first tensor, its **unnormalized** original tensor in mask-mass units is given by sums of at most $`r^3`$ entries per triple and the constant multiplier $`A/[E r(r-1)]`$. Use $`M=EH/A`$ and original mass $`H/[r(r-1)]`$. Polynomially many rational outputs with a polynomial bit guarantee can be summed and scaled exactly in polynomial bit work, even multiplying all denominators. For arbitrary real values this is only a real linear readout. The statement neither extracts a tensor from a Boolean accept bit nor bounds the cost of computing all descendants. That distinction applies also to the [single-entry test](switches.md).

[Disclosure.lean](Disclosure.lean) checks the weighted cancellation, saturation from group sums and inheritance of a zero coefficient. [switches.py](switches.py) checks the signed position identities. The full projection, including its quantifiers and resource bounds, is a hand proof.
