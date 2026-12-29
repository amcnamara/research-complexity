import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

namespace MissingSelector
open Finset

/-- A raw threshold and the available earlier complemented zeros suffice.
The first hypothesis uses lex order. The second states the pair restriction
with at most one excluded predecessor. -/
theorem select (w : ℕ → ℕ → Prop) (d j : ℕ) (allowed : ℕ → Prop)
    (sole : ∀ i l, i < j → l < j → ¬ allowed i → ¬ allowed l → i = l)
    (lex : ∀ b, b < d → w b j → ¬ w d j → ∃ i, i < j ∧ ¬ w b i ∧ w d i)
    (rule : ∀ b i, b < d → i < j → ¬ allowed i → w b j → ¬ w d j →
      (∀ h, h < j → (¬ w b h ∧ w d h ↔ h = i)) → False) :
    (∃ b, b ≤ d ∧ w b j ∧
      ∀ i, i < j → allowed i → ¬ w b i → ¬ w d i) ↔ w d j := by
  constructor
  · rintro ⟨b,hb,one,available⟩
    by_contra zero
    have bd : b < d := Nat.lt_of_le_of_ne hb (by rintro rfl; exact zero one)
    obtain ⟨i,ij,u,v⟩ := lex b bd one zero
    have missing : ¬ allowed i := fun ok => available i ij ok u v
    apply rule b i bd ij missing one zero
    intro h hj
    constructor
    · rintro ⟨x,y⟩
      exact sole h i hj ij (fun ok => available h hj ok x y) missing
    · rintro rfl
      exact ⟨u,v⟩
  · intro bit
    exact ⟨d,le_rfl,bit,fun _ _ _ => id⟩

/-- Going from one prefix to another with only one gain changes the
weighted score, for an arbitrary set of intervening losses. -/
theorem strictChange (i : ℕ) (hi : 0 < i) (lost : Finset ℕ)
    (late : ∀ x ∈ lost, i < x) (base : ℕ) :
    base + i ≠ base + ∑ x ∈ lost, x := by
  by_cases any : lost.Nonempty
  · obtain ⟨x,hx⟩ := any
    have h : x ≤ ∑ y ∈ lost, y :=
      single_le_sum (f := fun y => y) (fun _ _ => Nat.zero_le _) hx
    have := late x hx
    omega
  · rw [not_nonempty_iff_eq_empty.mp any, sum_empty]
    omega

/-- The two rails decode the true leaf after the last NOT. -/
theorem decode {I J : Type} (w : I → J → Prop) (inj : Function.Injective w)
    (d b : I) :
    ((∀ i, w b i → w d i) ∧ (∀ i, ¬ w b i → ¬ w d i)) ↔ b = d := by
  constructor
  · rintro ⟨yes,no⟩
    apply inj
    funext i
    exact propext ⟨yes i,fun a => by_contra fun c => no i c a⟩
  · rintro rfl
    exact ⟨fun _ => id,fun _ => id⟩

#print axioms select
#print axioms strictChange
#print axioms decode
end MissingSelector
