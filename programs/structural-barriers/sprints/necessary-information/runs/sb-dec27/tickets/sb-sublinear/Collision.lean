import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A leaf is uniform on U. For every seed Y identify the allowed affine
slice with the same finite index type W. The success test can depend on Y.
L indexes the nonzero functionals on the direction space of the slice. -/

noncomputable section
open Finset
open scoped BigOperators
namespace Certificate
variable {U W Y L : Type} [Fintype U] [Nonempty U] [Fintype W] [Nonempty W]
    [DecidableEq W] [Fintype Y] [Nonempty Y] [Fintype L]

def density (f : U → W) (w : W) : ℝ :=
  (Fintype.card W : ℝ) * 𝔼 u, if f u = w then (1 : ℝ) else 0

omit [Nonempty U] in
lemma changeMeasure (f : U → W) (g : W → ℝ) :
    (𝔼 w, density f w * g w) = 𝔼 u, g (f u) := by
  have pos : (Fintype.card W : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  unfold density
  simp_rw [mul_assoc, Finset.expect_mul]
  rw [← Finset.mul_expect, expect_comm]
  simp_rw [Fintype.expect_eq_sum_div_card (ι := W)]
  simp only [ite_mul, one_mul, zero_mul, sum_ite_eq, mem_univ, if_true]
  rw [Finset.mul_expect]
  refine expect_congr rfl fun u _ => ?_
  field_simp

lemma oneSeed (f : U → W) (g : W → ℝ) (lo : ∀ w, 0 ≤ g w) (hi : ∀ w, g w ≤ 1) :
    (𝔼 u, g (f u)) ≤ (𝔼 w, g w) + 1 / 64 +
      16 * ((𝔼 u, density f (f u)) - 1) := by
  have norm : (𝔼 w, density f w) = 1 := by
    simpa using changeMeasure f (fun _ => 1)
  have a : (𝔼 w, density f w * g w) ≤
      𝔼 w, (g w + 1 / 64 + 16 * (density f w * density f w - 2 * density f w + 1)) := by
    refine expect_le_expect fun w _ => ?_
    nlinarith only [sq_nonneg (8 * (density f w - 1) - g w / 4),
      mul_nonneg (lo w) (sub_nonneg.mpr (hi w)), hi w]
  rw [expect_add_distrib, expect_add_distrib, Fintype.expect_const, ← Finset.mul_expect,
    expect_add_distrib, expect_sub_distrib, Fintype.expect_const, ← Finset.mul_expect,
    norm, changeMeasure, changeMeasure] at a
  linarith only [a]

/-- The rank identity holds for each pair of inputs, before averaging
over the leaf. Only an upper bound on each dual collision is required. -/
theorem simulation (f : Y → U → W) (g : Y → W → ℝ)
    (lo : ∀ y w, 0 ≤ g y w) (hi : ∀ y w, g y w ≤ 1)
    (bad : L → U → U → ℝ) (bound : L → ℝ)
    (rankId : ∀ u v, (Fintype.card W : ℝ) *
      (𝔼 y, if f y v = f y u then (1 : ℝ) else 0) = 1 + ∑ l, bad l u v)
    (coll : ∀ l, (𝔼 u, 𝔼 v, bad l u v) ≤ bound l) :
    (𝔼 y, 𝔼 u, g y (f y u)) ≤ (𝔼 y, 𝔼 w, g y w) + 1 / 64 + 16 * ∑ l, bound l := by
  have b : (𝔼 y, 𝔼 u, density (f y) (f y u)) ≤ 1 + ∑ l, bound l := by
    have row (u : U) : (𝔼 y, density (f y) (f y u)) = 1 + ∑ l, 𝔼 v, bad l u v := by
      unfold density
      rw [← Finset.mul_expect, expect_comm, Finset.mul_expect]
      simp_rw [rankId, expect_add_distrib, Fintype.expect_const, expect_sum_comm]
    rw [expect_comm]
    simp_rw [row, expect_add_distrib, Fintype.expect_const, expect_sum_comm]
    exact add_le_add le_rfl (sum_le_sum fun l _ => coll l)
  have a := expect_le_expect (s := univ)
    (fun y _ => oneSeed (f y) (g y) (lo y) (hi y))
  rw [expect_add_distrib, expect_add_distrib, Fintype.expect_const,
    ← Finset.mul_expect, expect_sub_distrib, Fintype.expect_const] at a
  linarith only [a, b]

#print axioms simulation
end Certificate
