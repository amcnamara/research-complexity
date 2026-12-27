import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card

/- Finite counting on restricted truth tables. Reader slots are padded to four.
   A node uses a sentinel followed by its earlier answers to address a row.
   Its raw tuple selects one of sixteen entries. The last array decodes. -/
namespace LayerAudit
open Fintype

abbrev Code (k v : ℕ) :=
  (Fin v → Fin 4 → Fin k) × (Fin (2^v) → Fin 16 → Bool) × (Fin (2^v) → Bool)

theorem codeSize (k v : ℕ) :
    card (Code k v) = (k^4)^v * ((2^16)^(2^v) * 2^(2^v)) := by
  simp [Code, card_fun]

/-- One labelling defeats every placement and every code there.
    The remaining labels can be supplied in any order depending on placement. -/
theorem avoid {I X A R P : Type} [Fintype I] [Fintype X] [Fintype R] [Fintype P]
    (inside : I → A → X) (other : I → R → X)
    (cover : ∀ i x, (∃ a, inside i a = x) ∨ (∃ r, other i r = x))
    (eval : I → P → A → Bool)
    (small : card I * (card P * 2^card R) < 2^card X) :
    ∃ y : X → Bool, ∀ i p, ¬ ∀ a, y (inside i a) = eval i p a := by
  classical
  by_contra h
  have repr : ∀ y : X → Bool, ∃ ip : I × P, ∀ a,
      y (inside ip.1 a) = eval ip.1 ip.2 a := by
    intro y
    by_contra no
    exact h ⟨y, fun i p eq => no ⟨(i,p), eq⟩⟩
  let pick := fun y => Classical.choose (repr y)
  let encode := fun y : X → Bool =>
    ((pick y).1, (pick y).2, fun r => y (other (pick y).1 r))
  have inj : Function.Injective encode := by
    intro y z eq
    have hi : (pick y).1 = (pick z).1 := congrArg (fun t : I × P × (R → Bool) => t.1) eq
    have hp : (pick y).2 = (pick z).2 := congrArg (fun t => t.2.1) eq
    have ho : (fun r => y (other (pick y).1 r)) =
        (fun r => z (other (pick z).1 r)) := congrArg (fun t => t.2.2) eq
    have ey : ∀ a, y (inside (pick y).1 a) =
        eval (pick y).1 (pick y).2 a := Classical.choose_spec (repr y)
    have ez : ∀ a, z (inside (pick z).1 a) =
        eval (pick z).1 (pick z).2 a := Classical.choose_spec (repr z)
    funext x
    rcases cover (pick y).1 x with ⟨a, rfl⟩ | ⟨r, rfl⟩
    · rw [ey, hi, hp, ez]
    · have hr := congrFun ho r
      rw [hi] at hr ⊢
      exact hr
  apply (Nat.not_le.mpr small)
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_bool] using
    Fintype.card_le_of_injective encode inj

#print axioms codeSize
#print axioms avoid
end LayerAudit
