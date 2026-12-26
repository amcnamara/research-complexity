import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- Finite tail estimate. H=L-r and q is a fixed initial shift.
   The multiplier for each stage is an upper bound on internal band boundaries. -/
namespace MarginCheck

def copies (H q j : ℕ) := 2^(H-(q+3*j))

def tail (H q K c : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => tail H q K c n + copies H q (c+n+1) * (2*(K*(c+n+1))^2)

theorem stage (H q K j : ℕ) (init : 8*K^2 ≤ 2^q) (fits : q+3*j ≤ H) :
    4 * (copies H q j * (2*(K*j)^2)) ≤ 2^(H-j) := by
  have small : j ≤ 2^j := Nat.lt_two_pow_self.le
  calc
    _ = copies H q j * (8*K^2) * j^2 := by ring
    _ ≤ copies H q j * 2^q * (2^j)^2 := by gcongr
    _ = 2^(H-j) := by
      unfold copies
      rw [← pow_mul, ← pow_add, ← pow_add]
      congr 1
      omega

/-- Moving the first c stages to DNF frees enough room for one inverter. -/
theorem capacity (H q K c n : ℕ) (init : 8*K^2 ≤ 2^q) (fits : q+3*(c+n) ≤ H) :
    4 * tail H q K c n + 2^(H-(c+n)) ≤ 2^(H-c) := by
  induction n with
  | zero => simp [tail]
  | succ n ih =>
    have a := ih (by omega)
    have b := stage H q K (c+n+1) init (by omega)
    have e : 2^(H-(c+n)) = 2^(H-(c+n+1)) * 2 := by
      rw [← pow_succ]
      congr 1
      omega
    rw [tail, Nat.mul_add, ← Nat.add_assoc c n 1]
    omega

/-- For m=q*h, slicing m+1 weights at width h/q uses at most 2q^2 boundaries. -/
theorem boundaries (q h : ℕ) (hq : 0 < q) (room : 2*q ≤ h) :
    (q*h) / (h/q) ≤ 2*q^2 := by
  have u : 0 < h/q := Nat.div_pos (by omega) hq
  have v : h ≤ 2 * (q * (h/q)) := by
    have heq := Nat.mod_add_div h q
    have cut := Nat.mod_lt h hq
    omega
  have cost : q*h ≤ 2*q^2 * (h/q) := calc
    q*h ≤ q * (2 * (q * (h/q))) := Nat.mul_le_mul_left q v
    _ = _ := by ring
  exact (Nat.div_le_div_right cost).trans (by rw [Nat.mul_div_cancel _ u])

#print axioms stage
#print axioms capacity
#print axioms boundaries
end MarginCheck
