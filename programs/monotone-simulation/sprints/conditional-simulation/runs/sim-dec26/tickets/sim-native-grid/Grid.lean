import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace GridBoundary
open Finset
variable {ι : Type*}

/-- The weighted list count (6). The pair input bounds distinct ordered
list coincidences, while the diagonal is bounded by the number of lists. -/
theorem weightedLists (S : Finset ι) (w n : ι → ℝ) {q t z : ℝ}
    (nw : ∀ i ∈ S, 0 ≤ w i) (mass : ∑ i ∈ S, w i ≤ 1)
    (nq : 0 < q) (nt : 0 ≤ t)
    (hits : q * t ≤ ∑ i ∈ S, w i * n i)
    (diag : ∑ i ∈ S, w i * n i ≤ q)
    (pairs : ∑ i ∈ S, w i * n i * (n i - 1) ≤ 7 * z * q ^ 2)
    (small : 14 * z ≤ t ^ 2) :
    q * t ^ 2 ≤ 2 := by
  have step : ∀ i ∈ S,
      2 * (q * t) * (w i * n i) ≤ w i * n i * (n i - 1) +
        w i * n i + (q * t)^2 * w i := by
    intro i hi
    nlinarith only [mul_nonneg (nw i hi) (sq_nonneg (n i - q * t))]
  have summed := sum_le_sum step
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum] at summed
  have low := mul_le_mul_of_nonneg_left hits (show 0 ≤ 2 * (q*t) by positivity)
  have high := mul_le_mul_of_nonneg_left mass (sq_nonneg (q*t))
  apply le_of_mul_le_mul_left _ nq
  linarith only [summed, diag, pairs, low, high,
    mul_le_mul_of_nonneg_left small (sq_nonneg q)]

/-- A fixed list of increasing Boolean answers on a chain. If changing
the target on each counted step requires one of these answers to
change, the list is at least as long as the set of counted steps. -/
theorem chain (steps : Finset ℕ) (answers : Finset ι)
    (f : ι → ℕ → Prop)
    (up : ∀ i ∈ answers, ∀ a b : ℕ, a ≤ b → f i a → f i b)
    (changed : ∀ a ∈ steps, ∃ i ∈ answers, ¬ f i a ∧ f i (a + 1)) :
    steps.card ≤ answers.card := by
  classical
  by_cases nonempty : steps.Nonempty
  · obtain ⟨a, ha⟩ := nonempty
    obtain ⟨i, _, _⟩ := changed a ha
    letI : Nonempty ι := ⟨i⟩
    choose! g hg hl hh using changed
    refine card_le_card_of_injOn g hg ?_
    intro j hj k hk eq
    rcases lt_trichotomy j k with h | h | h
    · have on := up (g j) (hg j hj) (j+1) k h (hh j hj)
      rw [eq] at on
      exact (hl k hk on).elim
    · exact h
    · have on := up (g k) (hg k hk) (k+1) j h (hh k hk)
      rw [← eq] at on
      exact (hl j hj on).elim
  · simp [not_nonempty_iff_eq_empty.mp nonempty]

/-- The integer reserve needed for one step of the variable chain. -/
theorem reserve (r a n : ℕ) (before : a < r) (room : r ≤ n) :
    ∃ b ≤ n, a + b < r ∧ r ≤ (a+1) + b := by
  exact ⟨r-1-a, by omega, by omega, by omega⟩

#print axioms weightedLists
#print axioms chain
#print axioms reserve
end GridBoundary
