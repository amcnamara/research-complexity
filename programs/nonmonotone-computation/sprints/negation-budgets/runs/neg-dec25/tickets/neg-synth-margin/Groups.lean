import Std

/- Geometric sums for the unequal groups used by one family at
   every fixed margin. No hypothesis about circuits is built in. -/
namespace Allocation

def total (f : Nat → Nat) (i : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => f i + total f (i+1) n

theorem series {R Z : Nat} (two : 2 ≤ R) (f : Nat → Nat)
    (each : ∀ i, f i * R^i ≤ Z) (j n : Nat) :
    total f j n * R^j ≤ 2*Z := by
  induction n generalizing j with
  | zero => simp [total]
  | succ n ih =>
    have tail := ih (j+1)
    rw [Nat.pow_succ, ← Nat.mul_assoc] at tail
    have h := Nat.mul_le_mul_left (total f (j+1) n * R^j) two
    have one := each j
    rw [total, Nat.add_mul]
    omega

theorem per_group {i K L T D : Nat}
    (count : T * 2^(4*i) ≤ K) (length : D*2^i ≤ L) :
    T * 2^(3*i) * 2^i ≤ K ∧
      T * (2^(3*i) * D - 1) * 4^i ≤ K*L := by
  constructor
  · rw [Nat.mul_assoc, ← Nat.pow_add, show 3*i+i=4*i by omega]
    exact count
  · apply Nat.le_trans
      (Nat.mul_le_mul_right (4^i) (Nat.mul_le_mul_left T (Nat.sub_le (2^(3*i)*D) 1)))
    have id : 2^(3*i) * 4^i = 2^(4*i) * 2^i := by
      rw [show 4 = 2^2 by decide, ← Nat.pow_mul, ← Nat.pow_add, ← Nat.pow_add]
      congr 1
      omega
    calc
      _ = T * (2^(3*i) * 4^i) * D := by ac_rfl
      _ = (T * 2^(4*i)) * (D * 2^i) := by rw [id]; ac_rfl
      _ ≤ K*L := Nat.mul_le_mul count length

theorem space {K L N : Nat} (size : K*L ≤ 2*N)
    (f : Nat → Nat) (each : ∀ i, f i * 4^i ≤ K*L)
    {j : Nat} (start : 2 ≤ j) (n : Nat) :
    2 * total f j n ≤ N := by
  have h := series (R := 4) (by decide) f each j n
  have lo : 16 ≤ 4^j := Nat.pow_le_pow_right (n := 4) (by decide) start
  have := Nat.mul_le_mul_left (total f j n) lo
  omega

theorem tail {K p c j : Nat} (identity : K = 2^p * 2^c)
    (pos : 0 < p) (start : c+2 ≤ j)
    (f : Nat → Nat) (each : ∀ i, f i * 2^i ≤ K) (n : Nat) :
    1 + total f j n ≤ 2^p := by
  have h := series (R := 2) (by decide) f each j n
  have lo := Nat.mul_le_mul_left (total f j n)
    (Nat.pow_le_pow_right (n := 2) (by decide) start)
  have scaled : (total f j n * 4) * 2^c ≤ (2 * 2^p) * 2^c := by
    have bound := Nat.le_trans lo h
    rw [Nat.pow_add, identity, Nat.mul_comm (2^c) (2^2), ← Nat.mul_assoc, ← Nat.mul_assoc 2 (2^p)] at bound
    exact bound
  have reduce := Nat.le_of_mul_le_mul_right scaled (Nat.pow_pos (by decide))
  have upper : 2 ≤ 2^p := Nat.pow_le_pow_right (n := 2) (by decide)
    (show 1 ≤ p by omega)
  omega

#print axioms series
#print axioms per_group
#print axioms space
#print axioms tail
end Allocation
