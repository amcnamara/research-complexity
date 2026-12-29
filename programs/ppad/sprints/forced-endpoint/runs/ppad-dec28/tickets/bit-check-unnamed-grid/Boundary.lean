import Std

namespace Unsupplied.Boundary
abbrev Label := Fin 3

def edge (a b : Label) : Nat := if a = 0 ∧ b = 1 then 1 else 0

def incoming (a b c : Label) : Nat := edge a b + edge b c + edge c a

def full (a b c : Label) : Prop := a ≠ b ∧ b ≠ c ∧ c ≠ a

instance (a b c : Label) : Decidable (full a b c) := by unfold full; infer_instance

def sign (a b c : Label) : Int :=
  if full a b c then (if (a.val+1)%3 = b.val then 1 else -1) else 0

/-- The reverse order counts outgoing arcs. Even the triangle at the
    inlet uses these counts once the external source is attached. -/
theorem localDegree : ∀ a b c : Label,
    incoming a b c ≤ 1 ∧ incoming a c b ≤ 1 ∧
    (incoming a b c + incoming a c b = 1 ↔ full a b c) ∧
    (incoming a b c : Int) - (incoming a c b : Int) = sign a b c := by decide

def cell (sw se ne nw : Label) := (sign sw se ne, sign sw ne nw)

/-- Horizontal coordinates here are relative to the seam. -/
def base (x : Int) : Label := if x = -1 then 0 else if x = 0 then 1 else 2

def lifted (P x : Int) : Label :=
  if -P ≤ x ∧ x < 0 then 0 else if 0 ≤ x ∧ x < P then 1 else 2

theorem inlet (P x : Int) (large : 2 ≤ P) :
    cell (base x) (base (x+1)) (lifted P (x+1)) (lifted P x) = (0, 0) := by
  simp only [base, lifted]
  repeat' first | decide | omega | split

def phase (z on : Bool) (p : Fin 4) : Label :=
  if on then
    if p = 0 then (if z then 1 else 0)
    else if p = 1 then (if z then 0 else 1)
    else 2
  else 2

/-- At the end of phase three even a wholly unrelated row can follow.
    Inside the band both columns are active in the same rows. -/
theorem stripe : ∀ (z on : Bool) (p : Fin 4) (next : Label),
    let lo := phase z on p
    let hi := if p = 3 then next else phase z on (p+1)
    let d : Int := if on ∧ p = 0 then (if z then -1 else 1) else 0
    cell 2 lo hi 2 = (d, 0) ∧ cell lo lo hi hi = (0, 0) ∧
      cell lo 2 2 hi = (0, -d) := by decide

#print axioms localDegree
#print axioms inlet
#print axioms stripe
end Unsupplied.Boundary
