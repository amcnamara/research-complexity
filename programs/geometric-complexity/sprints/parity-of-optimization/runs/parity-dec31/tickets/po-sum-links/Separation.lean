import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinkSeparation
open Finset
variable {R I : Type*} [Fintype R] [Fintype I]

/-- If one row is much larger than the sum outside the selected set, some
    generating ray has that row positive and every outside row zero. -/
theorem witness (a hi o : R → ℝ) (C : ℝ)
    (ca : 0 ≤ C) (ha : ∀ r, 0 ≤ a r) (bound : ∀ r, hi r ≤ C)
    (ho : ∀ r, o r = 0 ∨ 1 ≤ o r)
    (gap : C * (∑ r, a r * o r) < ∑ r, a r * hi r) :
    ∃ r, 0 < hi r ∧ o r = 0 := by
  by_contra h
  apply (not_le.mpr gap)
  rw [mul_sum]
  refine sum_le_sum fun r _ => ?_
  rw [mul_left_comm C]
  apply mul_le_mul_of_nonneg_left _ (ha r)
  rcases ho r with he | he
  · rw [he, mul_zero]
    exact le_of_not_gt fun hp => h ⟨r,hp,he⟩
  · exact (bound r).trans (le_mul_of_one_le_right ca he)

omit [Fintype I] in
theorem sum_pos_iff_of_nonneg {S : Finset I} {f : I → ℝ}
    (hf : ∀ i ∈ S, 0 ≤ f i) :
    0 < ∑ i ∈ S, f i ↔ ∃ i ∈ S, 0 < f i := by
  refine ⟨fun hp => ?_, fun h => sum_pos' hf h⟩
  by_contra h
  exact (not_le.mpr hp) (sum_nonpos fun i hi => le_of_not_gt fun hi' => h ⟨i, hi, hi'⟩)

/-- On a point supported exactly on S, positivity depends only on the
    coefficients restricted to S. -/
theorem support (S : Finset I) (l r : I → ℝ) (hl : ∀ i, 0 ≤ l i)
    (hs : ∀ i ∈ S, 0 < r i) (hz : ∀ i ∉ S, r i = 0) :
    (0 < ∑ i, l i * r i) ↔ (0 < ∑ i ∈ S, l i) := by
  rw [← sum_subset (subset_univ S) (fun i _ hi => show l i * r i = 0 by rw [hz i hi, mul_zero])]
  rw [sum_pos_iff_of_nonneg (fun i hi => mul_nonneg (hl i) (hs i hi).le),
      sum_pos_iff_of_nonneg (fun i _ => hl i)]
  constructor
  · rintro ⟨i, hi, hp⟩
    exact ⟨i, hi, pos_of_mul_pos_left hp (hs i hi).le⟩
  · rintro ⟨i, hi, hp⟩
    exact ⟨i, hi, mul_pos hp (hs i hi)⟩

theorem common (S : Finset I) (l l' r : I → ℝ)
    (hl : ∀ i, 0 ≤ l i) (hl' : ∀ i, 0 ≤ l' i)
    (hs : ∀ i ∈ S, 0 < r i) (hz : ∀ i ∉ S, r i = 0)
    (he : (∑ i, l i * r i) = ∑ i, l' i * r i) :
    (0 < ∑ i ∈ S, l i) ↔ (0 < ∑ i ∈ S, l' i) := by
  rw [← support S l r hl hs hz, ← support S l' r hl' hs hz, he]

/-- Ascending sorted values up to any fixed old row. -/
theorem scale (y : ℕ → ℝ) (K h : ℝ) (p : ℕ) (hk : 1 ≤ K) (hh : 0 ≤ h)
    (h0 : y 0 = 0) (step : ∀ j < p, y (j+1) ≤ K * y j + h) :
    y p ≤ (K+1)^p * h := by
  induction p with
  | zero => simpa [h0] using hh
  | succ n ih =>
    have hc : 1 ≤ (K+1)^n := one_le_pow₀ (by linarith)
    have hn := ih fun j hj => step j (Nat.lt_succ_of_lt hj)
    calc
      y (n+1) ≤ K * y n + h := step n (Nat.lt_succ_self n)
      _ ≤ K * ((K+1)^n * h) + (K+1)^n * h :=
        add_le_add (mul_le_mul_of_nonneg_left hn (by linarith)) (le_mul_of_one_le_left hh hc)
      _ = _ := by rw [pow_succ]; ring

theorem selector (K a b z : ℝ) (hk : 1 ≤ K) (ha : 0 ≤ a)
    (h : z ≤ a ∨ b ≤ z) (hb : 0 < b-K*a) :
    min (max (b-K*a) 0) (max (z-K*a) 0) =
      if b ≤ z then max (b-K*a) 0 else 0 := by
  have hab : a < b := by nlinarith
  split
  · apply min_eq_left
    exact max_le_max (by linarith) le_rfl
  · have hz : z-K*a ≤ 0 := by
      have : z ≤ a := h.resolve_right (by assumption)
      nlinarith
    rw [max_eq_right hz, min_eq_right (le_max_right _ _)]

#print axioms witness
#print axioms common
#print axioms scale
#print axioms selector
end LinkSeparation
