# Adverse tests for mobile observations

## Growing pointer budget with no row probes

The [old family of group tests](../ge-parity-extra/proof.md#a-signed-test-for-any-number-of-groups) can fail at a single label **before splitting by answer**. The [earlier example](../ge-parity-extra/boundary.md) had extra queries at the decoder. Move all of them into the two proposals and split them evenly. This changes which inputs contribute to the signed imbalance itself.

Let $`a\ge0`$ and put $`m=2^{2a+1}`$. Choose $`2a+1`$ disjoint pairs of sites. Starting with word $`100`$ everywhere at a tag $w$, flip the middle bit at both sites of one pair to get $z$. Each of the other pairs similarly produces one further tag from $w$. Partition those $`2a`$ further tags into two lists of length $a$. The directions remain independent after deletion of any single site. The affine span $C$ has $m$ tags, each with nonzero word at every site.

Take an isolated two-label component. The successor at $w$ receives its own residual and observes its list. It proposes $z$ exactly if all these residuals vanish. The predecessor at $z$ similarly proposes $w$ using its own view and its list. All other proposals are null. Each decoder always returns its own tag. This is an admissible local test using $`q=r=\ell=0`$. It does not supply a distinguished source or a graph solving the full relation.

The mutual edge event $E$ is exactly the vanishing of all $`2a+2`$ residuals. Its probability under the uniform input is $`4^{-(2a+2)t}`$ by independence after every puncture. On $E$ all of $C$ is valid. The signed imbalances are $`-[E]`$ at $w$ and $`+[E]`$ at $z$. On the complement both vanish, even if one proposal succeeds.

For $`1\le j\le m`$ use $j$ disjoint groups $G$ each of size at least $`2a+3`$ and take $t$ large enough to fit both the pairs and groups. They can overlap each other across the two families. With $T$ the set of all tags, the old test satisfies

```math
\mathbb E[D(G,T,1)\mid E]=
\sum_{i=0}^{j}\binom ji (m)_{i}(-1)^{j-i}(j-i)!
=(m-1)_{j},\qquad
(n)_i=n(n-1)\cdots(n-i+1).
```

Here $`(n)_0=1`$. To see the first equality expand the partial injections. Any used tag outside $C$ is independent of the observed residuals at some row of its group. Indeed, its lift extends the observed span to dimension $`2a+3`$. To handle **equality** of this dimension with group size, use the leading coordinate. Every vector killed by puncturing has leading coordinate zero. Their span has dimension at most $`2a+2`$ inside the extended space. At a remaining site translation preserves the observed residuals and averages the chosen centered contrast to zero. All other factors use disjoint rows. Every injection using only $C$ contributes one before its coefficient. The second equality also follows by deleting any one valid tag with the old deletion identity and counting the remaining full injections.

For $`j\lt m`$ the two label moments are nonzero and opposite, each of magnitude $`4^{-(2a+2)t}(m-1)_j`$. Thus a fixed group count cannot force individual cancellation this way. The two terms together cancel exactly. This is a limitation of this proof method, with no implication that the full endpoint guarantee is achievable cheaply.

## Why use all projection dimensions

In [equation (4)](proof.md#a-common-family-of-tests-for-all-intersections) take three independent vectors as $Y$ and take $C$ spanned by their sum. The three quotient images are exactly the nonzero vectors of a plane. Every scalar projection killing $C$ sends some member of $Y$ to zero, yet $`Y\cap C=\varnothing`$. The level contributions are $`0,1,0`$ in order. The projection identity needs more than rank one even for a set of three possible lifted tags.

## Exact checks

Run [check.py](check.py) with ordinary Python and assertions enabled. These checks are separate from the general proofs.

* For each dimension from one through three, enumerate all binary linear maps, check the square invertibility probability, compute the recursion with rational arithmetic and check the support, bound and invariance under every invertible map. All nonempty subsets against all subspaces gave $`6+75+4080=4161`$ instances of the common identity, including projected collisions.
* In dimension four with a leading bit and three one-bit sites, all 13,467 combinations of two ordered subspaces and a deleted site gave 8,982 failures of injectivity on their sum. In 3,318 cases the intersection after deletion strictly contained the image of the intersection. Every strict inclusion was at a failure site. The number of failure sites per sum obeyed the dimension bound.
* For all binary maps from three bits to two, partition by the restriction to each subspace. All 1,505 histograms on ordered nonempty tuples independent modulo that subspace were exactly uniform in their respective cells.
* For $`a=0,1,2,3`$ check punctured independence of the pair directions, both signs over every zero versus nonzero flag pattern, and the partial injection expansion through its first zero. These first occur at $`j=2,8,32,128`$, respectively. With $`a=1`$ the conditional sink moments are $`7,42,210,840,2520,5040,5040,0`$. This uses the reduction to $C$ above. No large matrix enumeration is claimed.
* Clear denominators in the strict numerical contraction of [equation (7)](proof.md#the-contradiction) using rational arithmetic.
