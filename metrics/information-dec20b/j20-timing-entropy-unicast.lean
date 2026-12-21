import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace EntropyUnicast

-- Pathwise use of the menu potential, including instructions longer than d.
theorem cap (d l r c : ℝ) (hd : 0 ≤ d) (hr : 0 ≤ r)
    (bounded : c ≤ d*d) (penalty : c ≤ 4*d*(r + 2*l)) :
    c ≤ 4*d*(r + 2*min l d) := by
  rcases le_total l d with h | h
  · simpa [min_eq_left h] using penalty
  · rw [min_eq_right h]
    nlinarith [mul_nonneg hd hr]

-- The term R is preexisting score. At a fixed history the likelihood
-- multiplier is r and the directional derivative numerator is v.
theorem increment {ι : Type*} (s : Finset ι) (q r v : ι → ℝ) (R : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hr : ∀ i ∈ s, 1/2 ≤ r i)
    (one : ∑ i ∈ s, q i * r i = 1)
    (zero : ∑ i ∈ s, q i * v i = 0) :
    ∑ i ∈ s, q i * r i * (R + v i / r i)^2 ≤
      R^2 + 2 * ∑ i ∈ s, q i * (v i)^2 := by
  calc
    _ ≤ ∑ i ∈ s, ((q i * r i)*R^2 + (q i * v i)*(2*R) + 2*(q i*(v i)^2)) := by
      refine sum_le_sum ?_
      intro i hi
      have h : 0 < r i := by linarith [hr i hi]
      have hvr : r i * (v i / r i) = v i := mul_div_cancel₀ _ h.ne'
      have hc : r i * (v i / r i)^2 ≤ 2 * (v i)^2 := by
        rw [← show (r i * (v i / r i))^2 = (v i)^2 by rw [hvr], mul_pow]
        exact mul_le_mul_of_nonneg_right (by nlinarith [hr i hi] : r i ≤ 2 * (r i)^2)
          (sq_nonneg _) |>.trans_eq (by ring)
      have hx := mul_le_mul_of_nonneg_left hc (hq i hi)
      linarith [congrArg (fun z : ℝ => 2 * R * q i * z) hvr]
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, ← mul_sum,
          one, zero]
      ring

-- Averaged scalar score inequality implies the full unicast lower order.
theorem rate (d k risk info signal : ℝ) (hd : 0 < d)
    (hr : 0 ≤ risk) (hb : info ≤ 26*d*(1+k))
    (hs : d/32 ≤ signal) (cs : signal^2 ≤ risk*info) :
    d ≤ 26624*risk*(1+k) := by
  have h : d*d ≤ d*(26624*risk*(1+k)) := by
    nlinarith [mul_le_mul_of_nonneg_left hb hr]
  exact le_of_mul_le_mul_left h hd

#print axioms cap
#print axioms increment
#print axioms rate
end EntropyUnicast
