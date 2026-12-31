import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AgreementFaces

/-- Normal coordinates forced by the two intervals of one label.
The coefficient of the second interval is x + t. -/
theorem intervalPair (u x t : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hl : u < 1 → x = 0) (hr : 0 < u → x + t = 0) :
    x = -t*u ∧ (t ≠ 0 → u = 0 ∨ u = 1) := by
  rcases eq_or_lt_of_le hu with h|h
  · subst u
    simp [hl zero_lt_one]
  rcases eq_or_lt_of_le hu' with h'|h'
  · subst u
    exact ⟨by linarith [hr h], fun _ => Or.inr rfl⟩
  have hz := hl h'
  have ht : t = 0 := by linarith [hr h]
  simp [hz, ht]

theorem binaryProduct (x y p : ℝ) (hx : x = 0 ∨ x = 1)
    (hy : y = 0 ∨ y = 1) (l : 0 ≤ p) (a : p ≤ x)
    (b : p ≤ y) (c : x + y - 1 ≤ p) : p = x*y := by
  rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> linarith

theorem preserveFacet (a b t : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : 0 ≤ t) (hu : t ≤ 1) : 0 ≤ t*a+(1-t)*b :=
  add_nonneg (mul_nonneg ht ha) (mul_nonneg (sub_nonneg.mpr hu) hb)

theorem restoreOutput (x y t : ℝ) (ht : 0 ≤ t) :
    t/(1+t)*y + 1/(1+t)*(x+t*(x-y)) = x := by
  have h : 0 < 1+t := by linarith
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, div_eq_iff h.ne']
  ring

theorem positiveSlack (s t a : ℝ) (hs : 0 < s) (ht : 0 < t) (ha : 0 ≤ a) :
    0 < t*s+a := add_pos_of_pos_of_nonneg (mul_pos ht hs) ha

theorem zeroAtWitness (s w rest : ℝ) (hs : 0 < s) (hw : 0 ≤ w)
    (hr : 0 ≤ rest) (hg : w*s+rest = 0) : w = 0 := by
  by_contra hn
  have hp := mul_pos (lt_of_le_of_ne hw (Ne.symm hn)) hs
  linarith

theorem contactZero (top bottom w rise : ℝ) (h : w = 0 ∨ top = bottom) :
    w*(top-bottom)/rise = 0 := by rcases h with h|h <;> simp [h]

theorem unitAtWord (t : ℝ) (ht : t = 0) : (1-t)^2*(1-0) = 1 := by
  subst t
  ring

#print axioms intervalPair
#print axioms binaryProduct
#print axioms preserveFacet
#print axioms restoreOutput
#print axioms positiveSlack
#print axioms zeroAtWitness
#print axioms contactZero
#print axioms unitAtWord
end AgreementFaces
