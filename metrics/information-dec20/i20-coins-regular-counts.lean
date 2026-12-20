import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountRepair

theorem slack {core ref target e r : ℝ}
    (s : core ≤ (1+e)*ref) (t : (1+r)*ref ≤ target)
    (he : 0 ≤ e) (hr : 0 ≤ r) :
    (1+r)*core ≤ (1+e)*target := by
  calc
    _ ≤ (1+r)*((1+e)*ref) := mul_le_mul_of_nonneg_left s (by linarith)
    _ = (1+e)*((1+r)*ref) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left t (by linarith)

theorem tail {a K x : ℝ}
    (hx : 0 ≤ x) (h : 2*K ≤ a*x) :
    -a*x^2 + K*x ≤ -(a/2)*x^2 := by
  nlinarith [mul_le_mul_of_nonneg_right h hx]

theorem residual {q p r : ℝ} (hr : 0 < r) (hp : p ≤ (1+r)*q) :
    0 ≤ ((1+r)*q-p)/r ∧
    p/(1+r) + r/(1+r)*(((1+r)*q-p)/r) = q := by
  refine ⟨div_nonneg (sub_nonneg.mpr hp) hr.le, ?_⟩
  have h : 0 < 1+r := by linarith
  field_simp
  ring

theorem budget {h b h' b' a z c N m n R S e q : ℝ}
    (first : a + n*b - z ≤ n*(R+S+e))
    (block : c ≤ N*h' - m*n*h + m*a + N*b' - m*z)
    (nearH : h' ≤ h + q) (nearB : b' ≤ b + q)
    (hm : 0 ≤ m) (hn : 0 ≤ N) :
    c ≤ m*n*(R+S+e) + (N-m*n)*(h+b) + 2*N*q := by
  linarith [mul_le_mul_of_nonneg_left first hm, mul_le_mul_of_nonneg_left nearH hn,
    mul_le_mul_of_nonneg_left nearB hn]

#print axioms slack
#print axioms tail
#print axioms residual
#print axioms budget
end CountRepair
