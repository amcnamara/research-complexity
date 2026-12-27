import Mathlib.Data.Finset.Card

/-! Ordered Boolean replies on a set of still free coordinates.
A true reply has a short certificate relative to all earlier replies. A false
reply may have no such certificate. Coordinates lock both positive and negative
probes. The most recent reply is at the head of the list. -/

namespace BalanceScale

variable {ι : Type} [DecidableEq ι]
abbrev Assignment (ι : Type) := ι → Bool

structure Reply (ι : Type) where
  read : Assignment ι → Bool
  cost : ℕ

def agrees (D : Finset ι) (x y : Assignment ι) : Prop :=
  ∀ i ∈ D, x i = y i

def same (L : List (Reply ι)) (x y : Assignment ι) : Prop :=
  ∀ r ∈ L, r.read x = r.read y

def certified (r : Reply ι) (L : List (Reply ι)) : Prop :=
  ∀ x, r.read x = true → ∃ T : Finset ι, T.card ≤ r.cost ∧
    ∀ y, same L x y → agrees T x y → r.read y = true

inductive ordered : List (Reply ι) → Prop
  | start : ordered []
  | step {r : Reply ι} {L : List (Reply ι)} :
      ordered L → certified r L → ordered (r :: L)

theorem lock {L : List (Reply ι)} (well : ordered L) :
    ∃ (D : Finset ι) (x : Assignment ι), D.card ≤ (L.map Reply.cost).sum ∧
      ∀ y, agrees D x y → same L x y := by
  induction well with
  | start =>
    refine ⟨∅, fun _ => false, by simp, ?_⟩
    intro _ _ r hr
    simp at hr
  | @step r L _ cert ih =>
    obtain ⟨D, x, size, stable⟩ := ih
    by_cases h : ∃ y, agrees D x y ∧ r.read y = true
    · obtain ⟨y, xy, hit⟩ := h
      obtain ⟨T, ct, support⟩ := cert y hit
      refine ⟨T ∪ D, y, ?_, ?_⟩
      · simpa only [List.map_cons, List.sum_cons] using
          (Finset.card_union_le T D).trans (Nat.add_le_add ct size)
      intro z yz
      have xz : agrees D x z :=
        fun i hi => (xy i hi).trans (yz i (Finset.mem_union_right _ hi))
      have prev : same L y z :=
        fun t ht => (stable y xy t ht).symm.trans (stable z xz t ht)
      intro t ht
      rcases List.mem_cons.mp ht with rfl | ht
      · exact hit.trans (support z prev
          (fun i hi => yz i (Finset.mem_union_left _ hi))).symm
      · exact prev t ht
    · refine ⟨D, x, ?_, ?_⟩
      · rw [List.map_cons, List.sum_cons]
        exact size.trans (Nat.le_add_left _ _)
      intro z xz t ht
      rcases List.mem_cons.mp ht with rfl | ht
      · have nx : t.read x ≠ true :=
          fun hx => h ⟨x, fun _ _ => rfl, hx⟩
        have nz : t.read z ≠ true := fun hz => h ⟨z, xz, hz⟩
        exact (Bool.eq_false_iff.mpr nx).trans (Bool.eq_false_iff.mpr nz).symm
      · exact stable z xz t ht

-- Outside the locked cells the low completion is zero.  The high completion
-- can fill all cells except the additional probes made on the low transcript.
def low (D : Finset ι) (x : Assignment ι) : Assignment ι :=
  fun i => if i ∈ D then x i else false

def high (D P : Finset ι) (x : Assignment ι) : Assignment ι :=
  fun i => if i ∈ D ∪ P then low D x i else true

theorem completions {L : List (Reply ι)} (well : ordered L) :
    ∃ (D : Finset ι) (x : Assignment ι), D.card ≤ (L.map Reply.cost).sum ∧
      ∀ P : Finset ι, same L (low D x) (high D P x) ∧
        agrees P (low D x) (high D P x) ∧
        (∀ i, low D x i = true → i ∈ D) ∧
        ∀ row : Finset ι, D.card + P.card < row.card →
          ∃ i ∈ row, high D P x i = true := by
  obtain ⟨D, x, size, stable⟩ := lock well
  refine ⟨D, x, size, ?_⟩
  intro P
  have lo : agrees D x (low D x) := by
    intro i hi
    simp [low, hi]
  have up : agrees D x (high D P x) := by
    intro i hi
    simp [high, low, hi]
  refine ⟨fun t ht => (stable _ lo t ht).symm.trans (stable _ up t ht), ?_, ?_, ?_⟩
  · intro i hi
    simp [high, hi]
  · intro i hi
    by_contra hn
    simp [low, hn] at hi
  · intro row many
    have h : ¬row ⊆ D ∪ P :=
      fun sub => (Nat.not_le_of_gt many)
        ((Finset.card_le_card sub).trans (Finset.card_union_le D P))
    obtain ⟨i, hi, hnot⟩ := Finset.not_subset.mp h
    exact ⟨i, hi, by simp [high, hnot]⟩

#print axioms lock
#print axioms completions
end BalanceScale
