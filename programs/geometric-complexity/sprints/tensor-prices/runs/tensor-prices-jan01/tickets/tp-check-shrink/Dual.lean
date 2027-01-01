import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShrinkDual
open Finset

variable {I R C : Type} [Fintype I] [Fintype R] [Fintype C]

noncomputable def applyRows {A E : Type} [Fintype E]
    (B : A → E → ℝ) (w : E → ℝ) (r : A) : ℝ := ∑ j, B r j * w j

noncomputable def price {A E : Type} [Fintype A]
    (B : A → E → ℝ) (l : A → ℝ) (i : E) : ℝ := ∑ r, B r i * l r

theorem swap {A E : Type} [Fintype E] [Fintype A] (B : A → E → ℝ)
    (w : E → ℝ) (l : A → ℝ) :
    (∑ r, applyRows B w r * l r) = ∑ i, w i * price B l i := by
  simp only [applyRows, price, sum_mul, mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

/-- Product indices for the excess. Each inequality and each variable
    contributes a separate product, as do the reverse disagreements
    and the possibly negative value of the rejecting dual certificate. -/
abbrev Extra (R C I : Type) := R ⊕ (C ⊕ (I ⊕ Unit))

theorem charge :
    Fintype.card I + Fintype.card (Extra R C I) =
      Fintype.card R + Fintype.card C + 2*Fintype.card I + 1 := by
  simp only [Extra, Fintype.card_sum, Fintype.card_unit]
  omega

variable (B : R → C → ℝ) (b : R → ℝ) (U : R → I → ℝ) (c : C → ℝ)

noncomputable def left (x : I → ℝ) (w : C → ℝ) (a : ℝ) : Extra R C I → ℝ :=
  Sum.elim (fun r => (b r + applyRows U x r - applyRows B w r)/a)
    (Sum.elim (fun j => w j/a)
      (Sum.elim (fun i => (1-x i)/a) (fun _ => 1/a)))

noncomputable def right (y : I → ℝ) (l : R → ℝ) : Extra R C I → ℝ :=
  Sum.elim l
    (Sum.elim (fun j => price B l j - c j)
      (Sum.elim (fun i => y i * price U l i)
        (fun _ => -(∑ r, (b r + applyRows U y r)*l r))))

/-- A primal witness for one accept and a dual witness for one reject.
    The functions on each side are independent of the opposite input. -/
theorem payment (x y : I → ℝ) (w : C → ℝ) (l : R → ℝ) (a : ℝ)
    (mon : ∀ r i, 0 ≤ U r i)
    (bx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (by' : ∀ i, 0 ≤ y i ∧ y i ≤ 1)
    (pr : ∀ j, 0 ≤ w j) (du : ∀ r, 0 ≤ l r)
    (sp : ∀ r, applyRows B w r ≤ b r + applyRows U x r)
    (sd : ∀ j, c j ≤ price B l j)
    (ha : ∑ j, w j * c j = a) (positive : 0 < a)
    (reject : ∑ r, (b r + applyRows U y r)*l r ≤ 0) :
    (∀ i, 0 ≤ x i / a ∧ 0 ≤ (1-y i)*price U l i) ∧
    (∀ k, 0 ≤ left B b U x w a k ∧ 0 ≤ right B b U c y l k) ∧
    (∑ i, (x i / a) * ((1-y i) * price U l i)) =
       1 + ∑ k, left B b U x w a k * right B b U c y l k := by
  have pos (i : I) : 0 ≤ price U l i :=
    sum_nonneg fun r _ => mul_nonneg (mon r i) (du r)
  refine ⟨fun i => ⟨div_nonneg (bx i).1 positive.le,
    mul_nonneg (sub_nonneg.mpr (by' i).2) (pos i)⟩, ?_, ?_⟩
  · rintro (r|j|i|_)
    · exact ⟨div_nonneg (sub_nonneg.mpr (sp r)) positive.le, du r⟩
    · exact ⟨div_nonneg (pr j) positive.le, sub_nonneg.mpr (sd j)⟩
    · exact ⟨div_nonneg (sub_nonneg.mpr (bx i).2) positive.le,
        mul_nonneg (by' i).1 (pos i)⟩
    · exact ⟨div_nonneg zero_le_one positive.le, neg_nonneg.mpr reject⟩
  · have localEq (i : I) :
        x i * ((1-y i) * price U l i) =
        x i * price U l i - y i * price U l i + (1-x i)*(y i*price U l i) := by ring
    apply mul_left_cancel₀ positive.ne'
    simp only [left, right, Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr,
      Fintype.sum_unique]
    simp only [mul_add a, mul_one, mul_sum, ← mul_assoc a, mul_div_cancel₀ _ positive.ne']
    simp only [localEq, add_mul, sub_mul, mul_sub, sum_add_distrib, sum_sub_distrib,
      swap, ha]
    ring

#print axioms charge
#print axioms payment
end ShrinkDual
