import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.List.Basic

/-! A block is represented by its payload. Its tag and padding are fixed.
    The callback includes the stateless reply on the formatted pair. -/
namespace TapeStack
open Finset

variable {X Y A : Type} [AddCommMonoid A]

/-- Write successive first blocks with a fresh frame each time. -/
def load (x : ℕ → X) (tail : List X) : ℕ → List X
  | 0 => tail
  | r+1 => x r :: load x tail r

/-- Read the translated block indexed r when r+1 frames remain.
    Failure records an underflow. Only the current frame is used. -/
def popAll (z : ℕ → Y) (g : X → Y → A) : ℕ → List X → Option (A × List X)
  | 0, s => some (0, s)
  | _+1, [] => none
  | r+1, u :: s =>
      let a := g u (z r)
      (popAll z g r s).map fun p => (a + p.1, p.2)

theorem height (x : ℕ → X) (tail : List X) (r : ℕ) :
    (load x tail r).length = tail.length + r := by
  induction r with
  | zero => simp [load]
  | succ j ih => simp [load, ih, Nat.add_assoc]

theorem matched (x : ℕ → X) (z : ℕ → Y) (g : X → Y → A)
    (tail : List X) (r : ℕ) :
    popAll z g r (load x tail r) =
      some ((∑ j ∈ range r, g (x j) (z j)), tail) := by
  induction r with
  | zero => simp [popAll, load]
  | succ j ih =>
    simp only [load, popAll, ih, Option.map_some, sum_range_succ]
    rw [add_comm]
    rfl

/-- u is the occupied data span r*b. Motion through a nonempty batch,
    with separate charge for each of the r-1 backward resets. -/
def walk (a u b lag : ℕ) : ℕ :=
  a + u + ((lag - b) + (b - lag)) + u + 2 * (u - b) + (a + lag + b)

theorem price (a u b lag N : ℕ) (one : b ≤ u) (fits : a + u ≤ N)
    (offset : 2 * lag ≤ N) :
    walk a u b lag = 2*a + 4*u + 2*(lag-b) ∧ walk a u b lag ≤ 5*N := by
  unfold walk
  omega

#print axioms height
#print axioms matched
#print axioms price
end TapeStack
