import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AvailableSlots
open Finset

/-- A threshold at half the unit root mean square. The second premise
is Cauchy-Schwarz on the tail with the fourth moment at most nine. -/
theorem smallBall (p h : ℝ) (tail : 1 ≤ 1/4 + h) (moment : h^2 ≤ 9*p) :
    1/16 ≤ p := by
  nlinarith [sq_nonneg (h - 3/4)]

/-- The binomial atom just below the threshold has mass at most three
times the first atom in the cap. -/
theorem cap (a prior target : ℝ) (prev : target < prior)
    (adjacent : prior - a ≤ 3*a) : target/4 < a := by linarith

/-- After all erasures there are still enough readings of size 1/4. -/
theorem survive (n good erased left q : ℝ) (h : n/32 ≤ good)
    (he : erased ≤ n/64) (hl : good - erased ≤ left)
    (hq : left/16 ≤ q) : n/1024 ≤ q := by linarith

/-- A common dual frame reconstructs a coordinate of the normalized
identity in the mixed moment calculation. -/
theorem frame {I : Type*} (s : Finset I) (d u : I → ℝ)
    (w z : ℝ) (hw : w ≠ 0) (id : ∑ i ∈ s, d i * u i = z) :
    ∑ i ∈ s, ((d i / w)/4) * (w * u i) = z/4 := by
  rw [← id, div_eq_mul_inv (∑ i ∈ s, d i * u i), sum_mul]
  refine sum_congr rfl fun i _ => ?_
  have h := div_mul_cancel₀ (d i) hw
  calc
    _ = ((d i / w)*w)*u i/4 := by ring
    _ = _ := by rw [h, div_eq_mul_inv]

/-- Combine a bound for the trace of the inverse with Cauchy-Schwarz. -/
theorem dualBudget (n d e l : ℝ) (hd : 0 ≤ d)
    (cs : l^2 ≤ n*e) (ht : n*e ≤ 1024*d^2) :
    l ≤ 32*d := by
  by_contra! h
  have h2 := mul_self_lt_mul_self (show 0 ≤ 32*d by linarith) h
  linarith

/-- A lifted local cell realizes the exact mixed direction when the
binary variable is specified. -/
theorem cell (x y q : ℝ) (hq : q = 0 ∨ q = 1) :
    (x-q)*y = (1-q)*x*y - q*(1-x)*y := by
  rcases hq with h | h <;> rw [h] <;> ring

/-- Multiplication by a high parity leaves the atom support intact. -/
theorem support (a t : ℝ) (h : t = -1 ∨ t = 1) :
    a*(1+t/2) = 0 ↔ a = 0 := by
  rcases h with h | h <;> rw [h] <;> constructor <;> intro hx <;> linarith

/-- The private parity coefficient is 1/8 for the perturbed cell and
zero for every other column. -/
theorem isolate {I : Type*} [DecidableEq I] (s : Finset I) (j : I) (a : I → ℝ)
    (hj : j ∈ s)
    (col : ∑ i ∈ s, a i * (if j = i then (1:ℝ)/8 else 0) = 0) :
    a j = 0 := by
  simp only [mul_ite, mul_zero, sum_ite_eq_of_mem s j _ hj] at col
  linarith

end AvailableSlots
