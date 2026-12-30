import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Clipped

/-- The one-coordinate conditional expectation contracts L² into L⁴. -/
theorem oneBit (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a^4 + 3*((2*a+b)/3)^4)/4 ≤ ((3*a^2+b^2)/4)^2 := by
  have h : 0 ≤ (a-b)^2 * (71*a^2+14*a*b+23*b^2) := by positivity
  linarith only [show 432*(((3*a^2+b^2)/4)^2 -
      (a^4 + 3*((2*a+b)/3)^4)/4) =
        (a-b)^2 * (71*a^2+14*a*b+23*b^2) by ring, h]

theorem capAdd (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    min 1 (a+b) ≤ min 1 a + min 1 b := by
  have x := min_le_left (1 : ℝ) (a+b)
  have y := min_le_right (1 : ℝ) (a+b)
  rcases le_total (1 : ℝ) a with h | h <;>
    rcases le_total (1 : ℝ) b with k | k <;>
    simp only [min_eq_left, min_eq_right, h, k] <;> linarith

variable {I X : Type*}

theorem capSum (s : Finset I) (v : I → ℝ) (hv : ∀ i, 0 ≤ v i) :
    min 1 (∑ i ∈ s, v i) ≤ ∑ i ∈ s, min 1 (v i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
      rw [Finset.sum_insert hi, Finset.sum_insert hi]
      exact (capAdd _ _ (hv i) (Finset.sum_nonneg (fun j _ => hv j))).trans
        (add_le_add le_rfl ih)

/-- Only the disjoint expectation of the total may be truncated.
    A per-term bound for clipped terms suffices, without a bound
    on disjoint entries or on the number of distinct thresholds. -/
theorem transfer (s : Finset I) (f : I → X → ℝ) (hf : ∀ i x, 0 ≤ f i x)
    (D U : (X → ℝ) →+ ℝ) (hd : Monotone D) (hu : Monotone U)
    (c err : ℝ) (hc : 0 ≤ c)
    (term : ∀ i, c * D (fun x => min 1 (f i x)) ≤
        U (fun x => min 1 (f i x)) + err) :
    c * D (fun x => min 1 ((∑ i ∈ s, f i) x)) ≤
      U (∑ i ∈ s, f i) + s.card * err := by
  let g : I → X → ℝ := fun i x => min 1 (f i x)
  have h : (fun x => min 1 ((∑ i ∈ s, f i) x)) ≤ ∑ i ∈ s, g i := by
    intro x
    simp only [Finset.sum_apply, g]
    exact capSum s (fun i => f i x) (fun i => hf i x)
  apply (mul_le_mul_of_nonneg_left (hd h) hc).trans
  rw [map_sum, map_sum, Finset.mul_sum]
  have z : (∑ i ∈ s, c * D (g i)) ≤ ∑ i ∈ s, (U (f i) + err) :=
    Finset.sum_le_sum fun i _ => (term i).trans
      (add_le_add (hu (show g i ≤ f i from fun x => min_le_right _ _)) le_rfl)
  simpa only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul] using z

#print axioms oneBit
#print axioms capAdd
#print axioms capSum
#print axioms transfer

end Clipped
