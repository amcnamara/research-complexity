import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace AnonymousRate
open Finset

/-- A moment match for P bounds the gap of a uniformly approximated statistic g. -/
theorem dualGap {ι : Type} [Fintype ι] (a b P g : ι → ℝ) (e : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (ma : ∑ i, a i = 1) (mb : ∑ i, b i = 1)
    (h : ∑ i, a i * P i = ∑ i, b i * P i)
    (err : ∀ i, |g i - P i| ≤ e) :
    (∑ i, a i * g i) - (∑ i, b i * g i) ≤ 2 * e := by
  have upper : (∑ i, a i * g i) ≤ ∑ i, a i * (P i + e) := by
    exact sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (by linarith [(abs_le.mp (err i)).2]) (ha i)
  have lower : (∑ i, b i * (P i - e)) ≤ ∑ i, b i * g i := by
    exact sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (by linarith [(abs_le.mp (err i)).1]) (hb i)
  simp only [mul_add, sum_add_distrib, ← sum_mul, ma, one_mul] at upper
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, mb, one_mul] at lower
  linarith

/-- The private TV inequalities for a low budget and a high budget
force them onto opposite sides of the one-eighth threshold. -/
theorem transfer (lo hi errLo errHi : ℝ)
    (hlo : 1 - 1/16 ≤ lo) (hhi : hi ≤ 1/16)
    (lc : lo - 1/32 ≤ errLo) (uc : errHi ≤ hi + 1/64) :
    1/8 < errLo ∧ errHi ≤ 1/8 := by
  constructor <;> linarith

/-- Paid samples in (4), with N = n^(d-1) and c the squared bound constant. -/
theorem samples (v M N c : ℝ) (hN : 0 < N) (sep : 1/3 ≤ v)
    (bound : v^2 ≤ c * M / N) : N ≤ 9*c*M := by
  have low : 1/9 ≤ v^2 := by nlinarith
  linarith [(le_div_iff₀ hN).mp (low.trans bound)]

#print axioms dualGap
#print axioms transfer
#print axioms samples
end AnonymousRate
