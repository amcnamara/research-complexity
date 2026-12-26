# What positive wiring preserves when the language is free

**TRANSFER · reuse · candidate.** The two earlier lifts preserve the cost of **arbitrary sound** proof languages in both directions, up to their positive wiring. In particular they cannot amplify a lower bound on this cost starting from an instance where the cost is small. This holds with arbitrary shared gates and exact answers on the full cube. The distinction from the earlier theorem is the permission to accept a true support on which the redesigned guard is high.

## Normalization

Use the [sprint model](../../../../SPRINT.md) and the [one-hole matrices](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) at `005526c2a70f35229216dd9be868ea4bd5f71be2`. Pay for binary AND and OR and every unary NOT, even at inputs. Raw bits, constants and fan-out are free. All choices, including languages, are nonuniform. A positive producer has $b$ binary gates. Proofs choose one tagged child at OR and both ordered children at AND, independently at every use. One has an empty proof and zero has none. A proof is enabled when all distinct labels on its leaves are true.

For one fixed language $K$ of complete proofs, write $`J_K`$ for existence of an enabled member. At each physical node $v$, cover the ones of the matrix $`[c[p]\in K]`$ by $`r_v`$ all-one rectangles, using all subproofs $p$ and all one-hole contexts $c$ there. Boundaries of the rectangles are arbitrary sets. Let

```math
R=\sum_{v\ \mathrm{binary}}r_v,\qquad
\mu(f)=\min_{J_K=f}(1+b+R).
```

A reachable producer has at most $`b+1`$ leaves by the edge count. Each leaf matrix costs at most one additional rectangle, so at a minimizer counting all of them costs at most $`\mu(f)`$ extra. For a one-NOT redesign of size $t$ write $`f=H(x,\neg G(x))`$, using the same signal everywhere, and $`A=H(x,0)`$, $`D=H(x,1)`$. For a positive redesign put $`A=D=f`$. The ticket permits any $K$ with true accepted supports and coverage of all true words missed by $A$. Since $f$ is increasing and $`A\le f`$, this is exactly $`A\lor J_K=f`$.

* Adjoin a separate copy of $A$ by one OR and accept all its proofs. Inside the original branch every one-hole test is the old test. Each new binary gate has a single rectangle or none. This gives $`\mu(f)\le 1+b+R+2(t+1)`$.
* Conversely a full witness for $`\mu(f)`$ works with **every** redesign, including the source. Every accepted proof is enabled at its own support. A positive circuit for $f$ with all proofs accepted gives $`\mu(f)\le 1+2S_0(f)`$.

Thus the ticket hypothesis on all sources of size $s$ is equivalent to a fixed polynomial bound on $`\mu(f)`$ in $`s+1`$. The redesign and the language can be chosen separately in this formulation. This does not pay for a positive circuit evaluating the language. The question left by normalization is whether the bound on $`\mu`$ forces a polynomial bound on $`S_0`$ for this source class.

## Composition on a DAG

Allow an acyclic circuit of $h$ ordinary positive binary gates and $k$ extra gates computing increasing functions $`f_i`$ on lists of earlier wires, with constants and repetitions allowed. Each extra gate has **one** output with free fan-out. If the resulting bit is $F$, then

```math
\mu(F)\le 1+2h+\sum_{i=1}^k(\mu(f_i)+1). \qquad (1)
```

Install one disjoint producer per extra gate. If the producer output is a leaf, wrap it in an AND with one and transfer its language through the wrapper, paying at most two in gates plus covers. Wire its inputs to the indicated earlier outputs. To check a complete proof, collapse every invocation of an earlier module to its formal input leaf at the caller. Require each resulting local proof to be accepted. Ordinary gates use all proofs. Module boundaries are specified by the wiring, including which formal input each child position uses. A shared output read twice gives two independent invocations in the proof.

Induct in topological order. An enabled accepted expansion uses only true formal inputs, since the invoked proofs below them are accepted and enabled. Conversely substitute an enabled accepted expansion independently at each formal leaf of a local witness. Thus the complete language realizes $F$.

For a hole inside a module, collapse the calls below the hole in its row. Rows containing a failed call are zero. In the column, freeze all decisions except the surrounding invocation's own local test. Outer callers see the same formal leaf regardless of the filling. If any other test fails, the column is zero. Otherwise the remaining entry is precisely an old local incidence on the collapsed row and collapsed one-hole context. Pull each rectangle back through these two maps, omitting the zero rows and columns. This works across **all** consumers at once, including the other occurrences of that module in the context. Ordinary gates cost at most one rectangle each by the same argument. This proves (1) with no depth multiplier.

For a positive projection $`\pi`$ substituting raw inputs or constants, one can simply relabel the leaves. Keep syntax even at repeated children. False constants delete proofs and one-constants discharge a leaf. At binary gates the matrices are restrictions or inverse images of the original ones. The enabled test becomes $`f\circ\pi`$, so $`\mu(f\circ\pi)\le\mu(f)`$. In particular identifying any number of input pairs costs nothing here.

## Receiving the two lifts

In the following comparisons let $h$ count all the positive gates outside the displayed calls to $f$. Both lifts contain $f$ by fixing an occupied conflict-free orientation, with the marker bank full when present.

| Total bit | Witness cost |
|---|---|
| [Two selectors](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/lift.md#two-uses-of-the-original-computation), $`PQ\lor P f(x)\lor Q f(Y)`$ | $`\mu(f)\le\mu(F)\le 3+2h+2\mu(f)`$ |
| [Tied bank](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#after-identifying-the-pairs), $`(PM\lor Q)f(x\lor Qa)`$ | $`\mu(f)\le\mu(F)\le 2+2h+\mu(f)`$ |

Here $P$ tests occupancy, $Q$ tests conflict, $`M=\bigwedge_i a_i`$, and the first construction includes all gates for the positive map $Y$ in $h$. With $N$ vertices and $n$ active base inputs, the cited first construction has $`h\le320nN+6N+8`$ and pays at most twice the source size plus that overhead, using a common NOT when exactly one selector holds. The tied construction needs one source and $`h\le6N+3n+2`$ with the original ports. For the [edge labels](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels) each vertex instead has at most sixteen ports and $`h=O(N+n)`$. In every case a source for the lift may serve as its own redesign.

For example, any universal estimate $`S_0(f)\le\mathrm{poly}(s,\mu(F))`$ via one of these polynomial lifts would already give the corresponding estimate with $`\mu(f)`$ on its right by (1). The converse follows by projection. Hence invoking the hypothesis on these lifts gives no additional smallness condition on the base instance. This is a limit on the size comparison alone. An argument using another property of the matrices or the paid circuit could still prove the implication.

**Dropped premise.** In the tied lift a proof of the $PM$ branch may use one conflicting set of ports after a splice and still carry an accepted proof of $`f(x)`$ using only direct leaves. The new logical input $`x\lor Qa`$ can gain many bits absent in the collapsed proof. Monotonicity preserves truth. The old test requiring zero guard on the *actual* support can change. This is why the [historical identification equivalence](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) for default languages does not give the requested implication by relabeling. No claim about the number of missed products is needed for (1).
