import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps of the sibling switch and recipient count. -/
namespace PartnerSiblings
open Finset

/-- A gap on all matches of one mask and on surviving mismatches
has only the indicated slopes. Varying the other mask's payload
at a differing selector annihilates every remaining slope. -/
theorem flat (s t u x y a : ℝ) (ne : s ≠ t)
    (z0 : (t-s)*(u+x) = 0) (z1 : (t-s)*(u+y) = 0)
    (unit : y = x + a) : a = 0 := by
  have hx := (mul_eq_zero.mp z0).resolve_left (sub_ne_zero.mpr ne.symm)
  have hy := (mul_eq_zero.mp z1).resolve_left (sub_ne_zero.mpr ne.symm)
  linarith

/-- To pay on a mixture, a recipient active for this price
has to be free of the sibling's terminal zeros. -/
theorem recipient {I : Type} (B : Finset I) (current other : I → Prop)
    (z : I → ℝ) (paid : 0 < ∑ i ∈ B, z i)
    (zero : ∀ i ∈ B, ¬current i ∨ other i → z i = 0) :
    ∃ i ∈ B, current i ∧ ¬other i := by
  by_contra! h
  suffices hz : ∑ i ∈ B, z i = 0 by linarith
  apply sum_eq_zero
  intro i hi
  apply zero i hi
  by_cases H : current i
  · exact Or.inr (h i hi H)
  · exact Or.inl H

/-- Each mask is distinguished by its own terminal tight subset
even when the witnesses have been restricted to one menu. -/
theorem bits {S I : Type} [Fintype S] (B : Finset I)
    (tight : S → I → Prop)
    (separates : ∀ s t : S, s ≠ t → ∃ i ∈ B, tight s i ∧ ¬tight t i) :
    Fintype.card S ≤ 2 ^ B.card := by
  classical
  let f : S → Set ↥B := fun s => {i | tight s i.val}
  have inj : Function.Injective f := by
    intro s t he
    by_contra hne
    obtain ⟨i, hi, hs, ht⟩ := separates s t hne
    have hmem : (⟨i, hi⟩ : ↥B) ∈ f s := hs
    rw [he] at hmem
    exact ht hmem
  simpa using Fintype.card_le_of_injective f inj

/-- If one actual paying position is selected at each stage,
injectivity of first loss makes the ordered pairs distinct. -/
theorem distinct {S I J : Type} [Fintype S] [Fintype I]
    (payer : S → I) (inj : Function.Injective payer)
    (B : I → Finset J) (m : ℕ) (lower : ∀ s, m ≤ (B (payer s)).card) :
    Fintype.card S * m ≤ ∑ i, (B i).card := by
  classical
  calc
    _ = ∑ _s : S, m := by simp
    _ ≤ ∑ s : S, (B (payer s)).card := sum_le_sum (fun s _ => lower s)
    _ = ∑ i ∈ univ.image payer, (B i).card := by
      rw [sum_image (fun _ _ _ _ eq => inj eq)]
    _ ≤ _ := sum_le_sum_of_subset (subset_univ _)

#print axioms flat
#print axioms recipient
#print axioms bits
#print axioms distinct
end PartnerSiblings
