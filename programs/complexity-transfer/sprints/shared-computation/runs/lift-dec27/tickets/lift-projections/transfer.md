# Making the clauses indispensable and sharing the checks

[Separation](proof.md) · [Starting source](source.md)

Let $T$ be any unsatisfiable list of $`m\ge2`$ clauses on $u$ used bits with $`\ell`$ total occurrences. Each clause has two or three distinct variables. Address choices are binary throughout. On these $u$ coordinates fix any nonempty row family $A$ and allow all tables. Write $D(T,A)$ for the minimum physical size of a binary rectangle DAG returning a violated input clause.

Apply [the simultaneous signed-literal construction](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md) at `d56ba56c2e9cb65f9845a699173c9dc08f791c95`. Its proof of minimality and filling applies here. Its cost calculation concerns a different resource. We give the graph argument separately. Denote the final formula by $F$.

1. It has $`N=435m+60\ell-15u`$ variables including the $u$ original representatives, exactly four occurrences each, and $4N/3$ indispensable clauses on three distinct variables each.
2. One filling fixes at least $u$ other variables to constants. Each remaining variable takes a constant or a signed input bit of $T$. On this simultaneous filling each final violation vanishes identically or equals a particular starting violation.
3. For **any** nonempty family $E$ of rows of $F$ projecting into $A$ on the original representatives, with all Bob tables,

```math
D(F,E)=O\bigl(N+D(T,A)\bigr). \qquad (1)
```

The constant is absolute. This step must handle arbitrary helper values, including chains with several failures.

## Construction and the two uses of a filling

For clarity, use conjunctions of literal tests to denote **violations**. Let $`R_i`$ be the starting violation of clause $i$. Add switches $a,b,h$, guards $`g_i`$ and bits $`y_i`$. Set $`y_{m+1}=1-y_1`$ by convention. A jump at $i$ means $`y_i\ne y_{i+1}`$. Include each allowed orientation or specified value as a separate violation.

| Name | Simultaneous requirements |
|---|---|
| Off | $a=b=0$ |
| Main | $`a=g_i=1`$, all of $`R_i`$ |
| Test | $`a=g_i=1`$, $b=0$, one specified test of $`R_i`$ fails |
| Selection | $a=1$, a specified jump at $i$, $`g_i=0`$ |
| Equality | $b=1$, a specified disagreement of $`g_i,h`$ |
| Agreement | $a=0$, $b=1$, a specified jump at $i$, $`g_i=h`$ at a specified value |

At least one jump exists. The switch cases in the graph argument below prove unsatisfiability. A private assignment violates just the desired clause. Use a single jump of the desired orientation at $i$, obtained by complementing the suffix after $i$. At $(a,b)=(0,0)$ only Off fails. At $(1,0)$ use all guards off to isolate Selection. With only $`g_i`$ on, realize $`R_i`$ or miss exactly one test to isolate Main or Test. At $(0,1)$ set all guards equal to $h$ to isolate Agreement. Flipping just $`g_i`$ isolates Equality. For the simultaneous filling instead put every new bit equal to one. Only Main can survive.

Split this formula into triples $H$. Replace the binary Off group with both values of a fresh pad. Leave triples alone. For a violation of length $`k\ge4`$ form $k-2$ blocks with two tests at either end and singleton interior blocks. The triple at position $j$ requires its block together with a descent $`z_{j-1}=1,z_j=0`$, omitting fixed endpoints $`z_0=1,z_{k-2}=0`$. A descent always exists. To isolate a triple start at its group's private assignment and place the unique descent at the target block. In every satisfied group place it at a mismatching block. For the pad choose the desired value.

In the simultaneous filling non-main groups have a fixed mismatch, so the pad and all their split bits may be constant. For Main order the blocks as $`(p,a),(g_i,q)`$ for two original tests, or $`(p,a),(g_i),(q,r)`$ for three tests. Set all split bits there to the first signed test $p$. Only the last triple can survive, with violation exactly $`R_i`$. Counting as in equation (3) of the pinned proof gives

```math
M=2+22m+3\ell,\qquad v=u+15m+2\ell+4
```

triples and variables of $H$. In particular Test alone has $`\ell`$ length-four groups with one constant split bit each. These persist as distinct representatives and supply at least $u$ positions disjoint from the original ones.

For each variable of $H$, group its occurrences by the value falsifying the literal. Both signs occur since a pure variable would let a satisfying assignment of the proper subfamily omitting it extend to the whole formula. Within each group keep the first literal test on its representative and use successive fresh bits at later occurrences. Link the resulting tests by $`p_j\Rightarrow p_{j+1}`$. A false triple on representatives forces its copied triple unless a link fails. For the filling copy the first test throughout. This also extends private assignments of triples. To isolate a link entering position $j$, start from a private assignment for the triple using that occurrence. Keep ones through position $j-1$ and change the suffix to zeros. The target triple is repaired and changing a copied test from true to false can create no new triple violation.

For each link require the implication when a fresh bit $t$ is one and enforce $t=1$ by the six [Berman–Karpinski–Scott clauses, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3) displayed in equation (5) of the pinned proof. All ones work. With $t=0$ those clauses conflict and each can fail alone, by the six four-bit words in that proof. Thus a private break isolates the padded implication or any one of its enforcer clauses. The simultaneous filling uses ones for the enforcers.

There are $e=3M-2v$ links. The $v+6e$ variables in the $M+7e$ triples have between two and four occurrences. To add one use to the first variable of a clause with literal **truth** values $X,Y,Z$, use fresh bits $u',w'$ and require $Z,Y,X,X$ at their respective patterns $00,01,10,11$. Each requirement is a triple. An old failure yields exactly the indexed failure. A satisfied clause extends by $u'=X,w'=Y$, and that substitution leaves only the $00$ violation, equal to the old violation. Thus private assignments and the simultaneous filling pass through any succession of replacements. The fresh bits each already have four uses. The number of replacements is $f=4(v+6e)-3(M+7e)$ and the final count is

```math
N=v+6e+2f=30M-15v=435m+60\ell-15u.
```

Every occurrence is now counted four times per variable. Since $`u\le\ell\le3m`$, we have $`N\ge190u`$.

## Graph on arbitrary rows and tables

An address query followed by a query of the selected table bit is a binary rectangle split with at most four outcomes. Store a known test by fixing a row address and the value of that cell on the column side. A constant number of tests therefore costs constantly many rectangles per state. Forgetting tests enlarges a child. Merge only into a state justified by the tests retained. A transition into a containing state can be bypassed. All steps below use binary splits, with empty cases deleted if desired.

**Find a violated group on representatives.** Retain addresses and decoded bits of the three switches. At $(0,0)$ use Off. In cases needing a jump, scan from the first bit until the first change, retaining just the first bit and the current bit with their addresses. At the final step compare to the complement of the first. There are $O(m)$ states, even after forgetting the prefix, since the current bit is still the first bit along each continuing branch.

* At $(1,0)$ take a jump $i$. If $`g_i=0`$ use Selection. Otherwise check the at most three tests in $`R_i`$ and use Test on a mismatch or Main on success.
* At $(0,1)$ take a jump and read $`g_i`$. Use Equality on disagreement with $h$, Agreement otherwise.
* At $(1,1)$ with $h=0$ take a jump. Use Selection for $`g_i=0`$, Equality otherwise.
* At $(1,1)$ with $h=1$ run the starting graph. Pull it back by projecting the rows and tables to the original coordinates, intersecting each rectangle with the switch state. This is valid even if $E$ projects onto a strict subset of $A$. At its output $i$ query the addresses and selected bits of $`R_i`$. They must witness the violation. If $`g_i=1`$ use Main, otherwise Equality.

The switch states multiply the starting size by at most a constant. At each group reached the tests and their addresses are fixed. Use the pad or read the bounded number of split bits to find a violated triple in $H$. Share the next steps by the triple and the addresses of its three representative tests, forgetting every other restriction.

**Verify a copied triple or a link.** Read the actual three occurrence tests. If all are true, the copied triple fails. If position $j$ of a chain is false, its first test is known true. Pass to the common state for this signed chain, $j$ and the two endpoint addresses. Its rectangle imposes just the true first and false current test. Read position $j-1$. If true, the link entering $j$ fails. If false, retain the first test and the new false position and decrease $j$. When $j=2$ the first test already certifies the break.

This backward walk needs $O(1)$ states per chain position over **all** starting triples. It retains no history of interior addresses. In particular an unbounded number of uses of a switch costs only linear total space. For a broken link read $t$. If it is one use the padded implication. If it is zero read the four private bits and select a failed enforcer clause. This covers every assignment at every entry state.

**Finish at a final clause.** Reach a shared state for the selected violated triple before deficit replacements, indexed by its address pattern. At a replacement read the two fresh bits and take the unique failed descendant. Only the three original variables in that group can have deficits, each at most two. Even allowing all six replacements costs constantly many tests and states per starting triple. Output the final clause. All joins go forward through these phases or to a smaller chain position. Charging each state just once proves (1).
