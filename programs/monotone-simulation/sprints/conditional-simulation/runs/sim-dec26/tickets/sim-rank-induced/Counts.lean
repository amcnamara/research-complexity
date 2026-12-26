import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Induced
open Finset

private theorem twice (n : ℕ) :
    2 * (∑ i ∈ range n, (i : ℤ)) = (n : ℤ) * (n-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih, Nat.cast_succ]
    ring

/-- Equation (4), doubled to avoid division. -/
theorem cancel (d p : ℕ) (r : ℤ) (hp : p < d) :
    2 * ((∑ q ∈ range d, |(p : ℤ) - q|) + (d-p+r)*(1+p+r)) =
      (d : ℤ)*(d-1) + 2*(d+r)*(1+r) := by
  have split : (∑ q ∈ range d, |(p : ℤ) - q|) =
      (∑ q ∈ range p, ((p : ℤ)-q)) + (∑ q ∈ range (d-p), (q : ℤ)) := by
    conv_lhs => rw [← Nat.add_sub_of_le hp.le, sum_range_add]
    congr 1
    · refine sum_congr rfl ?_
      intro q hq
      have h := mem_range.mp hq
      rw [abs_of_nonneg (by omega)]
    · refine sum_congr rfl ?_
      intro q _
      rw [Nat.cast_add, abs_of_nonpos (by omega)]
      ring
  rw [split, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul,
    mul_add, mul_add, mul_sub, twice, twice, Nat.cast_sub hp.le]
  ring

def twiceE (d r : ℤ) : ℤ :=
  let W := d+1+2*r
  (66*d-2)*(66*d-3) +
    8*(2*(50*d-2)*W+W*(W-1)-d*(d-1)-2*(d+r)*(1+r))+8*W^2

theorem increment (d r : ℤ) :
    twiceE d (r+1) - twiceE d r = 2*(800*d-16+24*(d+1+2*r)) := by
  unfold twiceE
  ring

theorem costs (d r b T : ℤ) :
    6*b*17^2 + 3*b*33 + (30*b*17-24*b)+40*b*17 = 2999*b ∧
    50*d*17+33*d+17*(66*d-2+8*(d+1+2*r)-64*d+24*d-6)-24*b*T =
      1461*d+272*r-24*b*T := by constructor <;> ring

/-- Inputs to (9) count edges to unchanged common vertices.
The conclusion splits the extra edges between two future common
vertices and their mutual pair, respecting the old degree budgets. -/
theorem places (d D l p q : ℕ) (large : 24 ≤ d) (cap : D ≤ 93*d)
    (size : l+1 ≤ D) (lo : q ≤ l) (hi : l ≤ q + (27*d+1))
    (gain : 96*d ≤ p+3) (miss : p+2*(16*d-1) ≤ 3*l+3) :
    q ≤ p ∧ p-q ≤ 2*l+3 ∧ p-q ≤ 2*(D-2) ∧
    ∃ a b e : ℕ, a ≤ l+1 ∧ b ≤ l+1 ∧ e ≤ 1 ∧ a+e+1 ≤ D ∧ b+e+1 ≤ D ∧
      a+b+e = p-q := by
  refine ⟨by omega, by omega, by omega, ?_⟩
  by_cases h : p-q ≤ 2*(l+1)
  · exact ⟨(p-q)/2, (p-q+1)/2, 0, by omega⟩
  · exact ⟨l+1, l+1, 1, by omega⟩

/-- The missing helper to remainder incidences imply the aggregate
hypothesis of Balance.cap. Here M counts edges, not incidences. -/
theorem avg (d D l M : ℕ) (large : 24 ≤ d) (cap : D ≤ 93*d)
    (size : l+1 ≤ D) (density : 2*M + 2*(19*d)*(16*d-1) ≤ l*(l+1)) :
    2*M ≤ (l+1)*(D-4) := by
  have h' : 8 ≤ 16*d-1 := by omega
  have h'' := Nat.mul_le_mul_left (2*(19*d)) h'
  have slack : 3*(l+1) ≤ 2*(19*d)*(16*d-1) := by omega
  have bd : l ≤ (D-4)+3 := by omega
  nlinarith [Nat.mul_le_mul_right (l+1) bd]

#print axioms cancel
#print axioms increment
#print axioms costs
#print axioms places
#print axioms avg

end Induced
