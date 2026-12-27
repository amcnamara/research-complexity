import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Number of chunk tests, balance of the default bucket and gate budget. -/

namespace Rare
open Real

def trials (t : ℕ) := 3*t*2^(t-2)
def width (t : ℕ) := t * trials t

lemma squares (t : ℕ) (ht : 2 ≤ t) : 3*t^2 ≤ 4*2^t := by
  induction t, ht using Nat.le_induction with
  | base => decide
  | succ t ht ih =>
    rcases eq_or_lt_of_le ht with h|h
    · subst t; decide
    rw [pow_succ (2:ℕ) t]
    nlinarith [Nat.mul_le_mul_right t (show 3 ≤ t by omega)]

theorem space (t : ℕ) (ht : 2 ≤ t) :
    width t ≤ 2^(2*t) ∧ 2*width t ≤ 2^(4*t) ∧ trials t + 1 ≤ 2^width t := by
  have a : width t ≤ 2^(2*t) := by
    calc
      _ = 3*t^2*2^(t-2) := by unfold width trials; ring
      _ ≤ 4*2^t*2^(t-2) := Nat.mul_le_mul_right _ (squares t ht)
      _ = 2^(2*t) := by
        rw [show 4 = 2^2 by decide,← pow_add,← pow_add,show 2+t+(t-2) = 2*t by omega]
  have len : trials t ≤ width t := Nat.le_mul_of_pos_left _ (by omega)
  refine ⟨a,?_,len.trans_lt Nat.lt_two_pow_self⟩
  rw [Nat.mul_comm 2 (width t)]
  exact (Nat.mul_le_mul_right _ a).trans (by
    rw [← pow_succ]; exact Nat.pow_le_pow_right (by decide) (by omega))

lemma two : 2 ≤ exp (3/4) := by
  have pos : 0 ≤ (3:ℝ)/20+1 := by norm_num
  have h := pow_le_pow_left₀ pos (Real.add_one_le_exp _) 5
  rw [← Real.exp_nat_mul,show (5:ℕ)*((3:ℝ)/20) = 3/4 by norm_num] at h
  exact le_trans (by norm_num) h

theorem fallback (t : ℕ) (ht : 2 ≤ t) : (1-1/(2:ℝ)^t)^trials t ≤ 1/2^t := by
  let r := (2:ℝ)^t
  have hr : 1 ≤ r := one_le_pow₀ (by norm_num)
  have e : (trials t:ℝ) = (t:ℝ)*(3/4)*r := by
    unfold trials r
    push_cast
    have a : (2:ℝ)^t = 2^(t-2) * 4 := by
      rw [show (4:ℝ) = 2^2 by norm_num,← pow_add, Nat.sub_add_cancel ht]
    rw [a]; ring
  have pos : 0 < r := by linarith
  have le : 1 - 1/r ≤ exp (-(1/r)) := by
    rw [sub_eq_neg_add]; exact Real.add_one_le_exp _
  calc
    _ ≤ exp (-(1/r)) ^ trials t :=
      pow_le_pow_left₀ (sub_nonneg.mpr ((div_le_iff₀ pos).mpr (by simpa))) le _
    _ = (exp (3/4)^t)⁻¹ := by
      rw [← Real.exp_nat_mul,← Real.exp_nat_mul,← exp_neg,e]
      congr 1
      field_simp
      ring
    _ ≤ 1/2^t := by
      rw [← one_div]
      exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ (by norm_num) two _)

/-- Number of assignments to T nonzero chunks, per free suffix. -/
theorem all_fail (t : ℕ) (ht : 2 ≤ t) :
    (2^t-1)^trials t * 2^t ≤ (2^t)^trials t := by
  have h := fallback t ht
  have a : (0:ℝ) < 2^t := by positivity
  rw [show (1:ℝ)-1/2^t = (2^t-1)/2^t by field_simp,div_pow,
    div_le_div_iff₀ (by positivity) a,one_mul] at h
  exact_mod_cast (by simpa only [Nat.cast_mul,Nat.cast_pow,Nat.cast_sub (Nat.two_pow_pos t),
    Nat.cast_one,Nat.cast_ofNat] using h :
    (((2^t-1)^trials t * 2^t : ℕ) : ℝ) ≤ (((2^t)^trials t : ℕ) : ℝ))

def inventory (n c T : ℕ) :=
  (4*c+2*c*T) + 2*2^n + 2*(T+1)*(2^c-1) +
    6*2^c*(2^(n-c)-1) + 2*2^n + 2*2^n + 2

theorem gates (n c T : ℕ) (le : 2*c ≤ n) (fit : T+1 ≤ 2^c) :
    inventory n c T ≤ 20*2^n+2 := by
  have h : 2^c * 2^c ≤ 2^n := by
    rw [← pow_add]; exact Nat.pow_le_pow_right (by decide) (by omega)
  have bits : c < 2^c := Nat.lt_two_pow_self
  have base := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : c ≤ n)
  have len : c*T ≤ 2^n := (Nat.mul_le_mul bits.le (show T ≤ 2^c by omega)).trans h
  have pre := (Nat.mul_le_mul fit (Nat.sub_le (2^c) 1)).trans h
  have post : 2^c*(2^(n-c)-1) ≤ 2^n :=
    (Nat.mul_le_mul_left _ (Nat.sub_le _ 1)).trans (by
      rw [Nat.mul_comm, Nat.pow_sub_mul_pow 2 (by omega)])
  unfold inventory
  linarith only [len,pre,post,bits,base]

#print axioms space
#print axioms all_fail
#print axioms gates
end Rare
