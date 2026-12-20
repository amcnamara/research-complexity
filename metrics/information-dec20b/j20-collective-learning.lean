import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CollectiveLearning

/-- In units of the centered conditional mean coefficient, the average
product over distinct blocks comes from subtracting the diagonal. -/
theorem offDiagonal (n k q : ℝ) :
    (k-n*q)^2 - (k*(1-q)^2 + (n-k)*q^2) =
    (k-n*q)^2 - n*q*(1-q) - (1-2*q)*(k-n*q) := by ring

/-- Gap after multiplying both moments by n. -/
theorem split (same different gap T err : ℝ)
    (margin : 4*err < gap)
    (a : |same - T| ≤ err)
    (b : |different - (T-gap)| ≤ err) :
    T - gap/2 < same - err ∧ different + err < T - gap/2 := by
  obtain ⟨ha, _⟩ := abs_le.mp a
  obtain ⟨_, hb⟩ := abs_le.mp b
  constructor <;> linarith

#print axioms offDiagonal
#print axioms split
end CollectiveLearning
