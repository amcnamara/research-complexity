# Paying for the comparison

Use the [model, construction and counts](wires.md) with $R,L\ge1$ and $R\le C\log_2(m+1)$. The condition on a good helper at print $X$ is

```math
r_X\le R,\qquad L_X\le L.
```

There is no bound on the original $t$ beyond the vertex space. The cap $L$ can be universal. For a partial matching and exact local coverage one can take both caps to be a bound on the unmatched count.

## Quantifiers and gate inequality

A fixed circuit per length, of price $p$, on $X$ prepares $a\ge1$ sets of parameters. For each set allow a fixed template taking those parameters, the original bits and the local names. Include in $h$ a bound per template on gate count, name lengths, parameter length and number of output bits, for the crossing and both internal proposals together. This also accommodates dynamically produced gate lists via ordinary bounded circuit evaluation, paying for its multiplexers. All circuits terminate on every input. For every $X\in\mathcal D_m$ at least one set must be good. No index of a good set is given. The family of templates and the producer must work for **all** prints at that length. Guessing an unrestricted polynomial string separately per print is excluded from this budget.

There is $M_0=O_{K,C}(m+h)$ such that at any common $M\ge M_0$ and any $L'\ge L$,

```math
\begin{aligned}
F_{\mathcal D}&\le W_{\mathcal D},\\[0pt]
W_{\mathcal D}&\le p+a Q F_2(M,L')+
 a\big(N_K(m)+N_2(M)+h+2^R\big)^{O_{K,C}(1)},\\[0pt]
Q&=O(m^3 R^5 16^R).
\end{aligned}
\qquad (2)
```

For $R=1$ take $Q=m$. The first inequality selects a wire. The second applies to every eligible separator with its actual price substituted. All calls on mixed, invalid or out-of-cap prints can return arbitrary bits. The analysis uses only calls on a good construction. The price of checking the final word is included. No computation of either global count or test for a good index is charged or needed.

### Entire prints

For each parameter set, both graph proposals from [the construction](wires.md#exact-number-of-answers) take $O_K(m+h)$ gates after fixing $X$ and the parameters. Expand each original table in constant size with its actual names as taps. The role tests require only a constant number of copies of these maps. A root uses its old ports and directions. A named vertex tests its copy, the proposed internal step with its reciprocal and any crossing using just a constant number of local calls. Width, padding checks, zero tests and multiplexing are within the same bound. The original print used as data inside a helper can be hardwired, one bit at each use if necessary. The outer circuit has to generate these bits.

Attach any one of the [parent block labels](../bit-growing-choice/transfer.md#the-physical-circuit) to the projected $m$-bit vertex $v$. For the stated $R$ they take $O_C(m)$ gates. Apply the [linear compilation](../bit-agreement/two.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185`. It preserves each genuine answer exactly once with the required first bit and the old answer fields recoverable. This step uses the whole graph, with no reliance on reachability. Append zero outputs in both maps for padding. Only all-zero added coordinates can be incident. Thus each print has exactly $L_X$ answers on a good set, even if their labels coincide.

The compiler is polynomial time on explicit lists of these sizes. Unroll it, including hardwiring the helper parameters, producing each old map with its named taps, changing addresses, printing arities, shifted truth tables and every padding bit. A bound polynomial in $N_K(m)+N_2(M)+h$ per call suffices. The producer's $p$ gates can fan out to all calls. Expanding the other polynomial parts independently for each copy is already within (2). The $aQ$ physical separator copies are an upper bound. Any common subcircuits may be shared. There is no condition on the implementation of an optimal joint circuit.

### The smaller set to encode

Let $`V_X=\{v\in E:n_v\ne0\}`$ for a good set. For **every** Boolean label $\ell$ of projected words the possible replies are exactly constrained by membership in $\ell(V_X)$. Every member of $V_X$ occurs, all target answers project there and their repetitions do not affect unanimity. When $R=1$ this forces every coordinate separately.

For larger $R$ use the [odd-sum argument](../bit-growing-choice/transfer.md#the-sign-identity) at `c40eaa38f1502ad1c5944b91869e67a36e0a1338` on **distinct** members of $V_X$. In brief, $mR+1$ fixed maps to a power of two between $R^2$ and $2R^2$ include an injection on any set of at most $R$ words. This follows by a collision bound of one half for a random binary linear map and a union bound over padded $R$-tuples. Encode each word in its own marked block for the selected map. The maps and codes depend only on length and cap.

At each evaluation of the outer polynomial code, at least a $2^{1-R}$ fraction of the binary linear forms agree on the symbols. This is the annihilator of at most $R-1$ differences. On a column, averaging the correlation sign of the received bit over the first codeword plus a random subset sum of its differences with the others gives one for unanimous columns and zero for every mixed column. No consistency across mixed columns is needed. Some odd sum therefore has correlation at least $2^{1-R}$. The [list bound and charged implementation](../bit-growing-choice/transfer.md#standard-list-theorem-and-its-cost) using [Guruswami and Sudan, Theorem 8](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5) recover a polynomial list containing such a sum at cost polynomial in $m+2^R$ and within the stated $Q$. On an injective map at least one block is marked and each marked word of that sum is original. Neither the argument nor the list step requires $`|V_X|`$ odd.

Test candidate blocks on the **old** print for inequality to $s$ and exactly one mutual direction. Evaluating a table by multiplexing every address against a proposed vertex costs polynomial size, even separately per candidate. Select all output bits using one common first passing index across lists and parameter sets. A spurious list entry can win only if it is itself an original answer. This last validation does not guarantee a prescribed survivor when candidates outside $V_X$ also pass. Any claim about emitting only prescribed survivors needs a stronger argument.

## Scope at larger widths

With $a,p,h$ polynomially bounded, (2) yields polynomial joint size from polynomial separator size under the physical cap at a polynomially larger width. This includes a separator for all counts. If the hypothesis uses a schedule $c(M)$, choose a width with $c(M)\ge L$ or directly verify coverage of all the good labelled images. The support bound alone cannot justify a call to a logarithmically capped separator. For $K\ge2$ simple padding embeds the locality-two calls at locality $K$.

For example take a nondecreasing $r(m)=O(\log(m+1))$, positive integer valued. For **any** class containing all valid rows with $t\le r(m)$ and admitting polynomially many polynomial-cost helpers with $L_X\le r(m)$ for at least one helper on each row, polynomial $F_{\mathcal D}$ and polynomial $W_{\mathcal D}$ are equivalent. Use $R=L=r(m)$ in (2) and pad to $M\ge m$. On every good set all transformed prints belong to the class at the new width. The small-count rows can always use an empty matching and no internal steps. A class restricted to just certain large rows need not contain those prints. In that case (2) remains a comparison to an external separator.
