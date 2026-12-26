import Peel
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/- Bridge from the two density exclusions and active vertex count
   to the reserved slot hypothesis of the pinned deletion proof. -/
namespace GraphReview
open Induced Finset
variable {X : Type} [DecidableEq X]

def mark (p : X) (r : Word X) (x : X) : Finset X :=
  if x ≠ p ∧ r x = true then {x} else ∅

def outside (p : X) (r : Word X) : Graph X → Finset X
  | [] => ∅
  | (x,y) :: g => (mark p r x ∪ mark p r y) ∪ outside p r g

private theorem one (p : X) (r : Word X) (x : X) : (mark p r x).card ≤ 1 := by
  unfold mark
  split <;> simp

private theorem budget (p : X) (r : Word X) (g : Graph X) :
    (outside p r g).card ≤ star r p g + 2 * (trim p g).length := by
  induction g with
  | nil => simp [outside, star, trim]
  | cons edge g ih =>
    obtain ⟨x,y⟩ := edge
    rw [outside]
    refine (card_union_le _ _).trans ?_
    have bound : (mark p r x ∪ mark p r y).card ≤ 2 :=
      (card_union_le _ _).trans (Nat.add_le_add (one _ _ _) (one _ _ _))
    unfold star trim at *
    simp [touches] at ih
    by_cases xp : x = p
    · subst x
      by_cases yp : y = p
      · subst y
        cases e : r p <;> simp [mark, touches, e] <;> omega
      cases e : r y <;> simp [mark, touches, e, yp] <;> omega
    by_cases yp : y = p
    · subst y
      cases e : r x <;> simp [mark, touches, e, xp] <;> omega
    simp [touches, xp, yp]
    omega

theorem hitBound (p : X) (r : Word X) (g : Graph X) (S : Finset X)
    (present : ∀ v ∈ S, active v g ∧ r v = true) :
    S.card ≤ star r p g + 1 + 2 * (trim p g).length := by
  have cover : ∀ (l : Graph X) (v : X), active v l → v ≠ p → r v = true →
      v ∈ outside p r l := by
    intro l
    induction l with
    | nil => simp [active]
    | cons e l ih =>
      obtain ⟨x,y⟩ := e
      rintro v ⟨a, ha, h⟩ ne hv
      rw [outside]
      rcases List.mem_cons.mp ha with eq | tail
      · subst a
        simp only [touches, decide_eq_true_eq] at h
        rcases h with eq | eq <;> subst_vars <;> simp [mark, ne, hv]
      exact mem_union_right _ (ih v ⟨a,tail,h⟩ ne hv)
  have sub : S ⊆ insert p (outside p r g) := by
    intro v hv
    by_cases eq : v = p
    · simp [eq]
    exact mem_insert_of_mem (cover g v (present v hv).1 eq (present v hv).2)
  have h := (card_le_card sub).trans (card_insert_le _ _)
  have := budget p r g
  omega

/-- The branch with fewer than b remaining edges needs no second
    density exclusion. Take the integer bound max b q on both costs. -/
theorem protect (p x : X) (g : Graph X) (b : ℕ) (w r : Word X) (u C : ℝ)
    (ne : p ≠ x) (hc : 1 ≤ C)
    (sparse : 64 * C * edges w g < u * g.length)
    (guard : (trim p g).length < b ∨
      ((trim p g).length : ℝ) ≤ C * b ∧
      C * edges w (trim p g) < (trim p g).length)
    (rich : active x g → w p = true → ∃ S : Finset X,
      (∀ v ∈ S, active v g ∧ r v = true) ∧ u * g.length ≤ 4 * (S.card : ℝ)) :
    reservedOK g b w r x := by
  by_cases low : edges w g < b
  · exact Or.inl low
  let q := (trim p g).length
  have hc' : 0 < C := by linarith
  have base : (b : ℝ) ≤ C*b := le_mul_of_one_le_left (Nat.cast_nonneg b) hc
  have cost : (q : ℝ) ≤ C*b := by
    rcases guard with h | h
    · exact (Nat.cast_le.mpr h.le).trans base
    exact h.1
  have need : edges w (trim p g) < b := by
    rcases guard with h | h
    · exact lt_of_le_of_lt (List.length_filter_le _ _) h
    have h' := lt_of_mul_lt_mul_left (h.2.trans_le h.1) hc'.le
    exact Nat.cast_lt.mp h'
  refine Or.inr ⟨p, ne, need, ?_⟩
  intro hx hp
  obtain ⟨S, good, large⟩ := rich hx hp
  refine ⟨max b q, S.card, le_max_left _ _, ?_, ?_⟩
  · have cap : ((max b q : ℕ) : ℝ) ≤ C*b := by
      rw [Nat.cast_max]; exact max_le base cost
    have pass : (b : ℝ) ≤ edges w g := Nat.cast_le.mpr (le_of_not_gt low)
    have h := mul_le_mul_of_nonneg_left pass hc'.le
    have size : 4 * ((max b q : ℕ) : ℝ) ≤ S.card := by
      linarith [Nat.cast_nonneg (α := ℝ) (max b q)]
    exact_mod_cast size
  have hits := hitBound p r g S good
  exact hits.trans (Nat.add_le_add_left (Nat.mul_le_mul_left 2 (le_max_right b q)) _)

#print axioms hitBound
#print axioms protect
end GraphReview
