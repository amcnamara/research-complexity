import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace PrefixPrice
open Finset
variable {I R : Type*} [CommRing R]

/-- a and b are the empty tests on the free and used holes. s counts
free marks. The residual pair charge only involves free holes. -/
theorem endpoint (a b s : R) :
    1 = a * b + s - (s - 1 + a) + a * (1 - b) := by ring

/-- A separate cost for each exact set of hit holes. This is the
pointwise branching step at one block with occupancy K. -/
theorem correction (K : Finset I) (b : ℕ) :
    (∑ _S ∈ K.powersetCard b, (1 : ℤ)) +
        (1 - (K.card.choose b : ℤ)) = 1 := by
  simp

/-- Every partial branch is extended without a guard on its free hits. -/
theorem step (P : R) (F : Finset I) (x : I → R) (a b : R) :
    P = P*(a*b) + (∑ j ∈ F, P*x j) -
      P*((∑ j ∈ F, x j) - 1 + a) + P*(a*(1-b)) := by
  rw [← mul_sum]
  ring

/-- The endpoint counts the first occupied mark in prefix order. -/
theorem first (L : List R) :
    ((L.map (fun x => 1-x)).prod) +
      (L.foldr (fun x y => x + (1-x)*y) 0) = 1 := by
  induction L with
  | nil => simp
  | cons x l ih =>
    simp only [List.map_cons, List.prod_cons, List.foldr_cons]
    calc
      _ = x + (1-x)*((l.map (fun y => 1-y)).prod +
          (l.foldr (fun y t => y + (1-y)*t) 0)) := by ring
      _ = 1 := by rw [ih]; ring

#print axioms endpoint
#print axioms correction
#print axioms step
#print axioms first
end PrefixPrice
