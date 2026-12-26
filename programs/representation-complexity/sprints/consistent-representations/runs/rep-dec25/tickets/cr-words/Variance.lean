import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact weighted variance and the word identity. The ratios are used
    only through their linear transport equations, valid also on zero rows. -/

namespace WordVariance

variable {ι κ : Type} [Fintype ι] [Fintype κ]

theorem row (w x : ι → ℝ) (d m y : ℝ)
    (mass : d + ∑ j, w j = m)
    (flow : ∑ j, w j * x j = m * y) :
    d * y^2 + ∑ j, w j * (x j - y)^2 =
      d + (∑ j, w j * (1 - x j)^2) - m * (1 - y)^2 := by
  have h : (∑ j, w j * (x j - y)^2) - (∑ j, w j * (1 - x j)^2) =
      (∑ j, w j * x j) * (2 - 2*y) + (∑ j, w j) * (y^2 - 1) := by
    rw [← Finset.sum_sub_distrib, Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [flow, show (∑ j, w j) = m - d by linarith] at h
  linarith only [h]

/-- The residual charged at one time. Each term is a local weight
    times the square of an affine form in the two neighboring ratios. -/
def residual (w : κ → ι → ℝ) (d : κ → ℝ) (c x : ι → ℝ) (y : κ → ℝ) : ℝ :=
  (∑ i, (d i * y i^2 + ∑ j, w i j * (x j - y i)^2)) +
    ∑ j, c j * (1 - x j)^2

theorem layer (w : κ → ι → ℝ) (d : κ → ℝ) (c x : ι → ℝ) (y : κ → ℝ)
    (a : ι → ℝ) (b : κ → ℝ) (budget : ℝ)
    (incoming : ∀ i, d i + ∑ j, w i j = b i)
    (outgoing : ∀ j, c j + ∑ i, w i j = a j)
    (flow : ∀ i, ∑ j, w i j * x j = b i * y i) :
    budget - (∑ i, d i) + residual w d c x y =
      budget + (∑ j, a j * (1 - x j)^2) - (∑ i, b i * (1 - y i)^2) := by
  have col : (∑ j, a j * (1 - x j)^2) =
      (∑ j, c j * (1 - x j)^2) + ∑ i, ∑ j, w i j * (1 - x j)^2 := by
    rw [Finset.sum_comm (f := fun i j => w i j * (1 - x j)^2),
      ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [← Finset.sum_mul, ← add_mul, outgoing]
  unfold residual
  simp_rw [fun i => row (w i) x (d i) (b i) (y i) (incoming i) (flow i)]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, col]
  ring

/-- A local rounding error budget. D is the injected mass and M the
    whole cut mass. Both bounds are proved for the grid in the note. -/
theorem slack (n D M Q budget : ℝ) (pos : 0 < n) (cost : 2*n*D ≤ M)
    (cap : M ≤ 2*Q) (share : n*budget = Q) : 0 ≤ budget - D := by
  apply sub_nonneg.mpr
  apply le_of_mul_le_mul_left _ pos
  linarith

/-- The sum starts at time zero and term t pays for transition t to t+1. -/
theorem word (n : ℕ) (Q P z budget : ℝ) (E R : ℕ → ℝ)
    (share : (n : ℝ) * budget = Q) (endpoint : Q * z = P)
    (first : E 0 = 0) (last : E n = Q * (1-z)^2)
    (step : ∀ t < n, R t = budget + E t - E (t+1)) :
    Q*z^2 + (∑ t ∈ Finset.range n, R t) = 2*P := by
  have h : (∑ t ∈ Finset.range n, R t) =
      (∑ _t ∈ Finset.range n, budget) -
        ∑ t ∈ Finset.range n, (E (t+1) - E t) := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro t ht
    rw [step t (Finset.mem_range.mp ht)]
    ring
  rw [Finset.sum_range_sub, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    share, first, last] at h
  rw [h, ← endpoint]
  ring

#print axioms layer
#print axioms slack
#print axioms word

end WordVariance
