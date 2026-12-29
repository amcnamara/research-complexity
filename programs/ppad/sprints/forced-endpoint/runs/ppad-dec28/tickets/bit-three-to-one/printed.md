# A direct bound for reading local records

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Exchange bound](exchange.md) · [Finite checks](check_records.py)

**Claim.** At input locality eight there is a family with $m=21L+8$ vertex bits, for $L=4n$ as in [the exchange proof](exchange.md), on which any deterministic three-to-one map needs

```math
4(p+4q+e)\ \ge\ n+1. \qquad (3)
```

Here a single read gives the entire list of names and truth table of an arbitrary input proposal coordinate. The charges are $p$ for preprocessing, $q$ per whole target proposal and $e$ for decoding a candidate's colour, including any access to the original description. The target may itself use any locality. All other computation is free. There is no side information about the instance. The quantifier is over transformations correct on every promised input, with these worst-case budgets on that promise. As in the exchange proof, cap over-budget runs and fill in defaults on missing branches so that the target provides an answer or a failure name on controls.

Thus an endpoint check with all costs counted needs a linear number of records in the worst case. For a target with $h$ coordinates, if each target output bit can be evaluated in at most $a$ reads after preprocessing, take $q=ha$. Full construction from the printed description may read everything and so is outside the excluded costs.

## Encoding the pointer rows

Use any input to the exchange proof, including its controls, completions and deletions. Its nonself proposals are all reciprocal. The missing default is self, so a spare vertex has a loop. Reindex publicly from $1$ to $L$, red labels first and $s=L$ last. This relabelling costs no probes.

Use a tag $T$ with codes $H,F,R$ represented by $00,10,01$, and five arrays $X,A,Y,B,C$ of length $L$. The prefix array of a vector records the successive ORs, and a prefix through $l$ means keeping positions through $l$ and zeroing all later positions. The clock $C$ consists of $l$ ones followed by zeros. A hub $H(i)$ has $`X=e_i`$, its prefix array $A$, and everything else zero. For each nonloop edge $`i\to j`$ make the path

```math
H(i)\to F_0(i,j)\to\cdots\to F_L(i,j)\to
R_L(i,j)\to\cdots\to R_0(i,j)\to H(j).
```

Both interior tags keep $`X=e_i`$ and $`Y=e_j`$. At $`F_l`$ keep the full prefix array $A$ of $X$ and the prefix through $l$ of the prefix array $B$ of $Y$. At $`R_l`$ keep the full $B$ and truncate $A$ instead. Dropping old loops leaves their hubs isolated.

Here is a list of local tests. Use $`A_0=B_0=0`$. The first group has $L+3$ tests.

* Check the tag. Require $`C_1=0`$ at $H$. Require $`C_{i+1}\Rightarrow C_i`$ at each adjacent pair.
* Require $`A_L=1`$ unless the tag is $R$, and $`B_L=1`$ when it is $R$.

Use seven more tests per position $i$, with $`S_i,P_i`$ denoting the original row. Each equality guarded by a tag is a separate implication.

```math
\begin{aligned}
 A_i &= ([T\ne R]\lor C_i)\land(A_{i-1}\lor X_i),&
 0 &= X_i\land A_{i-1},\\[0pt]
 B_i &= ([T=R]\lor([T=F]\land C_i))\land(B_{i-1}\lor Y_i),&
 0 &= Y_i\land B_{i-1},\\[0pt]
 T=H &\ \Rightarrow\ Y_i=0,\\[0pt]
 T\ne H &\ \Rightarrow\ Y_i=[P_i\ne i]\land X_{P_i},\\[0pt]
 T\ne H &\ \Rightarrow\ X_i=[S_i\ne i]\land Y_{S_i}.
\end{aligned}
```

These tests characterize the displayed words. A full side has exactly one set position by the prefix array, exclusion of a second one and the last-bit check. At $F$, the predecessor equations then determine all of $Y$ from $X$. The successor equation at the set position forces the nonloop edge to exist. At $R$ interchange the roles. This works even with an empty opposite prefix. The other checks force every remaining bit. Conversely, reciprocity and the degree bounds make the tests true on the diagram. The largest test reads six bits, including the two tag bits.

## Both proposals on the data

At $H$ launch forward to $`F_0`$, keeping $X,A$ and writing $`Y_i=[P_i\ne i]\land X_{P_i}`$ with $B,C$ zero. Backward at the source ($`X_L=1`$) stay put. At other hubs launch backward to $`R_0`$, copying $X,A$ to $Y,B$ and writing $`X'_i=[S_i\ne i]\land X_{S_i}`$ with $A,C$ zero. **The right side uses old $X$ in both launch formulas.** If the port is missing, the launch fails the tests and will not be mutual.

Backward at $`F_0`$ return to the left hub, clearing the right side. Forward at $`R_0`$ return to the right hub, copying the right side into the left and clearing the right. At the middle switch tags only, forward from $`F_L`$ and backward from $`R_L`$. The remaining steps retain both one-hot vectors, the full prefix array and the tag. For a growing prefix, forward at $F$ or backward at $R$, use the following rule for the truncated array $D$ of vector $V$. Use $`C_0=1,C_{L+1}=0,D_0=0`$.

```math
C'_i=C_{i-1},\qquad D'_i=C_{i-1}\land(D_{i-1}\lor V_i).
```

For a shrinking prefix use $`C'_i=C_{i+1}`$ and $`D'_i=C_{i+1}\land D_i`$. These equations shift the prefix by exactly one and restore the stated diagrams in both directions. On unused tags write zero data.

Even taking the union of inputs across branches, arity is at most eight. For instance the forward $`B'_i`$ uses the tag and $`C_1,C_L,C_{i-1},B_i,B_{i-1},Y_i`$. The backward $`A'_i`$ uses the tag and $`X_L,C_L,C_{i-1},A_i,A_{i-1},X_i`$. For $`A'_i`$ forward and $`B'_i`$ backward the array at a shrinking step only needs its old entry and $`C_{i+1}`$. For the one-hot vectors, launch or return uses only that position on either side, one fixed indexed bit for the launch, the source bit, tag and empty-clock test. The remaining outputs need only the tag, clock neighbours, clock ends and source bit.

## Excluding every corrupt word

The two-sided check follows the forbidden-predicate method of [Lee, v1.0.0, Lemma 3.1, p. 9](https://zenodo.org/records/25293698/files/Main.pdf#page=9), as used in [the circuit encoding](../bit-agreement/traces.md) at `487445313c539bb2e769e060594e1c6f533e2ac6`. Here we can afford a different table with two bits per test. When its failure bit is $b$, update the two-bit number by $`\rho_b`$ in **both** proposals. The entries in order from zero to three are

```math
\rho_0=(0,0,1,2),\qquad \rho_1=(2,3,1,0).
```

Of the sixteen triples $b,c,a$, only $b=c=a=0$ satisfies $`\rho_c(\rho_b(a))=a`$, by direct substitution. Hence a mutual pair requires every test to pass and every extra bit to vanish at both ends. Conversely passing words with zero extra bits have exactly the intended mutual adjacencies. This also rules out an incoming edge from a corrupt word or a loop at one. Reading the test and two bits costs at most eight arguments.

There are $8L+3$ tests, giving $m=5L+2+2(8L+3)=21L+8$. Move $`A_{L/2}`$ first, then conjugate both proposals by XOR with the public hub $H(L)$ with zero added bits. This mask leaves the colour coordinate untouched. The distinguished vertex becomes zero, proposes itself backward and has a mutual first step. All other endpoints correspond one for one with unchanged orientation and colour, including in detached components. No entry of the mask depends on the graph.

## Cost of observing the result

Use a fixed-width format with padding to eight arguments. The header and position layout are public. Each data output and each test uses at most **one** original row, whose index is fixed by the position of the output or test. For example $`X_{P_i}`$ reads a vertex coordinate named by $`P_i`$. Printing that name needs only row $i$. Each of the two extra outputs for that test has the same property. Tables may be constructed by enumerating local arguments. This is a uniform linear-record construction in the size of the original pointer table.

Simulate any input record read by at most one whole-pointer query. The simulation applies to every graph used in [the proof of (2)](exchange.md), so it proves (3). This argument alone gives $`\Omega(N/\log N)`$ individual bit reads at printed length $`N=\Theta(L\log L)`$. It does not charge a whole record for each bit when deriving a stronger bound.

**Checks.** Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/check_records.py`. The formulas in the script track the union of input pins and the old rows needed for each output. It checks all sixteen two-step cases, all data words for one size-two and two size-three examples, then every canonical word and all its one-bit corruptions in examples of sizes eight and sixteen. It compares the passing set and both proposals on that set against separately generated paths. These include both colours, loops, cycles and two paths. The odd size tests omit colour. These are finite checks of the hand proof.
