import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sets
import Mathlib.Tactic.Choose

/- Finite parts of the seed test and savings calculation.
   V consists only of seed indices incident with a nonloop edge. -/
namespace Savings

variable {V : Type} [Fintype V]

private theorem readWords {X Y : Type} [Fintype X] [Fintype Y]
    (read : X → (Y → Bool)) (inj : Function.Injective read) :
    Fintype.card X ≤ 2 ^ Fintype.card Y := by
  classical
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective read inj

/-- Both possible polarities of an edge force the same agreement relation
    across solutions. Each component containing an edge has at least two vertices. -/
theorem seedCount (S : Finset (V → Bool))
    (edge : ∀ x : V, ∃ y : V, x ≠ y ∧ ∃ b : Bool,
      ∀ f ∈ S, f y = xor (f x) b) :
    S.card ^ 2 ≤ 2 ^ Fintype.card V := by
  classical
  let sig (x : V) (f g : ↥S) : Prop := f.val x = g.val x
  let C := Set.range sig
  have pair : ∀ c : ↥C, ∃ x y : V, x ≠ y ∧ sig x = c.val ∧ sig y = c.val := by
    intro c
    obtain ⟨x,hx⟩ := c.property
    obtain ⟨y,ne,b,h⟩ := edge x
    refine ⟨x,y,ne,hx,?_⟩
    apply Eq.trans _ hx
    funext f g
    unfold sig
    rw [h _ f.property, h _ g.property]
    cases b <;> simp
  choose x y ne left right using pair
  let two (p : ↥C × Bool) := if p.2 then x p.1 else y p.1
  have label (c : ↥C) (b : Bool) : sig (two (c,b)) = c.val := by
    cases b
    · exact right c
    exact left c
  have inj : Function.Injective two := by
    rintro ⟨c,b⟩ ⟨d,e⟩ same
    have eq : c = d := Subtype.ext ((label c b).symm.trans
      ((congrArg sig same).trans (label d e)))
    subst d
    cases b <;> cases e
    · rfl
    · exact False.elim (ne c same.symm)
    · exact False.elim (ne c same)
    · rfl
  have bound : Fintype.card ↥C * 2 ≤ Fintype.card V := by
    simpa only [Fintype.card_prod, Fintype.card_bool] using
      Fintype.card_le_of_injective two inj
  let read (f : ↥S) (c : ↥C) := f.val (x c)
  have recovers : Function.Injective read := by
    intro f g eq
    apply Subtype.ext
    funext v
    let c : ↥C := ⟨sig v, v, rfl⟩
    have same : sig (x c) f g := congrFun eq c
    rw [left c] at same
    exact same
  have words : S.card ≤ 2 ^ Fintype.card ↥C := by
    simpa using readWords read recovers
  calc
    _ ≤ (2 ^ Fintype.card ↥C)^2 := Nat.pow_le_pow_left words _
    _ = 2 ^ (Fintype.card ↥C * 2) := (pow_mul (2 : ℕ) _ 2).symm
    _ ≤ 2 ^ Fintype.card V := Nat.pow_le_pow_right (by decide) bound

/-- The one-call lower and upper bounds on the scratch selector formulation,
    from the costs of a projected choice and a multiplexer repair. -/
theorem savingsTest (c cost calls choice t : ℕ)
    (inline : c ≤ cost + calls)
    (mux : calls ≤ choice + 10)
    (rigid : calls < 2*t → choice ≤ calls)
    (saving : cost + t ≤ c) :
    t ≤ choice + 10 ∧ min (2*t) choice ≤ calls := by
  omega

/-- A selector forced to differ from the center at each of h neighbors
    needs all h of the corresponding inputs. -/
theorem forcedInputs {α : Type} (I : Finset α) (f : (α → Bool) → Bool)
    (center : α → Bool) (adj : α → α → Bool)
    (flip : ∀ i ∈ I, f center ≠ f (adj i))
    (only : ∀ i ∈ I, ∀ j, i ≠ j → center j = adj i j)
    (used : Finset α)
    (reads : ∀ u v, (∀ j ∈ used, u j = v j) → f u = f v)
    (gates : ℕ) (pins : used.card + gates ≤ 2*gates + 1) :
    I.card ≤ gates + 1 := by
  have sub : I ⊆ used := by
    intro i hi
    apply Classical.byContradiction
    intro missing
    apply flip i hi
    apply reads
    intro j hj
    exact only i hi j fun eq => missing (eq.symm ▸ hj)
  have h := Finset.card_le_card sub
  omega

theorem jointPrice (n g₁ g₂ common c t : ℕ)
    (shared : n + common = g₁ + g₂)
    (selector : c ≤ n + 4) (budget₁ : g₁ + t ≤ c) (budget₂ : g₂ + t ≤ c) :
    common + 2*t ≤ c + 4 ∧ g₁ + t ≤ n + 4 ∧ g₂ + t ≤ n + 4 := by omega

#print axioms seedCount
#print axioms savingsTest
#print axioms forcedInputs
#print axioms jointPrice
end Savings
