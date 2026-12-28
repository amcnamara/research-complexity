import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators

/- Finite ingredients used in affine.md. The seed is split into l pairs
   and the remaining observations. Every pair can be independently re-labelled
   by its first bit and the Boolean difference. -/
namespace AffinePatch
open Finset

def seedRelabel (l : ℕ) (Rest : Type) :
    ((Fin l → Bool × Bool) × Rest) ≃
      ((Fin l → Bool) × (Fin l → Bool) × Rest) where
  toFun s := (fun i => xor (s.1 i).1 (s.1 i).2, fun i => (s.1 i).1, s.2)
  invFun z := (fun i => (z.2.1 i, xor (z.2.1 i) (z.1 i)), z.2.2)
  left_inv := by
    rintro ⟨u,r⟩
    simp only [Prod.mk.injEq, and_true]
    funext i
    cases u i with
    | mk x y => cases x <;> cases y <;> rfl
  right_inv := by
    rintro ⟨u,v,r⟩
    simp only [Prod.mk.injEq, and_true]
    funext i
    cases u i <;> cases v i <;> rfl

theorem fixedDifferences (l : ℕ) (Rest : Type) [Fintype Rest] (diff : Fin l → Bool) :
    Fintype.card ((Fin l → Bool × Bool) × Rest) =
      2^l * Fintype.card {z // ((seedRelabel l Rest) z).1 = diff} := by
  let encode : {z // ((seedRelabel l Rest) z).1 = diff} ≃ ((Fin l → Bool) × Rest) :=
    { toFun := fun z => (seedRelabel l Rest z.val).2
      invFun := fun p => ⟨(seedRelabel l Rest).symm (diff,p), by simp⟩
      left_inv := by
        intro z
        apply Subtype.ext
        change (seedRelabel l Rest).symm (diff, (seedRelabel l Rest z.val).2) = _
        apply (seedRelabel l Rest).injective
        rw [Equiv.apply_symm_apply]
        exact Prod.ext z.property.symm rfl
      right_inv := by intro z; simp }
  rw [Fintype.card_congr encode, Fintype.card_congr (seedRelabel l Rest)]
  simp [Fintype.card_prod, Fintype.card_fun]

/-- One edit in every pair where the two original bits disagree and
    the new word is invariant. An involution is more than is needed. -/
theorem charge {α : Type} (D E : Finset α) (shift : α → α)
    (original new : α → Bool)
    (different : ∀ x ∈ D, original x ≠ original (shift x))
    (fixed : ∀ x ∈ D, new x = new (shift x))
    (sep : ∀ x ∈ D, shift x ∉ D)
    (inj : Function.Injective shift)
    (edit : ∀ x, original x ≠ new x → x ∈ E) :
    D.card ≤ E.card := by
  classical
  let pick (x : α) := if original x = new x then shift x else x
  apply card_le_card_of_injOn pick
  · intro x hx
    unfold pick
    split
    · next h =>
        apply edit
        intro eq
        exact different x hx ((h.trans (fixed x hx)).trans eq.symm)
    · next h => exact edit x h
  · intro x hx y hy eq
    unfold pick at eq
    split at eq <;> split at eq
    · exact inj eq
    · exact False.elim (sep x hx (eq.symm ▸ hy))
    · exact False.elim (sep y hy (eq ▸ hx))
    · exact eq

#print axioms fixedDifferences
#print axioms charge
end AffinePatch
