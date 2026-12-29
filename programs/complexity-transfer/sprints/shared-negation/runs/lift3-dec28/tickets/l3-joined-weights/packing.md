# Share prefix tables by residue and combine the repetitions

**WINDOW · circuit · candidate improvement.** The [complete supplier](supplier.md) and [full conversion](transfer.md) suffice at eight. Two further savings are available. First the width bound itself permits deterministic sharing across most counts without any random ordering. Second one amplification in the composed circuit suffices for two different sources of error.

## One table per live residue

Use the supplier notation $`n=2M`$, $`A=M+g-1`$, $`u=\lceil\log_2(n+2)\rceil`$, lower anchor $a$ and prefix length $i$. Form *all* the predicate bits
```math
 G_{i,w}=[\,|T\cap[i]|\ge w\,]\land[\,|T\setminus[i]|\ge a-w\,],
        \qquad 0\le w\le a .
```
At each prefix the live $w$ lie between $`a-|T\setminus[i]|`$ and $`|T\cap[i]|`$. The difference between the endpoints is $`|T|-a\le g-1`$ on every promised input, even on a high failure at the lowest anchor. Thus a residue $`s\in\{0,\ldots,g-1\}`$ contains at most one live $w$. It need not be known which one. No mask outside the interval is used to justify uniqueness.

For each anchor and prefix make only $g$ table collections, one per residue. Use the previous initialization, placed at residue zero and only when the zero count is live. Require the following two gate signals for outgoing data from the preceding prefix, where $i$ is the destination prefix length.
```math
 \begin{aligned}
  U_{i,s}&=\bigvee_{w\equiv s\bmod g}(G_{i,w}\land G_{i-1,w}),\\[0pt]
  V_{i,s}&=[i\in T]\land\bigvee_{\substack{w\equiv s\bmod g\\ w\ge1}}
                     (G_{i,w}\land G_{i-1,w-1}) .
 \end{aligned}
```
All counts in the displays are restricted to $`0,\ldots,a`$. The skip computation from residue $s$ requires $`U_{i,s}`$. The include computation from residue $`s-1\bmod g`$ requires $`V_{i,s}`$. Apply the guards on **every** outgoing bit of the corresponding computations. A dead destination has neither guard. In a live destination each true guard identifies the exact required live source by uniqueness, even at wraparound. Merely testing the destination residue could copy an unrelated live old count.

There is just one operation in an include transition that depends on the actual integer $w$. It tests the new equation. For each possible row entry $`b_w`$ in any real column, auxiliary column or named target, supply its two candidate values $`z=0,1`$ with
```math
                  \bigvee_{\substack{1\le w\le a,\ w\equiv s\bmod g\\ b_w=z}}G_{i,w}.
```
The conditions on $`b_w`$ are constants of the fixed circuit. Whenever the include guard holds these two wires are exact. Use the positive two-sign Boolean product of a coefficient and a coordinate before summing, checking the named right side by equality of signs. When the include guard fails, no row output from it is used. This also covers $`w=0`$, where no new equation exists. The real coordinate being added is always $i$, and the label maps are the same at all prefixes. The auxiliary matrices have fixed **column names** and a common row order. Changing the destination list requires only the same bounded series of additions of old tables.

By induction every live residue therefore implements the original live count exactly, as a table of flags, including any behavior on collisions. A disabled input branch gives zero in both constructions because the original dead source contains no complete row. At the last prefix the only possible live count is $a$, so reading residue $`a\bmod g`$ with the last guard suffices. This proves equality of the two implementations on every mask in the interval, without requiring a good random trial or making any claim on unpromised weights.

## Physical count

At a fixed anchor and prefix one shared selection over all $w$ costs $`O(M^2)`$ gates for all residues together. Indeed there are $`O(M)`$ real and extra column names including all right sides, and each pair of a count and a name enters just one residue and one value. The $U,V$ tests take $`O(M)`$ additional gates. The selected row wires feed every occurrence of the same check. Gate counts include all OR trees.

The $`O(g^2 M)`$ table collections, over all anchors and prefixes, still have $`O(M)`$ names per collection and cost $`O(M)u^{O(1)}2^{d+2q}`$ per name as in the [unshared calculation](supplier.md#gate-price). Multiplying a selected coefficient by a coordinate with both signs adds only a bounded cost per coordinate. Selection, initialization, all threshold tables and the final checks are included in
```math
        s_1=M^3\,2^{37g+O(\sqrt{\log_2 M})}
```
for one trial. Taking the majority of $`2n+1`$ independent trials as in the [standalone supplier](supplier.md#simultaneous-guarantees-and-deterministic-wiring) yields a deterministic circuit for both signs of the full central promise, of size
```math
        s=M^4\,2^{37g+O(\sqrt{\log_2 M})}.                              \qquad (8)
```
This is already $`2^{O(g)}M^{6-\epsilon}`$ with fixed $`\epsilon=1`$. No condition on the actual matrix in a trial is supplied to the circuit.

## One amplification after composition

Now revert to $`P=16v`$, $`M=16P`$, $`D=1+\lfloor P/g\rfloor`$ and the two grids of [the transfer](transfer.md#two-sorts-of-positive-calls). Using exact suppliers of size (8) separately in (2) costs $`O(D^2(s+1)+D^3+P^2)`$. We can do better for the original single output.

In one first-stage trial, after choosing the matrix for a call, sample **one** $`s_1`$ circuit conditionally on that fixed matrix with fresh independent randomness. A trial discarded in the global regularization is still a constant. For a fixed original word the supplier only needs to be right on the one induced mask of that draw. The error bound at the [three trial properties](supplier.md#simultaneous-guarantees-and-deterministic-wiring) is actually at most $`2^{-g}`$ eventually, since $`g\le\ell\le u`$, $`p=16u+1`$ and the leading term is $`4\cdot2^{-18u}`$. This bound is uniform in the fixed matrix and every mask that reaches the promise. Adding it to the earlier error estimate gives at most $`9\cdot2^{-g}`$ per required answer.

Use the same least odd $N$ at least $`16P/g`$ independent joint draws per index. For $`g\ge16`$ we have
```math
            2^N(9\cdot2^{-g})^{N/2}\le 2^{-Ng/4}\le2^{-4P}.
```
Union over $`2^P`$ words and all required grid answers again yields fixed wiring. Dualizing the entire complementary computation is still exact as Boolean dualization, including any erroneous individual trials. Keep the **inner bitwise votes** across old label maps. They ensure a composed prefix update is sound. We save only the extra repetition of whole supplier decisions. No claim is made that an individual $`s_1`$ circuit solves every mask of (1).

The complete size with both closures, the weight selector, final guards and output is therefore
```math
       O(D^2(s_1+1)+D^3+P^2)
           \le P^5\,2^{37g+O(\sqrt{\log_2 P})}/g^2 + O(P^3).
```
The NOT count remains $`\lceil\log_2 D\rceil`$. On every sufficiently large order at any fixed cap $`P^a`$ with $`a\gt5`$, take $`g=\lfloor c\ell\rfloor`$ for fixed $`0\lt c\le1`$ with $`37c\lt a-5`$. This gives $`\ell-L+O_a(1)`$ NOTs. In particular $`c=1/16`$ fits eight by this joint price. Even using the deterministic suppliers separately in (2), $`c=1/32`$ fits eight. The latter choice costs $`P^{7+5/32+o(1)}/g^2+O(P^3)`$ at most since $`6+37/32=7+5/32`$. At the midpoint or slower diverging widths, joint size is $`P^{5+o(1)}`$. These are all-order claims on the very same fixed family, conditional for the matching lower comparison on the three premises stated in [the transfer](transfer.md#amplify-dualize-and-select-once).
