import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace Shared

/-- Every forward output depends on a part of the input partition.
An isolated positive and single hole detect every leaf. -/
theorem noMix {X I J : Type*} (group : X → I) (output : X → J)
    (project : I → Option X → J → Prop)
    (conjunction : ∀ i a j, project i a j ↔
      ∀ y, output y = j → group y = i ∧ a ≠ some y)
    (detect : ∀ x, ∃ j, project (group x) none j ∧ ¬ project (group x) (some x) j)
    {x y : X} (h : output x = output y) : group y = group x := by
  obtain ⟨j, on, off⟩ := detect x
  have pos := (conjunction _ _ _).mp on
  have aj : output x = j := by
    by_contra ne
    apply off
    apply (conjunction _ _ _).mpr
    intro z hz
    refine ⟨(pos _ hz).1, ?_⟩
    intro hx
    exact ne ((Option.some.inj hx).symm ▸ hz)
  exact (pos y (h.symm.trans aj)).1

/-- A failed guard vetoes only negatives. Every passing word is unchanged. -/
theorem protectedCall {I X : Type*} (group : X → I)
    (x : X → Prop) (M A : I → Prop) (answer : Prop)
    (complete : ∀ i, A i ↔ ∀ j, group j = i → x j)
    (required : ∀ i, ¬M i → ¬A i → ¬answer) :
    let J := ∀ i, M i ∨ A i
    let y := fun j => (M (group j) ∧ x j) ∨ A (group j)
    (¬J → ¬answer) ∧ (J → y = x) := by
  dsimp
  constructor
  · intro fail yes
    apply fail
    intro i
    by_cases h : M i
    · exact Or.inl h
    · by_contra hn
      exact required i h (fun a => hn (Or.inr a)) yes
  · intro ok
    funext j
    apply propext
    constructor
    · rintro (h | a)
      · exact h.2
      · exact (complete _).mp a j rfl
    · intro h
      rcases ok (group j) with m | a
      · exact Or.inl ⟨m, h⟩
      · exact Or.inr a

theorem slots (n b u q e D S : ℕ)
    (count : 2*b+u+q = n+b+u+e+D) (limit : q ≤ S) :
    n ≤ b+S ∧ (b+u+S = n → q = S ∧ e = 0 ∧ D = 0 ∧ u = 0) := by
  omega

/-- The forest argument supplies the four component inequalities.
G counts groups with no forked raw leaf, split has multiple components,
bad counts whole groups without a clean output among unsplit groups. -/
theorem stable (S G split bad clean m q e u D : ℕ)
    (raw : S ≤ G+D)
    (marks : m ≤ e+u+2*D)
    (components : G+split ≤ q+u+2*D+m)
    (dirty : bad ≤ u+2*D+2*m)
    (groups : G ≤ clean+split+bad) :
    2*S ≤ clean+q+12*(e+D+u) := by
  omega

#print axioms noMix
#print axioms protectedCall
#print axioms slots
#print axioms stable
end Shared
