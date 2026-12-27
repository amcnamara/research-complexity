import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Field.Rat

/-! The two truncations in the comparison via common missed directions. -/
namespace MeanTails

/-- For two failed receivers with a and b missed directions, bound overcounting. -/
theorem pair (a b : ℕ) :
    (if a*b = 0 then 0 else 1) ≤ a*b ∧
    a*b ≤ (if a*b = 0 then 0 else 1) + a.choose 2 * b + b.choose 2 * a := by
  cases a with
  | zero => simp
  | succ i =>
    cases b with
    | zero => simp
    | succ j =>
      rw [Nat.choose_succ_succ, Nat.choose_succ_succ j 1,
          Nat.choose_one_right, Nat.choose_one_right, if_neg (by positivity)]
      obtain ⟨u, hu⟩ : ∃ u, (i+1)*(j+1) = 1+u := ⟨i*j+i+j, by ring⟩
      constructor
      · omega
      · nlinarith [Nat.zero_le (i.choose 2 * j), Nat.zero_le (j.choose 2 * i)]

/-- For r failed receivers the quadratic Bonferroni excess is at most choose(r,3). -/
theorem receivers (r : ℕ) :
    r + (if r = 0 then 1 else 0) ≤ 1 + r.choose 2 ∧
    1 + r.choose 2 ≤ r + (if r = 0 then 1 else 0) + r.choose 3 := by
  cases r with
  | zero => simp
  | succ r =>
    rw [Nat.choose_succ_succ, Nat.choose_succ_succ r 2, Nat.choose_one_right,
        if_neg (by omega)]
    change r+1 + 0 ≤ 1 + (r + r.choose 2) ∧
      1 + (r + r.choose 2) ≤ r+1 + 0 + (r.choose 2 + r.choose 3)
    omega

/-- Add a receiver independent of the collection of its earlier nonneighbors. -/
theorem add_receiver (allEarlier nonneighbors joint failed cost : ℚ)
    (nonneg : 0 ≤ failed)
    (independent_bound : allEarlier - joint ≤ failed * nonneighbors)
    (union_bound : nonneighbors - allEarlier ≤ cost) :
    (1 - failed)*allEarlier - failed * cost ≤ joint := by
  linarith only [independent_bound,mul_le_mul_of_nonneg_left union_bound nonneg]

/-- The per-pair tilt replaces the success parameter and preserves independence. -/
theorem tilt (p : ℚ) (high : p ≤ 1) :
    p / 2 ≤ p / (2 - p) ∧
    (1 - p/2) * (p / (2 - p)) = p/2 ∧
    (1 - p/2) * (1 - p / (2 - p)) = 1-p := by
  have pos : 0 < 2 - p := by linarith
  constructor
  · rw [le_div_iff₀ pos]
    nlinarith [sq_nonneg p]
  have h : (1 - p/2) * (p / (2 - p)) = p/2 := by
    rw [← mul_div_assoc,div_eq_iff pos.ne']
    ring
  exact ⟨h,by linarith only [h]⟩

#print axioms add_receiver
#print axioms tilt
#print axioms pair
#print axioms receivers
end MeanTails
