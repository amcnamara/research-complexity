import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Turn expected occupied letters into the number of row pairs that a
random membership test can split. The estimate is for one fixed cell. -/
noncomputable section
namespace MaskCuts
open Finset

variable {U I : Type*} [Fintype U] [Fintype I] [DecidableEq I]

/-- All masks have q letters. A letter occurs with probability at most m
and by a union bound at most the number of its masks divided by q.
Charge excess over q*m to directed differences from a pivot mask. -/
theorem occupancy (A : U → Finset I) (p : I → ℝ) (q m : ℝ)
    (size : ∀ u, ((A u).card : ℝ) = q) (hq : 0 ≤ q)
    (peak : ∀ i, p i ≤ m)
    (hits : ∀ i, q * p i ≤ ∑ u, if i ∈ A u then (1 : ℝ) else 0) :
    (Fintype.card U : ℝ) * (q * ((∑ i, p i) - q * m)) ≤
      ∑ v, ∑ u, ((A u \ A v).card : ℝ) := by
  have pivot (v : U) : q * ((∑ i, p i) - q * m) ≤ ∑ u, ((A u \ A v).card : ℝ) := by
    have pointwise (i : I) :
        q * p i - (if i ∈ A v then q * m else 0) ≤
        ∑ u, if i ∈ A u \ A v then (1 : ℝ) else 0 := by
      by_cases h : i ∈ A v
      · rw [if_pos h]
        apply le_trans (sub_nonpos.mpr (mul_le_mul_of_nonneg_left (peak i) hq))
        exact sum_nonneg fun _ _ => by split <;> norm_num
      · simpa [mem_sdiff, h] using hits i
    have all := sum_le_sum (s := univ) (fun i _ => pointwise i)
    rw [sum_sub_distrib, ← mul_sum, sum_comm (s := (univ : Finset I))] at all
    simp only [← sum_filter, filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul,
      mul_one, size] at all
    convert all using 1
    ring
  simpa only [sum_const, card_univ, nsmul_eq_mul] using
    (sum_le_sum (s := univ) fun v _ => pivot v)

/-- Potential is the expected number of ordered pairs in a common block.
Every earlier large-block probability bounds the final one from above. -/
theorem accumulated (v : ℕ → ℝ) (n : ℕ) (rate bad : ℝ)
    (last : 0 ≤ v n)
    (drop : ∀ j < n, rate * bad ≤ v j - v (j+1)) :
    (n : ℝ) * (rate * bad) ≤ v 0 := by
  have h := sum_le_sum (s := range n) fun j hj => drop j (mem_range.mp hj)
  rw [sum_const, card_range, nsmul_eq_mul, sum_range_sub'] at h
  linarith

/-- A uniform lower bound on missing one fixed letter gives a quadratic
gap in expected occupancy between two alphabet sizes. -/
theorem gap (x y d : ℝ) (n : ℕ) (hy : 0 ≤ y) (h1 : y ≤ 1)
    (order : y ≤ x) (floor : ∀ j < n, d ≤ y^j) :
    (n : ℝ) * (n - 1 : ℝ) * (x-y) * d ≤
      2 * ((∑ j ∈ range n, x^j) - (∑ j ∈ range n, y^j)) := by
  have diff := sub_nonneg.mpr order
  have aux (j : ℕ) : (j : ℝ) * (x-y) * y^j ≤ y * (x^j-y^j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      have grow := mul_le_mul_of_nonneg_left ih hy
      have mono := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hy order j)
        (mul_nonneg hy diff)
      rw [Nat.cast_succ, pow_succ, pow_succ]
      linarith only [grow, mono]
  have single (i : ℕ) (hi : i < n) : (i : ℝ) * (x-y) * d ≤ x^i - y^i := by
    apply le_trans (mul_le_mul_of_nonneg_left (floor i hi)
      (mul_nonneg (Nat.cast_nonneg i) diff))
    apply le_trans (aux i)
    exact mul_le_of_le_one_left (sub_nonneg.mpr (pow_le_pow_left₀ hy order i)) h1
  have total (k : ℕ) (hk : k ≤ n) :
      (k : ℝ) * (k - 1 : ℝ) * (x-y) * d ≤
        2 * ((∑ j ∈ range k, x^j) - (∑ j ∈ range k, y^j)) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [sum_range_succ, sum_range_succ, Nat.cast_succ]
      linarith only [ih (Nat.le_of_succ_le hk), single k hk]
  exact total n le_rfl

#print axioms gap
#print axioms occupancy
#print axioms accumulated
end MaskCuts
