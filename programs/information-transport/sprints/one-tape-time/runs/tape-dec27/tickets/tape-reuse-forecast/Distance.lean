import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace GridForecast
open Finset
variable {k : ℕ}

def forecast (u : Fin k → Bool → ℕ) (i : Fin k) : Bool :=
  decide (u i true < u i false)

/-- N = p W, u counts long incidences by target, scaled by W.
    v is the selected split target count scaled by W and m the
    internal motion. The disjunction is the fine heavy case or the
    summed light estimate from all coarse offsets. -/
theorem distanceCost (N : ℕ) (b : Fin k → Bool)
    (u : Fin k → Bool → ℕ) (v m : Fin k → ℕ)
    (bill : ∀ i, N ≤ 10754 * v i ∨
      (u i (b i) ≤ v i ∧
        5376 * N ≤ 448 * (5376 * (u i false + u i true) + 6 * N + m i))) :
    (univ.filter fun i => b i ≠ forecast u i).card * N ≤
      10754 * ((∑ i, v i) + ∑ i, m i) := by
  have point (i : Fin k) :
      (if b i ≠ forecast u i then N else 0) ≤ 10754 * (v i + m i) := by
    split
    · rename_i ne
      rcases bill i with h | ⟨hs, hl⟩
      · omega
      · unfold forecast at ne
        cases e : b i <;> simp [e] at ne hs <;> omega
    · exact Nat.zero_le _
  have total := sum_le_sum (s := univ) (fun i _ => point i)
  rw [← sum_filter, sum_const, nsmul_eq_mul, ← mul_sum, sum_add_distrib] at total
  exact total

/-- No record of the predictor is needed on a low-motion path with
    few selected splits. The entire class fits inside the near event. -/
theorem nearOfSmall (N d : ℕ) (b : Fin k → Bool)
    (u : Fin k → Bool → ℕ) (v m : Fin k → ℕ)
    (bill : ∀ i, N ≤ 10754 * v i ∨
      (u i (b i) ≤ v i ∧
        5376 * N ≤ 448 * (5376 * (u i false + u i true) + 6 * N + m i)))
    (motion : 21508 * (∑ i, m i) ≤ d * N)
    (splits : 21508 * (∑ i, v i) < d * N) :
    (univ.filter fun i => b i ≠ forecast u i).card < d := by
  have h := distanceCost N b u v m bill
  exact Nat.lt_of_mul_lt_mul_right (show
    (univ.filter fun i => b i ≠ forecast u i).card * N < d * N by omega)

#print axioms nearOfSmall
end GridForecast
