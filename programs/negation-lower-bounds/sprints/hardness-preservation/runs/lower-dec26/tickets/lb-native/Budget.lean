import Std

namespace NativeHC

/-- Generic accounting for a copies per side and J panels. For the two
applications take (C,K) = (12,4) and (16,2), respectively. -/
theorem capacity {v n a D m J C K : Nat} (tri : 2*n ≤ v*v)
    (groups : v ≤ C*(a*D)) (density : D*D ≤ K*(m*J)) :
    2*n ≤ (C*C*K) * m * (a*a*J) := by
  calc
    2*n ≤ v*v := tri
    _ ≤ (C*(a*D)) * (C*(a*D)) := Nat.mul_le_mul groups groups
    _ = (C*C) * (a*a) * (D*D) := by ac_rfl
    _ ≤ (C*C) * (a*a) * (K*(m*J)) := Nat.mul_le_mul_left _ density
    _ = (C*C*K) * m * (a*a*J) := by ac_rfl

def block (n c A : Nat) := c * (A+1) * (n.log2+1)

/-- Use an additive budget test to avoid truncated subtraction at short
lengths. The exponent premise is non-strict at powers of two. -/
theorem schedule {n c A δ q B : Nat} (hn : 0 < n) (hc : 0 < c)
    (loss : 2048*c*(A+1) ≤ 2^δ)
    (budget : q + n.log2.log2 + δ ≤ n.log2)
    (pack : n ≤ 512 * block n c A * B) :
    2^q ≤ B ∧ n^A < 2^(block n c A / c) := by
  constructor
  · have pos : 0 < 512 * block n c A :=
      Nat.mul_pos (by decide) (Nat.mul_pos (Nat.mul_pos hc (Nat.succ_pos A)) (Nat.succ_pos _))
    apply Nat.le_of_mul_le_mul_left _ pos
    have hδ : 512*c*(A+1)*2 ≤ 2^δ := by
      rw [show 512*c*(A+1)*2 = (512*2)*c*(A+1) by ac_rfl]
      have h : 512*2 ≤ 2048 := by decide
      exact Nat.le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right c h)) loss
    calc
      512 * block n c A * 2^q = 2^q * (512*c*(A+1)) * (n.log2+1) := by
        unfold block
        ac_rfl
      _ ≤ 2^q * (512*c*(A+1)) * 2^(n.log2.log2 + 1) :=
        Nat.mul_le_mul_left _ (Nat.lt_log2_self (n := n.log2))
      _ = (2^q * 2^n.log2.log2) * (512*c*(A+1)*2) := by
        rw [Nat.pow_succ]
        ac_rfl
      _ ≤ (2^q * 2^n.log2.log2) * 2^δ := Nat.mul_le_mul_left _ hδ
      _ = 2^(q + n.log2.log2 + δ) := by rw [Nat.pow_add, Nat.pow_add]
      _ ≤ 2^n.log2 := Nat.pow_le_pow_right (by decide) budget
      _ ≤ n := Nat.log2_self_le (Nat.ne_of_gt hn)
      _ ≤ 512 * block n c A * B := pack
  · have size : block n c A / c = (A+1)*(n.log2+1) := by
      unfold block
      rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ hc]
    rw [size]
    calc
      n^A ≤ (2^(n.log2+1))^A := Nat.pow_le_pow_left (Nat.le_of_lt Nat.lt_log2_self) _
      _ = 2^(A*(n.log2+1)) := by rw [Nat.mul_comm A, Nat.pow_mul]
      _ < 2^((A+1)*(n.log2+1)) :=
        Nat.pow_lt_pow_of_lt (by decide) (by rw [Nat.succ_mul]; omega)

#print axioms capacity
#print axioms schedule
end NativeHC
