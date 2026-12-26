import Std
namespace Sphere

/- Row y is hidden outside the nominated blocks. For a centre z
   covering y, every outside discrepancy of z with x must be paid
   by a discrepancy of z with y. -/
theorem outside {α : Type} (x y z inside : α → Bool)
    (fixed : ∀ i, inside i = false → y i = x i)
    (i : α) (off : inside i = false) (diff : z i ≠ x i) :
    z i ≠ y i := by rw [fixed i off]; assumption

theorem fraction (d kept outsideCount cost : Nat)
    (total : d = kept + outsideCount) (charge : outsideCount ≤ cost)
    (covered : 4 * cost ≤ d) :
    3 * d ≤ 4 * kept := by omega

/- Binary exponents. log2 of the number of block choices is bounded
   by r times (2+q) when there are 2^q times r blocks. -/
theorem tail (d r q P : Nat)
    (large : 4*r ≤ d) (choice : 2*P + 8 ≤ q) :
    4*(P*d + r*(2+q) + d + d) ≤ 3*d*q := by
  have r1 := Nat.mul_le_mul_right q large
  have p1 := Nat.mul_le_mul_left d choice
  rw [Nat.mul_assoc] at r1
  rw [Nat.mul_add, Nat.mul_left_comm d 2, Nat.mul_comm d P] at p1
  rw [Nat.mul_add r, Nat.mul_comm r 2, Nat.mul_assoc 3 d q]
  omega

/- Given the simultaneous frequency bound, avoiding *all* rare
   distances leaves enough labels to choose at least one. -/
theorem choices (m n : Nat) (a : Nat → Nat)
    (small : ∀ i, i < m → 2*m*a i ≤ n)
    (bad : Nat → Nat) (none : bad 0 = 0)
    (cover : ∀ i, i < m → bad (i+1) ≤ bad i + a i) (pos : 0 < m) :
    2 * bad m ≤ n := by
  have aux (k : Nat) (hk : k ≤ m) : 2*m*bad k ≤ k*n := by
    induction k with
    | zero => simp [none]
    | succ i ih =>
      have h := Nat.mul_le_mul_left (2*m) (cover i (by omega))
      rw [Nat.mul_add] at h
      rw [Nat.succ_mul i n]
      have t := small i (by omega)
      have b := ih (by omega)
      omega
  have b := aux m (by omega)
  rw [Nat.mul_comm 2 m, Nat.mul_assoc] at b
  exact Nat.le_of_mul_le_mul_left b pos

#print axioms outside
#print axioms fraction
#print axioms tail
#print axioms choices
end Sphere
