import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoupledTags

/-- The four corners eliminate every fixed and single-bank term. -/
theorem corners (x x' y y' a a' b b' c : ℝ) :
    (x*y+a+b+c) - (x'*y+a'+b+c) - (x*y'+a+b'+c) + (x'*y'+a'+b'+c)
      = (x-x') * (y-y') := by ring

/-- Recover the tag bits on the pivot labels. B and D are the two
    pieces of one code matrix and U is the non-pivot part of the factor. -/
theorem pivot {K I J T : Type*}
    [Fintype I] [Fintype J] [Fintype T] [DecidableEq I]
    (B : Matrix K I ℝ) (D : Matrix K J ℝ) (U : Matrix J I ℝ)
    (V : Matrix I T ℝ) (W : Matrix T I ℝ) (P : Matrix K T ℝ)
    (rightInv : V * W = 1) (lock : (B + D * U) * V = P) :
    B = P * W - D * U := by
  rw [← lock, Matrix.mul_assoc, rightInv, Matrix.mul_one, add_sub_cancel_right]

/-- The space for the tag by tag equations, after conditioning on all
    but one label, has dimension at most a quarter of the square. -/
theorem smallSpace (r k : ℝ) (hr : 1 ≤ r) (h : 511*r ≤ k) :
    4 * (2*r*r + r + r) ≤ k^2 := by
  have hk : 4*r ≤ k := by linarith
  nlinarith only [mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ k+4*r by linarith),
    mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ r by linarith)]

/-- Budget for the two rank factors, pivot inverse and pure noise. -/
theorem parameters (t r k w : ℝ) (ht : 1 ≤ t) (hr : t ≤ r)
    (hw : w ≤ r) (h : 511*r ≤ k) :
    64 * (4*r*t + t^2 + w) ≤ k*t := by
  have hp : 0 ≤ t := by linarith
  have h1 := mul_le_mul_of_nonneg_right hr hp
  have h2 := mul_le_mul_of_nonneg_right h hp
  have h3 := mul_le_mul_of_nonneg_left ht (show 0 ≤ r by linarith)
  nlinarith only [h1, h2, h3, hw, sq_nonneg t]

/-- The two forbidden fractions still leave positive mass after the cover. -/
theorem unionBudget (m k r : ℝ) (hm : 512 ≤ m) (hr : 512*r ≤ m)
    (hk : k = m-r) :
    (m/16 + r + (1-k/2)/4 ≤ -2) ∧
    (m/16 + 1 + 2*r - 3*k/4 ≤ -2) := by
  constructor <;> linarith

#print axioms corners
#print axioms pivot
#print axioms smallSpace
#print axioms parameters
#print axioms unionBudget
end CoupledTags
