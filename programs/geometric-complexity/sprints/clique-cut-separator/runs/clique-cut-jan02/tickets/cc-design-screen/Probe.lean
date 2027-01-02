import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Algebra for screened comparisons. Real masses, no probability rounding. -/
namespace ScreenProbe
open Finset

/-- Half of a group contributes a half singleton rate and pair rate b.
    The full-union cut bounds the first group's residual. -/
theorem halfProbe (loss outside pairs b : ℝ)
    (half : loss + outside / 2 + b*pairs = 0)
    (full : 0 ≤ loss + outside + pairs) :
    loss ≤ (1-2*b)*pairs := by
  linarith

/-- Over the groups other than the one revealed, the sum of losses
    is at least the sum of internal pairs. The common half tests compare
    every ordered pair of distinct groups. A strict factor at two groups
    is enough, even if all the others have factor one. -/
theorem exactRecovery {I : Type*} [Fintype I] [DecidableEq I]
    (loss pairs factor : I → ℝ) (retained : ℝ)
    (hl : ∀ i, 0 ≤ loss i) (hp : ∀ i, 0 ≤ pairs i) (hr : 0 ≤ retained)
    (balance : ∑ i, loss i = retained + ∑ i, pairs i)
    (cap : ∀ i, factor i ≤ 1)
    (compare : ∀ i j, i ≠ j → loss i ≤ factor j * pairs j)
    (big : ∀ i, ∃ j, i ≠ j ∧ factor j < 1) :
    retained = 0 ∧ ∀ i, loss i = 0 ∧ pairs i = 0 := by
  have shrink (j : I) : factor j * pairs j ≤ pairs j := by
    simpa using mul_le_mul_of_nonneg_right (cap j) (hp j)
  have one (j : I) : factor j * pairs j ≤ pairs j := shrink j
  have distinct (i : I) : 1 < Fintype.card I := by
    obtain ⟨j,h,_⟩ := big i
    exact Fintype.one_lt_card_iff.mpr ⟨i,j,h⟩
  have off (i : I) : ∑ j ∈ univ.erase i, loss j ≤
      ∑ j ∈ univ.erase i, factor i * pairs i :=
    sum_le_sum fun j hj => compare j i (mem_erase.mp hj).1
  have totals : (∑ i, ∑ j ∈ univ.erase i, loss j) ≤
      ∑ i, ∑ _j ∈ univ.erase i, factor i * pairs i :=
    sum_le_sum fun i _ => off i
  have erase (i : I) : ∑ j ∈ univ.erase i, loss j = (∑ j, loss j) - loss i := by
    exact eq_sub_of_add_eq (sum_erase_add _ _ (mem_univ i))
  have vanish (j : I) (small : factor j < 1) : pairs j = 0 := by
    by_contra bad
    have lt : factor j * pairs j < pairs j := by
      simpa using mul_lt_mul_of_pos_right small (lt_of_le_of_ne (hp j) (Ne.symm bad))
    have strict : (∑ i, factor i * pairs i) < ∑ i, pairs i :=
      sum_lt_sum (fun i _ => one i) ⟨j, mem_univ _, lt⟩
    have n := distinct j
    have m : 0 < ((Fintype.card I : ℝ) - 1) := by
      have m' : (1 : ℝ) < Fintype.card I := by exact_mod_cast n
      linarith
    simp_rw [erase, sum_const, card_erase_of_mem (mem_univ _), card_univ,
      nsmul_eq_mul, Nat.cast_sub (le_of_lt n), Nat.cast_one] at totals
    rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum] at totals
    have le : (∑ i, factor i * pairs i) < ∑ i, loss i := by linarith
    linarith only [totals, mul_lt_mul_of_pos_left le m]
  have zero (i : I) : loss i = 0 := by
    obtain ⟨j,h,small⟩ := big i
    have hle := compare i j h
    rw [vanish j small, mul_zero] at hle
    exact le_antisymm hle (hl i)
  simp_rw [zero, sum_const_zero] at balance
  have pos : 0 ≤ ∑ i, pairs i := sum_nonneg fun i _ => hp i
  refine ⟨by linarith, fun i => ⟨zero i, ?_⟩⟩
  have h := single_le_sum (f := pairs) (fun j _ => hp j) (mem_univ i)
  linarith [hp i]

/-- A pointwise error bound on every entry but one bounds the last
    entry too when the total defect is prescribed. -/
theorem rectangles {I : Type*} [Fintype I] [DecidableEq I]
    (d : I → ℝ) (err gap : ℝ)
    (low : ∀ i, -err ≤ d i) (mass : ∑ i, d i ≤ gap) (i : I) :
    d i ≤ gap + ((univ.erase i).card : ℝ)*err := by
  have h : ∑ _j ∈ univ.erase i, -err ≤ ∑ j ∈ univ.erase i, d j :=
    sum_le_sum fun j _ => low j
  rw [sum_const, nsmul_eq_mul] at h
  linarith [sum_erase_add univ d (mem_univ i)]

#print axioms halfProbe
#print axioms exactRecovery
#print axioms rectangles
end ScreenProbe
namespace ScreenProbe
open Finset

/-- For a fixed missing first option, take one complementary pair per group.
    Each probe leaves a nonnegative unspent difference.  The half sizes need
    not coincide. The only mass omitted from the two sides is at the reveal. -/
theorem calibration {G : Type*} [Fintype G]
    (d kept err : ℝ) (a b within spare : G → ℝ)
    (degree : ∑ g, (a g + b g) = ((Fintype.card G : ℝ)-1)*d - kept)
    (test : ∀ g, 2*d - (a g + b g) + within g + spare g = 2*err) :
    ((Fintype.card G : ℝ)+1)*d + kept + ∑ g, (within g + spare g) =
      2 * (Fintype.card G : ℝ) * err := by
  have h : ∑ g, (2*d - (a g + b g) + within g + spare g) =
      ∑ _g : G, 2*err := sum_congr rfl fun g _ => test g
  rw [sum_add_distrib, sum_add_distrib, sum_sub_distrib, degree, sum_const,
    sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul] at h
  rw [sum_add_distrib]
  linarith

/-- The one-sided mass inequalities and normalization recover every weight
    and force even the unspent deviations to zero. -/
theorem fixedWeights {I : Type*} [Fintype I] [DecidableEq I]
    (c : ℝ) (positive : 0 < c) (d paid : I → ℝ)
    (mass : ∑ i, d i = 0)
    (cost : ∀ i, 0 ≤ paid i)
    (tests : ∀ i, c*d i + paid i = 0) :
    ∀ i, d i = 0 ∧ paid i = 0 := by
  have total : ∑ i, (c*d i + paid i) = 0 := by
    simp_rw [tests, sum_const_zero]
  rw [sum_add_distrib, ← mul_sum, mass, mul_zero, zero_add] at total
  intro i
  have h := single_le_sum (f := paid) (fun j _ => cost j) (mem_univ i)
  have zero : paid i = 0 := by linarith [cost i]
  have m : c*d i = 0 := by linarith [tests i]
  exact ⟨(mul_eq_zero.mp m).resolve_left positive.ne', zero⟩

/-- Exact conditional singleton recovery cancels the constant and linear
    terms on a synchronized probe, leaving just the pair comparison. -/
theorem synchronous (s h z extra kept err : ℝ) (hs : 0 < s)
    (test : 1 - h/s - ((s-1)*h-2*z)/s + kept ≤ 1 - h + z + err) :
    kept + extra - (s-2)/s*z ≤ extra + err := by
  have ident : 1 - h/s - ((s-1)*h-2*z)/s = 1-h+z-(s-2)/s*z := by
    field_simp
    ring
  rw [ident] at test
  linarith

#print axioms calibration
#print axioms fixedWeights
#print axioms synchronous
end ScreenProbe
