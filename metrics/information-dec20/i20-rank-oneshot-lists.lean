import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace ListDecision

/-- Squared norm after independent signs and one Walsh coordinate.
Independently summing an even quartic in a new sign. -/
theorem fourth (x y : ℝ) :
    ((x+y)^4+(x-y)^4)/2 = x^4+6*x^2*y^2+y^4 := by ring

/-- A conditional second and fourth moment force a large plane. -/
theorem hit (prob moment : ℝ) (pos : 0 < moment)
    (cs : (moment/2)^2 ≤ prob*(3*moment^2)) : 1/12 ≤ prob := by
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos pos)
  linarith

/-- A bounded count has to be large with some probability. -/
theorem count (n p : ℝ) (pos : 0 < n)
    (h : n/12 ≤ n/24 + n*p) : 1/24 ≤ p := by
  apply le_of_mul_le_mul_left _ pos
  linarith

/-- The block endpoint cost only needs the mean rotated inner product. -/
theorem block (initial finalMean paired overhead : ℝ)
    (h : initial - overhead ≤ paired) :
    finalMean + initial - 2*paired ≤ finalMean - initial + 2*overhead := by linarith

/-- Occurrence bound in terms of the mean squared norm. -/
theorem live (n p err : ℝ) (pos : 0 < n)
    (small : err ≤ 1/200000)
    (h : (1/200)^2-err ≤ (1/400)^2+n*p) :
    1/(100000*n) ≤ p := by
  rw [div_le_iff₀ (by linarith : 0 < 100000*n)]
  linarith

#print axioms fourth
#print axioms hit
#print axioms count
#print axioms block
#print axioms live
end ListDecision
