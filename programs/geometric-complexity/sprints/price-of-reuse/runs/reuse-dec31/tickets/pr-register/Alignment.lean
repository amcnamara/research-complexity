import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two register totals differ off the selected stage.
The reserve and the cone of nonnegative corrections below account for that case. -/
namespace RegisterAlignment
open Finset

def target (c z u a : ℝ) : ℝ := c * (a-u)^2 + z * (a-u)

/-- v is the register at the first flag, not necessarily the register u at the row. -/
def shared (d U M c z a b v s : ℝ) : ℝ :=
  c * (2*M-(2*d+2*U+1)) + c*(d+s*a) + c*(d-s*b) +
  2*c*(U+s*(b-v)) + (c+s*z)

/-- r and j record the actual and provisional bit mismatches. -/
def refund (U M v u s r j : ℝ) : ℝ :=
  (2*M+2*U) + 2*M*(r-j) + 2*s*(v-u)

theorem refund_nonneg (U M v u s r j : ℝ)
    (hm : 0 ≤ M) (hu : 0 ≤ u ∧ u ≤ U) (hv : 0 ≤ v ∧ v ≤ U)
    (hs : -1 ≤ s ∧ s ≤ 1) (hr : 0 ≤ r) (hj : j ≤ 1) :
    0 ≤ refund U M v u s r j := by
  have ha : -U ≤ s*(v-u) := by
    rcases le_total u v with h|h
    · nlinarith [mul_nonneg (sub_nonneg.mpr hs.1) (sub_nonneg.mpr h)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr hs.2) (sub_nonneg.mpr h)]
  unfold refund
  nlinarith [mul_nonneg hm (show 0 ≤ 1+r-j by linarith)]

theorem shared_amount (d U c : ℝ) (hc : 1/2 ≤ c) :
    1 ≤ c * (2*(d+U+2)-(2*d+2*U+1)) := by
  linarith

variable {I : Type*}

/-- The full mismatch cost is credited to stage-independent products. -/
theorem charge (J : Finset I) (s : I → ℝ) (d U M c z a b v u : ℝ)
    (hs : ∑ i ∈ J, s i = a - b) :
    target c z u b + (∑ i ∈ J, shared d U M c z a b v (s i)) =
      target c z u a + J.card*(2*M*c) + 2*c*(a-b)*(u-v) := by
  have h (i : I) : shared d U M c z a b v (s i) =
      2*M*c + s i*(c*(a+b-2*v)+z) := by
    unfold shared
    ring
  simp_rw [h]
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, ← sum_mul, hs]
  unfold target
  ring

/-- Only a column whose first flag differs from the current stage requires
a refund. Its total cancels the wrong mismatch cost and the wrong register. -/
theorem restore (D J : Finset I) (s r j : I → ℝ) (d U M c z a b v u : ℝ)
    (hs : ∑ i ∈ J, s i = a - b) (hall : ∑ i ∈ D, s i = a - b)
    (hj : ∑ i ∈ D, j i = (J.card : ℝ)) :
    target c z u b + (∑ i ∈ J, shared d U M c z a b v (s i)) +
      c * (∑ i ∈ D, refund U M v u (s i) (r i) (j i)) =
    target c z u a + 2*M*c * (∑ i ∈ D, r i) + c * D.card * (2*M+2*U) := by
  rw [charge J s d U M c z a b v u hs]
  have h (i : I) : refund U M v u (s i) (r i) (j i) =
    (2*M+2*U) + 2*M*(r i-j i) + s i*(2*(v-u)) := by
    unfold refund
    ring
  simp_rw [h]
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, hall, ← mul_sum,
      sum_sub_distrib, hj, sum_const, nsmul_eq_mul]
  ring

/-- A raw data difference eliminates the old negative term and every
contribution independent of the data. -/
theorem pair_difference (c z k p q : ℝ) :
    (k + target c z 0 (p+q)) - (k + target c z 0 p) -
    (k + target c z 0 q) + (k + target c z 0 0) = 2*c*p*q := by
  unfold target
  ring

#print axioms refund_nonneg
#print axioms shared_amount
#print axioms charge
#print axioms restore
#print axioms pair_difference
end RegisterAlignment
