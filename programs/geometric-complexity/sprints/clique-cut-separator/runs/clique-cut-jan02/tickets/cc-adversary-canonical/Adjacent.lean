import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CanonicalAdjacent

/-- Exact cancellation on the inactive cut and the full rise on
    the active one. c is 1 / choose S 2, l is 1 / (S - 1). -/
theorem toggle (K S d c l u : ℝ) (hs : S ≠ 0)
    (hc : S*c = 2*l) (hd : S*d = K*(S-2)) :
    d*l*(1-u) + K*(c-l*(1-u)) = K*c*u := by
  apply mul_left_cancel₀ hs
  calc
    _ = (S*d)*l*(1-u)+K*(S*c-S*l*(1-u)) := by ring
    _ = K*(S*c)*u := by rw [hc,hd]; ring
    _ = _ := by ring

/-- Pay all negative unary terms by nonnegative literal products. -/
theorem absorb {ι : Type*} (I : Finset ι) (p l : ι → ℝ) (M H u : ℝ) :
    M * (1-u) * (∑ i ∈ I, l i) + H*u - ∑ i ∈ I, p i*l i =
    (H - ∑ i ∈ I, p i)*u +
      ∑ i ∈ I, ((M-p i)*(1-u)*l i + p i*u*(1-l i)) := by
  calc
    _ = (H - ∑ i ∈ I, p i)*u + ∑ i ∈ I, (M*(1-u)*l i + p i*u - p i*l i) := by
      rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul]
      ring
    _ = _ := by
      congr 1
      exact sum_congr rfl (fun i _ => by ring)

/-- The bad secondary column has just the prescribed negative cut. -/
theorem isolated (v c gap : ℝ) (hc : 0 < c) (hg : c < gap)
    (hv : v = 0 ∨ gap ≤ v) :
    (v-c < 0 ↔ v = 0) ∧ 0 < v+c := by
  rcases hv with rfl | hv
  · constructor
    · simp [hc]
    · linarith
  · constructor
    · constructor <;> intro <;> linarith
    · linarith

/-- The off-block entries require only distances and a table of
    nonnegative constants, independent of the inherited factors. -/
theorem pad (H c a d : ℝ) (hc : 0 < c) (ha : a ≤ 1) (hd : 1 ≤ d) :
    0 ≤ d-a ∧ c*H+d-a = c*H+(d-a) ∧ c*(H-a/c) = c*H-a := by
  refine ⟨by linarith, by ring, ?_⟩
  rw [mul_sub, mul_div_cancel₀ _ hc.ne']

#print axioms toggle
#print axioms absorb
#print axioms isolated
#print axioms pad
end CanonicalAdjacent
