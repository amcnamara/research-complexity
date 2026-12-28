import Mathlib.Data.Nat.Log
import Mathlib.Algebra.Order.Ring.Nat

/- Arithmetic for the two delayed observations. The argument r is the word
   length. In finiteBox the number C is only a bound in the proof.
   The parameters p, b, d and q do not depend on C. -/
namespace CensusBand

def p (r : ℕ) := Nat.clog 2 (r+1)
def q (r a : ℕ) := 2^(a-p r)
def b (r a : ℕ) := 2+(p r-a)
def d (r a : ℕ) := 2^(b r a)

theorem nextPower (r : ℕ) : r+1 ≤ 2^p r ∧ 2^p r < 2*(r+1) := by
  constructor
  · exact (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).2 le_rfl
  cases h : p r with
  | zero => simp only [pow_zero]; omega
  | succ j =>
    have sm : 2^j < r+1 :=
      (Nat.pow_lt_iff_lt_clog (by decide : 1 < 2)).2 (by change j < p r; omega)
    rw [pow_succ]
    omega

theorem scale (r a : ℕ) : d r a * 2^a = 4 * q r a * 2^p r := by
  unfold d b q
  rw [← pow_add, show (4:ℕ) = 2^2 from rfl, ← pow_add, ← pow_add]
  congr 1
  omega

theorem fits (r a : ℕ) :
    4 ≤ d r a ∧ 1 ≤ q r a ∧
    4*q r a*(r+1) ≤ 2^(a+b r a) ∧ 2^(a+b r a) < 8*q r a*(r+1) := by
  have hd : 4 ≤ d r a := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show 2 ≤ b r a from Nat.le_add_right _ _)
  have hq : 0 < q r a := Nat.pow_pos (by decide : 0 < 2)
  obtain ⟨lo,hi⟩ := nextPower r
  rw [pow_add, Nat.mul_comm (2^a), ← d, scale]
  refine ⟨hd, hq, Nat.mul_le_mul_left _ lo, ?_⟩
  have lt := Nat.mul_lt_mul_of_pos_left hi hq
  rw [Nat.mul_left_comm (q r a)] at lt
  rw [Nat.mul_assoc, Nat.mul_assoc]
  omega

theorem finiteBox (r a C : ℕ) (pos : 1 ≤ C)
    (lo : r+1 ≤ C*2^a) (hi : 2^a ≤ C*(r+1)) :
    d r a < 8*C ∧ q r a ≤ C := by
  obtain ⟨left,right⟩ := nextPower r
  have eq := scale r a
  rcases le_total a (p r) with below|above
  · have unit : q r a = 1 := by rw [q, Nat.sub_eq_zero_of_le below, pow_zero]
    rw [unit] at eq ⊢
    refine ⟨?_, pos⟩
    apply Nat.lt_of_mul_lt_mul_right (a := 2^a)
    rw [Nat.mul_assoc 8]
    omega
  · have four : d r a = 4 := by rw [d, b, Nat.sub_eq_zero_of_le above]; rfl
    rw [four] at eq ⊢
    refine ⟨by omega, ?_⟩
    have h := hi.trans (Nat.mul_le_mul_left C left)
    apply Nat.le_of_mul_le_mul_right _ (by exact Nat.pow_pos (by decide : 0 < 2) : 0 < 2^p r)
    rw [Nat.mul_assoc] at eq
    omega

theorem clockBox (r a : ℕ) (scan : a ≤ r) :
    d r a < 8*(r+1) ∧ q r a ≤ 2^r := by
  refine ⟨?_, Nat.pow_le_pow_right (by decide : 0 < 2) ((Nat.sub_le a (p r)).trans scan)⟩
  have hi := (nextPower r).2
  have le := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le (p r) a)
  rw [d, b, pow_add, show (2:ℕ)^2 = 4 from rfl]
  omega

#print axioms nextPower
#print axioms scale
#print axioms fits
#print axioms finiteBox
#print axioms clockBox
end CensusBand
