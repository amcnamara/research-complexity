import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Hour02Spectrum

/-- On the support, z is the Fourier coefficient multiplied by the target sign.
    If the support cap and the unit energy both hold, equality fixes every z. -/
theorem aligned {ι : Type*} (s : Finset ι) (z : ι → ℝ) (a : ℝ)
    (ha : 0 < a) (cap : (s.card : ℝ) ≤ a^2) (energy : ∑ i ∈ s, (z i)^2 = 1) :
    (∑ i ∈ s, z i) ≤ a ∧
    ((∑ i ∈ s, z i) = a → ∀ i ∈ s, a * z i = 1) := by
  have hs : (∑ i ∈ s, (a * z i - 1)^2) =
      a^2 - 2 * a * (∑ i ∈ s, z i) + (s.card : ℝ) := by
    calc
      _ = ∑ i ∈ s, (a^2 * (z i)^2 - 2 * a * z i + 1) :=
        Finset.sum_congr rfl (fun i _ => by ring)
      _ = _ := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
          ← Finset.mul_sum, ← Finset.mul_sum, energy]
        simp
  have hpos : 0 ≤ ∑ i ∈ s, (a * z i - 1)^2 :=
    Finset.sum_nonneg fun _ _ => sq_nonneg _
  constructor
  · apply le_of_not_gt
    intro greater
    nlinarith [mul_pos ha (sub_pos.mpr greater)]
  · intro e i hi
    have each := Finset.single_le_sum
      (f := fun j => (a * z j - 1)^2) (fun _ _ => sq_nonneg _) hi
    rw [hs, e] at each
    have hz : (a * z i - 1)^2 = 0 := by
      apply le_antisymm _ (sq_nonneg _)
      exact each.trans (by nlinarith)
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp hz)

/-- Marginal inclusion mass bounds any atom hitting the chosen frequency. -/
theorem atom {ι : Type*} (s : Finset ι) (p : ι → ℝ) (a b : ℝ) (i : ι)
    (hi : i ∈ s) (hp : ∀ j ∈ s, 0 ≤ p j)
    (marginal : ∑ j ∈ s, p j = (a/b)^2) : p i ≤ (a/b)^2 := by
  rw [← marginal]
  exact Finset.single_le_sum hp hi

#print axioms aligned
#print axioms atom

end Hour02Spectrum
