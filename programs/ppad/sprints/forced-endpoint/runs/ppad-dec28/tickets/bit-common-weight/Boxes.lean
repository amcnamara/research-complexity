import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic

namespace Common.Boxes
open Finset
open scoped Classical

/-- Two distinct character values isolate the zero response.
    The two coefficients may depend on the row. -/
theorem isolate {K : Type} [Field K] (a b : K) (ne : a ≠ b) :
    ∃ u v : K, u + v = 1 ∧ u*a + v*b = 0 := by
  refine ⟨b/(b-a),-a/(b-a), ?_, ?_⟩
  · rw [← add_div, ← sub_eq_add_neg, div_self (sub_ne_zero.mpr ne.symm)]
  · rw [div_mul_eq_mul_div,div_mul_eq_mul_div,← add_div]
    ring

/-- For every translate of a list of frequencies, suppose some
    row multipliers recover the identity on the restricted labels.
    Charge each full frequency exactly as many times as the list size. -/
theorem boxes {X L J K : Type} [Fintype X] [Fintype L] [Fintype J]
    [AddCommGroup L] [Field K] (shift : J → L)
    (d : L → ℕ) (U V : ∀ l : L, X → Fin (d l) → K)
    (coef : L → J → X → K)
    (eye : ∀ a x y, ∑ j : J, coef a j x *
      (∑ i, U (a+shift j) x i * V (a+shift j) y i) = if x = y then 1 else 0) :
    Fintype.card L * Fintype.card X ≤ Fintype.card J * ∑ l, d l := by
  have per (a : L) : Fintype.card X ≤ ∑ j, d (a+shift j) := by
    let I := (j : J) × Fin (d (a+shift j))
    let P : Matrix X I K := Matrix.of fun x i =>
      coef a i.1 x * U (a+shift i.1) x i.2
    let Q : Matrix I X K := Matrix.of fun i y => V (a+shift i.1) y i.2
    have id : P * Q = 1 := by
      ext x y
      rw [Matrix.mul_apply,Matrix.one_apply,← eye a x y]
      change ∑ i : (j : J) × Fin (d (a+shift j)), P x i * Q i y = _
      rw [Fintype.sum_sigma]
      simp only [P,Q,Matrix.of_apply,mul_assoc,mul_sum]
    have rk := (Matrix.rank_mul_le_left P Q).trans P.rank_le_card_width
    rw [id,Matrix.rank_one] at rk
    simpa only [I,Fintype.card_sigma,Fintype.card_fin] using rk
  have h := sum_le_sum (s := univ) fun a _ => per a
  have translate (j : J) : ∑ a, d (a+shift j) = ∑ l, d l :=
    Equiv.sum_comp (Equiv.addRight (shift j)) d
  rw [sum_comm] at h
  simpa [translate] using h

#print axioms isolate
#print axioms boxes
end Common.Boxes
