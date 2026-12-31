import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace ContactSurvivors

/-- If x has 1 and y has 0 at the chosen bit, read the integral
    coefficients from height h and single s in their normal plane. -/
theorem readPlane {K : Type*} [CommRing K] (a b h s : K)
    (height : a+b=h) (bit : -a=s) : a = -s ∧ b=h+s := by
  rw [← height, ← bit]
  constructor <;> ring

/-- For a pure height the parity coefficients in this plane agree.
    The first bit and all other bits therefore give 0 or the label change. -/
theorem pureRow (a b x y : ℤ) (pure : (a+b)%2=0) :
    (a*x + b*y)%2 = (a*(x-y))%2 := by
  have h : a*x+b*y = a*(x-y) + (a+b)*y := by ring
  rw [h,Int.add_emod,Int.mul_emod (a+b),pure]
  omega

/-- Each reached wire is constant or a translate of all reached labels.
    Use any additive group after the binary pair reduction. -/
theorem translate {X V : Type*} [AddCommGroup V] (p f : X → V)
    (inj : Function.Injective p)
    (pairs : ∀ x y, f x = f y ∨ f x-p x=f y-p y) :
    (∀ x y, f x=f y) ∨
      ((∀ x y, f x-p x=f y-p y) ∧ Function.Injective f) := by
  by_cases hc : ∀ x y, f x=f y
  · exact .inl hc
  right
  push_neg at hc
  obtain ⟨u,v,huv⟩ := hc
  have t : ∀ x, f x-p x = f u-p u := by
    intro x
    rcases pairs x u with hx | hx
    · exact ((pairs x v).resolve_left (by rwa [hx])).trans
        ((pairs u v).resolve_left huv).symm
    · exact hx
  have all : ∀ x y, f x-p x=f y-p y := fun x y => (t x).trans (t y).symm
  refine ⟨all, ?_⟩
  intro x y e
  have z := all x y
  rw [e] at z
  exact inj (sub_right_injective z)

/-- One output transmits a nonconstant label under exact pairing. -/
theorem root {X V : Type*} [AddCommGroup V] (p u v : X → V)
    (pair : ∀ x, u x-v x=p x) (x y : X) (hne : p x ≠ p y) :
    u x ≠ u y ∨ v x ≠ v y := by
  by_cases e : u x=u y
  · right
    intro h
    exact hne (by rw [← pair x,← pair y,e,h])
  exact .inl e

/-- Follow one selected sum slot and the chosen maximum slot until
    a terminal is met. Different labels cannot share a terminal slot. -/
theorem terminal {X I S : Type*} (rootNode : I) (carries : I → X → Prop)
    (start : ∀ x, carries rootNode x)
    (depth : I → ℕ) (slot : S → Option X)
    (step : ∀ i x, carries i x → (∃ s, slot s = some x) ∨
      ∃ j, depth j < depth i ∧ carries j x) :
    ∀ x, ∃ s, slot s = some x := by
  have recStep : ∀ i x, carries i x → ∃ s, slot s = some x := by
    intro i
    induction i using (measure depth).wf.induction with
    | h i ih =>
      intro x hx
      rcases step i x hx with t | ⟨j,hj,e⟩
      · exact t
      · exact ih j hj x e
  exact fun x => recStep rootNode x (start x)

theorem count {I M X : Type*} [Fintype I] [Fintype M] [Fintype X]
    (assign : I ⊕ X → Option (I ⊕ M)) (inj : Function.Injective assign) :
    Fintype.card X ≤ Fintype.card M + 1 := by
  have q := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_sum, Fintype.card_option] at q
  omega

/-- D is the set of dead nodes, M the dead maxima (extra slots),
    H the live maxima with a missing slot, X the absent terminal labels.
    One incoming slot per dead node, with none needed for a live root. -/
theorem deletion {D M H X : Type*}
    [Fintype D] [Fintype M] [Fintype H] [Fintype X]
    (assign : D ⊕ X → D ⊕ M ⊕ H) (inj : Function.Injective assign) :
    Fintype.card X ≤ Fintype.card M + Fintype.card H := by
  have q := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_sum] at q
  omega

#print axioms readPlane
#print axioms pureRow
#print axioms translate
#print axioms root
#print axioms terminal
#print axioms count
#print axioms deletion
end ContactSurvivors
