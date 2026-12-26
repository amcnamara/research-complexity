import Std

namespace ResidualOrder

/- Cauchy and the pairwise incidence bound are inputs. -/
theorem incidence (M N t d sq : Nat)
    (cauchy : M*t * (M*t) ≤ N*sq)
    (count : sq + M*d ≤ M*t + M*M*d) :
    M * (t*t - d*N) ≤ N*(t-d) := by
  by_cases zero : M = 0
  · simp [zero]
  have bound : M * (M * (t*t) + N*d) ≤ M * (N*t + M*(d*N)) := by
    calc
      _ = M*t * (M*t) + N*(M*d) := by
        simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
      _ ≤ N*sq + N*(M*d) := Nat.add_le_add_right cauchy _
      _ = N*(sq + M*d) := by rw [Nat.mul_add]
      _ ≤ N*(M*t + M*M*d) := Nat.mul_le_mul_left _ count
      _ = _ := by
        simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  have := Nat.le_of_mul_le_mul_left bound (by omega)
  rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib]
  omega

theorem roundedJump (x y w : Int) (pos : 0 < w) :
    w * (x / w - y / w) ≤ x - y + w := by
  have := Int.emod_nonneg x (by omega : w ≠ 0)
  have := Int.emod_lt_of_pos y pos
  have := Int.ediv_add_emod x w
  have := Int.ediv_add_emod y w
  rw [Int.mul_sub]
  omega

theorem inRelation (offset left w : Int) (pos : 0 < w)
    (lo : left - w ≤ offset) (hi : offset ≤ left + w) :
    -2*w ≤ offset - w*(left/w) ∧ offset - w*(left/w) ≤ 2*w := by
  have := Int.emod_nonneg left (by omega : w ≠ 0)
  have := Int.emod_lt_of_pos left pos
  have := Int.ediv_add_emod left w
  omega

theorem anchored (p q anchor i j first : Int) (reverse : Bool) :
    let pos := fun z => anchor + (if reverse then first-z else z-first)
    anchor - pos first = 0 ∧
      (q - pos j) - (p - pos i) = q - p - (if reverse then i-j else j-i) := by
  cases reverse <;> simp <;> omega

theorem reset (oldTotal internal last jump : Int)
    (lo : -internal ≤ last) (hi : last ≤ internal)
    (resetToZero : jump = last ∨ jump = -last) :
    oldTotal + internal + jump ≤ oldTotal + 2*internal := by omega

theorem enoughMatches (kept bad v target : Nat)
    (many : 2 * bad ≤ v) (roundUp : 2 * target ≤ v+1)
    (covered : v ≤ kept + bad) : target ≤ kept := by omega

/- If each deleted neighborhood has at most 2D + 1 vertices. -/
theorem manyRetained (total picked target D : Nat)
    (size : (2*D+1) * target < total)
    (charge : total ≤ (2*D+1) * picked) : target < picked := by
  apply Nat.lt_of_not_ge
  intro h
  exact Nat.not_le_of_gt size (Nat.le_trans charge (Nat.mul_le_mul_left _ h))

#print axioms incidence
#print axioms roundedJump
#print axioms inRelation
#print axioms anchored
#print axioms reset
#print axioms enoughMatches
#print axioms manyRetained

end ResidualOrder
