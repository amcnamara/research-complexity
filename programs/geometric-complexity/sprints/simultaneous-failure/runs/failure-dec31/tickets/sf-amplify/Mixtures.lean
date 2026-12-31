import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The two local diagonals keep the projected mean fixed. These finite charges
apply to arbitrary nonnegative affine losses, including tests on hidden rows.
-/
namespace SingleHitMixtures
open Finset

/-- Opposite and equal signs on the two physical mixed differences. -/
theorem rectangles (x00 x01 x10 x11 y00 y01 y10 y11 : ℝ) :
    (x00 - x01 - x10 + x11 = y00 - y01 - y10 + y11 →
      x01 + x10 + y00 + y11 = x00 + x11 + y01 + y10) ∧
    (x00 - x01 - x10 + x11 = -(y00 - y01 - y10 + y11) →
      x01 + x10 + y01 + y10 = x00 + x11 + y00 + y11) := by
  constructor <;> intro h <;> linarith

/-- A single free bit, allowing one more extra position. -/
def vol (n k : ℕ) : ℕ := ∑ i ∈ range (k+1), n.choose i

theorem step (n k : ℕ) (small : n ≤ 7 * (k+1)) :
    vol (n+1) (k+1) ≤ 9 * vol n k := by
  have h : vol (n+1) (k+1) = vol n k + vol n k + n.choose (k+1) := by
    unfold vol
    rw [sum_range_succ' (fun i => Nat.choose (n+1) i)]
    simp only [Nat.choose_succ_succ, sum_add_distrib, Nat.choose_zero_right]
    have h' := sum_range_succ' (fun i => n.choose i) (k+1)
    rw [sum_range_succ, Nat.choose_zero_right] at h'
    simp only [Nat.succ_eq_add_one] at h' ⊢
    omega
  have top : n.choose (k+1) ≤ n.choose k * 7 := by
    apply le_of_mul_le_mul_right _ (Nat.succ_pos k)
    rw [Nat.choose_succ_right_eq, mul_assoc]
    exact Nat.mul_le_mul_left _ ((Nat.sub_le n k).trans small)
  have last : n.choose k ≤ vol n k := by
    unfold vol
    rw [sum_range_succ]
    omega
  omega

theorem twoSteps (n k : ℕ) (small : n ≤ 7 * (k+1)) :
    vol (n+2) (k+2) ≤ 81 * vol n k := by
  have h := step n k small
  have g : vol (n+2) (k+2) ≤ 9 * vol (n+1) (k+1) := step (n+1) (k+1) (by omega)
  omega

variable {I : Type} [Fintype I]

/-- Work throughout with masses multiplied by 164. -/
theorem available {u v t w p : ℝ}
    (u₁ : u ≤ p) (v₁ : v ≤ p) (t₁ : t ≤ 81*p) (w₁ : w ≤ 81*p) :
    0 ≤ 164*p - (u + v + t + w) := by linarith

/-- One output coordinate of an arbitrary reallocation, including the
    constant coordinate. Here old and new are aggregate contributions. -/
theorem sameMean (base old new : I → ℝ)
    (eq : ∑ i, old i = ∑ i, new i) :
    ∑ i, (164 * base i - old i + new i) = 164 * ∑ i, base i := by
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, eq, sub_add_cancel]

/-- The first removed hit is individually dominated. Charge the shortfall
    of its corresponding disjoint witness once against the original law. -/
theorem charge (μ removed short d : I → ℝ) (loss : ℝ)
    (dom : ∀ i, removed i ≤ μ i)
    (pos : ∀ i, 0 ≤ removed i)
    (short0 : ∀ i, 0 ≤ short i)
    (gap : ∀ i, 1 ≤ d i + short i)
    (budget : ∑ i, removed i * d i ≤ 164 * loss) :
    ∑ i, removed i ≤ 164 * loss + ∑ i, μ i * short i := by
  have localBound (i) : removed i ≤ removed i * d i + μ i * short i := by
    have h := mul_le_mul_of_nonneg_left (gap i) (pos i)
    rw [mul_one, mul_add] at h
    exact h.trans (add_le_add_left (mul_le_mul_of_nonneg_right (dom i) (short0 i)) _)
  have t := sum_le_sum (s := univ) fun i _ => localBound i
  rw [sum_add_distrib] at t
  exact t.trans (add_le_add_right budget _)

#print axioms rectangles
#print axioms step
#print axioms twoSteps
#print axioms available
#print axioms sameMean
#print axioms charge
end SingleHitMixtures
