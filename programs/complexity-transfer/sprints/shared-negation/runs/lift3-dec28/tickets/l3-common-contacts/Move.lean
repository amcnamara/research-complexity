import Mathlib.Data.Nat.Basic

namespace Move

/-- Passing a whole coarse bucket would violate the step bound. -/
theorem hit (x y B z : ℕ) (cross : x < z) (through : z ≤ y)
    (gap : y ≤ x+B) : z ≤ y ∧ y < z+B := by omega

/-- A pair of disjoint half-open blocks contains an aligned one. -/
theorem align (x y B : ℕ) (h : 0 < B) (room : x+B+B ≤ y) :
    ∃ u, x ≤ u*B ∧ (u+1)*B ≤ y := by
  have v := Nat.mod_add_div x B
  have j := Nat.mod_lt x h
  refine ⟨x/B+1,?_⟩
  rw [Nat.add_mul (x/B+1) 1 B, Nat.add_mul (x/B) 1 B, Nat.one_mul, Nat.mul_comm (x/B)]
  omega

/-- Subtract the OR of the selected top tests by a positive maximum. -/
theorem adjusted (x r : ℕ) :
    max (x-1) (x-r) = x - min 1 r := by omega

/-- The second possible ordering inserts another earlier gain. -/
theorem additional (x y live after : Prop)
    (left : live → x) (right : y → after)
    (gain : ¬x ∧ y) : ¬live ∧ after :=
  ⟨fun h => gain.1 (left h), right gain.2⟩

/-- Bounds for a bin at a prefix boundary and in the interior. -/
theorem edge (x z P v : ℕ) (top : z ≤ x) (raw : x ≤ P)
    (range : x ≤ z+v) :
    P ≤ x+(P-z) ∧ x+(P-z) < P+(v+1) := by omega

theorem interior (x z P v H : ℕ) (bit : H ≤ 1)
    (pos : 0 < z) (raw : x ≤ P) (lo : z+H ≤ x) (hi : x < z+v+H) :
    let j := if H=0 then P-z+1 else P-z-1
    j ≤ P ∧ P ≤ x+j ∧ x+j < P+(v+1) := by
  dsimp
  split <;> omega

/-- The integer read late changes by at most a constant on short jumps. -/
theorem late (q r h j D : ℕ) (a : r ≤ q+D) (b : j ≤ 1) :
    2*r+j ≤ 2*q+h+2*D+1 := by omega

theorem clamps (z P v : ℕ) (room : z < P) :
    z+(P-z-1) < P ∧ z+v+(P-z+1) = P+(v+1) := by omega

#print axioms hit
#print axioms align
#print axioms adjusted
#print axioms additional
#print axioms edge
#print axioms interior
#print axioms late
#print axioms clamps
end Move
