import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace AdaptiveDesign

/-- At one history m is the squared beta exponent, w is the squared
curvature floor, k is the largest conditional coordinate fourth moment,
a is the projected fourth moment. Absorb the unobserved components. -/
theorem conditional (m w k a d : ℝ)
    (hm : 10000 ≤ m) (hw : 0 ≤ w) (hk : 0 ≤ k)
    (h : m*k ≤ 8*m*a + 144*m*w + 576*k)
    (hd : m*d ≤ 2*m*w + 8*k) :
    m*d ≤ 3*m*w + 128*a := by
  have hm' : 0 < m := by linarith
  have haux : k ≤ 16*a + 288*w := by
    apply le_of_mul_le_mul_left _ hm'
    nlinarith [mul_le_mul_of_nonneg_right hm hk]
  nlinarith [mul_le_mul_of_nonneg_right hm hw]

/-- After charging innovations along the tree, f and g are the fourth
score moment and second trace moment. u is rank squared times w. -/
theorem absorb (f g u : ℝ) (hu : 0 ≤ u)
    (hf : 10000*f ≤ 270000*u + 1152*f)
    (hg : 10000*g ≤ 30000*u + 128*f) :
    2*f + 2*g ≤ 80*u := by linarith

/-- A predictable high leverage or low leverage curvature charge at one
node, already multiplied by lambda squared. -/
theorem nodeCharge {ι : Type*} (s : Finset ι)
    (t h : ι → ℝ) (r l c : ℝ) (hc : 0 ≤ c)
    (ht : ∑ i ∈ s, t i ^ 2 ≤ r)
    (hcase : ∀ i ∈ s, h i ≤ t i ^ 2 ∨
      (h i ≤ c * t i ^ 4 ∧ t i ^ 2 ≤ l ^ 2)) :
    ∑ i ∈ s, h i ≤ (1+c*l^2)*r := by
  have hp : 0 ≤ c*l^2 := mul_nonneg hc (sq_nonneg l)
  calc
    _ ≤ ∑ i ∈ s, (1+c*l^2)*t i^2 := by
      refine Finset.sum_le_sum ?_
      intro i hi
      rcases hcase i hi with ha | ⟨hb, hl⟩
      · nlinarith [mul_nonneg hp (sq_nonneg (t i))]
      · nlinarith [mul_le_mul_of_nonneg_left hl (mul_nonneg hc (sq_nonneg (t i))),
          sq_nonneg (t i)]
    _ ≤ _ := by rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left ht (by linarith)

/-- Exact identity used to majorize each complex step by the real step. -/
theorem modulus (a b s : ℝ) :
    (a^2+b^2)*s^2 = a^2*(s^2+b^2) + b^2*(s^2-a^2) := by ring

#print axioms conditional
#print axioms absorb
#print axioms nodeCharge
#print axioms modulus
end AdaptiveDesign
