import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.GCongr
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two modular counts, simultaneous divisibility and the final
comparison of the two changes in leading powers. -/
namespace TwoScales

private lemma sqFour (x : ℕ) : x^2 % 4 = x % 2 := by
  rw [Nat.pow_mod]
  have := Nat.mod_lt x (by decide : 0 < 4)
  interval_cases h : x % 4 <;> simp <;> omega

/-- This lemma uses the fact that there are only three terms. -/
theorem threeSquares (a x y z : ℕ)
    (h : 4^a ∣ x^2 + y^2 + z^2) : 2^a ∣ x ∧ 2^a ∣ y ∧ 2^a ∣ z := by
  induction a generalizing x y z with
  | zero => simp
  | succ a ih =>
    rw [pow_succ, mul_comm] at h
    have small := Nat.mod_eq_zero_of_dvd (dvd_trans (dvd_mul_right 4 (4^a)) h)
    rw [Nat.add_mod, Nat.add_mod (x^2) (y^2), sqFour, sqFour, sqFour] at small
    obtain ⟨u, rfl⟩ := Nat.dvd_of_mod_eq_zero (by omega : x % 2 = 0)
    obtain ⟨v, rfl⟩ := Nat.dvd_of_mod_eq_zero (by omega : y % 2 = 0)
    obtain ⟨w, rfl⟩ := Nat.dvd_of_mod_eq_zero (by omega : z % 2 = 0)
    rw [show (2*u)^2+(2*v)^2+(2*w)^2 = 4*(u^2+v^2+w^2) by ring] at h
    obtain ⟨hu,hv,hw⟩ := ih u v w (Nat.dvd_of_mul_dvd_mul_left (by decide) h)
    rw [pow_succ, mul_comm]
    exact ⟨Nat.mul_dvd_mul_left _ hu, Nat.mul_dvd_mul_left _ hv, Nat.mul_dvd_mul_left _ hw⟩

theorem fineDivisibility {d a x y z H : ℕ} (hd : 0 < d) (ha : 2^a ∣ H)
    (eq : x^(2*d)+y^(2*d)+z^(2*d) = H^(2*d)) :
    2^a ∣ x ∧ 2^a ∣ y ∧ 2^a ∣ z := by
  have h : 4^(a*d) ∣ (x^d)^2 + (y^d)^2 + (z^d)^2 := by
    rw [← Nat.pow_mul', ← Nat.pow_mul', ← Nat.pow_mul', eq]
    rw [show (4:ℕ) = 2^2 by decide, ← pow_mul, show 2*(a*d) = a*(2*d) by ring, pow_mul]
    exact pow_dvd_pow_of_dvd ha _
  have all := threeSquares _ _ _ _ h
  rw [Nat.pow_mul, Nat.pow_dvd_pow_iff hd.ne', Nat.pow_dvd_pow_iff hd.ne',
      Nat.pow_dvd_pow_iff hd.ne'] at all
  exact all

private lemma sqThree (x : ℕ) : x^2 % 3 = if x%3 = 0 then 0 else 1 := by
  rw [Nat.pow_mod]
  have := Nat.mod_lt x (by decide : 0 < 3)
  interval_cases x % 3 <;> decide

theorem atMostOne {d x y z H : ℕ} (hd : 0 < d) (hH : ¬3 ∣ H)
    (eq : x^(2*d)+y^(2*d)+z^(2*d) = H^(2*d)) (hx : ¬3 ∣ x) :
    3 ∣ y ∧ 3 ∣ z := by
  have nz (u : ℕ) : (u^d % 3 = 0) ↔ 3 ∣ u :=
    Nat.dvd_iff_mod_eq_zero.symm.trans ⟨Nat.prime_three.dvd_of_dvd_pow,
      fun h => dvd_pow h hd.ne'⟩
  have e := congrArg (fun r => r%3) eq
  simp only [Nat.pow_mul' _ 2 d] at e
  rw [Nat.add_mod, Nat.add_mod ((x^d)^2) ((y^d)^2)] at e
  simp only [sqThree, nz, if_neg hx, if_neg hH] at e
  split_ifs at e <;> first | exact ⟨by assumption, by assumption⟩ | contradiction

/-- Two-sided bounds for an integer difference of powers. -/
private lemma change (x z k : ℕ) :
    x^(k+1)+(k+1)*z*x^k ≤ (x+z)^(k+1) ∧
    (x+z)^(k+1) ≤ x^(k+1)+(k+1)*z*(x+z)^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    constructor
    · calc
        x^(k+1+1)+(k+1+1)*z*x^(k+1)
            = (x^(k+1)+(k+1)*z*x^k)*x + x^(k+1)*z := by ring
        _ ≤ (x+z)^(k+1)*x + (x+z)^(k+1)*z := Nat.add_le_add
          (Nat.mul_le_mul_right _ ih.1)
          (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (Nat.le_add_right _ _) _))
        _ = (x+z)^(k+1+1) := by ring
    · calc
        (x+z)^(k+1+1) = (x+z)^(k+1)*(x+z) := pow_succ _ _
        _ ≤ (x^(k+1)+(k+1)*z*(x+z)^k)*(x+z) := Nat.mul_le_mul_right _ ih.2
        _ = x^(k+1+1) + x^(k+1)*z + (k+1)*z*(x+z)^(k+1) := by ring
        _ ≤ x^(k+1+1) + (x+z)^(k+1)*z + (k+1)*z*(x+z)^(k+1) := by
          gcongr
          exact Nat.le_add_right _ _
        _ = x^(k+1+1)+(k+1+1)*z*(x+z)^(k+1) := by ring

/-- The bottom of a short interval is close in kth power to its top. -/
theorem closePower {x z k : ℕ} (h : 16*k*z ≤ x+z) :
    15*(x+z)^k ≤ 16*x^k := by
  cases k with
  | zero => simp
  | succ k =>
    have a := (change x z k).2
    have b := Nat.mul_le_mul_right ((x+z)^k) h
    have e : (x+z)^(k+1) = (x+z)*(x+z)^k := by ring
    linarith only [a, b, e]

/-- Compare the change on each side after all fixed terms cancel. -/
theorem compareChanges {k H u A B q R S : ℕ} (hq : 0 < q)
    (u0 : 0 < u+B*q) (scale : R = S*(u+B*q))
    (hcap : H+A*q ≤ R) (hH : 15*R^k ≤ 16*H^k)
    (hu : 15*(u+B*q)^k ≤ 16*u^k)
    (eq : (H+A*q)^(k+1) + u^(k+1) = (u+B*q)^(k+1) + H^(k+1)) :
    15*A*S^k ≤ 16*B ∧ 15*B ≤ 16*A*S^k := by
  obtain ⟨h1,h2⟩ := change H (A*q) k
  obtain ⟨u1,u2⟩ := change u (B*q) k
  have l : A*H^k ≤ B*(u+B*q)^k := by
    apply Nat.le_of_mul_le_mul_left (c := (k+1)*q) _ (by positivity)
    linarith only [h1, u2, eq]
  have r : B*u^k ≤ A*R^k := by
    have b : B*u^k ≤ A*(H+A*q)^k := by
      apply Nat.le_of_mul_le_mul_left (c := (k+1)*q) _ (by positivity)
      linarith only [u1, h2, eq]
    exact le_trans b (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hcap _))
  rw [scale, mul_pow] at hH r
  constructor
  · apply Nat.le_of_mul_le_mul_right (c := (u+B*q)^k) _ (by positivity)
    linarith only [Nat.mul_le_mul_left A hH, l]
  · apply Nat.le_of_mul_le_mul_right (c := (u+B*q)^k) _ (by positivity)
    linarith only [Nat.mul_le_mul_left B hu, r]

/-- The comparison forces a forbidden integral relation among lengths. -/
theorem forbiddenScale {k e m o e' A B : ℕ}
    (lengths : o+2*e'+2 = 2*e+2*m+3)
    (lo : 3*2^m ≤ 2*A) (hi : 4*A ≤ 7*2^m)
    (b1 : 2^e' ≤ B) (b2 : B < 2^(e'+1))
    (left : 15*A*(2^o)^k ≤ 16*B) (right : 15*B ≤ 16*A*(2^o)^k) :
    2*k+1 ∣ 2*e+1 := by
  have comp : 2^(m+o*k) ≤ B ∧ B < 2^(m+o*k+1) := by
    have a := Nat.mul_le_mul_right ((2^o)^k) lo
    have b := Nat.mul_le_mul_right ((2^o)^k) hi
    rw [pow_succ, pow_add, pow_mul]
    constructor
    · linarith only [a, left]
    · have pos : 0 < 2^m * (2^o)^k := by positivity
      linarith only [b, right, pos]
  have ex : e' = m+o*k := by
    rcases lt_trichotomy e' (m+o*k) with h | h | h
    · have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : e'+1 ≤ m+o*k)
      omega
    · exact h
    · have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : m+o*k+1 ≤ e')
      omega
  refine ⟨o, ?_⟩
  rw [ex] at lengths
  linarith only [lengths]

#print axioms threeSquares
#print axioms fineDivisibility
#print axioms atMostOne
#print axioms closePower
#print axioms compareChanges
#print axioms forbiddenScale
end TwoScales
