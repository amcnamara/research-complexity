import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic

/- Orthogonality of the transcript characters only uses the specified
   entries. The same weight is allowed for every frequency. -/
namespace Bank
open Finset
open scoped Classical

theorem phaseBound {X L K : Type} [Fintype X] [Fintype L] [AddCommGroup L] [Field K]
    (odd : (Fintype.card L : K) = 1)
    (χ : X → X → AddChar L K)
    (diag : ∀ x, χ x x = 0)
    (wt : X → X → K)
    (norm : ∀ x, wt x x = 1)
    (A : L → Type) [∀ i, Fintype (A i)]
    (a : ∀ i, X → A i → K) (b : ∀ i, A i → X → K)
    (split : ∀ i x y, ∑ j, a i x j * b i j y = wt x y * χ x y i)
    {D : ℕ} (u v : X → Fin D → K)
    (fits : ∀ x y, χ x y = 0 →
       ∑ j, u x j * v y j = if x = y then 1 else 0) :
    Fintype.card X ≤ (∑ i, Fintype.card (A i)) * D := by
  let B : Matrix X ((Σ i, A i) × Fin D) K :=
    Matrix.of fun x j => a j.1.1 x j.1.2 * u x j.2
  let C : Matrix ((Σ i, A i) × Fin D) X K :=
    Matrix.of fun j y => b j.1.1 j.1.2 y * v y j.2
  have eye : B * C = 1 := by
    ext x y
    have expand : (B * C) x y =
        (wt x y * ∑ i, χ x y i) * (∑ j, u x j * v y j) := by
      rw [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_sigma]
      have shift : wt x y * (∑ i, χ x y i) = ∑ i, wt x y * χ x y i := by rw [mul_sum]
      rw [shift]
      simp_rw [← split]
      rw [sum_mul]
      apply sum_congr rfl
      intro i _
      rw [sum_mul_sum]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro k _
      exact mul_mul_mul_comm _ _ _ _
    rw [expand, Matrix.one_apply, AddChar.sum_eq_ite, odd]
    by_cases hz : χ x y = 0
    · rw [if_pos hz, fits x y hz]
      by_cases h : x = y
      · subst y
        simp [norm]
      · simp [h]
    · have ne : x ≠ y := by rintro rfl; exact hz (diag x)
      rw [if_neg hz, mul_zero, zero_mul, if_neg ne]
  have rank := (Matrix.rank_mul_le_left B C).trans B.rank_le_card_width
  rw [eye, Matrix.rank_one] at rank
  simpa only [Fintype.card_prod,Fintype.card_sigma,Fintype.card_fin] using rank

#print axioms phaseBound
end Bank
