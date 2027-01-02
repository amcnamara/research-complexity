import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A signed combination of actual two-mask columns.
R is the tight class with the same edge bit as A. C is the opposite
class, with a fixed partner B. All quantities are unnormalized. -/

namespace SelectionCheck
open Finset
noncomputable section
/-- Every possible positive mask in the pair fiber is one of the
two original masks. No choice of statistics is involved. -/
theorem twoCliques {α : Type*} (A B T : Finset α)
    (a : A.card = T.card) (b : B.card = T.card) (h : 1 < T.card)
    (support : ∀ i ∈ T, ∀ j ∈ T, i ≠ j →
      (i ∈ A ∧ j ∈ A) ∨ (i ∈ B ∧ j ∈ B)) : T = A ∨ T = B := by
  by_cases sub : T ⊆ A
  · exact Or.inl (eq_of_subset_of_card_le sub a.le)
  obtain ⟨i, hi, ni⟩ := not_subset.mp sub
  right
  refine eq_of_subset_of_card_le ?_ b.le
  intro j hj
  have edge (u) (hu : u ∈ T) (ne : u ≠ i) : i ∈ B ∧ u ∈ B :=
    (support i hi u hu ne.symm).resolve_left (fun x => ni x.1)
  by_cases eq : j = i
  · subst j
    obtain ⟨u, hu, ne⟩ := exists_mem_ne h i
    exact (edge u hu ne).1
  · exact (edge j hj eq).2

variable {ι : Type*} (R C : Finset ι) (A B : ι) (K : ℝ)

def combine (g : ι → ι → ℝ) : ℝ :=
  (K * R.card - 1) * (∑ x ∈ R, ∑ y ∈ C, g x y) +
  C.card * (∑ x ∈ R, g x B) - (R.card : ℝ) * C.card * g A B

def scale : ℝ := (R.card : ℝ) * C.card * (K * R.card - 1)

/-- The combination recovers every affine coordinate of the signed measure.
Taking f zero also checks the normalization of the coefficients. -/
theorem recover (f : ι → ℝ) (d : ℝ) :
    combine R C A B K (fun x y =>
      d + (K * R.card - 1) * f x + K * C.card * f y) =
    scale R C K * (d + K * ((∑ x ∈ R, f x) + ∑ y ∈ C, f y) - f A) := by
  unfold combine scale
  simp_rw [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
  ring

theorem positive (hr : 0 < (R.card : ℝ)) (hc : 0 < (C.card : ℝ))
    (ha : 0 < K * (R.card : ℝ) - 1) : 0 < scale R C K :=
  mul_pos (mul_pos hr hc) ha

/-- An affine equation evaluated on the chosen lifts has zero residual
after the signed combination. -/
theorem equations (g : ι → ι → ℝ) (hb : B ∈ C)
    (bulk : ∀ x ∈ R, ∀ y ∈ C, g x y = 0) (one : g A B = 0) :
    combine R C A B K g = 0 := by
  unfold combine
  rw [sum_eq_zero (fun x hx => sum_eq_zero (bulk x hx)),
    sum_eq_zero (fun x hx => bulk x hx B hb), one]
  ring

/-- If an inequality fails, its one score at the fixed partner must
strictly beat every competitor in the tight class. -/
theorem order (g : ι → ι → ℝ) (hb : B ∈ C)
    (hk : (C.card : ℝ) ≤ K) (hc : 1 ≤ (C.card : ℝ))
    (hr : 0 < (R.card : ℝ)) (ha : 0 < K * (R.card : ℝ) - 1)
    (nonneg : ∀ x ∈ R, ∀ y ∈ C, 0 ≤ g x y)
    (fail : combine R C A B K g < 0) :
    ∀ x ∈ R, g x B < g A B := by
  intro x hx
  have h₁ : g x B ≤ ∑ u ∈ R, ∑ y ∈ C, g u y :=
    (single_le_sum (nonneg x hx) hb).trans
      (single_le_sum (fun u hu => sum_nonneg (nonneg u hu)) hx)
  have h₂ : g x B ≤ ∑ u ∈ R, g u B :=
    single_le_sum (fun u hu => nonneg u hu B hb) hx
  have h₃ : (R.card : ℝ) * C.card ≤ (K * R.card - 1) + C.card := by
    linarith [mul_le_mul_of_nonneg_right hk hr.le]
  have cp : 0 < (C.card : ℝ) := by linarith
  apply lt_of_mul_lt_mul_left _ (mul_pos hr cp).le
  unfold combine at fail
  calc
    _ ≤ ((K * R.card - 1) + C.card) * g x B :=
      mul_le_mul_of_nonneg_right h₃ (nonneg x hx B hb)
    _ ≤ _ := by
      rw [add_mul]
      exact add_le_add (mul_le_mul_of_nonneg_left h₁ ha.le)
        (mul_le_mul_of_nonneg_left h₂ cp.le)
    _ < _ := sub_neg.mp fail

#print axioms twoCliques
#print axioms recover
#print axioms positive
#print axioms equations
#print axioms order
end
end SelectionCheck
