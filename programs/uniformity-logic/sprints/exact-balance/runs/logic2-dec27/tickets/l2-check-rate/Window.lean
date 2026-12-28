import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/- Two disjoint pieces of a single array pay at most its full absolute error.
   Prefix counts include a jump at its position. The horizon is exclusive. -/
namespace RateReview
open Finset

theorem extract (H C : ℕ → ℤ) (a b q X : ℕ) (T : ℤ)
    (apart : a + q ≤ b) (fits : b + q ≤ X)
    (flat : ∀ i < q, C (b+i) - C (a+i) = T) :
    |(∑ i ∈ range q, (H (b+i) - H (a+i))) - (q : ℤ)*T| ≤
      ∑ n ∈ range X, |H n - C n| := by
  let E (n : ℕ) := |H n - C n|
  have mono (j k : ℕ) (h : j ≤ k) :
      ∑ n ∈ range j, E n ≤ ∑ n ∈ range k, E n :=
    sum_le_sum_of_subset_of_nonneg (range_mono h) (fun _ _ _ => abs_nonneg _)
  have low := mono (a+q) b apart
  have high := mono (b+q) X fits
  rw [sum_range_add] at low high
  have start : 0 ≤ ∑ n ∈ range a, E n := sum_nonneg (fun _ _ => abs_nonneg _)
  have constant : (q : ℤ)*T = ∑ _i ∈ range q, T := by
    rw [sum_const, card_range, nsmul_eq_mul]
  rw [constant, ← sum_sub_distrib]
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  calc
    _ ≤ ∑ i ∈ range q, (E (b+i) + E (a+i)) := by
      apply sum_le_sum
      intro i hi
      have h := flat i (mem_range.mp hi)
      rw [show H (b+i) - H (a+i) - T =
        H (b+i) - C (b+i) - (H (a+i) - C (a+i)) by omega]
      exact abs_sub _ _
    _ ≤ ∑ n ∈ range X, E n := by rw [sum_add_distrib]; omega

def jump (s n : ℕ) : ℕ := if s ≤ n then 1 else 0

theorem clippedMove (s t X : ℕ) (later : s ≤ t) :
    ∑ n ∈ range X, (jump s n - jump t n) = min t X - min s X := by
  induction X with
  | zero => simp
  | succ X ih =>
    rw [sum_range_succ, ih]
    unfold jump
    split_ifs <;> omega

theorem moveBound (s t X : ℕ) (later : s ≤ t) :
    ∑ n ∈ range X, (jump s n - jump t n) ≤ t-s := by
  rw [clippedMove s t X later]
  omega

#print axioms extract
#print axioms clippedMove
#print axioms moveBound
end RateReview
