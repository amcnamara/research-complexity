import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NeutralShift

open Finset

/-- All the selected starts pay one variation bound per unit shift.
    There is no separation or spacing premise on s. -/
theorem shift (s I : Finset ℕ) (v : ℕ → ℝ) (i : ℕ)
    (room : ∀ j ∈ s, i ≤ j)
    (inside : ∀ j ∈ s, ∀ k, j-i ≤ k → k < j → k ∈ I) :
    ∑ j ∈ s, |v j - v (j-i)| ≤
      (i:ℝ) * ∑ k ∈ I, |v (k+1) - v k| := by
  induction i with
  | zero => simp
  | succ i ih =>
    have smaller := ih (fun j hj => by have := room j hj; omega)
      (fun j hj k hkj hk => inside j hj k (by omega) hk)
    let t := fun j : ℕ => j-(i+1)
    have inj : Set.InjOn t (s : Set ℕ) := by
      intro j hj k hk h
      have := room j hj
      have := room k hk
      dsimp [t] at h
      omega
    have sub : s.image t ⊆ I := by
      intro k hk
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hk
      have := room j hj
      exact inside j hj _ le_rfl (by dsimp [t]; omega)
    have steps : ∑ j ∈ s, |v (t j + 1) - v (t j)| ≤
        ∑ k ∈ I, |v (k+1) - v k| := by
      calc
        _ = ∑ k ∈ s.image t, |v (k+1) - v k| := by rw [sum_image inj]
        _ ≤ _ := sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => abs_nonneg _)
    have tri : ∀ j ∈ s, |v j - v (j-(i+1))| ≤
        |v j - v (j-i)| + |v (t j+1) - v (t j)| := by
      intro j hj
      have := room j hj
      have h : t j + 1 = j-i := by dsimp [t]; omega
      rw [h]
      exact abs_sub_le _ _ _
    refine le_trans (sum_le_sum tri) ?_
    rw [sum_add_distrib, Nat.cast_succ, add_mul, one_mul]
    exact add_le_add smaller steps

/-- The same selected weights are used for both labels. -/
theorem compare (s : Finset ℕ) (y z gap : ℕ → ℝ) (i h : ℕ) (A B : ℝ)
    (hy : ∑ j ∈ s, |y j - y (j-i)| ≤ A)
    (hz : ∑ j ∈ s, |z j - z (j-h)| ≤ B)
    (same : ∀ j ∈ s, gap j ≤ y (j-i) - z (j-h)) :
    (∑ j ∈ s, gap j) - A - B ≤ ∑ j ∈ s, (y j - z j) := by
  have each : ∀ j ∈ s, gap j - |y j - y (j-i)| - |z j - z (j-h)| ≤ y j - z j := by
    intro j hj
    linarith only [same j hj, neg_le_abs (y j-y (j-i)), le_abs_self (z j-z (j-h))]
  have all := sum_le_sum each
  rw [sum_sub_distrib, sum_sub_distrib] at all
  linarith

/-- The distinguished-edge offset cancels even when chosen from the
    auxiliary graph after seeing the original law. -/
theorem cancel (a b u w i h : ℝ) :
    (a - u*(w+i)) - (b - u*(w+h)) = (a-b) - (i-h)*u := by
  ring

#print axioms shift
#print axioms compare
#print axioms cancel

end NeutralShift
