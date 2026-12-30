import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Joint

/-- The two templates at one label. A and B are expectations of the column
factor, U is its mean over the two templates after flipping the right side. -/
theorem template (P N A B U : ℝ)
    (hp : 0 ≤ P) (hn : 0 ≤ N) (ha : 0 ≤ A) (hb : 0 ≤ B) (hu : 0 ≤ U) :
    let D := (A+B)/2-U;
    - (P*(A-D) + N*(B-D))/2 ≤ |(P-N)/2| * max 0 D := by
  dsimp
  rcases le_total P N with h | h
  · rw [abs_of_nonpos (by linarith : (P-N)/2 ≤ 0)]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (le_max_right _ _)
      (by linarith : 0 ≤ -((P-N)/2)))
    nlinarith only [mul_nonneg hp hu, mul_nonneg (sub_nonneg.mpr h) hb]
  · rw [abs_of_nonneg (by linarith : 0 ≤ (P-N)/2)]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (le_max_right _ _)
      (by linarith : 0 ≤ (P-N)/2))
    nlinarith only [mul_nonneg hn hu, mul_nonneg (sub_nonneg.mpr h) ha]

/-- Forgetting the unused bits kills a character unless its support fits.
The template difference also kills every character with an even side. -/
theorem walsh (a b w : ℝ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) :
    (w+a*b*w)/2 - (a*w+b*w)/2 =
      if a = -1 ∧ b = -1 then 2*w else 0 := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> norm_num
  ring

theorem secondMoment (d : ℝ) (lo : -1/4 ≤ d) (hi : d ≤ 1/2) :
    1/4 + d/2 + d^2 ≤ 3/4 := by nlinarith

/-- Scalar budget from centered marginals. S is the weighted mismatch,
and A bounds the full reading after the triangle inequality. -/
theorem centeredBudget (m n C S A : ℝ) (hc : m ≤ C) (hm : 0 ≤ m)
    (hf : n^2 + m*n ≤ (2*C-m)*(m-n))
    (hl : (m-n)/2 ≤ S) (he : A ≤ n^2/4 + m*S/2 + m*n/4) :
    A ≤ C*S := by
  nlinarith only [hf, he, mul_nonneg (by linarith : 0 ≤ 2*C-m)
    (sub_nonneg.mpr hl)]

theorem prediction (x y q : ℝ) :
    (x+y)/2 - 1/4 - q*y = (x-q)/2 + (1/2-q)*(y-1/2) := by ring

#print axioms template
#print axioms walsh
#print axioms secondMoment
#print axioms centeredBudget
#print axioms prediction

end Joint
