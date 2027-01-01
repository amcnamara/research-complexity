import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TightVolume
open Finset

/-- A direct tight functional stays zero at a genuine step. -/
theorem carried (a q y v r : ℝ) (hy : y = 0) (hr : r = q*y - a*v)
    (ha : 0 < a) (small : |r| < a)
    (integerGap : v = 0 ∨ 1 ≤ |v|) : v = 0 ∧ r = 0 := by
  have e : r = -(a*v) := by rw [hr, hy]; ring
  rcases integerGap with hv | hv
  · exact ⟨hv, by rw [e, hv]; ring⟩
  · rw [e, abs_neg, abs_mul, abs_of_pos ha] at small
    exact False.elim (not_lt_of_ge (le_mul_of_one_le_right ha.le hv) small)

/-- The quotient volume not paid for by counting the directions. -/
theorem cancel (q c t p : ℝ) (hq : q ≠ 0) :
    (t*q) * (p/q) * c = (t*p)*c := by
  rw [mul_assoc t q, mul_div_cancel₀ _ hq]

/-- Sum triangular prefix costs by coordinates. -/
theorem prefixSum (f : ℕ → ℝ) (m : ℕ) :
    (∑ i ∈ range m, ∑ j ∈ range (i+1), f j) =
    ∑ j ∈ range m, ((m : ℝ)-j)*f j := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih, sum_range_succ (fun j => f j),
        sum_range_succ (fun j => (((m+1 : ℕ) : ℝ)-j)*f j)]
    have h : (∑ j ∈ range m, (((m+1 : ℕ) : ℝ)-j)*f j) =
        (∑ j ∈ range m, ((m : ℝ)-j)*f j) + ∑ j ∈ range m, f j := by
      rw [← sum_add_distrib]
      refine sum_congr rfl fun j _ => ?_
      rw [Nat.cast_add, Nat.cast_one]
      ring
    rw [h, Nat.cast_add, Nat.cast_one]
    ring

/-- The resulting square sum, in the indexing m = d - 2. -/
theorem squares (m : ℕ) :
    6 * (∑ i ∈ range m, ∑ j ∈ range (i+1), ((m : ℝ)-j)) =
       (m : ℝ)*(m+1)*(2*m+1) := by
  rw [prefixSum (fun j => ((m : ℝ)-j)) m]
  have rev : (∑ j ∈ range m, ((m : ℝ)-j)*((m : ℝ)-j)) =
      ∑ j ∈ range m, ((j : ℝ)+1)^2 := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [sum_range_succ (fun j => ((j : ℝ)+1)^2), ← ih]
      rw [sum_range_succ' (fun j => (((m+1 : ℕ) : ℝ)-j)*(((m+1 : ℕ) : ℝ)-j))]
      refine congrArg₂ (· + ·) (sum_congr rfl fun j _ => ?_) ?_
      · simp only [Nat.cast_add, Nat.cast_one]
        ring
      · simp only [Nat.cast_add, Nat.cast_one, Nat.cast_zero]
        ring
  rw [rev]
  clear rev
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add, ih, Nat.cast_add, Nat.cast_one]
    ring

/-- Apply all prefix thresholds at once. -/
theorem simultaneous (f : ℕ → ℝ) (c b : ℝ) (m : ℕ)
    (h : ∀ i ∈ range m, c * (∑ j ∈ range (i+1), ((m : ℝ)-j)) - b ≤
        ∑ j ∈ range (i+1), f j) :
    c*((m : ℝ)*(m+1)*(2*m+1))/6-m*b ≤
        ∑ j ∈ range m, ((m : ℝ)-j)*f j := by
  have hsum := sum_le_sum h
  rw [sum_sub_distrib, ← mul_sum, sum_const, card_range, nsmul_eq_mul, prefixSum f] at hsum
  rw [← squares]
  exact le_trans (le_of_eq (by ring)) hsum

#print axioms carried
#print axioms cancel
#print axioms prefixSum
#print axioms squares
#print axioms simultaneous
end TightVolume
