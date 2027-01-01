import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Restricting the full fixed-mask table to one predetermined matching. -/
namespace FacetReview
open Finset

noncomputable def loss (s t k : ℝ) : ℝ :=
  t * (1 - s) + (s - t) * k + k * (k - 1) / 2

/-- The two distinguished matching positions contribute s and 1-t.
    The pin is omitted from all the simulating masks. -/
theorem matchedLoss (s t k : ℝ) (hs : s * s = s) (ht : t * t = t) :
    loss 0 1 (k + s + (1 - t)) = loss s t k := by
  unfold loss
  linarith only [hs, ht]

/-- Spread the fixed part c of a reading and the cross terms l over
    ordered pairs. Add the two orientations to get an unordered entry.
    B i j is half of the physical edge entry on the two selected ends. -/
theorem spread {ι : Type*} [DecidableEq ι] (S : Finset ι) (m : ℕ)
    (h : S.card = m) (hbig : 2 ≤ m) (c : ℝ) (l : ι → ℝ) (B : ι → ι → ℝ) :
    (∑ i ∈ S, ∑ j ∈ S.erase i, ((c / m + l i) / ((m : ℝ) - 1) + B i j)) =
      c + (∑ i ∈ S, l i) + ∑ i ∈ S, ∑ j ∈ S.erase i, B i j := by
  have hm : 1 < (m : ℝ) := by exact_mod_cast hbig
  have hm0 : (m : ℝ) ≠ 0 := by linarith
  have hm1 : (m : ℝ) - 1 ≠ 0 := by linarith
  have row (i : ι) (hi : i ∈ S) :
      (∑ _ ∈ S.erase i, (c / m + l i) / ((m : ℝ) - 1)) = c / m + l i := by
    rw [sum_const, card_erase_of_mem hi, h, nsmul_eq_mul, Nat.cast_sub (by omega),
      Nat.cast_one, mul_div_cancel₀ _ hm1]
  simp only [sum_add_distrib]
  rw [sum_congr rfl row, sum_add_distrib, sum_const, h, nsmul_eq_mul, mul_div_cancel₀ _ hm0]

/-- Reusing the lifted point for a column at every row. The row certificate
    prices its physical slack at h. The translation has size e and the
    projected point reading is scaled by the same e. -/
theorem allRows {I R C : Type*} [Fintype I]
    (e : ℝ) (he : 0 < e) (h : R → ℝ) (raw step : R → C → ℝ)
    (price : R → I → ℝ) (slack : C → I → ℝ)
    (hp : ∀ r i, 0 ≤ price r i) (hs : ∀ c i, 0 ≤ slack c i)
    (payment : ∀ r c, h r - (raw r c - e * step r c) =
      ∑ i, price r i * slack c i) :
    ∃ q : R → I → ℝ, (∀ r i, 0 ≤ q r i) ∧ (∀ c i, 0 ≤ slack c i) ∧
      ∀ r c, step r c + h r / e - raw r c / e = ∑ i, q r i * slack c i := by
  refine ⟨fun r i => e⁻¹ * price r i,
    fun r i => mul_nonneg (inv_nonneg.mpr he.le) (hp r i), hs, ?_⟩
  intro r c
  simp only [mul_assoc, ← mul_sum, ← payment]
  rw [mul_sub, mul_sub, ← mul_assoc, inv_mul_cancel₀ he.ne', one_mul]
  simp only [div_eq_mul_inv]
  ring

/-- Size arithmetic also covers the two possible nonzero remainders. -/
theorem sizeBounds (r m : ℕ) (hr : 10 ≤ r) (hm : m = (r - 2) / 3) :
    2 ≤ m ∧ 3 * m + 2 ≤ r ∧ 3 * m + 2 + (r - (3 * m + 2)) = r ∧
    r - (3 * m + 2) ≤ 2 ∧ r - m - 2 ≤ r - 1 ∧ r ≤ 5 * m := by
  omega

#print axioms matchedLoss
#print axioms spread
#print axioms allRows
#print axioms sizeBounds

end FacetReview
