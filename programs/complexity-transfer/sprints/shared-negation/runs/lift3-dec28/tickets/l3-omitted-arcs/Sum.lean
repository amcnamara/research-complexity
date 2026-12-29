import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OmittedSum
open Finset

variable {V I Q E : Type} [Fintype V] [Fintype I] [Fintype Q] [Fintype E]

/-- Sum the local price over all charged edges. Q is the set of triples
with their good words. E is all the upward edges in the second group. -/
theorem sumPrice [DecidableEq E] (pay : Q → E) (h : E → ℤ)
    (price : ∀ e, ((univ.filter fun q => pay q = e).card : ℤ) ≤ 2*h e+1) :
    (Fintype.card Q : ℤ) ≤ 2 * ∑ e, h e + (Fintype.card E : ℤ) := by
  have u : (univ : Finset Q).card =
      ∑ e, (univ.filter fun q => pay q = e).card :=
    card_eq_sum_card_fiberwise (by simp)
  have c := congrArg (fun n : ℕ => (n : ℤ)) u
  simp only [card_univ, Nat.cast_sum] at c
  rw [c]
  calc
    _ ≤ ∑ e, (2 * h e + 1) := sum_le_sum (fun e _ => price e)
    _ = _ := by rw [sum_add_distrib, ← mul_sum]; simp

/-- The signs are the independent uniform coordinate signs on a cube.
This version only asks for their inner products. -/
theorem variationBound [DecidableEq I] (s : I → V → ℤ) (F : V → ℤ) (a : ℤ)
    (orth : ∀ i j, ∑ x, s i x * s j x =
       if i = j then (Fintype.card V : ℤ) else 0)
    (cap : ∀ x, 0 ≤ F x ∧ F x ≤ a) :
    (∑ x, F x * ∑ i, s i x)^2 ≤
      a^2 * (Fintype.card I : ℤ) * (Fintype.card V : ℤ)^2 := by
  have second : ∑ x, (∑ i, s i x)^2 =
      (Fintype.card I : ℤ) * Fintype.card V := by
    simp only [sq, sum_mul, mul_sum]
    rw [sum_comm]
    calc
      _ = ∑ i, ∑ j, ∑ x, s i x * s j x := by
        apply sum_congr rfl
        intro i _
        rw [sum_comm]
        simp only [mul_comm]
      _ = _ := by simp [orth]
  have sqF : ∑ x, (F x)^2 ≤ (Fintype.card V : ℤ) * a^2 := by
    calc
      _ ≤ ∑ _ : V, a^2 := by
        apply sum_le_sum
        intro x _
        obtain ⟨lo,hi⟩ := cap x
        nlinarith
      _ = _ := by simp
  have cs := sum_mul_sq_le_sq_mul_sq univ F (fun x => ∑ i, s i x)
  rw [second] at cs
  refine cs.trans ((mul_le_mul_of_nonneg_right sqF ?_).trans ?_)
  · exact mul_nonneg (Int.natCast_nonneg _) (Int.natCast_nonneg _)
  · apply le_of_eq
    ring

/-- Integer form of the final square count, after subtracting the one
free charge per upward edge and taking the positive part. -/
theorem total [DecidableEq E] [DecidableEq I] (pay : Q → E) (h : E → ℤ)
    (price : ∀ e, ((univ.filter fun q => pay q = e).card : ℤ) ≤ 2*h e+1)
    (nonneg : ∀ e, 0 ≤ h e)
    (s : I → V → ℤ) (F : V → ℤ) (a : ℤ)
    (orth : ∀ i j, ∑ x, s i x * s j x =
       if i = j then (Fintype.card V : ℤ) else 0)
    (cap : ∀ x, 0 ≤ F x ∧ F x ≤ a)
    (pairing : ∑ e, h e = ∑ x, F x * ∑ i, s i x) :
    (max 0 ((Fintype.card Q : ℤ) - Fintype.card E))^2 ≤
      4 * (a^2 * (Fintype.card I : ℤ) * (Fintype.card V : ℤ)^2) := by
  have bound := sumPrice pay h price
  have v := variationBound s F a orth cap
  rw [← pairing] at v
  have pos : 0 ≤ ∑ e, h e := sum_nonneg (fun e _ => nonneg e)
  have hi : max 0 ((Fintype.card Q : ℤ) - Fintype.card E) ≤ 2 * ∑ e, h e := by
    exact max_le (by omega) (by omega)
  have lo : (0 : ℤ) ≤ max 0 ((Fintype.card Q : ℤ) - Fintype.card E) :=
    le_max_left _ _
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (add_nonneg (lo.trans hi) lo)]

#print axioms sumPrice
#print axioms variationBound
#print axioms total
end OmittedSum
