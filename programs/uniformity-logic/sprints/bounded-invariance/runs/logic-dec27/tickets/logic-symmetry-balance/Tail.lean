import Std

namespace Tail

-- The label and role factor per extra point fits in k / 8 bits.
theorem square (k : Nat) (big : 256 ≤ k) : k*k ≤ 2^(k/8) := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases lo : k < 264
    · have small := Nat.mul_le_mul (show k ≤ 263 by omega) (show k ≤ 263 by omega)
      have high : 2^32 ≤ 2^(k/8) := Nat.pow_le_pow_right (by decide) (by omega)
      omega
    · let d := k - 8
      have hd : 256 ≤ d := by unfold d; omega
      have recD := ih d (by unfold d; omega) hd
      have sq := Nat.mul_le_mul_right d hd
      have up : k*k ≤ d*d*2 := by
        rw [show k = d+8 by unfold d; omega]
        simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d 8]
        omega
      rw [show k/8 = d/8+1 by unfold d; omega, Nat.pow_succ]
      exact Nat.le_trans up (Nat.mul_le_mul_right 2 recD)

def edges (n : Nat) := (n*n-n)/2

theorem twice (n : Nat) : 2*edges n + n = n*n := by
  induction n with
  | zero => decide
  | succ n ih =>
    unfold edges at *
    simp only [Nat.succ_eq_add_one, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

theorem loss (t k : Nat) (h : t ≤ k) :
    4*(edges (k-t) + t*t/4) + k*t ≤ 4*edges k + 2*t := by
  have sq : (k-t)*(k-t) + 2*(k*t) = k*k + t*t := by
    have eq := congrArg (fun x => x*x) (Nat.sub_add_cancel h)
    dsimp at eq
    have sp := Nat.sub_add_cancel (Nat.mul_le_mul_right t h)
    rw [← Nat.sub_mul] at sp
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm t (k-t)] at eq
    omega
  have a := twice (k-t)
  have b := twice k
  have c := Nat.mul_le_mul_right t h
  omega

def cost (r v t k : Nat) :=
  (r+5)*v + r*t + v*t + (t*t)/4 + edges (k-t)

theorem margin (r v t k : Nat) (hv : 1 ≤ v) (ht : 1 ≤ t) (h : t ≤ k)
    (size : 16*(r+8)*v ≤ k) :
    k/8*t + cost r v t k + 2*t ≤ edges k := by
  have a := loss t k h
  have b := Nat.mul_le_mul_right t size
  have c := Nat.mul_le_mul_right t (show 8*(k/8) ≤ k by omega)
  have d := Nat.mul_le_mul_left ((r+5)*v) ht
  have e := Nat.mul_le_mul_right t (Nat.mul_le_mul_left r hv)
  have f := Nat.mul_le_mul_right t hv
  unfold cost
  simp only [Nat.mul_one, Nat.one_mul, Nat.mul_add, Nat.add_mul,
    Nat.mul_assoc] at *
  omega

-- Input bound is the counting inequality after multiplying by
-- W * 2^(edges k) and bounding binom(k,t)*(3*Q)^t by (k*k)^t.
theorem part (r v t k w cnt : Nat) (hv : 1 ≤ v) (ht : 1 ≤ t) (h : t ≤ k)
    (size : 16*(r+8)*v ≤ k) (big : 256 ≤ k)
    (count : cnt * 2^(edges k) ≤ w * ((k*k)^t * 2^(cost r v t k))) :
    cnt * 4^t ≤ w := by
  have fac := Nat.pow_le_pow_left (square k big) t
  rw [← Nat.pow_mul] at fac
  have p : (k*k)^t * 2^(cost r v t k) * 4^t ≤ 2^(edges k) := by
    have m := Nat.pow_le_pow_right (by decide : 0 < 2) (margin r v t k hv ht h size)
    rw [Nat.pow_add, Nat.pow_add, Nat.pow_mul 2 2 t] at m
    exact Nat.le_trans
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ fac)) m
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos (edges k))
  calc
    cnt * 4^t * 2^(edges k) = cnt * 2^(edges k) * 4^t := by ac_rfl
    _ ≤ w * ((k*k)^t * 2^(cost r v t k)) * 4^t := Nat.mul_le_mul_right _ count
    _ = w * ((k*k)^t * 2^(cost r v t k) * 4^t) := Nat.mul_assoc _ _ _
    _ ≤ w * 2^(edges k) := Nat.mul_le_mul_left _ p

-- Sum the parts indexed 1 through k. Index zero is the main term.
def rest (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => rest f k + f (k+1)

theorem geom (f : Nat → Nat) (w k : Nat)
    (cap : ∀ t, 1 ≤ t → t ≤ k → f t * 4^t ≤ w) :
    3 * (rest f k * 4^k) + w ≤ w * 4^k := by
  induction k with
  | zero => simp [rest]
  | succ k ih =>
    have recK := ih (fun t ht h => cap t ht (by omega))
    have last := cap (k+1) (by omega) (by omega)
    rw [rest, Nat.add_mul]
    rw [Nat.pow_succ, ← Nat.mul_assoc, ← Nat.mul_assoc, ← Nat.mul_assoc]
    rw [Nat.pow_succ, ← Nat.mul_assoc] at last
    omega

theorem recover (r v k w a : Nat) (f : Nat → Nat) (hv : 1 ≤ v)
    (size : 16*(r+8)*v ≤ k) (big : 256 ≤ k) (pos : 0 < w)
    (count : ∀ t, 1 ≤ t → t ≤ k →
      f t * 2^(edges k) ≤ w * ((k*k)^t * 2^(cost r v t k))) :
    (w*a + rest f k) / w = a := by
  have g := geom f w k (fun t ht h => part r v t k w (f t) hv ht h size big (count t ht h))
  have small : rest f k < w :=
    Nat.lt_of_mul_lt_mul_right (a := 4^k) (by omega)
  rw [Nat.add_comm, Nat.add_mul_div_left _ _ pos, Nat.div_eq_of_lt small, Nat.zero_add]

#print axioms square
#print axioms loss
#print axioms margin
#print axioms part
#print axioms geom
#print axioms recover
end Tail
