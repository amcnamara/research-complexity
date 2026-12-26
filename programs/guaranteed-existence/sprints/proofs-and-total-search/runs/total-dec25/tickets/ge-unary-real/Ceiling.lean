import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.GeomSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace RealCeiling
open Finset

-- Each of the first n−1 slots has eight full parity patterns.
-- The last has four. Any completion preserving those totals pays this peak.
theorem unavoidable {ι : Type*} (slots : Finset ι) (weight : ι → ℝ)
    (last total peak : ℝ)
    (ordinary : ∀ j ∈ slots, weight j ≤ 8*peak)
    (short : last ≤ 4*peak)
    (cover : (∑ j ∈ slots, weight j) + last = total) :
    total ≤ (8*(slots.card : ℝ)+4)*peak := by
  have h : ∑ j ∈ slots, weight j ≤ ∑ _j ∈ slots, 8*peak := sum_le_sum ordinary
  rw [sum_const, nsmul_eq_mul] at h
  linarith

-- Bound the geometric majorant for all marked subsets containing one port.
theorem narrow (n k H : ℝ) (m : ℕ) (hn : 0 < n) (hk : 1 ≤ k)
    (size : 4*k ≤ n) (near : H ≤ n+1) :
    H/(2*n) * ((∑ j ∈ range m, ((k-1)/(n-k+1))^j)/(n-k+1)) ≤ 1/n := by
  have hd : 0 < n-k+1 := by linarith
  let r := (k-1)/(n-k+1)
  have hr : 0 ≤ r := div_nonneg (by linarith) hd.le
  have sub : 0 < 1-r := sub_pos.mpr ((div_lt_one hd).mpr (by linarith))
  let s := ∑ j ∈ range m, r^j
  have bound : s*(1-r) ≤ 1 := by
    have g : s*(r-1) = r^m - 1 := geom_sum_mul r m
    linarith [pow_nonneg hr m]
  have scale : (1-r)*(n-k+1) = n-2*k+2 := by
    unfold r
    field_simp
    ring
  have h : H ≤ 2*(1-r)*(n-k+1) := by linarith
  have t : H*s ≤ 2*(n-k+1) := by
    have nn : 0 ≤ s := sum_nonneg (fun i _ => pow_nonneg hr i)
    nlinarith [mul_le_mul_of_nonneg_right h nn,
      mul_le_mul_of_nonneg_right bound hd.le]
  change H/(2*n) * (s/(n-k+1)) ≤ 1/n
  rw [div_mul_div_comm, div_le_div_iff₀ (by positivity) hn]
  nlinarith [mul_le_mul_of_nonneg_right t hn.le]

#print axioms unavoidable
#print axioms narrow
end RealCeiling
