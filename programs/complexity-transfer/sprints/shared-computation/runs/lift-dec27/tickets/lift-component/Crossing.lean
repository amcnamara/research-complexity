import Std

namespace Square

abbrev even (x y z : Bool) := xor (xor x y) z = false

/-- Alice has a,c. Bob has b,d. Every displayed wire is a single product. -/
theorem tile (a c b d : Bool) :
    let pr := a && d
    let qs := c && b
    let pu := a && xor b d
    let qu := c && xor b d
    let uv := xor a c && xor b d
    let vr := xor a c && d
    let vs := xor a c && b
    even (a && b) pr pu ∧ even (c && d) qs qu ∧
    even pu qu uv ∧ even uv vr vs ∧
    even pr vr (c && d) ∧ even qs vs (a && b) := by
  cases a <;> cases c <;> cases b <;> cases d <;> decide

/-- After fixing Alice's edge bit, the complement can be sent by Bob. -/
theorem chargeEntry (rowBit bobBit : Bool) :
    let z := rowBit && bobBit
    let along := true && !(rowBit && bobBit)
    (xor z along = true) ∧ (xor along true = z) := by
  cases rowBit <;> cases bobBit <;> decide

/-- The shared internal cut contributes twice. The other two edge
    classes are the two parts of the parent boundary. -/
theorem splitParity (a b x y k : Bool) :
    xor (xor a (xor x k)) (xor b (xor y k)) = xor (xor a b) (xor x y) := by
  cases a <;> cases b <;> cases x <;> cases y <;> cases k <;> decide

/-- The two child states are chosen by Bob after the boundary pattern
    has been fixed. -/
theorem uniqueChild (x y : Bool) (odd : xor x y = true) :
    (x = true ∧ y = false) ∨ (x = false ∧ y = true) := by
  cases x <;> cases y <;> simp_all

theorem side (l M t g : Nat) (pos : 1 ≤ l) (many : 1 ≤ M)
    (count : t ≤ 5 * (6*l+1) * M^3) (space : 1600*l*M^3 ≤ g) :
    42*t + 2 ≤ g := by
  have lm : M^3 ≤ l * M^3 := Nat.le_mul_of_pos_left _ pos
  have h : 0 < M^3 := Nat.pow_pos many
  rw [Nat.mul_assoc, Nat.add_mul, Nat.one_mul, Nat.mul_assoc] at count
  rw [Nat.mul_assoc] at space
  omega

#print axioms tile
#print axioms chargeEntry
#print axioms splitParity
#print axioms uniqueChild
#print axioms side

end Square
