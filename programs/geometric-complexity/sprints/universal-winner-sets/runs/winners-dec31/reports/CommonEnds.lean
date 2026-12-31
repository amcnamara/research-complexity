import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace CommonEnds

/-- Split an oriented reserve between an eligible and an unused copy. -/
theorem reserve (z y x a b p : ℝ) :
    z*x*a*((1-b)*(1-y*p)) + (1-z)*x*a*(1-b)
      = x*a*(1-b)-z*y*p*x*a*(1-b) := by ring

/-- Four signed changes replace exactly the share of the old pivot. -/
theorem cell (z y x a b p : ℝ) :
    z*a*(y*(1-b)*p) + z*(1-x)*(1-a)*(y*(1-b)*p)
    + z*(1-x)*(y*b*p) - z*y*p*x*a*(1-b)
      = z*y*p*(1-x) := by ring

theorem probe (x a b : ℝ) (hx : x = 0) (ha : a = 1) (hb : b = 0) :
    a*(1-b) = 1 ∧ (1-x)*(1-a)*(1-b) = 0 ∧ (1-x)*b = 0 ∧ x*a*(1-b) = 0 := by
  simp [hx, ha, hb]

/-- An independent list of kernel vectors has many ordered bases. -/
theorem next_choices (k i : ℕ) (hi : i < k) : 2^(k-1) ≤ 2^k - 2^i := by
  have hpow : 2^i ≤ 2^(k-1) := Nat.pow_le_pow_right (by decide) (by omega)
  have h2 : (2 : ℕ)^k = 2^(k-1)*2 := by
    calc
      _ = (2 : ℕ)^(k-1+1) := by congr 1; omega
      _ = _ := pow_succ _ _
  omega

/-- Floor guard for simultaneous subspace avoidance. -/
theorem exponent (d n m e k : ℕ) (hm : n+e ≤ m+k)
    (hk : d < k*(e-1)) : d+n*k < m*k + k*(k-1) := by
  have he : 1 ≤ e := by
    by_contra! he
    have h : e-1 = 0 := by omega
    simp [h] at hk
  have hp : 1 ≤ k := by
    by_contra! hp
    have h : k = 0 := by omega
    simp [h] at hk
  have h1 := Nat.mul_le_mul_right k hm
  rw [Nat.mul_sub_left_distrib, mul_one] at hk
  rw [Nat.mul_sub_left_distrib, mul_one]
  have h2 : k ≤ k*e := Nat.le_mul_of_pos_right k he
  have h3 : k ≤ k*k := Nat.le_mul_of_pos_right k hp
  rw [Nat.add_mul, Nat.add_mul, Nat.mul_comm e] at h1
  omega

#print axioms reserve
#print axioms cell
#print axioms probe
#print axioms next_choices
#print axioms exponent
end CommonEnds
