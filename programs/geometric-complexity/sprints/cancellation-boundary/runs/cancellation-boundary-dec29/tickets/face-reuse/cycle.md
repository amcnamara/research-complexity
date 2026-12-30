# One old face works for every sign, with every pair product still visible

This is a placement variation of [the paired paths of FACE](https://github.com/amcnamara/research-complexity/blob/7cecdb211e36eaa20dd5b92ace30cbc71a817810/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/paths.md). There the balanced clique placement takes as many third-port readers as possible. Such products disappear under the deletion tested here. We can put **all the readers on old ports**, with the same number of copies and third ports. All third ports enter the signed diagonal score, with no change of the old preparation when the signs change.

For $`N\ge4`$ take $`r=N(N-3)`$ active labels in the [fixed mixed dictionary](observations.md#family-and-charged-resource) and $`m\ge r`$ a multiple of four, for instance $`4\lceil r/4\rceil`$. All other labels are inactive padding. Write $`s=9m/2`$ and take any prescribed disjoint port rows. There is **one old score** $u$ such that $`H=F_{P_0}(u)`$ has $`2^{r+N}`$ configuration vertices and an ordinary lift with at most $`4\binom N2`$ inequalities. For each $`\sigma\in\{1,-1\}^r`$,

```math
 A_\sigma=\pi F_P(a_\sigma),\qquad
 F_{A_\sigma}(u)=A_\sigma\cap H\ \simeq\ C_N .
```

Here $`C_N`$ is the convex hull of bits and all distinct unordered pair products on $N$ inputs. The isomorphism reads only old coordinates. The $`2^r`$ vertex sets partition the vertices of $H$. The intersection is a face of $`A_\sigma`$. This assertion gives no faciality inside $H$.

## Routing the flags

Use groups $i$ cyclically numbered from zero to $`N-1`$, each with $`\ell=N-3`$ copies $`b=(i,k)`$ for $`1\le k\le\ell`$. A link means that two port rows may pair to one another or individually take only their own exits. Its two flags coincide. A bound endpoint must also have flag equal to its bit. Only old endpoints are bound in the preparation.

* Link port three of copy $k$ to port two of copy $`k+1`$ in the same group for $`k\lt\ell`$. Bind the latter.
* Link port three of the last copy in group $i$ to port two of the first copy in group $`i+1`$. Bind neither. The latter endpoint reads this cycle edge.
* Remove the cycle edges from the complete graph on the groups. Its residual degree is $`\ell`$. Assign the $`\ell`$ incidences at a group bijectively to the first ports of its copies. Link the two ports assigned to each edge. Bind the smaller group's endpoint. The other endpoint reads this edge.

This accounts for every port exactly once, including $`\ell=1`$. The $r$ links using third ports and $`r/2`$ residual links occupy $3r$ distinct rows. At all unused rows permit only exit to the first bit and pin the padding bits to zero. Give weight two to each allowed pair and one to each allowed exit. Subtract the padding bits and $`x+y-2xy`$ at each bound endpoint, where $y$ is that endpoint's own-exit flag. These are all old coordinates. The score deficit from $s$ is exactly the count of rows using forbidden choices plus the binding and padding violations. A forbidden pair contributes twice through its two rows. Every term is nonnegative on generators. Old coefficients have absolute value at most two because each copy has at most two bound endpoints. The face is nonempty by taking all copy bits and all link flags zero, using the indicated fixed exits elsewhere.

## What remains free before the signed score

The $r$ copy bits are independent. The flags across the $N$ cycle links are additional independent bits. All other flags are prescribed by the binding rule, so every choice specifies exactly one configuration. Every old entry is affine in these bits and the following products.

* Each residual edge joins two separate copy bits and reads their product at its old unbound endpoint.
* Each cycle edge joins its own free flag to the first copy bit of the receiving group and reads their product at port two.

Indeed an internally bound product equals the bound bit. The hidden endpoints have no old product. Row pairs are one minus their common flag. All remaining readings follow from the [old affine expansion](../one-host/faces.md#forward-dictionary-and-coordinate-selectors). Conversely all the listed variables and products are selected old entries.

The interaction graph here is a matching on the $r$ copy bits with $N$ private leaves, one at the first copy of each group. For clarity, the usual tree marginal description on this **old** face takes four nonnegative joint masses per edge, each list summing to one, agreeing at shared endpoints on their one-bit marginals. It projects to the bits and products. Every such point extends to a joint law by rooting each tree and using each incident table's conditional distribution down the tree, choosing arbitrarily at zero-probability parent values. The product of the component laws suffices. This proves the old inequality count since there are $`\binom N2`$ edges. It also explains why matching alone is an inadequate test of the next restriction.

## All signed ties after deletion

Write $`f_{i,k}=(1-\sigma_{i,k})/2`$ and denote addition of bits modulo two by $`\oplus`$. A winning configuration for the [signed diagonal](observations.md#family-and-charged-resource) obeys $`y_{i,k,3}=x_{i,k}\oplus f_{i,k}`$. On $H$, setting $`b_i=x_{i,1}`$ gives

```math
 x_{i,k}=b_i\oplus\bigoplus_{j\lt k} f_{i,j},\qquad
 y_{i+1,1,2}=b_i\oplus\bigoplus_{j=1}^{\ell} f_{i,j}.
```

The first equation follows along the internal bound links, the second along the free cycle link. The latter imposes **no** requirement on $`b_{i+1}`$. Each word $b$ gives exactly one such configuration, attaining both maxima. Conversely every old configuration on $H$ determines its unique sign at each third port by comparing the bit and the flag. This proves the counts and the partition, since the old singles distinguish all configurations and every distinct binary vector is extreme. The joint maximum can equally be exposed on $P$ by $`a_\sigma+\pi^\top u`$. Its value is $s$ plus the number of negative signs. No penalty scale is needed on $P$.

At every reader the two old singles $`X,Y`$ are the two corresponding input bits up to known complements. If the complements are $`c,d\in\{0,1\}`$, respectively, the desired pair product in old coordinates is

```math
 cd+(1-2c)dX+c(1-2d)Y+(1-2c)(1-2d)w ,
```

where $w$ is the reader's old product. This defines an affine map $`\Gamma_\sigma`$ together with the selected input singles. Conversely all flags and copy bits are affine literals or constants, and every old product is affine in the indicated input singles and pair products. This proves both compositions by linearity on the hull, including all mixtures. It never multiplies two marginals.

For any additional real score, the maps pull it back exactly up to an additive constant. Products in the forgotten coordinates on this joint face are also determined, equal to the copy bit at positive signs and zero at negative signs. All configurations attaining the additional score and every class in their reading fibers tie. These statements do not require a unique cover over a configuration. On the sum with an arbitrary $Q$ take the diagonal face first and apply $u$ within its projected face. The sum may require this order, since simultaneous attainment on $Q$ is not presumed.

The placement and literals take $`O(m)`$ index entries and $`O(m\log(2m))`$ bits in sparse form. Each projected pair uses at most three linear entries and a constant of magnitude at most one. On dense displayed coordinates the [signed score conversion](../one-host/faces.md#objectives-and-ties) takes $`O(m^2)`$ arithmetic operations on $`O(B_0+\log m)`$-bit integers given $`B_0`$-bit coefficients. Sparse bit counts exclude the common geometric construction. No optimization is needed to specify these tests.

## Check

[cycle.py](cycle.py) checks all 256 old vertices at $`N=4`$ on the 22-row host, including the old and joint scores, the old expansion and the normalized XOR pullback. It exhausts 32768 reduced assignments at $`N=5`$ with 1024 sign patterns. Each sign has 16 and 32 configurations, respectively. For $`N=6,7,8,12,32`$ it checks every link and the complement identities on 32 deterministic cases apiece. The general proof is outside these checks.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse
python3 -B "$d/cycle.py"
```
