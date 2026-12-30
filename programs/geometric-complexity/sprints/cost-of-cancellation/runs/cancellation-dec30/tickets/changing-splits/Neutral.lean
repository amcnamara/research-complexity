import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChangingNeutral
open Finset

/-- Every corner is admissible in the added body. -/
theorem box_score (k i : ℝ) :
    -(k-2)*i+i*(k-i) ≤ 1 := by nlinarith [sq_nonneg (1-i)]

/-- Endpoint slack from the oriented star. -/
theorem star_score (k i y : ℝ) :
    1-(-(k-2)*i+k*y-i) = (1-y)+(k-1)*(i-y) := by ring

/-- Each positive part is included by summing only the indices
whose balance is positive. -/
theorem balances {ι : Type} [Fintype ι] (a : ι → ℝ) (m : ℝ)
    (h : ∀ f : ι → ℝ, (∀ j, f j = 0 ∨ f j = 1) → ∑ j, f j * a j ≤ m) :
    ∑ j, max (a j) 0 ≤ m := by
  let f : ι → ℝ := fun j => if a j ≤ 0 then 0 else 1
  have hf : ∀ j, f j = 0 ∨ f j = 1 := by
    intro j
    unfold f
    split <;> simp
  refine le_trans (le_of_eq ?_) (h f hf)
  apply sum_congr rfl
  intro j _
  unfold f
  split
  · next hj => simp [max_eq_right hj]
  · next hj => simp [max_eq_left (le_of_not_ge hj)]

/-- A slot cannot have two large entries if one of the crossed
payments is tiny and the reverse is bounded. -/
theorem crossed (a b c d θ η K : ℝ) (hc : 0 ≤ c) (hθ : 0 ≤ θ)
    (ha : θ < a) (hb : θ < b) (hu : c ≤ η) (hv : d ≤ K)
    (hk : 0 ≤ K) (h : η*K < θ^2) (hr : a*b = c*d) : False := by
  have h1 := mul_le_mul_of_nonneg_left hv hc
  have h2 := mul_le_mul_of_nonneg_right hu hk
  have h3 := mul_lt_mul_of_pos_right ha (lt_of_le_of_lt hθ hb)
  have h4 := mul_le_mul_of_nonneg_left hb.le hθ
  linarith

/-- One slot, at most t large users. The indicator may also
count extra users. -/
theorem sharing {ι : Type} [Fintype ι] (p e : ι → ℝ) (a θ t : ℝ)
    (ha : 0 ≤ a) (he : ∀ i, 0 ≤ e i) (hθ : 0 ≤ θ)
    (hh : ∀ i, p i ≤ θ ∨ e i = 1) (ht : ∑ i, e i ≤ t) :
    ∑ i, min a (p i) ≤ t*a + (Fintype.card ι : ℝ)*θ := by
  calc
    _ ≤ ∑ i, (e i*a + θ) := by
      apply sum_le_sum
      intro i _
      rcases hh i with h|h
      · exact (min_le_right _ _).trans (h.trans (le_add_of_nonneg_left (mul_nonneg (he i) ha)))
      · rw [h, one_mul]
        exact (min_le_left _ _).trans (le_add_of_nonneg_right hθ)
    _ = (∑ i, e i)*a + (Fintype.card ι : ℝ)*θ := by
      rw [sum_add_distrib, ← sum_mul]
      simp
    _ ≤ _ := add_le_add_right (mul_le_mul_of_nonneg_right ht ha) _

/-- Convert retained payment to distance. -/
theorem distance (a b : ℝ) : |a-b| = a+b-2*min a b := by
  rcases le_total a b with h|h
  · rw [min_eq_left h, abs_of_nonpos (sub_nonpos.mpr h)]
    ring
  · rw [min_eq_right h, abs_of_nonneg (sub_nonneg.mpr h)]
    ring

#print axioms box_score
#print axioms star_score
#print axioms balances
#print axioms crossed
#print axioms sharing
#print axioms distance
end ChangingNeutral
