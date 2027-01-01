import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi

/-! A test can choose a different successful formula at every face.
One neutral option per formula has value one. The signed weights in the
application are the alternating face weights on the subfaces of a fixed face. -/
namespace LocalMenu
open Finset

variable {G I : Type*} [Fintype G] [Fintype I] [DecidableEq I]
         {A : I → Type*} [∀ i, Fintype (A i)]

theorem nontrivial_choice (w : G → ℝ) (t : G → (i : I) → A i → ℝ)
    (o : ∀ i, A i) (unitVal : ∀ g i, t g i (o i) = 1)
    (total : ∑ g, w g ≠ 0)
    (hit : ∀ g, ∃ i, ∑ a, t g i a = 0) :
    ∃ f : ∀ i, A i, f ≠ o ∧ (∑ g, w g * ∏ i, t g i (f i)) ≠ 0 := by
  classical
  by_contra! hn
  have eq : (∑ f : ∀ i, A i, ∑ g, w g * ∏ i, t g i (f i)) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro g _
    rw [← mul_sum, ← Fintype.prod_sum]
    obtain ⟨i, hi⟩ := hit g
    rw [prod_eq_zero (mem_univ i) hi, mul_zero]
  rw [sum_eq_single o] at eq
  · simp only [unitVal, prod_const_one, mul_one] at eq
    exact total eq
  · exact fun f _ hf => hn f hf
  · simp

/-- If a nonempty choice can contribute to only one face, distinct faces
require distinct choices and the neutral choice cannot serve any of them. -/
theorem ledger {T : Type*} [Fintype T] [DecidableEq T]
    (g : G → T) (o : T) (ho : ∀ x, g x ≠ o)
    (hi : Function.Injective g) :
    Fintype.card G + 1 ≤ Fintype.card T := by
  let u : G → (↥((univ : Finset T).erase o)) := fun x =>
    ⟨g x, mem_erase.mpr ⟨ho x, mem_univ _⟩⟩
  have hin : Function.Injective u := by
    intro x y h
    exact hi (congrArg Subtype.val h)
  have b := Fintype.card_le_of_injective u hin
  rw [Fintype.card_coe, card_erase_of_mem (mem_univ o), card_univ] at b
  have hp := Fintype.card_pos_iff.mpr (show Nonempty T from ⟨o⟩)
  omega

#print axioms nontrivial_choice
#print axioms ledger
end LocalMenu
