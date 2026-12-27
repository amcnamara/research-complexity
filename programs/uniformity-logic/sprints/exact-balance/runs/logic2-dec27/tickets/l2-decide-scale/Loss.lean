import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.Order.Ring.Int

/-! One reported table H, two possible cumulative tables A and B.
A discrepancy in the increase across each pair forces aggregate absolute error. -/

namespace BalanceScale
open Finset

def cost (A H : ℕ → ℤ) (i : ℕ) := |A i - H i|

theorem pair (A B H : ℕ → ℤ) (i j : ℕ) (g : ℤ)
    (gap : g ≤ (B j - B i) - (A j - A i)) :
    g ≤ (cost A H i + cost B H i) + (cost A H j + cost B H j) := by
  unfold cost
  have h₁ := le_abs_self (A i - H i)
  have h₂ := neg_le_abs (B i - H i)
  have h₃ := neg_le_abs (A j - H j)
  have h₄ := le_abs_self (B j - H j)
  omega

theorem twoTables (A B H : ℕ → ℤ) (lo hi Q X : ℕ) (g : ℤ)
    (apart : lo + Q ≤ hi) (ends : hi + Q ≤ X)
    (gap : ∀ i < Q, g ≤
      (B (hi+i) - B (lo+i)) - (A (hi+i) - A (lo+i))) :
    (Q : ℤ) * g ≤ (∑ i ∈ range X, cost A H i) + ∑ i ∈ range X, cost B H i := by
  let f := fun i => cost A H i + cost B H i
  let U := (range Q).image (lo + ·)
  let V := (range Q).image (hi + ·)
  have disj : Disjoint U V := by
    apply disjoint_left.mpr
    intro i l r
    obtain ⟨x, hx, ex⟩ := mem_image.mp l
    obtain ⟨y, hy, ey⟩ := mem_image.mp r
    rw [mem_range] at hx hy
    omega
  have cover : U ∪ V ⊆ range X := by
    intro j hj
    rw [mem_range]
    rcases mem_union.mp hj with l | r
    · obtain ⟨i, h, e⟩ := mem_image.mp l
      rw [mem_range] at h
      omega
    · obtain ⟨i, h, e⟩ := mem_image.mp r
      rw [mem_range] at h
      omega
  have move (base : ℕ) :
      (∑ i ∈ (range Q).image (base + ·), f i) = ∑ i ∈ range Q, f (base+i) :=
    sum_image (fun _ _ _ _ => Nat.add_left_cancel)
  calc
    (Q : ℤ) * g = ∑ _i ∈ range Q, g := by simp [nsmul_eq_mul]
    _ ≤ ∑ i ∈ range Q, (f (lo+i) + f (hi+i)) :=
      sum_le_sum (fun i h => pair A B H _ _ g (gap i (mem_range.mp h)))
    _ = ∑ i ∈ U ∪ V, f i := by
      rw [sum_union disj, sum_add_distrib]
      exact congrArg₂ (· + ·) (move lo).symm (move hi).symm
    _ ≤ ∑ i ∈ range X, f i := by
      apply sum_le_sum_of_subset_of_nonneg cover
      intro i _ _
      exact add_nonneg (abs_nonneg _) (abs_nonneg _)
    _ = _ := sum_add_distrib

#print axioms pair
#print axioms twoTables
end BalanceScale
