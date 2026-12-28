# When separate supported changes combine

Use [one graph and one pair](one.md#setting). The upper bounds allow a proof to use many pin decisions simultaneously. Here is a sufficient lower test on the **same** graph. It permits many choices with two sources in total, even when one source feeds the other. It does not charge a new source for each choice.

## A graph on disjoint changes

Fix the two forced bits. A mask is a decision to clamp or leave alone at each eligible original pin. Fix a supported mask $m$ and choose pairwise disjoint nonempty blocks of those pins, indexed by $j$. The singleton change $j$ toggles the clamp decisions on its entire block, either removing or inserting clamps. Require **each singleton change** to give a supported output. Write $`m_A`$ for toggling all blocks indexed by $A$.

Choose any marker set $`D\subseteq T`$. At every address outside $T$ test the target bit one. At each address in $D$ test the target bit opposite to the output under $m$. None of these targets occurs under $m$. For each block $j$ let $`D_j`$ consist of the markers where toggling just $j$ produces the target.

Use the [tree of gate requests](matching.md#which-pin-can-matter-at-which-address) with the following relaxation. Pins **outside** the blocks keep exactly their baseline decisions. Pins inside the blocks may take either decision, independently at each occurrence. Join two distinct blocks in a graph $K$ when some relaxed proof of **one tested target** visits pins from both. Testing one pair uses the same two visit flags as before. Even a proof ending at a forced pin visits it. Two proofs visiting separate blocks at the same address do not alone create an edge.

**Claim.** For every independent set $A$ of $K$, the mask $`m_A`$ is supported. Its changed markers are exactly $`\bigcup_{j\in A}D_j`$. Consequently

```math
 |\mathcal V|\ge
 \left|\left\{\bigcup_{j\in A}D_j:A\text{ independent in }K\right\}\right| .
 \qquad (19)
```

To prove it, fix one tested address. A proof of its target under $`m_A`$ must encounter a toggled pin. Otherwise it replays under $m$. It can visit only one of the chosen blocks since it is a relaxed proof and $A$ is independent. Thus it replays under the corresponding singleton. Conversely any singleton proof for a chosen $j$ must meet its own block. By independence it meets no other chosen block, so it replays under $`m_A`$. The target appears exactly when it appears under at least one chosen singleton. This excludes all positive off-slice addresses and proves (19). Replaying a proof only uses the decisions that its tree actually visits, so sharing is harmless. [Blocks.lean](Blocks.lean) proves these implications.

If each $`D_j`$ contains a marker in no other $`D_i`$, every independent set gives a different table. For instance $h$ pairwise nonadjacent blocks with such markers yield $`2^h`$ answers. A growing number of choices can suffice even when no such large independent set exists. If $K$ is the disjoint union of cliques of sizes $`h_1,\ldots,h_b`$ and the markers are private in this sense, the bound is $`\prod_{i=1}^b (1+h_i)`$. Under either same-polarity test, superpolynomial growth of (19) on the required mass would give the full list implication.

## Positive and adverse tests

In [the exact minimum graph (9)](comparison.md) clamp $d$ low, leave the $x$ guard intact, and start with **all** $l$ uses of $x$ inside $`H_l`$ clamped low. Each block releases one such use. Take the private markers with $y=x=1$, all $a$ low, $d=0$ and exactly one $b$ high. The unchanged guard and the first factor exclude any relaxed positive proof off the terminal slice. On the markers a positive proof selects just one term of $`H_l`$. Thus $K$ is edgeless. The bound gives all $`2^l`$ distinct answers. Changing the guard pin as well leaves the same number of settings but no changed markers.

For an adverse test take five independent bits and

```math
 F=(a\lor (y\land p))\land(b\lor(y\land q)),
 \qquad T'=\{y=1\}. \qquad (20)
```

The indicated graph costs five and is minimum. All five inputs are essential, so cost four would require four binary gates with no NOT and no sharing. Yet at $`b=1,p=1`$ the restriction to $a,y$ is OR, and at $`b=0,p=0,q=1`$ it is AND. A read-once tree has a fixed operation at their lowest common ancestor.

Start with both $a,b$ clamped low. Each separate release preserves support and changes its own private marker on $T'$. Use $a=b=1$ and take $`(p,q)=(0,1)`$ and $`(1,0)`$ respectively. But the joint release gives one at $y=0,a=b=1$. The proof there visits both blocks, creating the edge. There are exactly **three** supported tables among the four choices. Thus individual success and private markers without the interaction condition do not suffice, even in a minimum graph with both changes of one polarity.

These tests concern the mechanism in (19). Neither comparison has the prescribed distribution of guarded cores.
