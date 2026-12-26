import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SelectorCost
open Finset

/-- The two slopes of the restriction cost, before normalizing by 2^q. -/
theorem rising (h q : ℕ) (lo : h ≤ q) (hi : q < 2*h) :
    q.choose h * 2 ≤ (q+1).choose h := by
  apply Nat.le_of_mul_le_mul_right _ (show 0 < q+1-h by omega)
  rw [Nat.mul_assoc, ← Nat.choose_mul_succ_eq]
  exact Nat.mul_le_mul_left _ (by omega)

theorem falling (h q : ℕ) (hi : 2*h ≤ q+1) :
    (q+1).choose h ≤ q.choose h * 2 := by
  apply Nat.le_of_mul_le_mul_right _ (show 0 < q+1-h by omega)
  rw [Nat.mul_assoc (q.choose h), ← Nat.choose_mul_succ_eq]
  exact Nat.mul_le_mul_left _ (by omega)

/-- Cross-multiplied probability envelope, including both maximizing sizes. -/
theorem peak (h q : ℕ) :
    q.choose h * 2^(2*h) ≤ (2*h).choose h * 2^q := by
  by_cases low : q < h
  · simp [Nat.choose_eq_zero_of_lt low]
  have lo : h ≤ q := by omega
  rcases le_total q (2*h) with hi | hi
  · suffices ∀ k, q ≤ k → k ≤ 2*h →
        q.choose h * 2^k ≤ k.choose h * 2^q from this _ hi le_rfl
    intro k hk
    induction k, hk using Nat.le_induction with
    | base => exact fun _ => le_rfl
    | succ k hk ih =>
      intro hk'
      rw [pow_succ, ← Nat.mul_assoc]
      calc
        _ ≤ (k.choose h * 2^q) * 2 := Nat.mul_le_mul_right _ (ih (by omega))
        _ = (k.choose h * 2) * 2^q := by rw [Nat.mul_right_comm]
        _ ≤ _ := Nat.mul_le_mul_right _ (rising h k (by omega) (by omega))
  · clear low lo
    induction q, hi using Nat.le_induction with
    | base => exact le_rfl
    | succ q hi ih =>
      rw [pow_succ, ← Nat.mul_assoc]
      calc
        _ ≤ (q.choose h * 2) * 2^(2*h) :=
          Nat.mul_le_mul_right _ (falling h q (by omega))
        _ = (q.choose h * 2^(2*h)) * 2 := by rw [Nat.mul_right_comm]
        _ ≤ _ := Nat.mul_le_mul_right _ ih

/-- Good draws occupy at least 3/4 of the space. Each touched A column
has unconditional expected absolute multiplier at most 9/16. -/
theorem nonexpansion {Ω I : Type*} (good : Finset Ω) (s : Finset I)
    (p : Ω → ℝ) (c : I → ℝ) (a : I → Ω → ℝ)
    (hp : ∀ r ∈ good, 0 < p r)
    (hg : 3/4 ≤ ∑ r ∈ good, p r)
    (ha : ∀ i ∈ s, ∑ r ∈ good, p r * |a i r| ≤ 9/16) :
    ∃ r ∈ good, ∑ i ∈ s, |c i * a i r| ≤ (3/4) * ∑ i ∈ s, |c i| := by
  have hn : good.Nonempty := by
    by_contra h
    rw [not_nonempty_iff_eq_empty.mp h, sum_empty] at hg
    norm_num at hg
  by_contra! bad
  have hpos : 0 ≤ ∑ i ∈ s, |c i| := sum_nonneg fun _ _ => abs_nonneg _
  have absurd : (9/16:ℝ) * (∑ i ∈ s, |c i|) < (9/16:ℝ) * (∑ i ∈ s, |c i|) := by
    calc
      _ = (3/4:ℝ) * (3/4 * ∑ i ∈ s, |c i|) := by ring
      _ ≤ (∑ r ∈ good, p r) * (3/4 * ∑ i ∈ s, |c i|) :=
        mul_le_mul_of_nonneg_right hg (mul_nonneg (by norm_num) hpos)
      _ = ∑ r ∈ good, p r * (3/4 * ∑ i ∈ s, |c i|) := by rw [sum_mul]
      _ < ∑ r ∈ good, p r * (∑ i ∈ s, |c i * a i r|) :=
        sum_lt_sum_of_nonempty hn fun r hr => mul_lt_mul_of_pos_left (bad r hr) (hp r hr)
      _ = ∑ i ∈ s, (∑ r ∈ good, p r * |a i r|) * |c i| := by
        simp_rw [mul_sum, sum_mul, abs_mul]
        rw [sum_comm]
        exact sum_congr rfl fun i _ => sum_congr rfl fun r _ => by ring
      _ ≤ _ := by
        rw [mul_sum]
        exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (ha i hi) (abs_nonneg _)
  exact lt_irrefl _ absurd

#print axioms peak
#print axioms nonexpansion
end SelectorCost
