import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueInspect
open Finset

/-- Weight the clipped crossed charge before absorbing the reflected failures.
Only the small unseen counts p are reflected, using an injection on that set. -/
theorem reflected {A : Type} [DecidableEq A] (s : Finset A)
    (p : A → Prop) [DecidablePred p] (r : A → A)
    (inj : Set.InjOn r ↑(s.filter p)) (maps : ∀ x ∈ s.filter p, r x ∈ s)
    (w J F charge : A → ℝ) (δ : ℝ) (hd : δ ≤ 1)
    (hw : ∀ x, 0 ≤ w x) (hf : ∀ x, 0 ≤ F x)
    (hj : ∀ x ∈ s, J x ≤ 1)
    (small : ∀ x ∈ s, p x → J x ≤ F (r x) + charge x)
    (large : ∀ x ∈ s, ¬p x → J x ≤ charge x)
    (ratio : ∀ x ∈ s, p x → w x ≤ (1-δ) * w (r x))
    (budget : ∑ x ∈ s, w x * F x ≤ ∑ x ∈ s, w x * J x) :
    δ * ∑ x ∈ s, w x * F x ≤ ∑ x ∈ s, w x * min 1 (charge x) := by
  have one (x : A) (hx : x ∈ s) :
      w x * J x ≤ (if p x then (1-δ) * (w (r x) * F (r x)) else 0) +
        w x * min 1 (charge x) := by
    split
    · rename_i hp
      have clipped : J x ≤ F (r x) + min 1 (charge x) := by
        rcases le_total 1 (charge x) with h | h
        · rw [min_eq_left h]
          exact (hj x hx).trans (le_add_of_nonneg_left (hf _))
        · rw [min_eq_right h]
          exact small x hx hp
      have h := mul_le_mul_of_nonneg_left clipped (hw x)
      rw [mul_add] at h
      rw [← mul_assoc]
      exact h.trans (add_le_add (mul_le_mul_of_nonneg_right (ratio x hx hp) (hf _))
        (le_refl _))
    · rename_i hp
      rw [zero_add]
      exact mul_le_mul_of_nonneg_left (le_min (hj x hx) (large x hx hp)) (hw x)
  have h := budget.trans (sum_le_sum one)
  rw [sum_add_distrib, ← sum_filter, ← mul_sum] at h
  have sub : (s.filter p).image r ⊆ s := by
    intro y hy
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
    exact maps x hx
  have img : ∑ x ∈ (s.filter p).image r, w x * F x ≤ ∑ x ∈ s, w x * F x :=
    sum_le_sum_of_subset_of_nonneg sub (fun x _ _ => mul_nonneg (hw x) (hf x))
  rw [sum_image inj] at img
  linarith only [h, mul_le_mul_of_nonneg_left img (sub_nonneg.mpr hd)]

#print axioms reflected
end ValueInspect
