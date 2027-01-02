import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TwoMasks

/-- Two active endpoints with zero intersection must be exclusive. -/
theorem exclusive (a b c d : Prop) (hi : a ∨ b) (hj : c ∨ d)
    (miss : ¬ ((a ∧ c) ∨ (b ∧ d))) :
    (a ∧ ¬b ∧ ¬c ∧ d) ∨ (¬a ∧ b ∧ c ∧ ¬d) := by
  have ha : a → ¬c := fun h h' => miss (Or.inl ⟨h,h'⟩)
  have hb : b → ¬d := fun h h' => miss (Or.inr ⟨h,h'⟩)
  rcases hi with a1|b1
  · have hd := hj.resolve_left (ha a1)
    exact Or.inl ⟨a1, fun h => hb h hd, ha a1, hd⟩
  · have hc := hj.resolve_right (hb b1)
    exact Or.inr ⟨fun h => ha h hc, b1, hc, hb b1⟩

/-- A closed neighborhood of an exclusive label recovers one entire mask. -/
theorem neighborhood {I : Type*} (A B : I → Prop) (i : I)
    (hi : A i) (hn : ¬ B i) (j : I) :
    ((A i ∧ A j) ∨ (B i ∧ B j)) ↔ A j := by
  simp [hi, hn]

/-- The private selector has cost four inequalities per weight times bit. -/
theorem weight (x w H t : ℝ) (ht : t = 0 ∨ t = 1)
    (a : 0 ≤ w) (b : w ≤ H*t) (c : w ≤ x) (d : x-H*(1-t) ≤ w) :
    w = x*t := by
  rcases ht with rfl|rfl <;> linarith

#print axioms exclusive
#print axioms neighborhood
#print axioms weight

end TwoMasks
