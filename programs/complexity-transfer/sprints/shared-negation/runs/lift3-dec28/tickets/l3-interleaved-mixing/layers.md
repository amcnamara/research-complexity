# More switchable equations than the midpoint count

Keep [the fixed host, simultaneous installation](installation.md) and [the joint index](index.md). The budget there gives $`O(P/\ell)`$ individually varying ranks of constant range. Here we add
```math
           \Theta(P/L^4)=\omega(P/\sqrt{\ell})
           \qquad (14)
```
**independently deletable rows** on shared unknowns, with a comparable raw switch on every row at once. This is a count of rows. Their independent contribution to projected dimension can be much smaller. The extension retains all earlier applications of (7) for its chosen partition and rank prescriptions.

## Optional equalities on coded bits

In each program reserve a second fixed subgraph for $h$ layers of matchings between two lists of $`r=\Theta(n)`$ exposed coefficients $`a_i,d_i`$. Take $r$ a power of two and $`1\le h\le b=\lfloor\ell/L^4\rfloor`$. These are actual variables at the interface with the generic program, which can impose arbitrary additional equations of the previous incidence budget on them, the data and other unknowns. This allows independent linear recodings in the definitions of the two lists. In particular $a=z$ and $`d=\tau\mathbf1+y`$ allow the permutation layers of (11).

Within layer $j$ impose rows
```math
               a_{\pi_j(i)}+d_i+s_{ji}=0
               \quad(1\le i\le r).
```
Each $`s_{ji}`$ has its **own** one-bit leaf. The allowed tuples are just zero when present, and zero and the unit tuple when deleted. All $hr$ mask coordinates are thus independent and reinstatement in every order is possible by raw deletions. Wire copies of each list to all layers by equality trees. Permute the first list in each layer by the two-wire switches from [the installation](installation.md#data-and-programs). Use parity and the permission leaf at each output. Pin every unused incidence to zero. Use this entire subgraph, including the fixed subdivision wires, as one piece for purposes of the following recognition test. It has the $2r$ distinguished exits and may have other pinned boundary edges.

The generic program and these additional diagrams together still cost $`O(nb\log(2nb))`$ vertices before routing per program. Subdivide the combined graph, including fixed ports for the generic program to read the exposed bits. Assign the wires once so the boundary cuts each such wire once. This does not affect the delivery tree or terminal counts. Reserve a sufficiently small fixed multiple of $n$ bit positions in advance, choosing the live data after routing as before. Unneeded variables can be copied to a free end. Keeping the switchable layers in a program discarded after the routing is harmless if the generic part allows the all-zero assignment on the exposed bits independently of the demand.

Use the same fixed graph for every mask and every permutation. There are $`\Theta(P/T)`$ retained programs. Their total number of optional rows is $`\Theta(hP/\ell)`$, giving (14) at $h=b$. Even all the **ordered pairs** of endpoints can be different within a program by choosing distinct cyclic shifts, since $`b\lt r`$ eventually for $`T=\lceil\ell^u\rceil`$ with fixed $`u\gt2`$. Any individual row can reverse the answer with all other optional rows deleted. Require its first endpoint to be zero and its second to equal $`\tau`$. This is allowed in the generic program. Equivalently for the displayed instance of (11), give the two participating demands failures and all others success, with $z=x$. In the first case both sides separately can satisfy their equations with private copies of the exposed coefficients. With the shared coefficients the present row makes the system inconsistent and deletion repairs it. By [the two expanding graphs](installation.md#why-the-earlier-propagation-stays-undecided) these are actual tests of both signs outside the earlier common agreement. For any fixed mask the surviving coupling consists of equality within each component of the graph of **present** rows. This follows by transitivity, with the converse obtained by setting each free leaf to the sum on its row.

## Recognition without extra inputs

Fix the partition and all rank prescriptions of (7) on the rest of the host. In particular the packed data tasks and the $O(n)$ earlier permission positions per program retain their rank intervals. On the new pieces permit **either** of two modes for the entire collection.

* All sites there obey the earlier individual exact rank requirements. Choose the ranks of the intended fixed and programmable sites, and the rank for a present row at its permission leaf. In this mode ordinary rank decoding is valid even for unrecognized wiring.
* All the pieces are recognized. Verify every fixed menu exactly, every leaf in its two possibilities, and every switch in one of its two legal joint settings, including pinned incidences. This mode allows all row masks simultaneously.

Both modes can be tested by a constant number of aggregate positive bits with prescribed values. For recognition split into bounded checks, one per fixed menu, permission or switch. For a fixed menu require every prescribed tuple present and forbid every extra tuple. For a leaf require zero present and forbid everything outside the two allowed tuples. The two full patterns at a switch are incomparable. Require containment of at least one pattern, and forbid containment of a pattern together with any tuple extra for that pattern. Take the AND of all positive requirements and the OR of all forbidden hits. Also check both exact rank conditions from the first mode by their two aggregate tests. Each aggregate bit costs linear size. Exact values are available through the shared sum. On a recognized switch each pattern gives a positive test of its own setting by containment.

## Recover every component using one count

For each piece compute a positive bit $D(i,j)$ expressing **disconnection** of any two exposed positions. This is possible even though *presence* of a row has the wrong sign.

1. Send one-hot source labels through every switch network. Both switch settings have containment tests. One AND per path choice followed by OR at the selected output suffices per bit. On a recognized word this gives the exact permutation with no signed input. A mismatch to a given label can be read by OR over other labels, with all such omissions obtained in linear size per list by prefix and suffix ORs.
2. A possible edge is missing in a layer exactly on a mismatch or if the corresponding deletion tuple is present. AND these bits over the layers to test absence of a direct edge. Use constant absences within a part and zero on the diagonal. To allow an extra intermediate vertex $k$ replace the current entry for $i,j$ by its AND with $`D(i,k)\lor D(k,j)`$, reading the old table on the right. Inductively this excludes paths using just the allowed intermediate vertices. This computes all disconnections in $`O(r^3)`$ gates.
3. Order the positions in each piece. Set $`R_i`$ to the AND of the disconnection bits to all earlier positions. Exactly the first position of each component has this flag. Add the $`R_i`$ themselves as summands in the final early score $S$ of [the joint index](index.md#the-actual-not-word). Their **total** uses $`O(P/\ell)`$ slots across all programs. Include the constant number of mode bits there too. All summands have positive raw circuits even on unrecognized words, where their interpretations may fail.

The reverse comparator identities recover the complements of all $`R_i`$ from the one score. On recognized words use
```math
  E(i,j)=\bigvee_q\ \bigwedge_{s\ne q}
              \big(\neg R_s\lor (D(i,s)\land D(j,s))\big)
              \qquad (15)
```
within a piece. This says that there is at most one component representative connected to at least one of $i,j$. Each has a unique representative, so (15) is **connection**. Both signs of the full projected system now follow. Use a fixed potential equation on every pair, imposing equality when connected and the vacuous equation when disconnected. Enforce all pinned exits too. The tests require no separate rank for any matching, order, or piece.

## Cost and coverage of the decision

On the recognized mode keep the rest of the decoded projections and replace all the pieces by their recovered equalities. The other mode uses the individual-site projections throughout the pieces. Ignore the branch for a mode whose test failed. On either valid branch, feasibility of its recovered system is equivalent to feasibility of the joint hulls. In (15) it even suffices to connect each vertex to its representative. If both modes hold their results coincide. The accepted activity predicate requires the rest of the host to be active and at least one of the two modes to hold. It and its complement are available before the fine search, using only the mode bits and the earlier activity checks. This gives the same actual-word formula (9) with the enlarged $S$ and activity.

With $`n=\Theta(T/\ell)`$ the extra work per program before the last NOT, apart from the common sorting and reversal, is
```math
       O(h n^2\log(2n)+n^3).
```
This pays for the label routes, omissions, edge tests, recognition and the whole table. For $`T=\lceil\ell^{5/2}\rceil`$ the extra total is $`O(P\ell^2)`$, including $h=b$. Thus for this choice **(13) and the original mixed gate bound both persist**. For any fixed $`u\gt2`$ the extra cost is $`O_u(P(\ell^{u-1}+\ell^{2u-3}))`$, still within the $`O_\epsilon(P^{1+\epsilon})`$ bound on all ordinary ancestors for every fixed $`\epsilon\gt0`$ with the local shift constant chosen accordingly. Beyond the NOTs the direct (15) costs $`O(n^4)`$ per program. Even using every pair gives $`O(Pn^2/T)`$ potential extra rows. With $O(P)$ variables the insertion calculation uses $`O(P^2)`$ gates per row and fits $`O(P^4)`$ in total since $u$ is fixed.

Only the constant in the $`O(P/\ell)`$ early range changed. Choose the multiplier in the fine width after it. This proves the same full $`O(P^6)`$ price and $`\lceil\ell\rceil-17`$ NOT limit for the extended union. Both the active decision alone and the fixed-score one-sided witnesses still cost $`O(P^4)`$ gates. In the latter use the new modes at the proposed early flag. The original hard product remains present by leaving the exposed bits at zero, or by allowing them freely with all additional rows deleted. Therefore (12) still holds on the enlarged union. The conclusion applies even to all interleavings of the $hr$ row deletions in every program, all masks and all new choices of the matching permutations on the same physical circuit.

The bottleneck for this example is the number of exposed coefficients. Every effective deletion splitting a component increases their component count. Along one increasing deletion chain at most $2r-1$ such increases occur per program, even when every row could matter on a different mask. Arbitrary higher-arity projected constraints need a further argument. The calculation uses the equality structure **after** the coding and does not bound the interval count outside the two modes and the other prescribed rank conditions.
