import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Tactic.Linarith

namespace GroupThreshold

/- Once the minimizing components are assigned to a single actual
certificate, payoff per literal is bounded by an endpoint ratio. -/
theorem oneCertificate (f : ℕ → ℝ) (cap : ℝ) (nonneg : 0 ≤ cap)
    (sizes : List ℕ) (k : ℕ) (budget : sizes.sum ≤ k)
    (rate : ∀ d ≤ k, f d ≤ (d : ℝ)*cap) :
    (sizes.map f).sum ≤ (k : ℝ)*cap := by
  apply le_trans _ (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr budget) nonneg)
  induction sizes with
  | nil => simp
  | cons d ds ih =>
    simp only [List.sum_cons] at budget
    simp only [List.map_cons, List.sum_cons, Nat.cast_add, add_mul]
    exact add_le_add (rate d (by omega)) (ih (by omega))

theorem projected (lo high a b : ℝ)
    (h1 : lo ≤ a) (h2 : a ≤ b) (h3 : b ≤ high) :
    |b-a| ≤ high-lo := by
  rw [abs_of_nonneg (sub_nonneg.mpr h2)]
  linarith

theorem thin (mass price paid : ℝ)
    (covers : 1 ≤ price*mass) (more : mass ≤ paid) (pos : 0 ≤ price) :
    1 ≤ price*paid := by
  exact le_trans covers (mul_le_mul_of_nonneg_left more pos)

/- A second-moment bound without assuming independent outcomes
of all the trials. On a miss the squared deviation is mean^2. -/
theorem misses (failure mean : ℝ)
    (big : 7 ≤ mean) (variance : failure*mean*mean ≤ mean) :
    failure ≤ 1/7 := by
  have p : 0 < mean := by linarith
  have h : failure*mean ≤ 1 :=
    le_of_mul_le_mul_right (by simpa using variance : failure*mean*mean ≤ 1*mean) p
  by_contra! j
  linarith [mul_le_mul_of_nonneg_left big (show 0 ≤ failure by linarith)]

theorem falseAlarm (groups trials low err : ℝ)
    (ideal : groups*trials*low ≤ 9/64) (loss : groups*trials*err ≤ 1/8) :
    groups*trials*(low+err) ≤ 1/3 := by
  rw [mul_add]
  linarith

#print axioms oneCertificate
#print axioms projected
#print axioms thin
#print axioms misses
#print axioms falseAlarm
end GroupThreshold
