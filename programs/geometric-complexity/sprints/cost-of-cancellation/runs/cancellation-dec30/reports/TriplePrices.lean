import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace TriplePrices

/-- The pairwise penalty on a triple has just the diagonal as its zero set. -/
theorem triple (x y z : ℝ) :
    (x-y)^2 + (y-z)^2 + (z-x)^2 = 0 ↔ x = y ∧ y = z := by
  constructor
  · intro h
    have hxy : (x-y)^2 = 0 := by nlinarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x)]
    have hyz : (y-z)^2 = 0 := by nlinarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x)]
    exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp hxy), sub_eq_zero.mp (sq_eq_zero_iff.mp hyz)⟩
  · rintro ⟨rfl, rfl⟩
    norm_num

/-- At a negative effective coefficient the preferred member of an opposite
pair is nonpositive. This argument uses feasibility under one exchange. -/
theorem swap (c x rest : ℝ) (hc : c < 0)
    (opt : c*(-x)+rest ≤ c*x+rest) : x ≤ 0 := by
  by_contra! h
  nlinarith [mul_neg_of_neg_of_pos hc h]

/-- A direction is killed if both perturbations must remain nonpositive at zero. -/
theorem fixedAtZero (x : ℝ) (h : x ≤ 0) (k : -x ≤ 0) : x = 0 := by linarith

/-- Two ordered blocks cannot both contain signs of each kind. -/
theorem singleMixed (p n : ℝ) (hp : 0 < p) (hn : n < 0) (h : p ≤ n) : False := by
  linarith

/-- Count vertices after contracting the hidden edges and nonpivot triples. -/
theorem deficit (t r l e v : ℕ) (hrt : r ≤ t)
    (low : 2*r + 1 ≤ v) (high : v ≤ 1 + l + e + 3*(t-r)) :
    2*t ≤ 5*(t-r) + l + e := by omega

/-- A translated nuisance term in the lifted projection cancels. -/
theorem extract (x y c d : ℝ) (h : c = d) :
    (x+c)-(y+d) = x-y := by rw [h]; ring

/-- A pair of consecutive magnitudes sits strictly inside a segment of
permutations even after a unit variation of either sign. -/
theorem interval (a t : ℝ) (l : -1 ≤ t) (h : t ≤ 1) :
    a-5 ≤ a+t ∧ a+t ≤ a+1 ∧ a-5 ≤ a-4-t ∧ a-4-t ≤ a+1 ∧
    (a+t)+(a-4-t) = (a-5)+(a+1) := by
  constructor
  · linarith
  · refine ⟨by linarith, by linarith, by linarith, ?_⟩
    ring

/-- Equality of a paired sum propagates the displacement through an item. -/
theorem propagate (x y a b : ℝ) (h : (a+x)-(b+y) = a-b) :
    x = y := by linarith

#print axioms triple
#print axioms swap
#print axioms fixedAtZero
#print axioms singleMixed
#print axioms deficit
#print axioms extract
#print axioms interval
#print axioms propagate
end TriplePrices
