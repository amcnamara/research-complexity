import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockOrbit
open Finset

/-- Apply to any pair of nonconstant factors, all others costing at most one. -/
theorem two (a b c : ℝ) (hc : |c| ≤ 1) :
    2 * |a*b*c| ≤ a^2+b^2 := by
  rw [abs_mul, abs_mul]
  have h := mul_le_mul_of_nonneg_left hc (mul_nonneg (abs_nonneg a) (abs_nonneg b))
  nlinarith [sq_nonneg (|a|-|b|), sq_abs a, sq_abs b]

/-- If the same number is bounded by the average on every pair, it
is bounded by the full average. -/
theorem average {ι : Type*} [DecidableEq ι] (s : Finset ι) (r : ι → ℝ) (z : ℝ)
    (hn : 2 ≤ s.card) (hp : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → 2*z ≤ r i+r j) :
    (s.card : ℝ)*z ≤ ∑ i ∈ s, r i := by
  obtain ⟨i, hi, hmin⟩ := exists_min_image s r (card_pos.mp (by omega))
  obtain ⟨j, hj⟩ := (card_pos (s := s.erase i)).mp (by rw [card_erase_of_mem hi]; omega)
  have hj' := mem_erase.mp hj
  have pair := hp i hi j hj'.2 (Ne.symm hj'.1)
  have rest : ∑ _k ∈ (s.erase i).erase j, z ≤
      ∑ k ∈ (s.erase i).erase j, r k := by
    apply sum_le_sum
    intro k hk
    have hk' := mem_erase.mp (mem_erase.mp hk).2
    linarith [hmin k hk'.2, hp i hi k hk'.2 (Ne.symm hk'.1)]
  have h : ∑ _k ∈ s, z ≤ ∑ k ∈ s, r k := by
    rw [← sum_erase_add s (fun _ => z) hi, ← sum_erase_add s r hi,
      ← sum_erase_add (s.erase i) (fun _ => z) hj, ← sum_erase_add (s.erase i) r hj]
    linarith
  simpa only [sum_const, nsmul_eq_mul] using h

theorem constant (b D z E : ℝ) (hD : 0 ≤ D)
    (hz : b*z ≤ 11*(D+6/5)) (hE : b*E ≤ 64*(b*z)+1024) :
    b*E ≤ 2048*(1+D) := by linarith

#print axioms two
#print axioms average
#print axioms constant
end BlockOrbit
