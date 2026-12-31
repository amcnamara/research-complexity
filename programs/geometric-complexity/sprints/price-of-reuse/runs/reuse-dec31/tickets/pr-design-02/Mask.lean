import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Three exact steps for masks.md. -/
open Finset Matrix
namespace SiblingMasks

theorem difference (old earlier c a : ℝ) :
    let loss := fun t y : ℝ => old + earlier + c * (t * (t + 1) / 2 - t*y); -(loss a 1 - loss a 0 - loss 0 1 + loss 0 0) = c * a := by
  dsimp
  ring

variable {I L J : Type} [Fintype I] [Fintype L] [Fintype J] [DecidableEq I]

omit [DecidableEq I] in
/-- A short combination satisfying the weighted relation contributes zero
at every label whose weight is nonzero. The weight may depend on the slot. -/
theorem short (B : L → I → ℝ) (w f : L → ℝ)
    (spark : ∀ s : Finset L, s.card ≤ Fintype.card I →
      ∀ c : L → ℝ, (∀ i, ∑ l ∈ s, c l * B l i = 0) → ∀ l ∈ s, c l = 0)
    (vanish : ∀ i, ∑ l, w l * f l * B l i = 0)
    (small : (univ.filter fun l => f l ≠ 0).card ≤ Fintype.card I) :
    ∀ l, w l ≠ 0 → f l = 0 := by
  let s := univ.filter fun l => f l ≠ 0
  have sub (i : I) : ∑ l ∈ s, (w l * f l) * B l i = 0 := by
    rw [← vanish i]
    apply sum_subset (subset_univ s)
    intro l hl h
    have hz : f l = 0 := by simpa [s] using h
    simp [hz]
  intro l hw
  by_contra hf
  have h := spark s small (fun j => w j * f j) sub l (by simp [s, hf])
  exact (mul_ne_zero hw hf) h

/-- A spanning family factoring the identity through a set of long vectors
has to spend for at least m long vectors, even with signed coefficients. -/
theorem spend (cost : J → ℕ) (Lset : Finset J)
    (long : ∀ j ∈ Lset, Fintype.card I + 1 ≤ cost j)
    (X : Matrix I Lset ℝ) (Y : Matrix Lset I ℝ) (span : X * Y = 1) :
    Fintype.card I * (Fintype.card I + 1) ≤ ∑ j, cost j := by
  have dim := (rank_mul_le_left X Y).trans X.rank_le_card_width
  rw [span, rank_one, Fintype.card_coe] at dim
  calc
    _ ≤ Lset.card * (Fintype.card I + 1) := Nat.mul_le_mul_right _ dim
    _ = ∑ _j ∈ Lset, (Fintype.card I + 1) := by simp
    _ ≤ ∑ j ∈ Lset, cost j := sum_le_sum long
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) (by intros; exact Nat.zero_le _)

#print axioms difference
#print axioms short
#print axioms spend
end SiblingMasks
