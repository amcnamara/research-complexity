import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Reader estimates in coefficient.md.
    Restrict to the retained edges. All other raw pins are fixed.
    A gate may depend on the full ordered list of earlier answers. -/

namespace AffineLists

abbrev Word (E : Type) := E → Bool

structure Network (E : Type) (q : ℕ) where
  first : E → Fin q
  last : E → Fin q
  earlier : ∀ e, first e < last e
  run : Word E → Fin q → Bool
  localGate : ∀ x y i, (∀ j, j < i → run x j = run y j) →
    (∀ e, first e = i ∨ last e = i → x e = y e) → run x i = run y i

variable {E : Type} {q : ℕ} (G : Network E q)

def Before (i : Fin q) (x y : Word E) := ∀ j, j < i → G.run x j = G.run y j

def Raw (i : Fin q) (x y : Word E) :=
  ∀ e, G.first e = i ∨ G.last e = i → x e = y e

theorem past {x y : Word E} {i : Fin q}
    (step : ∀ j, j < i → G.run x j = G.run y j ∨ Raw G j x y) :
    Before G i x y := by
  intro j
  induction j using WellFoundedLT.induction with
  | ind j ih =>
    intro hj
    rcases step j hj with h | h
    · exact h
    · exact G.localGate _ _ _ (fun k hk => ih k hk (hk.trans hj)) h

theorem sameRun {x y : Word E}
    (step : ∀ j, G.run x j = G.run y j ∨ Raw G j x y) :
    G.run x = G.run y := by
  funext j
  exact (step j).elim id (G.localGate _ _ _ (past G (fun k _ => step k)))

section Flips

variable [DecidableEq E]

def flip (x : Word E) (e : E) : Word E := fun a => if a = e then !(x a) else x a

theorem commute (x : Word E) (e g : E) : flip (flip x g) e = flip (flip x e) g := by
  funext a
  unfold flip
  split <;> split <;> rfl

theorem unchanged (x : Word E) (e : E) (i : Fin q)
    (h : G.first e ≠ i) (k : G.last e ≠ i) : Raw G i (flip x e) x := by
  intro a ha
  have hne : a ≠ e := by
    rintro rfl
    exact ha.elim h k
  simp [flip, hne]

/-- These two consequences of affine separation are about the full transcript. -/
structure Separates : Prop where
  changes : ∀ x e, G.run (flip x e) ≠ G.run x
  distinct : ∀ x e d, G.run (flip x e) = G.run (flip x d) → e = d

lemma mustChange (h : Separates G) (x : Word E) (e : E)
    (first : G.run (flip x e) (G.first e) = G.run x (G.first e)) :
    G.run (flip x e) (G.last e) ≠ G.run x (G.last e) := by
  intro last
  apply h.changes x e
  apply sameRun G
  intro j
  by_cases a : G.first e = j
  · exact .inl (a ▸ first)
  by_cases b : G.last e = j
  · exact .inl (b ▸ last)
  exact .inr (unchanged G x e j a b)

/-- Pointwise form of (3). -/
theorem oneAtSink (h : Separates G) (x : Word E) (e d : E)
    (he : G.run (flip x e) (G.first e) = G.run x (G.first e))
    (hd : G.run (flip x d) (G.first d) = G.run x (G.first d))
    (common : G.last e = G.last d) : e = d := by
  have ne := mustChange G h x e he
  have nd := mustChange G h x d hd
  rw [← common] at nd
  apply h.distinct x e d
  apply sameRun G
  intro j
  by_cases hj : G.last e = j
  · subst j
    exact .inl ((Bool.eq_not_of_ne ne).trans (Bool.eq_not_of_ne nd).symm)
  by_cases fst : G.first e = j ∨ G.first d = j
  · have lt : j < G.last e := by
      rcases fst with eq | eq
      · exact eq ▸ G.earlier e
      · rw [common]
        exact eq ▸ G.earlier d
    have aux (a : E) (ha : G.last a = G.last e)
        (s : G.run (flip x a) (G.first a) = G.run x (G.first a)) :
        Before G (G.last e) (flip x a) x := by
      apply past G
      intro k hk
      by_cases f : G.first a = k
      · exact .inl (f ▸ s)
      · exact .inr (unchanged G x a k f (fun hz => hk.ne (hz.symm.trans ha)))
    exact .inl ((aux e rfl he j lt).trans (aux d common.symm hd j lt).symm)
  · exact .inr fun a ha =>
      (unchanged G x e j (fun z => fst (.inl z)) hj a ha).trans
      (unchanged G x d j (fun z => fst (.inr z)) (common ▸ hj) a ha).symm

def doubleFlip (x : Word E) (e g : E) := flip (flip x e) g

def silent (x : Word E) (e g : E) :=
  G.run (doubleFlip x e g) (G.first e) = G.run x (G.first e) ∧
  G.run (doubleFlip x e g) (G.last e) = G.run x (G.last e)

/-- With the same first reader and a later reserve, the two cancellations
    suffice to keep every answer unchanged before the reserve sink. -/
theorem silentPast {x : Word E} {e g : E}
    (same : G.first e = G.first g) (h : silent G x e g) :
    Before G (G.last g) (doubleFlip x e g) x := by
  apply past G
  intro i hi
  by_cases a : G.first e = i
  · exact .inl (a ▸ h.1)
  by_cases b : G.last e = i
  · exact .inl (b ▸ h.2)
  exact .inr fun u hu =>
    (unchanged G (flip x e) g i (same ▸ a) hi.ne' u hu).trans
      (unchanged G x e i a b u hu)

/-- The simultaneous failures remaining after first-reader cancellation in (5)
    are unique at each source. The common reserve may be read adaptively
    through its earlier answers. Its direct raw positions are fixed. -/
theorem oneAtSource (h : Separates G) (x : Word E) (e d g : E)
    (se : G.first e = G.first g) (sd : G.first d = G.first g)
    (le : G.last e < G.last g) (ld : G.last d < G.last g)
    (he : silent G x e g) (hd : silent G x d g) : e = d := by
  apply h.distinct (flip x g) e d
  rw [commute x e g, commute x d g]
  apply sameRun G
  intro i
  by_cases hi : i < G.last g
  · exact .inl ((silentPast G se he i hi).trans (silentPast G sd hd i hi).symm)
  · have gfirst : G.first g ≠ i := fun a => hi (a ▸ G.earlier g)
    have ge : G.last g ≤ i := le_of_not_gt hi
    right
    rw [commute x g e, commute x g d]
    exact fun u hu =>
      (unchanged G (flip x g) e i (se ▸ gfirst) (le.trans_le ge).ne u hu).trans
      (unchanged G (flip x g) d i (sd ▸ gfirst) (ld.trans_le ge).ne u hu).symm

end Flips

/-- One step at a given gate. Different gates may have different chains. -/
def toggles (i : Fin q) (x y : Word E) :=
  Before G i x y ∧ G.run x i ≠ G.run y i

inductive EvenChain (i : Fin q) : Word E → Word E → Prop
  | nil (x) : EvenChain i x x
  | pair {x y z w} : toggles G i x y → toggles G i y z →
      EvenChain i z w → EvenChain i x w

lemma chainReturn {i : Fin q} {x y : Word E} (h : EvenChain G i x y) :
    Before G i x y ∧ G.run x i = G.run y i := by
  induction h with
  | nil => exact ⟨fun _ _ => rfl, rfl⟩
  | pair a b _ ih =>
    refine ⟨fun j hj => (a.1 j hj).trans ((b.1 j hj).trans (ih.1 j hj)), ?_⟩
    exact (Bool.eq_not_of_ne a.2).trans ((Bool.eq_not_of_ne b.2.symm).symm.trans ih.2)

/-- From the auxiliary tests to one actual collision in (6). The raw inputs
    at a gate agree with the end of its own chain. The histories align by
    induction, even when other gates used different auxiliary changes. -/
theorem evenCollision (x y : Word E)
    (tests : ∀ i, ∃ z, EvenChain G i x z ∧ Raw G i z y) :
    G.run x = G.run y := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    obtain ⟨z, hz, raw⟩ := tests i
    obtain ⟨hist, eq⟩ := chainReturn G hz
    exact eq.trans (G.localGate z y i (fun j hj => (hist j hj).symm.trans (ih j hj)) raw)

/-- A translated union bound on the finite cube. Each local step starts at
    a fixed permutation of the common base, with no independence needed. -/
theorem goodBase {X I : Type} [Fintype X] (steps : Finset I)
    (bad : I → Finset X) (shift : I → Equiv.Perm X)
    (small : ∑ i ∈ steps, (bad i).card < Fintype.card X) :
    ∃ x, ∀ i ∈ steps, shift i x ∉ bad i := by
  classical
  let fail := fun i => (bad i).map (shift i).symm.toEmbedding
  have lt : (steps.biUnion fail).card < Fintype.card X := by
    apply lt_of_le_of_lt Finset.card_biUnion_le
    simpa only [fail, Finset.card_map] using small
  by_contra! hall
  apply not_le_of_gt lt
  rw [← Finset.card_univ]
  apply Finset.card_le_card
  intro x _
  obtain ⟨i, hi, h⟩ := hall x
  refine Finset.mem_biUnion.mpr ⟨i, hi, ?_⟩
  exact Finset.mem_map.mpr ⟨shift i x, h, (shift i).symm_apply_apply x⟩

#print axioms oneAtSink
#print axioms oneAtSource
#print axioms goodBase
#print axioms evenCollision

end AffineLists
