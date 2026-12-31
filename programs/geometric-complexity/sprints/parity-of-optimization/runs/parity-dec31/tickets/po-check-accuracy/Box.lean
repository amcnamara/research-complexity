import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A second-price check. Bound support excess directly, without
assembling a chosen family of chord displacements. -/

namespace SecondPrice
open Finset

/-- Heights are directed coordinate differences to the two endpoints
at the strictly next grid price. They are distinct integers. -/
theorem far_end (j k : ℤ) (g h t : ℝ) (step : 0 < t) (diff : j ≠ k)
    (old₁ : g ≤ 0) (old₂ : h ≤ 0)
    (new₁ : 0 ≤ g + t*j) (new₂ : 0 ≤ h + t*k) :
    1 ≤ (j : ℝ) ∨ 1 ≤ (k : ℝ) := by
  have pj : 0 ≤ (j : ℝ) :=
    nonneg_of_mul_nonneg_right (by linarith : 0 ≤ t*j) step
  have pk : 0 ≤ (k : ℝ) :=
    nonneg_of_mul_nonneg_right (by linarith : 0 ≤ t*k) step
  have u : 0 ≤ j := by exact_mod_cast pj
  have v : 0 ≤ k := by exact_mod_cast pk
  have : 1 ≤ j ∨ 1 ≤ k := by omega
  exact_mod_cast this

/-- A is the signed pivot price of the second test. d is the
remaining price coordinate after subtracting A times the normalized
original price. S is the excess over the original chosen vertex. -/
theorem pair_excess (A d δ t h g S : ℝ)
    (height : 1 ≤ h) (mesh : t ≤ δ) (old : g ≤ 0) (next : 0 ≤ g + t*h)
    (self : 0 ≤ S) (witness : A*g + |d| * h ≤ S) :
    |d| - max A 0 * δ ≤ S := by
  have hp : 0 ≤ h := by linarith
  have size : 0 ≤ g + δ*h := by linarith [mul_le_mul_of_nonneg_right mesh hp]
  rcases le_total 0 A with pos | neg
  · rw [max_eq_left pos]
    by_cases small : |d| ≤ A*δ
    · linarith
    · have nonneg : 0 ≤ |d| - A*δ := by linarith
      have first := mul_nonneg pos size
      have second := mul_le_mul_of_nonneg_left height nonneg
      linarith
  · rw [max_eq_right neg]
    linarith [mul_nonneg_of_nonpos_of_nonpos neg old,
      mul_le_mul_of_nonneg_left height (abs_nonneg d)]

/-- In an actual pair chart the second-price displacement has
exactly the form used above. -/
theorem change_price (s a v y z r i : ℝ)
    (unit : s*s = 1) (dir : a*a = 1)
    (orient : (z - s*y*v)*a = |z - s*y*v|) :
    y*r + z*i = (s*y)*(s*r + v*i) + |z - s*y*v| * (a*i) := by
  rw [← orient]
  calc
    _ = (s*s)*y*r + (s*y*v)*i + (z - s*y*v)*(a*a)*i := by rw [unit,dir]; ring
    _ = _ := by ring

/-- Pivot support can absorb either tilt. The negative case
requires the full reserve at the opposite end of the segment. -/
theorem pivot (X G A t eps n : ℝ) (credit : X ≤ G + max A 0 * eps)
    (room : -2*n ≤ t) (side : t ≤ -eps) :
    X + A*t ≤ G + 2*n*max (-A) 0 := by
  rcases le_total 0 A with ha | ha
  · rw [max_eq_left ha] at credit
    rw [max_eq_right (by linarith : -A ≤ 0)]
    linarith [mul_le_mul_of_nonneg_left side ha]
  · rw [max_eq_right ha] at credit
    rw [max_eq_left (by linarith : 0 ≤ -A)]
    linarith [mul_le_mul_of_nonpos_right room ha]

/-- I is the set of coordinates other than the pivot. W is the
original normalized price evaluated on u. Both requested bounds
hold at the same second price for every permitted u. -/
theorem both_moves {I : Type*} [Fintype I]
    (d u S : I → ℝ) (A W eps δ n : ℝ)
    (box : ∀ i, |u i| ≤ 1)
    (pairs : ∀ i, |d i| - max A 0 * δ ≤ S i)
    (precision : (Fintype.card I : ℝ)*δ ≤ eps)
    (unit : eps ≤ 1) (size : 1 ≤ n) (lower : -n ≤ W) :
    (W ≤ 0 → (∑ i, d i * u i) + A*(W-eps) ≤ (∑ i, S i) + 2*n*max (-A) 0) ∧
    (W ≤ -eps → (∑ i, d i * u i) + A*W ≤ (∑ i, S i) + 2*n*max (-A) 0) := by
  have credit : (∑ i, d i * u i) ≤ (∑ i, S i) + max A 0 * eps := by
    calc
      _ ≤ ∑ i, (S i + max A 0 * δ) := by
        apply sum_le_sum
        intro i _
        have bound : d i * u i ≤ |d i| := by
          apply (le_abs_self _).trans
          rw [abs_mul]
          simpa using mul_le_mul_of_nonneg_left (box i) (abs_nonneg (d i))
        linarith [pairs i]
      _ = (∑ i, S i) + max A 0 * ((Fintype.card I : ℝ)*δ) := by
        rw [sum_add_distrib]
        simp only [sum_const,card_univ,nsmul_eq_mul]
        ring
      _ ≤ _ := add_le_add le_rfl
        (mul_le_mul_of_nonneg_left precision (le_max_right A 0))
  constructor
  · intro h
    exact pivot _ _ _ _ _ _ credit (by linarith) (by linarith)
  · intro h
    exact pivot _ _ _ _ _ _ credit (by linarith) h

/-- Obstruction to exposing a nonzero direction on a generic
wall. A wire supported on a pair misses a coordinate on which
the apex direction is nonzero. -/
theorem sparse {I : Type*} (x y H : I → ℝ) (i : I) (a : ℝ)
    (miss : x i = y i) (hit : H i ≠ 0)
    (generic : ∀ j, x j - y j = a * H j) : x = y := by
  have zero : a * H i = 0 := by rw [← generic, miss, sub_self]
  have az := (mul_eq_zero.mp zero).resolve_right hit
  funext j
  exact sub_eq_zero.mp (by rw [generic,az,zero_mul])

/-- Counting positive physical gates. A state update has at most
2 J additions for shared powers, 6 J gates for signed folds and
10 gates for the last difference and two comparisons. The coarse
bound even allows N squared pairs. -/
theorem gate_bound (N J : ℕ) :
    2*N^2 + N^2 * (8 + (J+1)*(2*J + 6*J + 10)) ≤ 20*N^2*(J+1)^2 := by
  have h : 0 ≤ 12*N^2*J^2 + 22*N^2*J := Nat.zero_le _
  linarith

#print axioms gate_bound
#print axioms far_end
#print axioms pair_excess
#print axioms change_price
#print axioms pivot
#print axioms both_moves
#print axioms sparse

end SecondPrice
