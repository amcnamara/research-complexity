# Learning one companion using only forced answers on triples

Let $W$ be the set accepted by a printed circuit on $m$ bits and $x$ a proposed member that has passed the original test. We can ask for a deterministic pick bit at any given member of another printed predicate. If its accepting set has exactly three words then precisely one word is picked, and the pick is identical across **all descriptions of that triple at that arity**. On any other size allow any bit at each proposed member. All circuits and tests may use the same fixed oracle.

This question weakens the [earlier interface](https://github.com/amcnamara/research-complexity/blob/63a628c70a2191dfb0e2fe5401892b8008969d59/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensional-tags/discovery.md). For example, two descriptions of a singleton, even two coordinate tests in the same calculation, may disagree at its sole word. An answer cannot be compared with an independently printed empty-mask experiment as if it were a common baseline.

## Queries at a known word

Use width $m+1$ throughout. Write $`v_0,v_1`$ for $v$ with the indicated bit appended. Always include $`x_0`$ and optionally $`x_1`$. For every other member $u$ include zero, one or two copies as specified by a multiplicity function on $u$. One copy always means $`u_0`$. This is a printed predicate with a copy of the input circuit, equality to $x$ and a local test of the last bit against the multiplicity. Probe the pick at $`x_0`$ when there is one anchor copy and the OR of the two pick bits there when both are present.

For the proof suppose $`W=\{x,y,z\}`$ with three distinct words. The two companions are unknown to the procedure. Write

```math
\begin{aligned}
a_x &= [x_0\text{ picked in }\{x_0,y_0,z_0\}],\\[0pt]
p_{xy} &= [x_0\text{ picked in }\{x_0,y_0,y_1\}],\\[0pt]
q_{xy} &= [x_0\text{ or } x_1\text{ picked in }\{x_0,x_1,y_0\}]=1-p_{yx}.
\end{aligned}
```

Only triples occur in these definitions. Their values do not depend on which predicate prints a given set. The equality for $q$ compares a two-copy probe by $x$ with the complementary one-copy probe by $y$.

Try each coordinate as a split. The following table gives **two profiles** per experiment. Each profile lists the multiplicities for words with split bit zero and one respectively. In the proof of a successful split, name the companion on the zero side $y$ and the other $z$.

| Copies of $x$ | Profile zero | Profile one | Forced bits on the two profiles |
|---|---|---|---|
| One | $(1,1)$ | $(2,0)$ | $`a_x,p_{xy}`$ |
| One | $(1,1)$ | $(0,2)$ | $`a_x,p_{xz}`$ |
| Two | $(1,0)$ | $(0,1)$ | $`q_{xy},q_{xz}`$ |

The procedure does not need to know which coordinate separates the two words, which row has different forced bits, or what those bits are. It tries every row at each coordinate.

## Two replies advance one of two readings

In one experiment suppose the two forced bits differ. Call them $`\alpha`$ and $`1-\alpha`$. Start with two empty strings. When the next unread coordinates are $j$ for $y$ and $k$ for $z$, make the following two probes.

* On the zero side a word $u$ uses the zero-side multiplicity of **profile $`u_j`$** in both probes.
* On the one side it uses the one-side multiplicity of profile $`u_k`$ in the first probe and of profile $`1-u_k`$ in the second.

Write $l,r$ for the replies. The zero and one sides use matching profiles in the first probe if $`y_j=z_k`$, and in the second otherwise. The matching probe specifies exactly the triple of the corresponding profile. Thus

```math
\begin{cases}
l=\alpha\oplus y_j & \text{if }y_j=z_k,\\[0pt]
r=\alpha\oplus y_j & \text{if }y_j\ne z_k .
\end{cases}
```

We impose **no condition** on the other reply. If $l=r$, append $l$ to the first string. It is $`\alpha\oplus y_j`$ whichever probe matched. If $`l\ne r`$, append $l$ to the second string. In the equal-coordinate case $`l=\alpha\oplus z_k`$ directly. In the other case $l$ is the complement of $r$ and the two hidden bits are complementary, giving the same identity.

Stop as soon as one string has length $m$. At most $2m-1$ steps are needed for $`m\ge1`$. Test the completed word and its bitwise complement on the original circuit, excluding $x$. Because the same $`\alpha`$ applies at every matching query in this experiment, one of them is a genuine companion. This also works if the circuit inside a query has different syntax at every step. [Probes.lean](Probes.lean) checks the reply law, both prefix invariants and completion by the stated bound. The interpretation of the two printed predicates is the argument above.

## What no discovery implies

Record the genuine companions recovered in any experiment as outgoing neighbours of $x$. Recheck first, discard duplicates and keep the two least if needed. Use no experiments at width zero. With fewer or more members than three the procedure can still run, always with the same clock and with no reliance on its answers. On a singleton it cannot report another genuine word.

On a triple at least one split separates $y$ and $z$. Any row with unequal forced bits at that split recovers some companion. Hence **a word with no outgoing neighbours** satisfies

```math
p_{xy}=p_{xz}=a_x,\qquad q_{xy}=q_{xz}. \qquad (1)
```

This conclusion concerns the responses on exact triples only. It does not identify which companion was recovered when a row succeeds. In particular, failing to recover $y$ while recovering $z$ need not imply any equality about $y$. The signed calculation has to deal with this asymmetry.

One observation uses at most $8m(2m-1)$ pick-bit calls for $`m\ge1`$, since the three rows cost two, two and four calls per step. It proposes at most $6m$ words for rechecking. Every predicate in these experiments uses only equality to the anchor, the input circuit and a constant number of additional coordinate reads and Boolean operations besides the copy logic. All experiments in a step can be batched across splits and rows. No code for another word is guessed in a passing tag.
