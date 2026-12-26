import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.GroupTheory.PGroup
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Prime.Factorial
open Nat

/-! The orbit arithmetic. k and l are the sizes of the clique and its
complementary set of vertices. No primality of either is required. -/
namespace FirstLayer

theorem nondiv {w k p : ℕ} [Fact p.Prime] (big : 2 < p)
    (kp : p ≤ k) (lp : k + p ≤ w) (wp : w < 3*p) :
    ¬ p ∣ w.choose k := by
  have prime : p.Prime := Fact.out
  have dw : w / p = 2 := Nat.div_eq_of_lt_le (by omega) wp
  have dk : k / p = 1 := Nat.div_eq_of_lt_le (by omega) (by omega)
  have le : k % p ≤ w % p := by
    rw [Nat.mod_eq_sub_mul_div, Nat.mod_eq_sub_mul_div (x := w), dk, dw]
    omega
  have luc := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := w) (k := k) (p := p)
  rw [dw, dk, choose_one_right] at luc
  intro h
  have eq := luc.symm.trans (Nat.modEq_zero_iff_dvd.mpr h)
  rcases prime.dvd_mul.mp (Nat.modEq_zero_iff_dvd.mp eq) with bad | bad
  · have dvd : p ∣ (w%p)! := by
      rw [← Nat.choose_mul_factorial_mul_factorial le]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left bad _) _
    exact (Nat.not_le.mpr (Nat.mod_lt w prime.pos)) (prime.dvd_factorial.mp dvd)
  · exact (Nat.not_le.mpr big) (Nat.le_of_dvd (by decide) bad)

theorem fixed {w k p : ℕ} [Fact p.Prime] (big : 2 < p)
    (kp : p ≤ k) (lp : k + p ≤ w) (wp : w < 3*p)
    {G : Type*} [Group G] (pg : IsPGroup p G)
    (F : Type*) [Finite F] [MulAction G F] (card : Nat.card F = w.choose k) :
    (MulAction.fixedPoints G F).Nonempty := by
  apply pg.nonempty_fixed_point_of_prime_not_dvd_card
  rw [card]
  exact nondiv big kp lp wp

private theorem lower {a p : ℕ} (pa : p ≤ a) (d : ℕ) :
    a ! * p^d ≤ (a+d)! := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [pow_succ, ← mul_assoc, ← Nat.add_assoc, factorial_succ, mul_comm (a + d + 1)]
    exact Nat.mul_le_mul ih (by omega)

private theorem upper (a d w : ℕ) (le : a+d ≤ w) :
    (a+d)! ≤ a ! * w^d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [pow_succ, ← mul_assoc, ← Nat.add_assoc, factorial_succ, mul_comm (a + d + 1)]
    exact Nat.mul_le_mul (ih (by omega)) le

/-- The exceptional vertices must account for every edge outside the
large complete class. Use twice the edge count to avoid division. -/
theorem deficit {a k w p u : ℕ} (pa : p ≤ a) (ak : a ≤ k)
    (large : 4 ≤ p) (small : 4*w ≤ 9*p)
    (edges : k*(k-1) ≤ a*(a-1)+2*w*u) : k-a ≤ 3*u := by
  have e : (k-a)*(k+a-1) ≤ 2*w*u := by
    have ka : (k-a)+a = k := by omega
    have a1 : a-1+1 = a := by omega
    have k1 : k-1+1 = k := by omega
    have s : k+a-1+1 = k+a := by omega
    nlinarith [congrArg (fun n => n * (k+a-1)) ka,
      congrArg (fun n => n * a) s, congrArg (fun n => n * k) s,
      congrArg (fun n => n * a) a1, congrArg (fun n => n * k) k1]
  apply Nat.le_of_mul_le_mul_right _ (show 0 < k+a-1 by omega)
  have h : 2*w ≤ 3*(k+a-1) := by omega
  exact e.trans (by nlinarith [Nat.mul_le_mul_right u h])

theorem too_many_labels {a b k l w p u : ℕ}
    (tot : a+b+u = w) (host : k+l = w) (pa : p ≤ a) (pb : p ≤ b)
    (ak : a ≤ k) (gap : k-a ≤ 3*u) (few : 27*u < p)
    (small : w ≤ 3*p) (pos : 0 < u) :
    a ! * b ! * u ! < k ! * l ! := by
  let d := k-a
  have ak' : a+d = k := by unfold d; omega
  have bl : b+u = l+d := by omega
  have apos := lower pa d
  rw [ak'] at apos
  have bpos := lower pb u
  rw [bl] at bpos
  have bound := bpos.trans (upper l d w (by omega))
  have core : w^d * u ! < p^(d+u) := by
    calc
      w^d * u ! ≤ (3*p)^d * u^u := Nat.mul_le_mul
        (Nat.pow_le_pow_left small _) (factorial_le_pow _)
      _ = p^d * (3^d * u^u) := by rw [mul_pow]; ring
      _ ≤ p^d * (3^(3*u) * u^u) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
        (Nat.pow_le_pow_right (by decide : 0 < 3) gap))
      _ = p^d * (27*u)^u := by rw [pow_mul, mul_pow]; rfl
      _ < p^(d+u) := by
        rw [pow_add]
        exact (Nat.mul_lt_mul_left (pow_pos (show 0 < p by omega) _)).mpr
          (Nat.pow_lt_pow_left few (by omega))
  apply Nat.lt_of_mul_lt_mul_right (a := p^(d+u))
  calc
    a ! * b ! * u ! * p^(d+u) = (a ! * p^d) * (b ! * p^u) * u ! := by
      rw [pow_add]; ring
    _ ≤ k ! * (l ! * w^d) * u ! := Nat.mul_le_mul_right _ (Nat.mul_le_mul apos bound)
    _ = k ! * l ! * (w^d * u !) := by ring
    _ < k ! * l ! * p^(d+u) := (Nat.mul_lt_mul_left
      (Nat.mul_pos (factorial_pos _) (factorial_pos _))).mpr core

#print axioms nondiv
#print axioms fixed
#print axioms deficit
#print axioms too_many_labels
end FirstLayer
