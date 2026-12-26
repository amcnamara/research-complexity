import Std.Tactic

/- The cofactor interface in orbits.md. Edges are arbitrary identifiers.
   Neither the size bound nor any promise about a child off its interval
   is hidden in an invocation of monotonicity. -/
namespace NativeCofactors
open Classical
variable {I : Type}

abbrev Word (I : Type) := I → Prop
abbrev Wire (I : Type) := Word I → Prop

def clear (s : List I) (x : Word I) : Word I := fun i => i ∉ s ∧ x i
def fill (s : List I) (x : Word I) : Word I := fun i => i ∈ s ∨ x i

-- A path uses distinct coordinates in the application. The inequality
-- still holds if a coordinate occurs twice.
inductive Below (root : Wire I) : List I → Wire I → Prop where
  | start : Below root [] root
  | step {s : List I} {parent child : Wire I} (e : I)
      (d : Below root s parent)
      (lo : ∀ x, parent (clear [e] x) → child x)
      (hi : ∀ x, child x → parent (fill [e] x)) :
      Below root (e :: s) child

private theorem clearStep (s : List I) (e : I) (x : Word I) :
    clear (e :: s) x = clear s (clear [e] x) := by
  funext i
  simp [clear, not_or, and_assoc, and_left_comm]

private theorem fillStep (s : List I) (e : I) (x : Word I) :
    fill (e :: s) x = fill s (fill [e] x) := by
  funext i
  simp [fill, or_assoc, or_left_comm]

theorem bounds {s : List I} {root g : Wire I} (d : Below root s g) (x : Word I) :
    (root (clear s x) → g x) ∧ (g x → root (fill s x)) := by
  induction d generalizing x with
  | start =>
    have a : clear [] x = x := by funext i; simp [clear]
    have b : fill [] x = x := by funext i; simp [fill]
    rw [a, b]
    exact ⟨id, id⟩
  | @step s parent child e _ lo hi ih =>
    rw [clearStep, fillStep]
    exact ⟨fun h => lo x ((ih _).1 h), fun h => (ih _).2 (hi x h)⟩

def Ignores (s : List I) (g : Wire I) :=
  ∀ x y, (∀ i, i ∉ s → (x i ↔ y i)) → (g x ↔ g y)

-- Only the two root evaluations on the promised weights are needed.
theorem different {s t : List I} {root g h : Wire I}
    (d : Below root s g) (blind : Ignores t h)
    (x y : Word I) (agree : ∀ i, i ∉ t → (x i ↔ y i))
    (no : ¬root (fill s x)) (yes : root (clear s y)) : g ≠ h := by
  intro eq
  subst h
  exact no ((bounds d x).2 ((blind x y agree).mpr ((bounds d y).1 yes)))

-- A projection for which the two endpoint assignments agree transfers
-- to the intervening wire as well.
theorem transport {J : Type} {s : List I} {root g : Wire I} (d : Below root s g)
    (p : J → Word I) (target : J → Prop)
    (lo : ∀ z, target z → root (clear s (p z)))
    (hi : ∀ z, root (fill s (p z)) → target z) :
    ∀ z, g (p z) ↔ target z :=
  fun z => ⟨fun h => hi z ((bounds d _).2 h), fun h => (bounds d _).1 (lo z h)⟩

#print axioms bounds
#print axioms different
#print axioms transport
end NativeCofactors
