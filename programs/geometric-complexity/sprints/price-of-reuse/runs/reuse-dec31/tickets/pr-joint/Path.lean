import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Reusing the quadratic correction across every sibling of one path. -/
namespace JointPath
open Finset

/-- A stage with square coefficient c and linear correction z. -/
def gap (c z u a : ℝ) := c * (a - u)^2 + z * (a - u)

def reserve (c d U : ℝ) := (2*d + 2*U + 1)*c

/-- s is the oriented data bit at a mask difference. -/
def block (c d U z u a b s : ℝ) :=
  c*(d + s*a) + c*(d + s*b) + 2*c*(U - s*u) + (c + s*z)

theorem block_nonneg {c d U z u a b s : ℝ}
    (hc : 0 ≤ c) (hz : -c ≤ z ∧ z ≤ c) (hu : 0 ≤ u ∧ u ≤ U)
    (ha : 0 ≤ a ∧ a ≤ d) (hb : 0 ≤ b ∧ b ≤ d) (hs : -1 ≤ s ∧ s ≤ 1) :
    0 ≤ block c d U z u a b s := by
  have h₁ : 0 ≤ d + s*a := by nlinarith [mul_nonneg (sub_nonneg.mpr hs.1) ha.1]
  have h₂ : 0 ≤ d + s*b := by nlinarith [mul_nonneg (sub_nonneg.mpr hs.1) hb.1]
  have h₃ : 0 ≤ U - s*u := by nlinarith [mul_nonneg (sub_nonneg.mpr hs.2) hu.1]
  have h₄ : 0 ≤ c + s*z := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hs.1) (sub_nonneg.mpr hz.1),
      mul_nonneg (sub_nonneg.mpr hs.2) (sub_nonneg.mpr hz.2)]
  exact add_nonneg (add_nonneg (add_nonneg (mul_nonneg hc h₁) (mul_nonneg hc h₂))
    (mul_nonneg (by linarith : 0 ≤ 2*c) h₃)) h₄

variable {I : Type*}

/-- The difference set uses s i = (A i - C i) * x i.
Only the signed sum identity is needed. -/
theorem correct (J : Finset I) (s : I → ℝ) (c d U z u a b : ℝ)
    (hs : ∑ i ∈ J, s i = a - b) :
    gap c z u b + (∑ i ∈ J, block c d U z u a b (s i)) =
      gap c z u a + J.card * reserve c d U := by
  have h (i : I) : block c d U z u a b (s i) =
      reserve c d U + s i * (c*(a + b - 2*u) + z) := by
    unfold block reserve
    ring
  simp_rw [h]
  rw [sum_add_distrib, ← sum_mul, hs, sum_const, nsmul_eq_mul]
  unfold gap
  ring

/-- On an earlier first mismatch remove the whole advance from just that
coordinate. The mark used to do this is a column function on the fixed path. -/
theorem firstDebit (P : Finset I) (w mark : I → ℝ) (d k j : ℝ)
    (hw : ∀ i ∈ P, d*k ≤ w i) (hm : ∀ i ∈ P, 0 ≤ mark i ∧ mark i ≤ 1)
    (hone : ∑ i ∈ P, mark i = 1)
    (hk : 0 ≤ k) (hj : 0 ≤ j ∧ j ≤ d) :
    (∀ i ∈ P, 0 ≤ (w i - d*k)*mark i ∧ 0 ≤ w i*(1-mark i)) ∧
    0 ≤ k*(d-j) ∧
    (∑ i ∈ P, ((w i - d*k)*mark i + w i*(1-mark i))) + k*(d-j) + j*k =
      ∑ i ∈ P, w i := by
  have hd : 0 ≤ d := le_trans hj.1 hj.2
  refine ⟨fun i hi => ⟨mul_nonneg (sub_nonneg.mpr (hw i hi)) (hm i hi).1,
    mul_nonneg (le_trans (mul_nonneg hd hk) (hw i hi)) (sub_nonneg.mpr (hm i hi).2)⟩,
    mul_nonneg hk (sub_nonneg.mpr hj.2), ?_⟩
  have h (i : I) : (w i - d*k)*mark i + w i*(1-mark i) = w i - d*k*mark i := by ring
  simp_rw [h]
  rw [sum_sub_distrib, ← mul_sum, hone]
  ring

#print axioms block_nonneg
#print axioms correct
#print axioms firstDebit
end JointPath
