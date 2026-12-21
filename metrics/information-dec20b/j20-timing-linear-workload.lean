import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Finset
namespace LateWorkload

-- A normalized shared sublaw has density at most two at either endpoint.
theorem density_cap (p q a r : ℝ) (hp : 0 < p) (hq : 0 ≤ q)
    (ha : 1/2 ≤ a) (hr : p * a * r = min p q) :
    0 ≤ r ∧ r ≤ 2 := by
  have h : 0 < p * a := mul_pos hp (by linarith)
  constructor
  · exact nonneg_of_mul_nonneg_right ((le_min hp.le hq).trans hr.ge) h
  · apply le_of_mul_le_mul_left _ h
    nlinarith [min_le_left p q, mul_le_mul_of_nonneg_left ha hp.le]

-- Pairing across an edge eliminates every decoder, including biased ones.
theorem pairing {ι : Type*} (s : Finset ι)
    (p q r u common estimate : ι → ℝ) (a t w scale : ℝ)
    (hscale : t * scale = 2)
    (hp : ∀ i ∈ s, p i * r i = common i)
    (hq : ∀ i ∈ s, q i * u i = common i)
    (hc : ∑ i ∈ s, common i = 1) :
    ∑ i ∈ s, (p i * (estimate i - a) * (scale * r i)
      + q i * (estimate i - (a + t*w)) * (-scale * u i)) / 2 = w := by
  calc
    _ = ∑ i ∈ s, common i * w := by
      apply sum_congr rfl
      intro i hi
      calc
        _ = ((p i * r i) * (estimate i - a)
          - (q i * u i) * (estimate i - a - t*w)) * scale / 2 := by ring
        _ = common i * w := by
          rw [hp i hi, hq i hi]
          linear_combination (common i * w / 2) * hscale
    _ = w := by rw [← sum_mul, hc, one_mul]

theorem lower (risk n g : ℝ) (hn : 0 < n)
    (bound : g^2 ≤ risk * (64*n)) :
    g^2 / (64*n) ≤ risk := by
  exact (div_le_iff₀ (by linarith : 0 < 64*n)).mpr bound

#print axioms density_cap
#print axioms pairing
#print axioms lower
end LateWorkload
