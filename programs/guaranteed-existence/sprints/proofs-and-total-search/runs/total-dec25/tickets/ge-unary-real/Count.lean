import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RealCount

open Finset

def falling (x : ℝ) (d : ℕ) : ℝ :=
  ∏ i ∈ range d, (x - i)

-- Each of the d marked ports is distinct from those on the s edges.
-- Here h = H - s and h - δ = n - s.
theorem deficitStep (h δ : ℝ) (d : ℕ) (hh : (d : ℝ) < h)
    (pos : 0 < falling h (d+1)) :
    falling δ d / falling h d -
      ((h-δ) / h) * (falling δ d / falling (h-1) d) =
        falling δ (d+1) / falling h (d+1) := by
  have step (x : ℝ) : falling x (d+1) = falling x d * (x-d) :=
    prod_range_succ _ d
  have shift : falling h (d+1) = falling (h-1) d * h := by
    unfold falling
    rw [Finset.prod_range_succ']
    simp only [Nat.cast_add, Nat.cast_one, Nat.cast_zero, sub_zero]
    congr 1
    exact prod_congr rfl (fun i _ => by ring)
  have hpos : 0 < h := lt_of_le_of_lt (Nat.cast_nonneg d) hh
  have f : falling h d ≠ 0 := by
    intro eq
    rw [step, eq, zero_mul] at pos
    exact lt_irrefl _ pos
  have g : falling (h-1) d ≠ 0 := by
    intro eq
    rw [shift, eq, zero_mul] at pos
    exact lt_irrefl _ pos
  have lift : falling δ d / falling h d =
      falling δ d * (h-d) / falling h (d+1) := by
    rw [step, mul_div_mul_right _ _ (ne_of_gt (sub_pos.mpr hh))]
  have lift' : (h-δ) / h * (falling δ d / falling (h-1) d) =
      (h-δ) * falling δ d / falling h (d+1) := by
    rw [div_mul_div_comm, shift, mul_comm h]
  rw [lift, lift', step δ, ← sub_div]
  congr 1
  ring

-- Cancellation of the small denominator at the full terminal matching.
theorem fullRank (n δ m next : ℝ) (hn : 1 ≤ n) (hd : 0 ≤ δ)
    (hm : 0 ≤ m) (ratio : n * next = δ * m) : next ≤ δ * m := by
  have h : 0 ≤ next :=
    nonneg_of_mul_nonneg_right (ratio.symm ▸ mul_nonneg hd hm) (by linarith : 0 < n)
  nlinarith

-- Average all retained characters, supplying zero for missing ones.
theorem walshAverage {α : Type*} (s : Finset α) (f : α → ℝ)
    (bound : ∀ x ∈ s, |f x| ≤ 2) (w : ℕ) (count : s.card ≤ 2^w) :
    |(∑ x ∈ s, f x) / (2:ℝ)^w| ≤ 2 := by
  have c : (s.card : ℝ) ≤ (2:ℝ)^w := by exact_mod_cast count
  rw [abs_div, abs_of_pos (by positivity : (0:ℝ) < 2^w), div_le_iff₀ (by positivity)]
  calc
    _ ≤ ∑ x ∈ s, |f x| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _ ∈ s, (2:ℝ) := sum_le_sum bound
    _ = (s.card : ℝ) * 2 := by simp
    _ ≤ _ := by linarith

-- The entire price of the wide tail is charged column by column.
theorem parityPrice (n k : ℕ) (a : ℝ)
    (small : k ≤ n → |a| ≤ (2:ℝ)^k / 2^n)
    (big : n < k → |a| ≤ 2) : |a| / (2:ℝ)^k ≤ 1 / 2^n := by
  rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  rcases le_or_gt k n with h|h
  · exact (le_div_iff₀ (by positivity)).mp (small h)
  · calc
      _ ≤ 2 * (2:ℝ)^n := mul_le_mul_of_nonneg_right (big h) (by positivity)
      _ = 2^(n+1) := by rw [pow_succ, mul_comm]
      _ ≤ _ := pow_le_pow_right₀ (by norm_num) h

#print axioms deficitStep
#print axioms fullRank
#print axioms walshAverage
#print axioms parityPrice
end RealCount
