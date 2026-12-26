import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

namespace CrossingRepair
open Finset

/-- A guard at m allows discard of the far tail before comparing the
two rank laws. Only losses of a pivot from above are being charged. -/
theorem survivalBound (s m L : ℕ) (space : m + L ≤ s + 1)
    (a b f : ℕ → ℚ) (K : ℚ) (kn : 0 ≤ K)
    (bn : ∀ h, h < s → 0 ≤ b h) (mf : Monotone f)
    (cmp : ∀ h < m, ∀ i < L, a h ≤ K * b (h+i)) :
    (∑ h ∈ range m, a h * (f (h+L) - f h)) ≤
      L * (K * ∑ k ∈ range s, b k * (f (k+1) - f k)) := by
  let g (k : ℕ) := f (k+1) - f k
  have gn (k : ℕ) : 0 ≤ g k := sub_nonneg.mpr (mf (Nat.le_succ k))
  have telescopes (h l : ℕ) : f (h+l) - f h = ∑ i ∈ range l, g (h+i) := by
    induction l with
    | zero => simp
    | succ l ih =>
      rw [sum_range_succ, ← ih, Nat.add_succ]
      dsimp [g]
      linarith
  have one (i : ℕ) (il : i ∈ range L) :
      (∑ h ∈ range m, a h * g (h+i)) ≤ K * ∑ k ∈ range s, b k * g k := by
    have below := mem_range.mp il
    have sub : (range m).image (fun h => h+i) ⊆ range s := by
      intro k hk
      obtain ⟨h, hh, rfl⟩ := mem_image.mp hk
      have lt := mem_range.mp hh
      exact mem_range.mpr (by omega)
    have inj : Set.InjOn (fun h : ℕ => h+i) ↑(range m) := by
      intro h1 _ h2 _ eq
      exact Nat.add_right_cancel eq
    calc
      _ ≤ ∑ h ∈ range m, K * (b (h+i) * g (h+i)) := by
        refine sum_le_sum fun h hm => ?_
        rw [← mul_assoc]
        exact mul_le_mul_of_nonneg_right (cmp h (mem_range.mp hm) i below) (gn _)
      _ = ∑ k ∈ (range m).image (fun h => h+i), K * (b k * g k) := by
        rw [sum_image inj]
      _ ≤ ∑ k ∈ range s, K * (b k * g k) := by
        refine sum_le_sum_of_subset_of_nonneg sub ?_
        intro k ks _
        exact mul_nonneg kn (mul_nonneg (bn k (mem_range.mp ks)) (gn k))
      _ = _ := (mul_sum ..).symm
  simp_rw [telescopes _ L, mul_sum (range L)]
  rw [sum_comm]
  exact (sum_le_sum one).trans_eq (by simp [g])

#print axioms survivalBound
end CrossingRepair
