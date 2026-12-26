import Layers

namespace HyperReview
open Finset
variable {V I : Type} [DecidableEq V] [DecidableEq I]

/-- The original off-point check uses the full family H. The number of
    edges supplied on retaining p may be proved on a much smaller residual. -/
theorem original (H : Finset (Finset V)) (E N : Finset V) (p x : V) (b l : ℕ)
    (ne : p ≠ x) (keep : ∀ v ∈ E, v ≠ x → v ∈ N)
    (off : (inside (H.filter fun e => p ∉ e) E).card < b)
    (level : b ≤ l) (supply : p ∈ N → l ≤ (inside H N).card)
    (pass : b ≤ (inside H E).card) : b ≤ (inside H N).card := by
  have hp : p ∈ E := by
    by_contra no
    have sub : inside H E ⊆ inside (H.filter fun e => p ∉ e) E := by
      intro e he
      obtain ⟨he, sub⟩ := mem_filter.mp he
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨he,fun h => no (sub h)⟩,sub⟩
    exact (not_lt_of_ge (pass.trans (card_le_card sub))) off
  exact level.trans (supply (keep p hp ne))

structure Slot (V : Type) where
  first : Option V
  b : ℕ
  level : ℕ
  away : ℕ

def Slot.protect (s : Slot V) (C : ℝ) (T : ℕ) : Prop :=
  s.first.isSome ∧ s.b ≤ s.level ∧
    (s.away < s.b ∨ (T < s.b ∧ (s.away : ℝ) ≤ C * s.b))

omit [DecidableEq V] in
theorem lowering (s : Slot V) {C : ℝ} {T U : ℕ} (inc : T ≤ U)
    (h : s.protect C U) : s.protect C T := by
  rcases h with ⟨f,l,a | ⟨a,b⟩⟩
  · exact ⟨f,l,Or.inl a⟩
  · exact ⟨f,l,Or.inr ⟨inc.trans_lt a,b⟩⟩

omit [DecidableEq V] in
/-- A passing witness away from a protected point has the density
    required by the tail bound at the larger cutoff. -/
theorem denseAway (s : Slot V) {C : ℝ} (pos : 0 < C) (T z : ℕ)
    (h : s.protect C T) (upper : z ≤ s.away) (pass : s.b ≤ z) :
    T < s.away ∧ (s.away : ℝ) ≤ C * z := by
  rcases h.2.2 with bad | ⟨lt, bound⟩
  · exact False.elim (not_lt_of_ge (pass.trans upper) bad)
  · exact ⟨lt.trans_le (pass.trans upper), bound.trans
      (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr pass) pos.le)⟩

open scoped Classical in
noncomputable def guarded (J : Finset I) (s : I → Slot V) (C : ℝ) (T : ℕ) :=
  J.filter fun i => (s i).protect C T

variable [Fintype V]

/-- Duplicating a protected point does not subtract a second position. -/
theorem lost (J : Finset I) (s : I → Slot V) (C : ℝ)
    (T U slack : ℕ) (inc : T ≤ U) (room : J.card + slack ≤ Fintype.card V)
    (fill : V) :
    let center := fun i => (s i).first.getD fill
    let remain := univ \ (guarded J s C U).image center
    (J \ guarded J s C U).card + slack ≤ remain.card ∧
    (guarded J s C T \ guarded J s C U).card + slack ≤ remain.card ∧
    guarded J s C U ⊆ guarded J s C T := by
  classical
  intro center remain
  have low : guarded J s C T ⊆ J := filter_subset _ _
  have nest : guarded J s C U ⊆ guarded J s C T := by
    intro i hi
    obtain ⟨mem,h⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨mem,lowering _ inc h⟩
  have lim : ((guarded J s C U).image center).card ≤ (guarded J s C U).card :=
    card_image_le
  have budget : (J \ guarded J s C U).card + slack ≤ remain.card := by
    have hJ := card_le_card (nest.trans low)
    unfold remain
    rw [card_sdiff (subset_univ _),card_univ,card_sdiff (nest.trans low)]
    omega
  refine ⟨budget, ?_, nest⟩
  exact (Nat.add_le_add_right (card_le_card (sdiff_subset_sdiff low (Subset.refl _))) _).trans
    budget

#print axioms original
#print axioms lowering
#print axioms denseAway
#print axioms lost
end HyperReview
