import Std

/-! Integer counts use any common denominator. No assumptions on the list
law enter the clipping test or the interpolation step. -/
namespace ValueList

/-- B is the true empirical event count, P the uniform count, U the
floored count. Either there are no decoys, or U = P and their centered
contribution E is small. Active mass is 2*U in the same units. -/
theorem noClip (B P U E : Int) (nonneg : 0 ≤ B) (floor : P ≤ U)
    (ordinaryLo : 4*(P-B) ≤ U) (ordinaryHi : 4*(B-P) ≤ U)
    (noise : E = 0 ∨ (U = P ∧ -P ≤ 2*E ∧ 2*E ≤ P)) :
    0 ≤ B+E ∧ B+E ≤ 2*U := by
  omega

/-- A one-word active list is forced at and below the density floor.
Z is the integer chosen by the sensor, L = 1024*n*r. -/
theorem shortList (Z L : Nat) (pos : 0 < L) (active : Z ≤ 2*L) :
    1 + Z / (4*L) = 1 := by
  rw [Nat.div_eq_of_lt (show Z < 4*L by omega)]

/-- P/D is the uniform event probability. B/D and G/D represent
(r-1) times the true frequency and mean list answer respectively.
The reveal contributes Q/D before dividing the total by r. -/
theorem exactRepair (P B G D err : Nat) (lower : err ≤ P)
    (upper : P + err ≤ D) (hi : B ≤ G + err) (lo : G ≤ B + err) :
    ∃ Q : Nat, Q ≤ D ∧ G + Q = B + P := by
  exact ⟨B + P - G, by omega, by omega⟩

#print axioms noClip
#print axioms shortList
#print axioms exactRepair
end ValueList
