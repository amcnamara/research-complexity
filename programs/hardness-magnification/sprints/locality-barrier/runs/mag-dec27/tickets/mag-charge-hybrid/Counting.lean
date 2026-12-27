import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Nat.Basic

/-! Finite counting and the two possible states of a signed arm. -/
namespace HybridCounting

/-- The "heads" have absorbed every available intercept. They need not
have a separate decoder. Only joint recovery is assumed. -/
theorem partners {Heads Partners Cuts Answers Obs : Type}
    [Fintype Heads] [Nonempty Heads] [Fintype Partners] [Fintype Cuts] [Fintype Answers]
    (answer : Heads × Partners → Answers)
    (cut : Heads × Partners → Cuts) (obs : Heads × Partners → Obs)
    (separate : Function.Injective obs)
    (barrier : ∀ x y, answer x = answer y → cut x = cut y → obs x = obs y)
    (slots : Fintype.card Cuts ≤ Fintype.card Heads) :
    Fintype.card Partners ≤ Fintype.card Answers := by
  have h : Function.Injective (fun x => (cut x, answer x)) := by
    intro x y eq
    exact separate (barrier x y (congrArg Prod.snd eq) (congrArg Prod.fst eq))
  have count := Fintype.card_le_of_injective _ h
  rw [Fintype.card_prod, Fintype.card_prod] at count
  exact Nat.le_of_mul_le_mul_left
    (count.trans (Nat.mul_le_mul_right _ slots)) Fintype.card_pos

/-- In the subcube test the hidden-coordinate set may depend on all answers.
Here R indexes retained coordinates, with extra paid observations included. -/
theorem hidden {X A R Obs : Type} [Fintype X] [Fintype A] [Fintype R]
    (answer : X → A) (observe : A → X → Obs) (retain : A → X → R)
    (invisible : ∀ a x y, retain a x = retain a y → observe a x = observe a y)
    (recover : Function.Injective (fun x => observe (answer x) x)) :
    Fintype.card X ≤ Fintype.card A * Fintype.card R := by
  have h : Function.Injective (fun x => (answer x, retain (answer x) x)) := by
    intro x y eq
    have ha : answer x = answer y := congrArg Prod.fst eq
    have hr : retain (answer x) x = retain (answer y) y := congrArg Prod.snd eq
    rw [ha] at hr
    apply recover
    change observe (answer x) x = observe (answer y) y
    rw [ha]
    exact invisible (answer y) x y hr
  rw [← Fintype.card_prod]
  exact Fintype.card_le_of_injective _ h

/-- First arm either constant or forcing at a prescribed x. At a prescribed y,
the second arm cannot see x. Which of the two flips is hidden can depend
on all external values. -/
theorem merger (left : Bool → Bool) (right : Bool → Bool → Bool)
    (gate : Bool → Bool → Bool) (x y force : Bool)
    (arm : left x = force ∨ left (!x) = left x)
    (kill : ∀ b, gate force b = gate force false)
    (sealed : right (!x) y = right x y) :
    gate (left x) (right x (!y)) = gate (left x) (right x y) ∨
    gate (left (!x)) (right (!x) y) = gate (left x) (right x y) := by
  rcases arm with pass | const
  · left
    rw [pass, kill, kill (right x y)]
  · right
    rw [const, sealed]

#print axioms partners
#print axioms hidden
#print axioms merger
end HybridCounting
