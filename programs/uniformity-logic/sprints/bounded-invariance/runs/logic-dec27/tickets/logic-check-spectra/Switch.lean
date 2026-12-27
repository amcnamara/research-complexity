import Mathlib.Logic.Equiv.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs

/-!
An ordered diagram records both directions, both endpoint labels and equality.
The switch copies whole diagrams. Its outgoing counts need only two equalities
on *observations* of diagrams. In particular, two silent types can differ.
-/
namespace SpectraSwitch

variable {V D L : Type} [DecidableEq V] (a b u v : V)

def shift (x y : V) : V :=
  if x = a ∨ x = u then Equiv.swap b v y else y

def switched (d : V → V → D) (x y : V) : D :=
  d (shift a b u v y x) (shift a b u v x y)

theorem inherited (d : V → V → D) (ok : D → Prop)
    (h : ∀ i j, ok (d i j)) (x y : V) :
    ok (switched a b u v d x y) :=
  h _ _

theorem converse (d : V → V → D) (rev : D → D)
    (h : ∀ i j, d j i = rev (d i j)) (x y : V) :
    switched a b u v d y x = rev (switched a b u v d x y) :=
  h _ _

theorem label (c : V → L) (same : c b = c v) (x y : V) :
    c (shift a b u v x y) = c y := by
  unfold shift
  split
  · by_cases hb : y = b
    · subst y
      simpa using same.symm
    by_cases hv : y = v
    · subst y
      simpa using same
    rw [Equiv.swap_apply_of_ne_of_ne hb hv]
  · rfl

/-- The two sides of the rectangle are disjoint. -/
def apart : Prop :=
  ∀ z, z = a ∨ z = u → z ≠ b ∧ z ≠ v

theorem diagonal (sep : apart a b u v) (d : V → V → D) (x : V) :
    switched a b u v d x x = d x x := by
  unfold switched shift
  split
  · next h => rw [Equiv.swap_apply_of_ne_of_ne (sep x h).1 (sep x h).2]
  · rfl

theorem equality (sep : apart a b u v) (x y : V) :
    shift a b u v y x = shift a b u v x y ↔ x = y := by
  refine ⟨?_, fun h => by rw [h]⟩
  unfold shift
  by_cases hx : x = a ∨ x = u
  · rw [if_pos hx, Equiv.swap_apply_of_ne_of_ne (sep x hx).1 (sep x hx).2, ite_self]
    intro h
    apply (Equiv.swap b v).injective
    rw [Equiv.swap_apply_of_ne_of_ne (sep x hx).1 (sep x hx).2]
    exact h
  rw [if_neg hx]
  split
  · next hy =>
      intro h
      apply (Equiv.swap b v).injective
      rw [Equiv.swap_apply_of_ne_of_ne (sep y hy).1 (sep y hy).2]
      exact h
  · exact id

def targets (x : V) : Equiv.Perm V :=
  if x = a ∨ x = u then Equiv.swap b v
  else if x = b ∨ x = v then Equiv.swap a u
  else Equiv.refl _

/-- At b and v the old parallel diagrams agree in reverse. Both old
cross diagrams give the same silent observation in reverse. -/
theorem row (sep : apart a b u v) (d : V → V → D) (obs : D → L)
    (parallel : obs (d b a) = obs (d v u))
    (silent : obs (d v a) = obs (d b u)) (x y : V) :
    obs (switched a b u v d x y) = obs (d x (targets a b u v x y)) := by
  unfold switched shift targets
  by_cases hx : x = a ∨ x = u
  · rw [if_pos hx, if_pos hx, Equiv.swap_apply_of_ne_of_ne (sep x hx).1 (sep x hx).2]
    simp
  rw [if_neg hx, if_neg hx]
  by_cases h : x = b ∨ x = v
  · rw [if_pos h]
    by_cases k : y = a ∨ y = u
    · rw [if_pos k]
      rcases h with rfl | rfl <;> rcases k with rfl | rfl <;>
        simp only [Equiv.swap_apply_left, Equiv.swap_apply_right] <;>
        first | exact parallel | exact parallel.symm | exact silent | exact silent.symm
    · rw [if_neg k, Equiv.swap_apply_of_ne_of_ne (not_or.mp k).1 (not_or.mp k).2]
  rw [if_neg h, Equiv.swap_apply_of_ne_of_ne (not_or.mp h).1 (not_or.mp h).2]
  simp

/-- Use the indicator of an outgoing witness, a designated edge in
either direction, or a specified colour of active target as the weight. -/
theorem counts [Fintype V] (sep : apart a b u v) (d : V → V → D)
    (weight : D → ℕ) (parallel : weight (d b a) = weight (d v u))
    (silent : weight (d v a) = weight (d b u)) (x : V) :
    ∑ y, weight (switched a b u v d x y) = ∑ y, weight (d x y) := by
  simp_rw [row a b u v sep d weight parallel silent x]
  exact Equiv.sum_comp (targets a b u v x) (fun y => weight (d x y))

#print axioms inherited
#print axioms converse
#print axioms label
#print axioms diagonal
#print axioms equality
#print axioms row
#print axioms counts
end SpectraSwitch
