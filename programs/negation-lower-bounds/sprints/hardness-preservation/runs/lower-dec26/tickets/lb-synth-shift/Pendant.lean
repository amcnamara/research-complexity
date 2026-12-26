import Mathlib.Data.Fintype.Powerset

namespace Pendant
open Finset

abbrev V := Fin 6

/-- Vertex order r, a, b, c, d, e. Each edge appears once. -/
def bonds (wide : Bool) : List (V × V) :=
  if wide then [(0,1), (0,3), (0,4), (1,2), (2,5)]
  else [(0,1), (0,2), (0,3), (1,4), (2,5)]

def deg (wide : Bool) (i : V) :=
  ((bonds wide).filter (fun e => e.1 == i || e.2 == i)).length

def allowed (wide blocked : Bool) (s : Finset V) : Bool :=
  (!blocked || !(decide (0 ∈ s))) &&
  (bonds wide).all (fun e => !(decide (e.1 ∈ s) && decide (e.2 ∈ s)))

def witness (wide : Bool) : Finset V :=
  if wide then {1,3,4,5} else {3,4,5}

def value (wide : Bool) : ℕ := if wide then 4 else 3

theorem sameDegrees : ∀ i : V, deg true i = deg false i := by decide

theorem feasible : ∀ wide blocked : Bool,
    allowed wide blocked (witness wide) = true ∧
    (witness wide).card = value wide := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem optimal : ∀ wide blocked : Bool, ∀ s : Finset V,
    allowed wide blocked s = true → s.card ≤ value wide := by decide

/-- If a hidden binomial has both endpoints of a symmetric displacement,
at least one of those endpoints stays far from any common forecast. -/
theorem twoSides (forecast lo hi radius : ℤ)
    (apart : 2*radius ≤ hi-lo) :
    radius ≤ forecast-lo ∨ radius ≤ hi-forecast := by
  omega

#print axioms sameDegrees
#print axioms feasible
#print axioms optimal
#print axioms twoSides
end Pendant
