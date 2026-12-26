import Std.Tactic

/- One-sided propagation in width.md. A term, a word and a background
   are predicates of positions. Families can contain the empty term. -/
namespace UnionClosure
variable {α E : Type}

abbrev Mask (α : Type) := α → Prop
abbrev Rule (α : Type) := Mask α → Prop

def sub (S X : Mask α) : Prop := ∀ x, S x → X x
def dnf (F : Rule α) (X : Mask α) : Prop := ∃ T, F T ∧ sub T X

def insertCore (F : Rule α) (A : Mask α) : Rule α :=
  fun T => T = A ∨ (F T ∧ ¬ sub A T)

def agreement (R : Mask α) (f g : Rule α) : Prop :=
  (∀ X, f X → g X) ∧ (∀ X, sub R X → g X → f X)

theorem one_step {F : Rule α} {R A : Mask α}
    (hit : ∃ T, F T ∧ ∀ x, T x → ¬ A x → R x) :
    agreement R (dnf F) (dnf (insertCore F A)) := by
  constructor
  · rintro X ⟨T, old, inX⟩
    by_cases covers : sub A T
    · exact ⟨A, Or.inl rfl, fun x hx => inX x (covers x hx)⟩
    · exact ⟨T, Or.inr ⟨old, covers⟩, inX⟩
  · rintro X ext ⟨T, mem, inX⟩
    rcases mem with rfl | ⟨old, _⟩
    · obtain ⟨U, old, petal⟩ := hit
      refine ⟨U, old, ?_⟩
      intro x hx
      by_cases h : T x
      · exact inX x h
      · exact ext x (petal x hx h)
    · exact ⟨T, old, inX⟩

theorem compose {R : Mask α} {f g h : Rule α}
    (first : agreement R f g) (last : agreement R g h) : agreement R f h :=
  ⟨fun X hx => last.1 X (first.1 X hx),
   fun X rx hx => first.2 X rx (last.2 X rx hx)⟩

inductive Steps (R : Mask α) : Rule α → Rule α → Prop
  | empty (F) : Steps R F F
  | more {F G A} (prev : Steps R F G)
      (hit : ∃ T, G T ∧ ∀ x, T x → ¬ A x → R x) :
      Steps R F (insertCore G A)

theorem iterate {R : Mask α} {F G : Rule α} (steps : Steps R F G) :
    agreement R (dnf F) (dnf G) := by
  induction steps with
  | empty => exact ⟨fun _ h => h, fun _ _ h => h⟩
  | more _ hit ih => exact compose ih (one_step hit)

theorem keep_other_branches {R : Mask α} {F G : Rule α} (steps : Steps R F G)
    (other : Rule α) :
    agreement R (fun X => other X ∨ dnf F X) (fun X => other X ∨ dnf G X) :=
  ⟨fun X => Or.imp id ((iterate steps).1 X),
   fun X rx => Or.imp id ((iterate steps).2 X rx)⟩

/- Only the original passing clique must be on the selected edge list.
   In particular no count or union bound for new cliques is assumed. -/
theorem restore {P N R : Mask α} {C : Mask E} {old new : E → Rule α}
    (extendsR : sub R N)
    (pass : ∀ e, C e → old e P)
    (onList : ∀ e, C e → old e N ∨
      (agreement R (old e) (new e) ∧ (new e P → new e N))) :
    ∀ e, C e → old e N := by
  intro e he
  rcases onList e he with done | ⟨approx, persist⟩
  · exact done
  · have hp := pass e he
    exact approx.2 N extendsR (persist (approx.1 P hp))

#print axioms one_step
#print axioms iterate
#print axioms keep_other_branches
#print axioms restore
end UnionClosure
