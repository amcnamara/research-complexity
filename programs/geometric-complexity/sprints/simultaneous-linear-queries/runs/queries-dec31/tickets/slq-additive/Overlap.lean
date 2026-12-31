import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

/-! One layer of the common-list estimate. The bit to toggle can be chosen
after fixing all the other layers, spanning subspaces and their quotient. -/

namespace AdditiveQueries

open Module Finset

variable {Z : Type*} [AddCommGroup Z] [Module ℝ Z] [FiniteDimensional ℝ Z]

noncomputable def gain (V T : Submodule ℝ Z) :=
  finrank ℝ (V ⊔ T : Submodule ℝ Z) - finrank ℝ V

private theorem expand (V T : Submodule ℝ Z) :
    finrank ℝ (V ⊔ T : Submodule ℝ Z) = finrank ℝ V + gain V T := by
  exact (Nat.add_sub_of_le (Submodule.finrank_mono (le_sup_left : V ≤ V ⊔ T))).symm

private theorem shrink {V U : Submodule ℝ Z} (h : V ≤ U) (T : Submodule ℝ Z) :
    gain U T ≤ gain V T := by
  have hf := V.finrank_sup_add_finrank_inf_eq T
  have hg := U.finrank_sup_add_finrank_inf_eq T
  have hh := Submodule.finrank_mono (inf_le_inf_left T h)
  rw [inf_comm T V, inf_comm T U] at hh
  unfold gain
  omega

variable {X : Type*} [Fintype X]

/-- V is the joint span of previous layer and evaluated columns. A x
is the span of previous evaluated columns alone. W is the current layer,
T its largest singleton modulo V, and Y x the current evaluated image.
The last hypothesis is precisely the contraction estimate modulo V. -/
theorem overlapStep (V W T : Submodule ℝ Z) (A Y : X → Submodule ℝ Z)
    (flip : X ≃ X) (r : ℕ) (ha : ∀ x, A x ≤ V)
    (ht : ∀ x, T ≤ Y x ⊔ Y (flip x)) (hc : gain V W ≤ r * gain V T) :
    (∑ x, finrank ℝ (V ⊔ W ⊔ Y x : Submodule ℝ Z)) ≤
      Fintype.card X * finrank ℝ V + (2*r+1) * ∑ x, gain (A x) (Y x) := by
  let q := fun x => gain (A x) (Y x)
  have pair (x : X) : gain V T ≤ q x + q (flip x) := by
    have hl : A (flip x) ≤ V ⊔ Y x := le_sup_of_le_left (ha _)
    have hi : V ⊔ T ≤ V ⊔ Y x ⊔ Y (flip x) := by
      rw [sup_assoc]
      exact sup_le_sup_left (ht x) _
    have hh := Submodule.finrank_mono hi
    rw [expand V T, expand (V ⊔ Y x) _, expand V (Y x)] at hh
    have h1 := shrink (ha x) (Y x)
    have h2 := shrink hl (Y (flip x))
    dsimp [q]
    omega
  have htog : Fintype.card X * gain V T ≤ 2 * ∑ x, q x := by
    have hu := sum_le_sum (s := univ) (fun x _ => pair x)
    rw [sum_add_distrib, Equiv.sum_comp flip q, sum_const, card_univ, smul_eq_mul] at hu
    rw [two_mul]
    exact hu
  have layer : Fintype.card X * gain V W ≤ 2*r * ∑ x, q x := by
    calc
      _ ≤ Fintype.card X * (r * gain V T) := Nat.mul_le_mul_left _ hc
      _ = r * (Fintype.card X * gain V T) := by ring
      _ ≤ r * (2 * ∑ x, q x) := Nat.mul_le_mul_left _ htog
      _ = _ := by ring
  have heval (x : X) :
      finrank ℝ (V ⊔ W ⊔ Y x : Submodule ℝ Z) ≤ finrank ℝ V + gain V W + q x := by
    rw [expand (V ⊔ W) _, expand V W]
    exact Nat.add_le_add_left (shrink (le_sup_of_le_left (ha x)) (Y x)) _
  have he := sum_le_sum (s := univ) (fun x _ => heval x)
  rw [sum_add_distrib, sum_const, card_univ, smul_eq_mul, mul_add] at he
  rw [add_mul, one_mul, ← add_assoc]
  exact he.trans (Nat.add_le_add_right (Nat.add_le_add_left layer _) _)

#print axioms overlapStep

end AdditiveQueries
