import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite identities for the guarded projection of directed reveals. -/
namespace GuardedGroups
open Finset

/-- U is outside a complete group G of mutually exclusive labels.
    The row hypotheses omit internal pairs, all of which vanish. -/
theorem outside {I : Type*} (G U : Finset I) (s : ℝ) (h : I → ℝ) (z : I → I → ℝ)
    (full : ∑ i ∈ G, h i = 1)
    (rest : ∑ x ∈ U, h x = s-1)
    (degree : ∀ i ∈ G, ∑ x ∈ U, z x i = (s-1)*h i)
    (cut : ∀ x ∈ U, 0 ≤ 1-((∑ i ∈ G, h i)+h x)+(∑ i ∈ G, z x i))
    (x : I) (hx : x ∈ U) : ∑ i ∈ G, z x i = h x := by
  have total : (∑ y ∈ U, ∑ i ∈ G, z y i) = ∑ y ∈ U, h y := by
    rw [sum_comm, sum_congr rfl degree, ← mul_sum, full, mul_one, rest]
  have le (y : I) (hy : y ∈ U) : h y ≤ ∑ i ∈ G, z y i := by
    have pos := cut y hy
    rw [full] at pos
    linarith
  by_contra bad
  have strict := sum_lt_sum le ⟨x, hx, lt_of_le_of_ne (le x hx) (Ne.symm bad)⟩
  exact (ne_of_lt strict) total.symm

/-- This works for a split of the guard or of a data label. -/
theorem everyPiece {I : Type*} (V : Finset I) (p y : I → ℝ)
    (positive : ∀ i ∈ V, 0 < p i)
    (upper : ∀ i ∈ V, y i ≤ 1)
    (pooled : (∑ i ∈ V, p i * y i) = ∑ i ∈ V, p i)
    (i : I) (hi : i ∈ V) : y i = 1 := by
  by_contra bad
  have le (j : I) (hj : j ∈ V) : p j * y j ≤ p j := by
    simpa using mul_le_mul_of_nonneg_left (upper j hj) (positive j hj).le
  have lt : p i * y i < p i := by
    simpa using mul_lt_mul_of_pos_left (lt_of_le_of_ne (upper i hi) bad) (positive i hi)
  exact (ne_of_lt (sum_lt_sum le ⟨i, hi, lt⟩)) pooled

/-- Compare a register and the alternative group for its first bit.
    x conflicts with the one cell in which just that first bit is set. -/
theorem copy (hx s00 s01 s10 s11 direct : ℝ)
    (register : s00+s01+s10+s11 = hx)
    (alternative : s00+s01+direct = hx)
    (conflict : s10 = 0) : direct = s11 := by
  linarith

/-- Cut on the other side of the pivot and a family of joint cells.
    Pairs J index the unordered pairs of the selected labels I. -/
theorem pivotCut {I J : Type*} (S : Finset I) (E : Finset J)
    (p : ℝ) (b y : I → ℝ) (u z : J → ℝ)
    (one : ∀ i ∈ S, p * y i = b i)
    (two : ∀ e ∈ E, p * z e = u e) :
    p*(1-(∑ i ∈ S, y i)+(∑ e ∈ E, z e)) =
      1-((1-p)+(∑ i ∈ S, b i))+(∑ e ∈ E, u e) := by
  rw [mul_add, mul_sub, mul_one, mul_sum, mul_sum, sum_congr rfl one, sum_congr rfl two]
  ring

/-- Sparse signed replacement of an active pattern of size b. -/
theorem sparse (b : ℝ) :
    b*(b-1)/2 - b*(b-2) + (b-1)*(b-2)/2 = 1 ∧ (b-1) - (b-2) = 1 := by
  constructor <;> ring

#print axioms outside
#print axioms everyPiece
#print axioms copy
#print axioms pivotCut
#print axioms sparse
end GuardedGroups
