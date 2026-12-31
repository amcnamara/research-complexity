# Choosing the winners and testing the whole face

[Brief](SPRINT.md) · [Correlation cost](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md)

**Pre-launch arguments for independent review.** These are proposed starting lemmas and an adverse construction. The unrestricted cost is open. All logarithms are base two. The tag design uses the prime residue method from [Eppstein, Goodrich and Hirschberg](https://ics.uci.edu/~goodrich/pubs/C-107.pdf). Compare [Maksimenko on neighborly faces](https://doi.org/10.1007/s10958-014-2171-x) separately from the cost after cancellation.

## 1. Polynomial dimension and arbitrary lists

For $`n\ge2`$, identify a binary word $x$ with $`j(x)=\sum_{i=1}^n 2^{i-1}x_i`$. Take the first $`L=n^2+1`$ primes. For each such prime $p$ and $`0\le a\lt p`$ set

```math
 b_{p,a}(x)=[j(x)\equiv a\pmod p],\qquad
 t_{p,a}(x)=(b_{p,a}(x),b_{p,a}(x)x_1,\ldots,b_{p,a}(x)x_n).
```

Concatenate these blocks to obtain $t(x)$. Let $c(x)$ contain the original single bits and distinct unordered pair products. Write

```math
 f(x)=(c(x),t(x)),\qquad U_n=\mathrm{conv}\{f(x):x\in\{0,1\}^n\},
 \qquad D_n=\frac{n(n+1)}2+(n+1)\sum_p p .
```

The standard bound $`p_L=O(L\log L)`$ for prime number $L$ in increasing order gives $`D_n=O(n^5\log(n+1))`$. Sieving and repeated modular doubling generate the features in polynomial time. For every application distinguish the word length $n$, the actual dimension $D_n$ and the bit length of the whole objective.

Two distinct words collide at fewer than $n$ primes because the product of $n$ distinct primes is at least $`2^n`$ and the nonzero difference has smaller absolute value. For any nonempty set $S$ of at most $n$ words, every outsider therefore has a bucket occupied by nobody in $S$. Also every member has a bucket in which it is the only member, by the same union bound against the other members. The corresponding indicator coordinates give an identity matrix on the chosen words.

Define the canonical price $w_S$ to be zero on $c$, zero on every tag coordinate used by a member and $-1$ on each other tag coordinate. Its optimum is zero, attained exactly by $S$, with gap at least one to every outsider. Thus the winning face is a simplex with precisely the desired vertices. Each selected word has a private coordinate on that simplex. The bits accompanying the indicators make the next adverse test explicit.

## 2. The transfer under full redesign

For a polytope $K$ let $`V(K)=\min_Q(\mathrm{xc}(Q)+\mathrm{xc}(K+Q))`$ over nonempty polytopes in its ambient space. Count inequalities in arbitrary real lifts, including unbounded fibers. Equations and affine maps are free. Denote by $K^w$ the face maximizing $w$.

For any linear projection $P$, a pair for $K$ projects to a pair for $PK$. For a face use $`(K+Q)^w=K^w+Q^w`$. Impose optimality on the two entire preimages by equations, retaining all ties. Neither operation adds inequalities. For an affine projection, put its constant translation on the positive output only. In particular

```math
                 V(C_n)\le V(U_n)\le V(C_{m(n)})
```

for polynomial $m(n)$. Forgetting the tags proves the first inequality. For the second, take a polynomial-size Boolean circuit computing all the tags using AND, NOT and bit constants. Give each gate a bit in addition to the inputs. With $a,b$ input bits and $z$ the output bit, use penalties

```math
 ab-2az-2bz+3z\quad\text{for AND},\qquad (a+z-1)^2\quad\text{for NOT}.
```

Use $z$ or $1-z$ for the two constants. These functions are nonnegative on bits and vanish exactly on the right assignments. Reduce squares, sum and negate. Drop the constant. This price on $C_{m(n)}$ exposes every complete computation and no other word. Keep the inputs, their pairs and the output bits for the tags. The full projected face is $U_n$.

Consequently a superpolynomial lower bound for $U_n$ excludes polynomial size for the original pair. Alternatively, threshold optimization over $U_n$ is in NP and includes CLIQUE by setting all tag prices to zero. The [V3 compilation implication](https://arxiv.org/pdf/2612.21167v1#page=5) would give a polynomial pair if P = NP. A polynomial-time generator of rational pairs of polynomial bit length for $U_n$ decides the original problem by two linear programs. Small real lifts alone give no such algorithm.

## 3. A cheap pair that passes every canonical test

The following is an adverse claim about **one common pair**. It covers all nonempty lists of size at most $n$ together, all directions of perturbation in the displayed neighborhoods and every tie. It makes no global containment or global support claim.

Set $`\rho=1/(8D_n)`$. If $`\|w-w_S\|_\infty\le\rho`$, outsiders still lose since any score difference changes by at most $`D_n\rho`$. Thus $`h_{U_n}(w)=\max_{x\in S}\langle w,f(x)\rangle`$. The circuit below receives $w$ alone.

**Read the union.** Let $`T=\max_i |w_i|`$. Some indicator bucket is unused, so $`1-\rho\le T\le1+\rho`$. For each tag price $z$, the value $`\min(T,\max(0,2T+4z))`$ is $T$ on a used coordinate and zero otherwise. Indeed on the zero band $`T+4z\ge1-5\rho`$, and on the negative band $`2T+4z\le -2+6\rho`$. Compute minimum and absolute value using maximum and subtraction. Propagate Boolean logic with values zero and $T$ using minimum, maximum and $`T-u`$.

**Recover the list.** For each occupied bucket, form a candidate from the $n$ bits following its indicator. A private bucket gives its owner's exact word. Collisions can create a false word by taking the union of bits. Check that all the candidate's indicator buckets are marked occupied, using the same modular circuit as above. The outsider test in section 1 rejects every false word. Discard empty buckets. This polynomial list includes every member, duplicates allowed. Implement discarding by replacing invalid entries with the first valid entry via Boolean selectors. There is a valid entry on every tested input. Define any fixed fallback elsewhere.

**Evaluate the winners.** Compute $f$ for each filled entry in the same Boolean encoding. If $u$ is an encoded feature, $`\max(-u,\min(u,w_i))`$ gives zero or the actual price $w_i$, since $`|w_i|\le T`$. Sum across coordinates and maximize across entries. The resulting polynomial-size signed circuit equals the support on the entire union of neighborhoods.

**Produce the two lifts.** Represent a signed wire by $A-B$. For two such wires $A-B$ and $C-E$ use pairs $`(A+C,B+E)`$, $`(A+E,B+C)`$ and $`(\max(A+E,C+B),B+E)`$ for sum, difference and maximum. Use input pairs $`(w_i,0)`$ and share every pair. The two final components are supports of polytopes $R,Q$.

For completeness, a maximum and addition graph on linear inputs and zero gives a small lift. Send unit mass from the output backward. At a maximum split the incoming mass arbitrarily into two nonnegative amounts. At a sum send its full amount to **each** input. Aggregate all uses at a shared gate, keeping parallel arcs separate. Project to the sum of the leaf vectors weighted by received masses. All constraints are linear, there are at most two nonnegativity constraints per gate and flows are bounded by acyclicity. For any objective, internal contributions telescope to give an upper bound by the circuit value. Routing all mass at each maximum through a maximizing input attains it. This proves the claimed support at every price for each component.

Thus $`h_R-h_Q=h_{U_n}`$ throughout the neighborhoods. At each interior price the one-sided derivative in every direction also agrees. Since the derivative of support is support of the maximizing face, $`R^w=U_n^w+Q^w`$ there. This includes every center and the entire smaller closed radius $`\rho/2`$. The equality of values on the outer boundary alone would not justify that last face assertion there.

**Consequence for the experiment.** Counting lists, independently pricing a face, or testing every perturbation in these small boxes can all be defeated simultaneously. The missing demand is compatibility at other prices. In particular the graph above has no guarantee on arbitrary objectives exposing those same lists.

## 4. One growing list size retains the original problem

Set $`r=\lfloor\log_2 n\rfloor`$ and $`k=2^r`$. Let $`W(n)`$ minimize $`\mathrm{xc}(R)+\mathrm{xc}(Q)`$ over fixed nonempty polytopes in the displayed coordinates. Require only

```math
             R^w=U_n^w+Q^w\qquad
             \text{whenever exactly }k\text{ words maximize the score on }U_n .
```

No containment or equality is required elsewhere. The proposed comparison is

```math
          V(C_{n-r})\le W(n)\le V(U_n)\le V(C_{m(n)}).
```

The middle inequality follows by taking faces of an exact sum. To prove the first, assign an arbitrary price $v$ to the singles and pairs of the first $n-r$ labels. Set all other coordinates to zero, including all tags. For a dense set of $v$ there is exactly one best prefix, since there are finitely many distinct prefix vectors. All $k$ completions tie. At this embedded price the stated face identity implies the scalar support identity by evaluating at the same price. Project both polytopes onto the prefix coordinates. Their support difference therefore equals $`h_{C_{n-r}}(v)`$ on a dense set, hence everywhere by continuity. Projection adds no inequalities. The argument works for every choice of the silent coordinates, using the same pair.

In the opposite direction a polynomial-time rational construction for this restricted task gives an exact pair for each original length. The integer sequence $`n-\lfloor\log_2 n\rfloor`$ starts at one for $n=2$, is unbounded and increases by at most one per step. For a desired length $d$, search up to $2d$ and project. This is a polynomial conversion. No efficiency claim follows from the mere existence of small real lifts.
