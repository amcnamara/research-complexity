import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
Finite steps for cr-rounds. The count laws, independence of different replicas,
analytic inverse and information hypotheses remain separate hand arguments.
-/

namespace Preset
open Finset

/-- The expectation of the first-success position capped at m, times the hit rate. -/
theorem wait (q : ℝ) (m : ℕ) :
    q * ∑ k ∈ range m, (1-q)^k = 1 - (1-q)^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add, ih, pow_succ]
    ring

variable {Ω : Type*} [Fintype Ω]

/-- A heavy list can be correlated with posterior divergence. Truncate the *distance*.
Here c is the total planned charge and k absorbs the local distance multiplier. -/
theorem rareList (w c D : Ω → ℝ)
    (hw : ∀ a, 0 ≤ w a) (mass : ∑ a, w a = 1)
    (hc : ∀ a, 0 ≤ c a) (hd : ∀ a, 0 ≤ D a)
    {k R : ℝ} (hk : 0 ≤ k) (hr : 0 < R) :
    ∑ a, w a * min 2 (k * c a * (1 + D a)) ≤
      (2/R) * (∑ a, w a * c a) + (k*R) * (1 + ∑ a, w a * D a) := by
  have bound (a : Ω) :
      min 2 (k * c a * (1 + D a)) ≤ (2/R) * c a + (k*R) * (1 + D a) := by
    have hn : 0 ≤ 1 + D a := by linarith [hd a]
    by_cases h : c a ≤ R
    · apply (min_le_right _ _).trans
      apply le_add_of_nonneg_of_le (mul_nonneg (by positivity) (hc a))
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h hk) hn
    · apply (min_le_left _ _).trans
      apply le_add_of_le_of_nonneg _ (by positivity)
      calc
        2 = (2/R)*R := (div_mul_cancel₀ _ hr.ne').symm
        _ ≤ _ := mul_le_mul_of_nonneg_left (le_of_not_ge h) (by positivity)
  calc
    _ ≤ ∑ a, w a * ((2/R) * c a + (k*R) * (1+D a)) :=
      sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (bound a) (hw a)
    _ = ∑ a, ((2/R)*(w a*c a) + (k*R)*(w a + w a*D a)) :=
      sum_congr rfl fun _ _ => by ring
    _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_add_distrib, mass]

/-- Expansion allowing dependent coordinates of a random one-cell contribution. -/
theorem centered (w v : Ω → ℝ) (mass : ∑ a, w a = 1) (z : ℝ)
    (hz : z = ∑ a, w a * v a) :
    ∑ a, w a * (v a - z)^2 ≤ ∑ a, w a * (v a)^2 := by
  calc
    _ = ∑ a, (w a * (v a)^2 - 2*z*(w a*v a) + z^2*w a) :=
      sum_congr rfl fun _ _ => by ring
    _ = (∑ a, w a * (v a)^2) - 2*z*z + z^2 := by
      rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, mass, ← hz, mul_one]
    _ ≤ _ := by nlinarith [sq_nonneg z]

/-- One replica can land at any label, hence at one known cell. Sum variances
without assuming independence of different labels within this replica. -/
theorem cellVariance {J : Type*} [Fintype J] [DecidableEq J]
    (w v : Ω → ℝ) (mass : ∑ a, w a = 1) (cell : Ω → J) (z : J → ℝ)
    (hz : ∀ j, z j = ∑ a, w a * (if cell a = j then v a else 0)) :
    ∑ j, ∑ a, w a * ((if cell a = j then v a else 0) - z j)^2 ≤
      ∑ a, w a * (v a)^2 := by
  calc
    _ ≤ ∑ j, ∑ a, w a * (if cell a = j then v a else 0)^2 := by
      exact sum_le_sum fun j _ =>
        centered w (fun a => if cell a = j then v a else 0) mass (z j) (hz j)
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl fun a _ => ?_
      simp [ite_pow, mul_ite]

/-- At r = sqrt(h / w), the first part of the replica allocation in (4)
gives the two summable sides of (6). -/
theorem scale {r cost N : ℝ} (hr : 0 < r) (hc : 0 < cost) (hn : 0 < N)
    (size : cost * r^3 ≤ N) :
    r^4 * min 1 (1/r^2) / N ≤ min r (1/r) / cost := by
  apply (div_le_div_iff₀ hn hc).2
  apply le_trans _ (mul_le_mul_of_nonneg_left size (by positivity))
  by_cases h : r ≤ 1
  · rw [min_eq_left (show r ≤ 1/r from (le_div_iff₀ hr).2 (by nlinarith))]
    calc
      _ ≤ r^4 * 1 * cost := by gcongr; exact min_le_left _ _
      _ = _ := by ring
  · rw [min_eq_right (show 1/r ≤ r from (div_le_iff₀ hr).2 (by nlinarith))]
    calc
      _ ≤ r^4 * (1/r^2) * cost := by gcongr; exact min_le_right _ _
      _ = _ := by field_simp; ring

#print axioms Preset.wait
#print axioms Preset.rareList
#print axioms Preset.cellVariance
#print axioms Preset.scale

end Preset
