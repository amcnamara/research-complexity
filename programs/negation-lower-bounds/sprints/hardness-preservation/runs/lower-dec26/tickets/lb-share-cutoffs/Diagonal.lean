import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PinDiagonal

/-- Units here include the binomial multiplicities. Use adjacent columns
a and a+1. The four components are count, graph moment and the two
required tree incidence sums. -/
theorem pivot (j a d m y : ℚ) (sum : y = j*d - m) :
    let u := (a+1)*d - m
    let v := m - a*d
    u+v = d ∧ a*u + (a+1)*v = m ∧ y - (j-a)*u = (j-a-1)*v := by
  dsimp
  rw [sum]
  constructor
  · ring
  constructor <;> ring

/-- In columns zero and one, the prescribed moment m has a factor Q.
Only the second column needs the binomial factor Q. -/
theorem exact_end (j q d m y : ℤ) (sum : y = j*d - m) (dvd : q ∣ m) :
    ∃ u v x z : ℤ, u+q*v = d ∧ q*v = m ∧ x + q*z = y ∧
      x = j*u ∧ z = (j-1)*v := by
  obtain ⟨v, rfl⟩ := dvd
  refine ⟨d-q*v, v, y-q*((j-1)*v), (j-1)*v, ?_, rfl, ?_, ?_, rfl⟩
  · ring
  · ring
  · rw [sum]
    ring

/-- Put equal probability p on the two off-diagonal pairs of colors.
Both marginals are unchanged. -/
theorem adjacent_pair (a b p : ℚ) (ha : p ≤ a) (hb : p ≤ b) (hp : 0 ≤ p) :
    0 ≤ p ∧ 0 ≤ a-p ∧ 0 ≤ b-p ∧
    (a-p)+p = a ∧ p+(b-p) = b ∧
    (a-p) + p + p + (b-p) = a+b := by
  refine ⟨hp, ?_⟩
  constructor
  · exact sub_nonneg.mpr ha
  constructor
  · exact sub_nonneg.mpr hb
  constructor
  · ring
  constructor <;> ring

/-- An integer threshold change between s and s+1 changes one column. -/
theorem one_column (t s : ℕ) :
    (if s ≤ t then (1 : ℤ) else 0) - (if s+1 ≤ t then 1 else 0)
      = if s = t then 1 else 0 := by
  split_ifs <;> omega

#print axioms pivot
#print axioms exact_end
#print axioms adjacent_pair
#print axioms one_column

end PinDiagonal
