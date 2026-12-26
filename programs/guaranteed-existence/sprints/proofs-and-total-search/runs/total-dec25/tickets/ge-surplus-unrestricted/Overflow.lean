import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FirstOverflow

/-- In either orientation a and b test misses on the two sides. -/
theorem split {R : Type*} [CommRing R] (a b : R) :
    a + b - a*b + (1-a)*(1-b) = 1 := by ring

theorem leaf {R : Type*} [CommRing R] (x y : R) :
    (1-x) + x*(1-y) + x*y = 1 := by ring

/-- Charging a single miss on each of k+1 rows. -/
theorem single (k b : ℕ) (hk : 1 ≤ k) (hb : 2*b ≤ k+1) :
    2*((k+1)*b) ≤ k*k+3*k ∧ 2*(k*b+k) ≤ k*k+3*k := by
  constructor <;> nlinarith

/-- At most b exclusions on side a and a on side b. -/
theorem both (k a b : ℕ) (hk : 1 ≤ k) (hab : a+b = k+1) :
    2*(a*b+b*a) ≤ k*k+3*k := by
  have h : 4*(a*b) ≤ (a+b)^2 := by
    rcases le_total a b with h|h
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
      nlinarith
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
      nlinarith
  rw [hab] at h
  nlinarith

theorem degree (k j localCost childCost : ℕ) (hk : 2 ≤ k) (hj : 2*j ≤ k+1)
    (hc : 2*localCost ≤ k*k+3*k) (hi : 3*childCost ≤ 2*j*j+24*j) :
    3*(localCost+childCost) ≤ 2*k*k+24*k := by
  nlinarith [Nat.mul_le_mul hj hj]

#print axioms split
#print axioms leaf
#print axioms single
#print axioms both
#print axioms degree
end FirstOverflow
