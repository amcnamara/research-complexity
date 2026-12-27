import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max

/-!
A balanced support in an arbitrary ranked binary cover, including covers
pulled back along maps that duplicate coordinates or set constants.
The vertex predicates, edge flips, and hypotheses about the graph are
parameters. See width.md for the Tseitin instantiation and the cut estimate.
-/

namespace LiftWidth

open Finset

variable {V E X I : Type*} [Fintype V] [Fintype I]

/-- No input in the node satisfies every row of this support. -/
def Blocks (P : X → V → Prop) (node : X → Prop) (s : Finset V) : Prop :=
  ∀ x, node x → ¬ ∀ v ∈ s, P x v

/-- Each node is either everywhere wrong on one row or covered by two
lower-ranked nodes. No containment in the reverse direction is imposed. -/
def Cover (P : X → V → Prop) (Q : I → X → Prop) (rank : I → ℕ) : Prop :=
  ∀ i, (∃ v, ∀ x, Q i x → ¬ P x v) ∨
    ∃ j k, rank j < rank i ∧ rank k < rank i ∧ ∀ x, Q i x → Q j x ∨ Q k x

/-- There is a node with a minimum support between one and two thirds.
A support of size zero is allowed for an empty preimage. -/
theorem balanced (P : X → V → Prop) (Q : I → X → Prop) (rank : I → ℕ)
    (root : I) (allInputs : ∀ x, Q root x)
    (proper : ∀ s : Finset V, s.card < Fintype.card V → ∃ x, ∀ v ∈ s, P x v)
    (many : 3 < Fintype.card V) (cover : Cover P Q rank) :
    ∃ (i : I) (s : Finset V), Blocks P (Q i) s ∧
      Fintype.card V ≤ 3 * s.card ∧ 3 * s.card < 2 * Fintype.card V ∧
      ∀ t : Finset V, Blocks P (Q i) t → s.card ≤ t.card := by
  classical
  let big := fun i => ∀ s : Finset V, Blocks P (Q i) s → Fintype.card V ≤ 3 * s.card
  have hroot : big root := by
    intro s hs
    by_contra h
    obtain ⟨x, hx⟩ := proper s (by omega)
    exact hs x (allInputs x) hx
  obtain ⟨i, hi, hmin⟩ := exists_min_image (univ.filter big) rank
    ⟨root, mem_filter.mpr ⟨mem_univ _, hroot⟩⟩
  have large := (mem_filter.mp hi).2
  have smaller (j : I) (hj : rank j < rank i) :
      ∃ s : Finset V, Blocks P (Q j) s ∧ 3 * s.card < Fintype.card V := by
    have h : ¬big j := fun h => not_le_of_gt hj (hmin j (mem_filter.mpr ⟨mem_univ _, h⟩))
    unfold big at h
    push_neg at h
    exact h
  rcases cover i with ⟨v, hv⟩ | ⟨j, k, hj, hk, hcov⟩
  · have hs : Blocks P (Q i) {v} := fun x hx ok => hv x hx (ok v (mem_singleton_self _))
    have h := large _ hs
    rw [card_singleton] at h
    omega
  obtain ⟨a, ha, ca⟩ := smaller j hj
  obtain ⟨b, hb, cb⟩ := smaller k hk
  have hu : Blocks P (Q i) (a ∪ b) := by
    intro x hx ok
    rcases hcov x hx with hl | hr
    · exact ha x hl (fun v hv => ok v (mem_union_left _ hv))
    · exact hb x hr (fun v hv => ok v (mem_union_right _ hv))
  let supports := univ.filter (Blocks P (Q i))
  have member (t : Finset V) (ht : Blocks P (Q i) t) : t ∈ supports :=
    mem_filter.mpr ⟨mem_univ _, ht⟩
  obtain ⟨s, hs, least⟩ := exists_min_image supports Finset.card ⟨_, member _ hu⟩
  have block := (mem_filter.mp hs).2
  refine ⟨i, s, block, large s block, ?_, fun t ht => least t (member t ht)⟩
  have h := (least _ (member _ hu)).trans (card_union_le a b)
  omega

/-- Cut edges toggle exactly one row inside the support. If absent from
the paid set, they can be flipped without leaving the node. -/
theorem paid_cut (P : X → V → Prop) (Q : I → X → Prop) (rank : I → ℕ)
    (root : I) (allInputs : ∀ x, Q root x)
    (proper : ∀ s : Finset V, s.card < Fintype.card V → ∃ x, ∀ v ∈ s, P x v)
    (many : 3 < Fintype.card V) (cover : Cover P Q rank)
    (cut : Finset V → Finset E) (paid : I → Finset E) (flip : E → X → X)
    (free : ∀ i e, e ∉ paid i → ∀ x, Q i x → Q i (flip e x))
    (toggle : ∀ s e, e ∈ cut s → ∃ v ∈ s, ∀ x,
      (P (flip e x) v ↔ ¬ P x v) ∧ ∀ u ∈ s, u ≠ v → P x u → P (flip e x) u) :
    ∃ (i : I) (s : Finset V), Fintype.card V ≤ 3 * s.card ∧
      3 * s.card < 2 * Fintype.card V ∧ cut s ⊆ paid i := by
  classical
  obtain ⟨i, s, block, lo, hi, least⟩ := balanced P Q rank root allInputs proper many cover
  refine ⟨i, s, lo, hi, ?_⟩
  intro e he
  by_contra hfree
  obtain ⟨v, hv, changes⟩ := toggle s e he
  have h : ¬Blocks P (Q i) (s.erase v) :=
    fun hs => not_le_of_gt (card_erase_lt_of_mem hv) (least _ hs)
  unfold Blocks at h
  push_neg at h
  obtain ⟨x, hx, ok⟩ := h
  have bad : ¬ P x v := by
    intro good
    apply block x hx
    intro u hu
    by_cases huv : u = v
    · exact huv.symm ▸ good
    exact ok u (mem_erase.mpr ⟨huv, hu⟩)
  apply block _ (free i e hfree x hx)
  intro u hu
  by_cases huv : u = v
  · subst u
    exact (changes x).1.mpr bad
  exact (changes x).2 u hu huv (ok u (mem_erase.mpr ⟨huv, hu⟩))

#print axioms balanced
#print axioms paid_cut

end LiftWidth
