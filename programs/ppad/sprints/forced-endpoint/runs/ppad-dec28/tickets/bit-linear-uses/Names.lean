import Std

namespace LinearUses.Names

/-- r i counts variables lost when deleting one of i remaining names. -/
def total (r : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => total r i + r (i+1)

def Good (cap : Nat) (r : Nat → Nat) :=
  ∀ i, 0 < i → 0 < r i → i * 2 ^ r i ≤ cap

def tailCost (r : Nat → Nat) (i : Nat) := r i - 1

theorem half (cap : Nat) (r : Nat → Nat) (ok : Good cap r)
    (i : Nat) (hi : 0 < i) (on : 0 < r i) :
    i * 2 ^ tailCost r i ≤ cap / 2 := by
  have eq : r i = tailCost r i + 1 := by unfold tailCost; omega
  have h := ok i hi on
  rw [eq, Nat.pow_succ, ← Nat.mul_assoc] at h
  exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr h

theorem layer (cap : Nat) (r : Nat → Nat) (ok : Good cap r) (k : Nat) :
    total r k ≤ min k (cap/2) + total (tailCost r) k := by
  induction k with
  | zero => simp [total]
  | succ k ih =>
    rw [total, total]
    by_cases on : 0 < r (k+1)
    · have h := half cap r ok (k+1) (by omega) on
      have u := Nat.mul_le_mul_left (k+1)
        (Nat.one_le_two_pow (n := tailCost r (k+1)))
      rw [Nat.mul_one] at u
      have d : tailCost r (k+1) = r (k+1) - 1 := rfl
      omega
    · omega

theorem capacity (cap : Nat) (r : Nat → Nat) (ok : Good cap r) (k : Nat) :
    total r k ≤ cap - 1 := by
  induction cap using Nat.strongRecOn generalizing r with
  | ind cap ih =>
    by_cases h : cap = 0
    · have z : ∀ i, 0 < i → r i = 0 := by
        intro i hi
        by_cases on : 0 < r i
        · have u := ok i hi on
          have v := Nat.mul_le_mul_left i (Nat.one_le_two_pow (n := r i))
          rw [Nat.mul_one] at v
          omega
        · omega
      clear ih
      induction k with
      | zero => simp [total]
      | succ k s => rw [total, z _ (by omega), Nat.add_zero]; exact s
    · have next : Good (cap/2) (tailCost r) := by
        intro i hi on
        apply half cap r ok i hi
        unfold tailCost at on
        omega
      have b := ih (cap/2) (by omega) _ next
      have a := layer cap r ok k
      omega

#print axioms half
#print axioms layer
#print axioms capacity
end LinearUses.Names
