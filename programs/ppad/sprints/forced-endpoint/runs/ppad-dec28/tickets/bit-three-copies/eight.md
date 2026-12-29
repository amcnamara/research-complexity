# Width and use even at one known path length

The [construction](three.md) works for every source-valid pair. Here is a separate quantitative test on unique-answer inputs. Fix **four label bits**. Require a projection to work only when the entire mutual graph is a path of **exactly eight edges** from zero and isolated vertices. The target must be legal, have a valid source and have all answers of the right colour. Permit any behaviour elsewhere and arbitrary signed, nonuniform projections.

With $`s=2^k`$ wires and $L=(s-4)(2k+4)$, let $`U_2`$ count positions of the source used zero, one or two times across both target maps. For locality two and target label width $m$ I obtain

```math
 U_2=O\left(\sqrt{s(m+s)k}\right).
```

Thus linear printed length requires at least three occurrences of almost every position. With a cap of three it requires **exactly** three for all but $`O(L/\sqrt{\log L})`$ positions, even counting only target name fields. This last qualification uses the fact that only $8m=O(s)$ source positions can touch a target truth slot at all. In particular $`N\ge(3-o(1))L`$, where $`N=2m(2\lceil\log_2 m\rceil+4)`$. We also have $`m\ge(3/2-O(1/\sqrt{k}))s`$ with no cap. Indeed for $`m\le2s`$ use $`2m(2k+6)\ge3(L-U_2)`$, and for larger $m$ this is immediate. If $`U_2\ge\delta L`$ with fixed $`\delta\gt0`$, then $`m=\Omega_\delta(sk)`$ and $`N=\Omega_\delta(L\log L)`$.

The proof changes the [previous promise test](../bit-promised-copies/promise.md) at `191f8a425603db48e66d077b27dc1308cface816`. Its successful path has two edges and the blue ones have one or three. Just padding those cases uniformly could never give this family. Here the source can count exactly the same number of edges and isolated labels on the two sides. The changes are three disjoint requests, three separately controlled detours and a shorter suffix whenever a detour was added.

## 1. Three requests for the same table

I use the [cover proof](../bit-promised-copies/roles.md) at the above revision. The following gives the precise changes. Use its same domains $`D_i\subseteq[q]^2`$ of size at least $`q^{31/16}`$, injections $`\phi_i:D_i\to V`$, $t$ words with $`\log t=o(q^{31/16})`$, and joint filters $`h_i:D_i\to[4]`$. Again $`q,t\to\infty`$. Use a table $`T:V\to\{0,1\}^3`$. A role now selects **one** of the three bits. There is just one demanded bit per word.

For some $T$ and for any collection of $`2^{o(t)}`$ filter tuples there is a role assignment such that covering all points by hits takes $`2^{\Omega(t\log q)}`$ witnesses. A witness specifies demands, pins on at most $t/12288$ words, a filter tuple, required filter values on the remaining words and a rectangle on their row and column vectors. Hits require matching pins, rectangle, filters and demands. Forbid acceptance when all wrong demands are confined to one role and at least one is wrong. All other errors are free.

To verify the variant, use equation (1) of [the matrix argument](../bit-promised-copies/roles.md#2-each-filter-has-a-difficult-request) with the same mass and norm thresholds, now applied to one demanded bit. If every test failed, the separation, singular value truncation and rounding there would give **24** predictors, indexed by four filter values, three roles and two demands. For each filter value, require a unique predicted bit in each of the three roles. Together these determine at most one triple per filter value. At the actual filter value the triple is correct except on at most $`24|D_i|/256+O(q^{7/4})`$ cells. Thus the list of size four still succeeds on more than three quarters of the domain. The union bound over $`2^{O(q^{7/4}\log q)}`$ descriptions and $t$ grids gives the same contradiction. No filter family had to be fixed to choose the table.

For each tuple each coordinate therefore has a difficult role with at least a $1/512$ fraction marked. Independent uniform role assignments over three choices give at least $t/6$ matches for every tuple simultaneously by the same exponential tail bound. A uniform independent sample of the cells has at least $1/1024$ of these matches marked for every tuple with probability $1-o(1)$. After the pins, at least $t/12288$ such positions remain. Some role contributes at least $`j=\lfloor t/36864\rfloor`$. Freeze all other cells at a hit and apply [the signed rectangle estimate](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role). On this slice every acceptance is correct, giving probability at most $`(512q^{-3/16})^j`$ for any one choice of the set and witness. Summing over at most $`2^t`$ sets gives the stated lower bound. The restriction to hits before freezing remains essential.

## 2. An eight-edge path

Let $a,b,c$ be the conjunctions that the demands of roles one, two and three respectively are correct. Empty conjunctions pass. For a single flag failure make one of three changes before vertex $6$. Here are the exact proposal tables, with any unlisted output zero. The third column records the **only** flag the joint source array needs at that input.

| Label | $(F,G)$ | Flag |
|---|---|---|
| $0$ | $(1,0)$ if $a$, else $(9,0)$ | $a$ |
| $1$ | $(2,0)$ if $a$, else $(2,9)$ | $a$ |
| $2$ | $(3,1)$ if $b$, else $(10,1)$ | $b$ |
| $3$ | $(4,2)$ if $b$, else $(4,10)$ | $b$ |
| $4$ | $(11,3)$ if $c$, else $(5,3)$ | $c$ |
| $5$ | $(6,11)$ if $c$, else $(6,4)$ | $c$ |
| $6$ | $(8,5)$ if $a$, else $(0,5)$ | $a$ |
| $7$ | $(0,0)$ if $c$, else $(0,8)$ | $c$ |
| $8$ | $(7,6)$ if $b$, else $(0,0)$ | $b$ |
| $9$ | $(1,0)$ | none |
| $10$ | $(3,2)$ | none |
| $11$ | $(5,4)$ | none |

The full mutual paths on all the cases used are

```math
\begin{array}{c|l}
(a,b,c)&\text{labels in path order}\\[0pt]
111&0,1,2,3,4,11,5,6,8\\[0pt]
011&0,9,1,2,3,4,11,5,6\\[0pt]
101&0,1,2,10,3,4,11,5,6\\[0pt]
110&0,1,2,3,4,5,6,8,7.
\end{array}
```

All other labels are isolated. The extra vertex inserted by a failed first or second flag compensates for the lost last edge. A failed third flag omits vertex $11$ and adds the final edge to $7$. The answer is red only on full success among these four cases. The proof uses no target assertion on any of the four remaining flag settings.

## 3. Reduction and costs

Here are the details for applying [Sections 2–6 of the promise proof](../bit-promised-copies/promise.md#2-realizing-the-switch-with-available-positions). Count gates with $p$ available positions in a single name as $`M_p`$, with available meaning at most two occurrences. In the nontrivial range $`\sqrt{k}\le p\le k`$, $`m\le sk`$, $`M_p\gt s/k`$, choose the largest power $`r\le M_p/128`$. Discard the first $4r$ and last $16r$ wires. Reserve the same $16r$ control gates and $r$ possible query gates. For large $k$, wire $r$ and its one-bit variants can still supply the zero and one anchors with four inputs. Reserve the aligned $r$-entry table block, with preparation space in the gap of at least $91r$.

For each input label, a constant-size decoder selects the required flag in the table above. Each table entry supplies just the bit for that flag, using two three-gate multiplexers and putting the final OR in the aligned block. Each query copies one entry by its address. After the queries, check equality to its one-bit demand conditional on the query role matching the selected flag. Two bit comparisons and their conjunction check the role, and a comparison, implication and conjunction update the current flag. The $16r$ suffix suffices, including fixed label logic and eight output copies. Use two independent control bits per role, restricted to three codes, and one per demand. Together with the table this uses $3r+3t$ controls.

In particular the [field cut](../bit-promised-copies/promise.md#3-keeping-the-joint-tests-independent-of-the-controls) still protects all controls and yields $`t=\Omega(M_p p/k)`$ active words, with $`\log_2 q=\Theta(p)`$. All designated names are legal on every cell by completing with matching demands to the first path. The [index restrictions](../bit-promised-copies/promise.md#4-limiting-the-collection-before-choosing-roles) therefore give the same $`2^{o(t)}`$ collection before the roles are fixed.

Use Section 1. For each product point choose its true demands and take a red target sink. As in [the saved-view argument](../bit-promised-copies/promise.md#5-a-small-cover-from-a-projected-red-sink), save the mutual pair, the demand vector, all truth bits and addressed values on that pair, and one failed composition coordinate with the indicated records pinned. There are $O(k)$ pins, less than $t/12288$ eventually. The witness costs $`O(m+t+k^2)`$ bits. The non-designated checks form a rectangle, and each word contributes at most two joint read bits. Any accepted error in just one role gives one of the three blue paths and still has the red sink, impossible. Thus $`m+s=\Omega(t\log q)=\Omega(M_p p^2/k)`$. The remaining ranges are trivial as before. Summing over thresholds and charging all $4(s-4)$ truth positions gives the claimed $`U_2`$ bound.

The premise here concerns the description map only. In particular it cannot be imposed on an arbitrary separator. With three read bits a filter can report the whole triple, so this test is consistent with [the linear upper bound](three.md).

[Eight.lean](Eight.lean) verifies the three source conditions, equality of the **entire** mutual edge relation to the consecutive pairs on the listed simple paths, path length and last label in every used case. It also checks the new three-way counting step. From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-copies/Eight.lean` with Lean 4.19.0. Theorem `paths` reports `propext`, and `slice` reports `propext` and `Quot.sound`. The adaptations to the matrix, layout and witness arguments are handwritten and inherit the review status of the earlier proof.
