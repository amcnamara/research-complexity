import Std

namespace Residue.Guard
open Classical

/-- Each coordinate can be a local subset count. Clause indices are
    vectors of possible coordinate values, including unrealizable ones. -/
theorem forbid {I V B : Type} (combine : (I → V) → B) (actual : I → V) (target : B) :
    (∀ bad, combine bad ≠ target → ∃ i, actual i ≠ bad i) ↔
    combine actual = target := by
  constructor
  · intro yes
    apply Classical.byContradiction
    intro neq
    obtain ⟨_, h⟩ := yes actual neq
    exact h rfl
  · intro h bad n
    apply Classical.byContradiction
    intro no
    have eq : actual = bad := by
      funext i
      apply Classical.byContradiction
      exact fun dif => no ⟨i,dif⟩
    exact n (eq ▸ h)

/-- Factor one clause into its modular part and its ordinary signed literals.
    Their disjunction may have different reasons for truth at each clause. -/
theorem residual {I X V : Type} (read : X → V) (atom : I → V → Prop)
    (literal : I → X → Prop) (x y : X)
    (agree : read x = read y)
    (answer : (∀ i, ¬atom i (read x) → literal i x) →
              (∀ i, ¬atom i (read x) → literal i y))
    (yes : ∀ i, atom i (read x) ∨ literal i x) :
    ∀ i, atom i (read y) ∨ literal i y := by
  have keep := answer (fun i off => (yes i).resolve_left off)
  intro i
  rw [← agree]
  exact or_iff_not_imp_left.mpr (keep i)

variable {I : Type}
abbrev SetOf (I : Type) := I → Prop
def inside (A B : SetOf I) : Prop := ∀ i, A i → B i

/-- One pivotal point drops. Outside the reserve no other position
    changes, and the witness avoids it. The new word can be far from X. -/
theorem single {P K W X Y R : SetOf I} {v : I} {h : SetOf I → Prop}
    (mono : ∀ a b, inside a b → h a → h b)
    (dead : ¬h (fun i => P i ∨ (K i ∧ i ≠ v)))
    (live : inside R P) (avoid : ∀ i, W i → ¬ R i)
    (good : h W) (held : inside W X) (within : ∀ i, X i → P i ∨ K i)
    (lost : ¬Y v) (same : ∀ i, i ≠ v → ¬ R i → (X i ↔ Y i)) :
    h X ∧ X v ∧ ¬h (fun i => X i ∧ i ≠ v) ∧ ¬h Y ∧ W v ∧
    (∀ i, W i → (¬Y i ↔ i = v)) := by
  have down : ∀ i, X i → i ≠ v → P i ∨ (K i ∧ i ≠ v) := by
    intro i hi ne
    exact (within _ hi).imp_right (fun hk => ⟨hk,ne⟩)
  have need : W v := by
    apply Classical.byContradiction
    intro miss
    apply dead
    apply mono W _ _ good
    intro i hi
    exact down i (held _ hi) (fun e => miss (e ▸ hi))
  refine ⟨mono _ _ held good, held _ need, ?_, ?_, need, ?_⟩
  · exact fun yes => dead (mono _ _ (fun i hi => down i hi.1 hi.2) yes)
  · intro yes
    apply dead
    apply mono Y _ _ yes
    intro i hi
    by_cases hr : R i
    · exact Or.inl (live i hr)
    · have dif : i ≠ v := fun e => lost (e ▸ hi)
      exact down i ((same _ dif hr).mpr hi) dif
  · intro i hi
    constructor
    · intro out
      apply Classical.byContradiction
      intro dif
      exact out ((same i dif (avoid i hi)).mp (held i hi))
    · intro e
      exact e.symm ▸ lost

#print axioms forbid
#print axioms residual
#print axioms single
end Residue.Guard
