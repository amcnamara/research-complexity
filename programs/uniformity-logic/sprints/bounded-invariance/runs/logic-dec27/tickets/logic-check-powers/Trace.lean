import Std

namespace PowerTrace

variable {Row : Type}

/-- Groups list (old, new) even though their two events are read new first.
    A row is the entire decoded record, including its two end flags. -/
def front (x : Row) (gs : List (Row × Row)) := x :: gs.map Prod.snd
def rear (gs : List (Row × Row)) (z : Row) := gs.map Prod.fst ++ [z]

inductive Run (step : Row → Row → Prop) : Row → Nat → Row → Prop
  | stop (x) : Run step x 0 x
  | next {x y z n} (one : step x y) (tail : Run step y n z) : Run step x (n+1) z

def cells (last : Row → Nat) (xs : List Row) := (xs.map (fun x => last x + 1)).sum

/-- No restart between groups. The same induction counts one projection,
    without requiring the rows to be pairwise distinct. -/
theorem stitch (step : Row → Row → Prop) (last : Row → Nat)
    (width : ∀ x y, step x y → last x = last y)
    (gs : List (Row × Row)) (x z : Row)
    (ok : ∀ g ∈ gs, step g.1 g.2)
    (eq : front x gs = rear gs z) :
    Run step x gs.length z ∧
    cells last (front x gs) = (gs.length+1)*(last x+1) := by
  induction gs generalizing x with
  | nil =>
    have : x = z := by simpa [front, rear] using eq
    subst z
    exact ⟨.stop _, by simp [cells, front]⟩
  | cons g gs ih =>
    have pair : x = g.1 ∧ front g.2 gs = rear gs z := by
      simpa only [front, rear, List.map_cons, List.cons_append, List.cons.injEq] using eq
    rw [pair.1]
    have s := ok g (by simp)
    obtain ⟨trace, size⟩ := ih g.2 (fun q h => ok q (by simp [h])) pair.2
    refine ⟨.next s trace, ?_⟩
    change last g.1 + 1 + cells last (front g.2 gs) =
      (gs.length+1+1)*(last g.1+1)
    rw [size, width _ _ s, Nat.succ_mul (gs.length+1), Nat.add_comm]

/-- Marker shifts and the two bottom conditions force both borders. -/
theorem borders (step : Row → Row → Prop) (west east last : Row → Nat)
    (shift : ∀ x y, step x y → west x = west y + 1 ∧ east y = east x + 1 ∧ last x = last y)
    {x z : Row} {t : Nat} (run : Run step x t z)
    (top : west x = east x) (bottom : west z = 0 ∧ east z = last z) :
    west x = t ∧ last x = 2*t := by
  have delta : west x = west z + t ∧ east z = east x + t ∧ last x = last z := by
    clear top bottom
    induction run with
    | stop => simp
    | next one _ ih =>
      obtain ⟨_,_,_⟩ := shift _ _ one
      omega
  omega

theorem rectangle (step : Row → Row → Prop) (west east last : Row → Nat)
    (shift : ∀ x y, step x y → west x = west y + 1 ∧ east y = east x + 1 ∧ last x = last y)
    (gs : List (Row × Row)) (x z : Row)
    (ok : ∀ g ∈ gs, step g.1 g.2) (eq : front x gs = rear gs z)
    (top : west x = east x) (bottom : west z = 0 ∧ east z = last z) :
    Run step x gs.length z ∧
    cells last (front x gs) + cells last (rear gs z) =
      2*(gs.length+1)*(2*gs.length+1) := by
  obtain ⟨run,size⟩ := stitch step last (fun u v h => (shift u v h).2.2) gs x z ok eq
  have dist := (borders step west east last shift run top bottom).2
  refine ⟨run, ?_⟩
  rw [← eq, size, dist, ← Nat.two_mul, Nat.mul_assoc 2 (gs.length+1)]

#print axioms stitch
#print axioms borders
#print axioms rectangle
end PowerTrace
