import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Contact
open Finset

-- Equality in the chord majorant forces one of the two endpoints.
theorem chord (a b p : ℝ) (lo : a ≤ p) (hi : p ≤ b) :
    let h := max 0 ((a+b)/2-p)
    h ≤ (b-p)/2 ∧ (h = (b-p)/2 ↔ p = a ∨ p = b) := by
  dsimp only
  constructor
  · exact max_le (by linarith) (by linarith)
  · constructor
    · intro eq
      rcases max_choice (0 : ℝ) ((a+b)/2-p) with left | right
      · exact Or.inr (by linarith)
      · exact Or.inl (by linarith)
    · rintro (rfl | rfl)
      · rw [max_eq_right (by linarith : 0 ≤ (p+b)/2-p)]
        ring
      · rw [max_eq_left (by linarith : (a+p)/2-p ≤ 0)]
        ring

theorem pair (m x y z : ℝ) (hx : x = 0 ∨ x = m) (hy : y = 0 ∨ y = m)
    (h0 : 0 ≤ z) (h1 : z ≤ x) (h2 : z ≤ y) (h3 : x+y-m ≤ z) :
    m*z = x*y := by
  rcases hx with h | h
  · have hz : z = 0 := by linarith
    rw [hz,h,mul_zero,zero_mul]
  rcases hy with g | g
  · have hz : z = 0 := by linarith
    rw [hz,g,mul_zero,mul_zero]
  have hz : z = m := by linarith
  rw [hz,h,g]

-- Any active generator with a negative sign must touch the same point.
theorem bad_generator {I : Type} [Fintype I] (w gap loss : I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hg : ∀ i, 0 ≤ gap i)
    (eq : ∑ i, w i * gap i = 0) (bad : ∑ i, w i * loss i < 0) :
    ∃ i, 0 < w i ∧ gap i = 0 ∧ loss i < 0 := by
  classical
  by_contra h
  apply (not_le.mpr bad)
  apply sum_nonneg
  intro i _
  rcases (hw i).eq_or_lt with z | pos
  · rw [← z, zero_mul]
  have le : w i * gap i ≤ ∑ j, w j * gap j :=
    single_le_sum (f := fun j => w j * gap j)
      (fun j _ => mul_nonneg (hw j) (hg j)) (mem_univ i)
  have zero : gap i = 0 := by
    apply (hg i).eq_of_not_lt _ |>.symm
    intro hpos
    linarith [mul_pos pos hpos]
  exact mul_nonneg pos.le (le_of_not_gt (fun x => h ⟨i, pos, zero, x⟩))

#print axioms chord
#print axioms pair
#print axioms bad_generator
end Contact
