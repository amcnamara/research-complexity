# Sharing both one-bit restrictions at once

**An explicit construction for the same example.** The [basis bound](proof.md) is nonuniform. On the [family separating every table schedule](schedules.md) one can also give a direct circuit with at most $66n+1$ gates beyond the matching products. It uses one reverse traversal per branch. This section allows redesign and computes just the required root. The argument works more generally when one side of a product is affine in the common bits and its coefficient circuits are supplied.

## Recovering the missing constant terms

Let $A$ be a supplied disjoint-product circuit with $g$ binary gates and let $B$ be a subset of $n$ of its syntactic input variables $b_i$. Merge repeated leaves with the same label. The circuit can have arbitrary sharing, arbitrary sums, coefficients in $`\mathbb F_2`$ and other inputs. Discard unreachable nodes. On each sum edge $e=(v,u)$ from a parent to one child, form the set

```math
 D_e=B\cap(V_v\setminus V_u).
```

Include both edge occurrences in the bookkeeping. Give each nonempty set occurrence its own formal input. Suppose an addition circuit of size $`\rho`$ sends those inputs to $n$ outputs with the following property. Input $e$ has an odd number of directed paths to output $i$ when $b_i\in D_e$, and **no path** otherwise. Empty sums are free zeros. This is a structural condition on the routing, checkable by propagating reachability and parity for each input. The usual matrix equality over $`\mathbb F_2`$ alone could allow an unwanted variable to appear twice and cancel.

**Claim.** One disjoint-product DAG with at most $`5g+\rho+n`$ binary gates provides $A$ and every $`A|_{b_i=0},A|_{b_i=1}`$, with the latter wires syntactically avoiding $b_i$.

**Reverse pass.** Let $F_v$ be the forward polynomial at $v$. Initialize $Q_{\rm root}=1$. Each sum gate $v$ sends $Q_v$ to each child. Each product sends $Q_v$ times the sibling's forward output. Sum the contributions at a shared gate, preserving multiplicity. Inductively $Q_v$ avoids the entire $V_v$, as the sibling of a product is disjoint from its other child. All reverse products are syntactically disjoint. For each sum edge with a nonempty $D_e$, form $T_e=Q_v F_u$, another disjoint product. Then

```math
 A|_{b_i=0}=\sum_{e:\ b_i\in D_e}T_e,\qquad
 A|_{b_i=1}=A|_{b_i=0}+Q_{b_i}.
```

To prove both identities, fix $i$ and either bit value. Start with the restricted root. Process every gate still containing $b_i$ from parents to children. At a product only one child contains $b_i$, so pass the outside coefficient times the unrestricted sibling to that child. At a sum pass the coefficient to each child still containing $b_i$. Each other child contributes the completed term $T_e$. No path to a gate containing $b_i$ could have lost the variable earlier. Thus the accumulated coefficients at all processed gates are exactly the $Q_v$ of the single reverse pass. At the input itself the last term is the assigned bit times $Q_{b_i}$. This proves the identities including cancellations and repeated uses.

Route the $T_e$ through the given addition circuit. Odd coverage gives the correct coefficient of every required term. The absence of all other paths makes each zero restriction syntactically free of $b_i$, since both factors of each arriving $T_e$ avoid it. Adding the derivative also preserves that guarantee. The forward gates cost $g$, accumulating reverse messages costs at most $2g$ additions, and the reverse and edge products together cost at most $2g$ since a wire supplies at most one of these multiplications. The routing and final additions cost at most $`\rho+n`$.

For example $A=1+b_i$ has derivative one but restriction at one equal to zero. Omitting the term from the constant child would change the Boolean value of $b_i A$.

## Pricing the addition circuit

Separate sums give $`\rho\le\sum_e |D_e|`$. Identical sets can first share a subtotal. There is also a general bound without assuming any structure on the sets. If there are $p$ nonempty edge occurrences, group the inputs into blocks of size at most $`h=\max(1,\lfloor\log_2(n+1)\rfloor)`$. Build every subset sum within a block by adjoining just one input to a smaller subset. Then for each output add the one requested subset sum per block. Each contributing input has just one path to that output. This gives

```math
 \rho\le \lceil p/h\rceil(2^h+n)
 =O\left(n+\frac{pn}{\log_2(n+1)}\right).
```

Here $n\ge 1$. With no designated bits the original circuit suffices. These are gate costs. Constructing all scopes and routing from the supplied DAG is polynomial time by ordinary finite set operations. No test of semantic independence is needed.

## One product with an affine side

Suppose a second factor is given as $`H_0+\sum_i b_i H_i`$, where one disjoint-product DAG of size $s$ supplies all $H_i$ including $H_0$, in variables outside $V_{\rm root}$ of $A$. It may freely share those coefficient computations. For Boolean evaluation of the product, use

```math
 A H_0+\sum_i b_i\big(A|_{b_i=1}\big) H_i .
```

All new products are syntactically disjoint. Each summand agrees at both values of its designated bit. Counting the coefficient circuit, the projection construction, $2n+1$ products and $n$ additions gives $`5g+\rho+s+4n+1`$ gates. This is conditional on the **supplied coefficient representation**. Affineness of the values alone would not supply the coefficient circuits at that price.

## Direct application to the two branches

For either bank $B$, take initial registers $u=1,v=t$. At each bit $b_i$ update simultaneously using the old right-hand sides,

```math
 (u,v)\ \longleftarrow\ (u+b_i v,\ v+b_i(u+v)).
```

The first output $A$ is the coefficient of $H$ in the original final $U_n$. Indeed the original update of the second register uses the new first one, giving the same expression because $b_i^2=b_i$ on the cube. Both original registers start with a common factor $H$ and every update is linear in them. The new recurrence is syntactically disjoint at products, costs at most $5n$ gates and needs no expansion of the common factor. Both registers have exactly the preceding bank prefix before the update. Thus only the two outer sums per update can drop a bit, and each drops at most $b_i$. Use $`\rho\le2n`$.

For this branch $H_i=P_i$ and $H_0$ sums the $n$ other-bank terms, costing at most $2n-1$ beyond the shared $P_i$. The product estimate gives at most $33n$ more gates per branch. Share all matching products, then add the two branch outputs. With $m=(n+1)/2$ edges per matching the entire gate bound is

```math
 n(3m-1)+66n+1.
```

The $3m-1$ operations per matching include two per edge for $1+z_a z_b$ and $m-1$ products. This is an explicit quadratic disjoint-product circuit for the example on which every schedule retaining all distinct rows has exponential expense. It does not assert a quadratic lower bound or a general procedure for arbitrary overlapping factors.

## Comparison

The reverse propagation is standard syntactically multilinear differentiation. See [Alon, Kumar and Volk, Theorem 4.2 citing Raz, Shpilka and Yehudayoff, Theorem 3.1](https://arxiv.org/pdf/1708.02037v3#page=18). The derivative by itself measures the difference of the two restrictions. For recovering missing-variable contributions compare [Shih, Van den Broeck, Beame and Amarilli, Sections 4–6](https://arxiv.org/pdf/1906.00311v2). Their structured smoothing and positive-weight all-marginals analyses motivate charging sets missing at sum edges. Here the output is a family of symbolic restrictions of a binary-field polynomial with syntactic exclusions. We impose no common tree or positive weights and pay for a specified routing. This argument uses neither division nor a lower bound from the smoothing model. No priority claim. See the [finite check](omissions.py).
