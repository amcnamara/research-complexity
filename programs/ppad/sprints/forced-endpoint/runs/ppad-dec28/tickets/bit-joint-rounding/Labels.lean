import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact implications used in the two propagation arguments. -/

namespace JointLabels

/-- When two real values agree within the extrapolated tolerance,
their rounded integers coincide. -/
theorem agree (g z : ℤ) (x y e r : ℝ)
    (left : |x - g| ≤ e) (right : |y - z| ≤ e)
    (close : |x - y| ≤ r) (gap : 2*e+r < 1) : g = z := by
  have h₁ := abs_le.mp left
  have h₂ := abs_le.mp right
  have h₃ := abs_le.mp close
  have h : |((g-z : ℤ) : ℝ)| < 1 := by
    push_cast
    rw [abs_lt]
    constructor <;> linarith
  have h' : |g-z| < 1 := by exact_mod_cast h
  rw [abs_lt] at h'
  omega

/-- Apply first at scale w² and then at scale w. -/
theorem separate (a b : ℤ) (p s : ℝ) (pos : 0 < s)
    (ha : 2 * |p - a*s| < s) (hb : 2 * |p - b*s| < s) : a = b := by
  have ha' := abs_lt.mp (show |p - a*s| < s/2 by linarith)
  have hb' := abs_lt.mp (show |p - b*s| < s/2 by linarith)
  rcases lt_trichotomy a b with h|h|h
  · have g : (a:ℝ)+1 ≤ b := by exact_mod_cast (show a+1 ≤ b by omega)
    linarith [mul_le_mul_of_nonneg_right g pos.le]
  · exact h
  · have g : (b:ℝ)+1 ≤ a := by exact_mod_cast (show b+1 ≤ a by omega)
    linarith [mul_le_mul_of_nonneg_right g pos.le]

lemma short (m x y : ℤ) (small : |x| < m) (eq : x = m*y) : x = 0 := by
  have pos : 0 < m := lt_of_le_of_lt (abs_nonneg x) small
  rw [abs_lt] at small
  rcases lt_trichotomy y 0 with h|h|h
  · have g : y ≤ -1 := by omega
    linarith [mul_le_mul_of_nonneg_left g pos.le]
  · simp [eq, h]
  · have g : 1 ≤ y := by omega
    linarith [mul_le_mul_of_nonneg_left g pos.le]

/-- Lift one label across tied groups of size 2T. -/
theorem liftLabel (T A B C z u w j : ℤ)
    (step : w = u + 2*T*j) (atU : 2*T*z = A*u^2+B*u+C) :
    ∃ z' : ℤ, 2*T*z' = A*w^2+B*w+C := by
  refine ⟨z+j*(A*(w+u)+B), ?_⟩
  rw [mul_add, atU, step]
  ring

/-- Two values in the same progression with the same A and B
must also have the same remainder. -/
theorem remainder (T A B C D z z' u w j : ℤ)
    (step : w = u + 2*T*j) (atU : 2*T*z = A*u^2+B*u+C)
    (atW : 2*T*z' = A*w^2+B*w+D) (hc : |C| < T) (hd : |D| < T) :
    C = D := by
  obtain ⟨v, hv⟩ := liftLabel T A B C z u w j step atU
  rw [abs_lt] at hc hd
  have h : C-D = 0 := short (2*T) (C-D) (v-z')
    (by rw [abs_lt]; omega) (by rw [mul_sub, hv, atW]; ring)
  omega

/-- The blue value forces the coefficient pair excluded at w=1. -/
theorem blue (T q A B C : ℤ) (h : T*q^2 = A*q^2+B*q+C)
    (hb : |B| < q) (hc : |C| < q) : A = T ∧ B = 0 := by
  have pos : 0 < q := lt_of_le_of_lt (abs_nonneg B) hb
  have c := short q C ((T-A)*q-B) hc (by linarith)
  have rel : B = q*(T-A) := by
    apply mul_right_cancel₀ pos.ne'
    linarith
  have b := short q B (T-A) hb rel
  have qa : T-A = 0 := (mul_eq_zero.mp (rel.symm.trans b)).resolve_left pos.ne'
  exact ⟨by omega, b⟩

#print axioms agree
#print axioms separate
#print axioms liftLabel
#print axioms remainder
#print axioms blue
end JointLabels
