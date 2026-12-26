import Std

/-!
Address selection in the product argument. The source on a minus address
contains only the upper word and the source on a plus address only the lower.
Target data are arbitrary supports and the guard is shared. No probabilities
or independence assumptions are needed for these order implications.
-/
namespace Addresses

abbrev Word (I : Type) := I → Prop
def le {I : Type} (s t : Word I) := ∀ i, s i → t i

variable {I J : Type} (g : Word I → Prop) (X Y : J → Word I)
def term (s : J → Bool) (j : J) (v : Word I) :=
  if s j then g v ∨ le (X j) v else g v ∧ ¬ le v (Y j)
def value (s : J → Bool) (v : Word I) (a : Word J) :=
  ∃ j, a j ∧ term g X Y s j v

variable (up : ∀ u v, le u v → g u → g v)
include up

theorem forward {s t : J → Bool} {u v : Word I} {a b : Word J}
    (uv : le u v) (ab : le a b)
    (yes : value g X Y s u a) (no : ¬ value g X Y t v b) :
    ∃ j, s j = true ∧ t j = false ∧
         (g u → le u (Y j)) ∧ (¬ g v → le (X j) v) := by
  obtain ⟨j, aj, ok⟩ := yes
  have fail : ¬ term g X Y t j v := fun h => no ⟨j, ab j aj, h⟩
  have y : le v (Y j) → le u (Y j) := fun h i ui => h i (uv i ui)
  have x : le (X j) u → le (X j) v := fun h i xi => uv i (h i xi)
  have gg := up u v uv
  cases e : s j <;> cases r : t j <;> simp only [term, e, r, Bool.false_eq_true,
    ↓reduceIte] at ok fail
  · exact False.elim (fail ⟨gg ok.1, fun h => ok.2 (y h)⟩)
  · exact False.elim (fail (Or.inl (gg ok.1)))
  · refine ⟨j, e, r, fun gu => ?_, fun ng => x (ok.resolve_left (fun gu => ng (gg gu)))⟩
    exact y (Classical.byContradiction (fun bad => fail ⟨gg gu, bad⟩))
  · exact False.elim (fail (ok.imp gg x))

omit up in
theorem local_description {s : J → Bool} {X' Y' : J → Word I}
    (xs : ∀ j, s j = true → X j = X' j) (ys : ∀ j, s j = false → Y j = Y' j)
    (v : Word I) (a : Word J) :
    value g X Y s v a ↔ value g X' Y' s v a := by
  have e (j : J) : term g X Y s j v = term g X' Y' s j v := by
    cases h : s j with
    | false => simp [term, h, ys j h]
    | true => simp [term, h, xs j h]
  simp [value, e]

omit up in
theorem affine_drop {u v : Word I} {lower upper : Word I → Prop}
    (lo : ∀ a b, le a b → lower a → lower b)
    (hi : ∀ a b, le a b → upper a → upper b)
    {mid : Word I} (l : le u mid) (r : le mid v)
    (yes : lower u) (no : ¬ upper v)
    (switch : Word I → Prop) :
    ((switch mid ∧ lower mid ∧ ¬ upper v ∧ (¬ switch mid → ¬ switch v)) ∨
     (¬ switch mid ∧ lower u ∧ ¬ upper mid ∧ (¬ switch u → ¬ switch mid))) := by
  by_cases s : switch mid
  · exact Or.inl ⟨s, lo _ _ l yes, no, fun bad => False.elim (bad s)⟩
  · exact Or.inr ⟨s, yes, fun h => no (hi _ _ r h), fun _ => s⟩

#print axioms forward
#print axioms local_description
#print axioms affine_drop
end Addresses
