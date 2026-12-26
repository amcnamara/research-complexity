import Mathlib.Data.Finset.Card

namespace Conditioned

/-- Small panels leave an intrinsic degree cutoff and enough capacity to
    extend every false input. 100 t ≤ v is a convenient eventual margin. -/
theorem capacity (v t : ℕ) (large : 1000 ≤ v) (small : 100*t ≤ v) :
    let k := (v+1)/2
    let l := (t+1)/2
    let cut := 3*v/8
    let room := v/10
    let outside := v-(k-l+t)
    cut+room ≤ k-l ∧ cut+room < k-1 ∧
    (v*(v-1)/2)/12 + l*(l-1)/2 ≤ outside*room := by
  intro k l cut room outside
  have onum : 48*v ≤ 100*outside := by
    unfold outside k l
    omega
  have rnum : 99*v ≤ 1000*room := by
    unfold room
    omega
  have ln : 100*l ≤ 2*v := by
    unfold l
    omega
  have h1 := Nat.mul_le_mul onum rnum
  have h2 := Nat.mul_le_mul ln ln
  have h3 : v*(v-1) ≤ v*v := Nat.mul_le_mul_left v (Nat.sub_le _ _)
  have h4 : l*(l-1) ≤ l*l := Nat.mul_le_mul_left l (Nat.sub_le _ _)
  simp only [Nat.mul_mul_mul_comm 48 v 99 v, Nat.mul_mul_mul_comm 100 outside 1000 room]
    at h1
  simp only [Nat.mul_mul_mul_comm 100 l 100 l, Nat.mul_mul_mul_comm 2 v 2 v] at h2
  refine ⟨?_, ?_, ?_⟩
  · unfold k l cut room
    omega
  · unfold k cut room
    omega
  · omega

/-- Number needed from a single fixed addition order at a later weight. -/
theorem restoreOrbit (a z h m d D room : ℕ) (hz : z ≤ m) (low : h ≤ a)
    (start : m-h ≤ d) (stop : d ≤ D) (space : D+h ≤ room) :
    h+d-z ≤ room ∧ a-h+z+(h+d-z) = a+d := by omega

#print axioms capacity
#print axioms restoreOrbit
end Conditioned
