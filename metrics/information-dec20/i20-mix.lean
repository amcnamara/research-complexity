import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

/-! A deterministic packet of independent groups with bounded parity counts.
Independence (variance addition) and the asymptotic Gaussian integral are external. -/
namespace ParityPacket
open Finset
variable {I : Type} [Fintype I]

theorem count_bound (w x : I → ℝ) (j : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i) (hb : ∀ i, x i ≤ j) :
    ∑ i, w i * x i ^ 2 ≤ j * ∑ i, w i * x i := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  calc
    _ ≤ w i * (j * x i) := mul_le_mul_of_nonneg_left
      (by rw [sq]; exact mul_le_mul_of_nonneg_right (hb i) (hx i)) (hw i)
    _ = _ := by ring

theorem packet_bound (j m s : I → ℝ) (k p : ℝ)
    (hk : 0 ≤ k) (hj : ∀ i, 0 ≤ j i) (hb : ∀ i, j i ≤ k)
    (hm : ∀ i, 0 ≤ m i) (hu : ∀ i, m i ≤ 1)
    (hs : ∀ i, s i ≤ j i * (j i * m i))
    (mean : ∑ i, j i * m i = (∑ i, j i) * p) :
    ∑ i, (s i - (j i * m i)^2) ≤ k * (∑ i, j i) * (p * (1-p)) := by
  calc
    _ ≤ ∑ i, k * (p^2 * j i + (1-2*p) * (j i * m i)) := by
      refine Finset.sum_le_sum fun i _ => ?_
      have h₁ := mul_nonneg (sub_nonneg.mpr (hb i))
        (mul_nonneg (hj i) (mul_nonneg (hm i) (sub_nonneg.mpr (hu i))))
      have h₂ := mul_nonneg (mul_nonneg hk (hj i)) (sq_nonneg (m i - p))
      linarith only [hs i, h₁, h₂]
    _ = _ := by
      rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum,
          ← Finset.mul_sum, mean]
      ring

theorem cost_bound (v : ℝ) (hl : 1 ≤ v) (hu : v ≤ 7) :
    v / Real.sqrt (2*v-1) < 2 := by
  have h : 0 < 2*v-1 := by linarith
  have hs := Real.sqrt_pos.mpr h
  rw [div_lt_iff₀ hs]
  nlinarith [Real.sq_sqrt h.le, mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu)]

#print axioms count_bound
#print axioms packet_bound
#print axioms cost_bound
end ParityPacket
