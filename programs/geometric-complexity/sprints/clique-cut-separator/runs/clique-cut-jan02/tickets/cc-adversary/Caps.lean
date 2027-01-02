import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Conditional sign second moments give a mass bound on capped masks.
The geometric construction of signs and Gram factors is external. -/
namespace LocalCaps
open Finset

variable {I A : Type*} [Fintype I] [Fintype A] [DecidableEq I]

noncomputable def reading (sig : A → I → ℝ) (G : I → I → ℝ) (a : A) : ℝ :=
  ∑ i, ∑ j, sig a i * sig a j * G i j

theorem trace (w : A → ℝ) (sig : A → I → ℝ) (G : I → I → ℝ)
    (hiso : ∀ i j, ∑ a, w a * (sig a i * sig a j) = if i = j then 1 else 0) :
    ∑ a, w a * reading sig G a = ∑ i, G i i := by
  unfold reading
  simp only [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  simp only [← mul_assoc, ← sum_mul]
  simp_rw [mul_assoc (w _) (sig _ i) (sig _ _)]
  simp [hiso]

/-- Cauchy in Gram coordinates gives the pointwise inequality hdual.
    The Boolean predicate paid can select any subset passing the threshold. -/
theorem mass (w q : A → ℝ) (sig : A → I → ℝ) (G : I → I → ℝ)
    (paid : A → Prop) [DecidablePred paid] (p T : ℝ)
    (hw : ∀ a, 0 ≤ w a) (hT : 0 ≤ T)
    (hiso : ∀ i j, ∑ a, w a * (sig a i * sig a j) = if i = j then 1 else 0)
    (ht : ∑ i, G i i ≤ p) (hn : ∀ a, 0 ≤ reading sig G a)
    (hdual : ∀ a, p^2 ≤ 4 * q a * reading sig G a)
    (hpaid : ∀ a, paid a → q a ≤ T) :
    p^2 * (∑ a, if paid a then w a else 0) ≤ 4*T*p := by
  calc
    _ ≤ 4*T * ∑ a, w a * reading sig G a := by
      rw [mul_sum, mul_sum]
      apply sum_le_sum
      intro a _
      have hr := hn a
      split
      · rename_i h
        have hq := mul_le_mul_of_nonneg_right (hpaid a h) hr
        have h1 : p^2 ≤ 4*T*reading sig G a := by linarith [hdual a]
        nlinarith only [mul_le_mul_of_nonneg_right h1 (hw a)]
      · rw [mul_zero]
        exact mul_nonneg (by linarith) (mul_nonneg (hw a) hr)
    _ ≤ _ := by
      rw [trace w sig G hiso]
      exact mul_le_mul_of_nonneg_left ht (by linarith)

/-- Slack of the zero-hit clique can be subtracted on affine squares.
    u = value at 10, v at 01 and z at 11. -/
theorem exchange (u v z : ℝ) :
    (u + v - z)^2 + z^2 ≤ 4 * (u^2 + v^2 + z^2) := by
  nlinarith [sq_nonneg (u-v), sq_nonneg (u+z), sq_nonneg (v+z),
    sq_nonneg u, sq_nonneg v]

#print axioms trace
#print axioms mass
#print axioms exchange
end LocalCaps
