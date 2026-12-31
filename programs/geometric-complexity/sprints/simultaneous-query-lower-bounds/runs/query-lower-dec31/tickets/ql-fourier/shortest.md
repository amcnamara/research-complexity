# Two shortest policies on one sign dictionary

**FOURIER · second obstruction.** Is an expensive lower frame bound just an artifact of reading redundant measurements at a request? Even when every list has minimum possible size on its dictionary and the coefficients on it are unique, the answer depends on the choice between equally short lists.

For each sufficiently large $u$ we give **one** dictionary of at most $`u^3`$ scalar real linear measurements on all real matrices of order $u$. On all sign requests one policy has the following property for its decoder span $V$, including arbitrary linear recombinations of scalar components into new output vectors.

```math
             \|P_1 f\|^2 \le 4 p_f \|f\|^2 . \qquad (4)
```

Here $`p_f`$ is the probability of a nonzero vector and $`P_1`$ keeps the singleton Fourier coefficients as in the [first obstruction](proof.md). Thus every family with unit lower frame bound on the $`u^2`$ surviving dimensions has $`\sum_f p_f\|f\|^2\ge u^2/4`$. On the *same dictionary* another policy admits an orthonormal basis of its entire decoder span at price $`O(u^2/\log u)`$. All lists in both policies are shortest on this store, with $`\Theta(u^2/\log u)`$ readings per word. All their coefficients and measurement entries can have logarithmic bit length. This construction is for signs. The [separate grid example](proof.md#consequences-at-the-assigned-sizes) does not assert shortest lists.

## One block

Use a scalar output and $`r+2`$ input rows, $`r\ge1`$. Write the independent signs as $`a,x_1,\ldots,x_r,y`$. In the space of requests apply the fixed invertible change of coordinates

```math
        (a,x,y)\longmapsto(a,((a-x_i)/2)_i,y)=(a,a\,1_S,y),
        \qquad S=\{i:x_i\ne a\}.
```

Thus $`a,S,y`$ are independent and uniform. In these coordinates take $`N=2^r`$, $`M=16(r+1)^2N`$ and store the following directions, taking inverse images under the coordinate change when pairing with data.

```math
       G_S=(1,1_S,|S|/M)\quad(S\subseteq[r]),\qquad
       E_i=(0,e_i,0)\quad(1\le i\le r).
```

Use any edge incident to $S$ in the subset cube, with endpoints $P$ and $`Q=P\cup\{i\}`$ where $`i\notin P`$. Read $`G_P,G_Q,E_i`$. The following are identities in the request space.

```math
  \begin{aligned}
  G_Q-G_P-E_i&=(0,0,1/M),\\[0pt]
  (a,a\,1_S,y)&=aG_S+(My-a|S|)(G_Q-G_P-E_i).
  \end{aligned} \qquad (5)
```

The three columns are independent. The projections of any two distinct dictionary columns off the last coordinate are independent. If two readings sufficed, solve on a nonsingular two-row minor of those projections. The determinant has absolute value at least one, and the two coefficients have magnitude at most two since each numerator is a two-by-two determinant of entries of magnitude at most one. This would give last coordinate of magnitude at most $`4r/M\lt1`$. A single column is also excluded by adjoining another. Thus each prescribed list is shortest with unique coefficients.

For arbitrary scalars $`z_S,c_i`$ at the respective labels, the corresponding linear combination of decoder functions is

```math
 f=a\,U_S+My B_S,\qquad B_S=z_Q-z_P-c_i,\qquad
 U_S=z_S-|S|B_S . \qquad (6)
```

We analyze two choices of the incident edge, both depending only on $S$.

## A spanning tree makes the frame expensive

At nonempty $S$ take the edge to the parent obtained by deleting the least member. At the empty set take the edge to $`\{1\}`$. These decoder functions are independent. Indeed if $`f=0`$ then $`U=B=0`$ by varying $a,y$, whence all $`z_S`$ and then all $`c_i`$ vanish since each axis occurs.

Normalize a nonzero $f$ to $`\|f\|=1`$. Orthogonality gives $`\mathbb E_S(U_S^2+M^2 B_S^2)=1`$, so $`\max_S|B_S|\le\sqrt N/M`$. Telescoping the increments up the tree gives

```math
 H_S=z_\varnothing+\sum_{i\in S}c_i,\qquad
 |U_S-H_S|\le 2r\sqrt N/M=\eta .
```

The function $`a H_S`$ is linear in the original $`a,x`$. If $`p_f\ge1/4`$, (4) follows from orthogonal projection. Otherwise put $`D=\{S:(U_S,B_S)\ne(0,0)\}`$. Each member contributes conditional activity at least half by flipping one sign, so $`|D|/N\le2p_f\lt1/2`$ and $`p_f\ge1/(2N)`$. Outside $D$ we have $`|H_S|\le\eta`$. A set of more than half the $`(a,x)`$ words contains both ends of an edge in every coordinate direction. Taking differences on these edges shows each coefficient of $`a H_S`$ has absolute value at most $`\eta`$. Consequently

```math
 \|aU_S\|\le(1+\sqrt{r+1})\eta\le1/\sqrt{2N}.
```

The remaining term in (6) contributes only to the singleton for $y$, with squared coefficient at most $`(|D|/N)\mathbb E_S M^2B_S^2\le2p_f`$ by Cauchy. The first has no such singleton. This proves (4), even with $`3p_f`$ in the small-support case. The only large scale introduced is the explicit integer $M$.

## A matching admits a cheap orthonormal basis

Always take the edge changing membership of $1$. Index pairs by $`P\subseteq [r]\setminus\{1\}`$, and put $`Q=P\cup\{1\}`$. Now $`B_S=b_P`$ on the pair, $`U_P=d_P`$ and $`U_Q=d_P+c_1`$. Conversely all $`b_P,d_P,c_1`$ can be chosen independently by taking $`z_P=d_P+|P|b_P`$ and $`z_Q=z_P+c_1+b_P`$. Unused axes simply disappear.

Let $`I_P`$ indicate that the current set belongs to the pair at $P$. The span consequently has orthonormal basis

```math
          \sqrt{N/2}\,a I_P,\qquad
          \sqrt{N/2}\,y I_P \quad\text{for every }P,\qquad x_1 .
```

Indeed $`a\,1_{\{1\in S\}}=(a-x_1)/2`$. Independence of $a,y$, uniform membership of $1$ within each pair and disjointness give orthonormality. The two collections each have total activity one and the remaining function has activity one. The total price is three. By (5) the entire linear space belongs to the span under either policy.

## Direct sums keep the common list

Take $`h=\lfloor\log_2 u\rfloor`$ for large $u$. Divide the $u$ rows into $`\lceil u/h\rceil`$ blocks as equal as possible. Each has between three and $h$ signs. Apply the block construction separately to every block and output, storing the directions in the corresponding column with zeros elsewhere. There are at most $`u\lceil u/h\rceil(2^{h-2}+h)\le u^3`$ readings eventually. A common list must supply the scalar request in each block of each column, by testing the data supported there. The disjoint labels therefore cost exactly $`3u\lceil u/h\rceil`$ under either policy, even allowing arbitrary simultaneous decoders. Projecting onto each block shows the coefficients are unique on the chosen union.

For the matching, the union of the block bases in their own output positions is orthonormal since each scalar function has mean zero and separate blocks are independent. For the tree, a scalar combination even after mixing outputs adds independent symmetric block functions $`f_b`$ after merging copies on the same block. If the sum $f$ has activity below half, then $`p_{f_b}\le p_f`$ for every block. Indeed the atom at zero of the sum is at most the largest atom in each summand by conditioning on the others. Symmetry makes every nonzero atom at most half. The largest atom must thus be at zero. Add (4) over the orthogonal blocks, whose singleton projections are also orthogonal. At activity at least half contraction suffices. Finally apply the scalar result per component using the activity of the whole output vector as an upper bound. This proves (4) with dense recombinations, including any invertible change of basis of the measurement coordinates with compensating decoder change.

The length and minimum-list assertions concern the displayed dictionary in its given coordinates. Recomputing lists in a new dictionary is a separate operation. The two policies show that even optimizing over *all* bases of one span cannot substitute for choosing a different optimal policy. Neither the sign dimension conjecture nor the grid lower bound follows.
