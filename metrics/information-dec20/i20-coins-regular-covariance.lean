import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountVariance

theorem square (d w g : ℝ) :
    (d-g)^2 ≤ 2*(d-w)^2 + 2*(w-g)^2 := by
  nlinarith [sq_nonneg (d-2*w+g)]

theorem reserve {m n s r v e : ℝ} (hm : 0 ≤ m)
    (v1 : v ≤ n*(1+r/2)*s)
    (v2 : e ≤ m*n*(r/2)*s) :
    m*v+e ≤ m*n*(1+r)*s := by
  linarith [mul_le_mul_of_nonneg_left v1 hm]

theorem allocate {first second b s : ℝ} (wire : first ≤ b)
    (sum : first+second ≤ b+s) (pos : 0 ≤ first) :
    first ≤ b-max (second-s) 0 ∧ second ≤ s+max (second-s) 0 ∧
    max (second-s) 0 ≤ b := by
  rcases le_total (second-s) 0 with h|h
  · rw [max_eq_right h]
    exact ⟨by linarith, by linarith, by linarith⟩
  · rw [max_eq_left h]
    exact ⟨by linarith, by linarith, by linarith⟩

#print axioms square
#print axioms reserve
#print axioms allocate
end CountVariance
