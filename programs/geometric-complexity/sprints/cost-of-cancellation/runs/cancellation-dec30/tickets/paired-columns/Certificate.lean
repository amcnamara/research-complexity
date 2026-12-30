import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Consequences of the fooling-set support conditions and of the two
mass estimates used for shifted matching. The geometric certificates,
the crossing operator norm and the information lower bound are inputs. -/
namespace ColumnCertificates

open Finset

variable {I K : Type} [Fintype I] [Fintype K]

/-- The rank lower bound used on the two optimal lifts. Only the
designated columns are needed, even if they are not vertices. -/
theorem fooling (u v : I → K → ℝ)
    (pos : ∀ i k, 0 ≤ u i k) (nonneg : ∀ i k, 0 ≤ v i k)
    (diag : ∀ i, 0 < ∑ k, u i k * v i k)
    (cross : ∀ i j, i ≠ j →
      (∑ k, u i k * v j k) = 0 ∨ (∑ k, u j k * v i k) = 0) :
    Fintype.card I ≤ Fintype.card K := by
  classical
  have has : ∀ i, ∃ k, 0 < u i k * v i k := by
    intro i
    by_contra bad
    have h : ∑ k, u i k * v i k ≤ 0 :=
      sum_nonpos fun k _ => le_of_not_gt (fun p => bad ⟨k, p⟩)
    exact not_lt_of_ge h (diag i)
  obtain ⟨σ, ok⟩ := Classical.axiomOfChoice has
  have zero (i j : I) (k : K) (h : (∑ z, u i z * v j z) = 0) :
      u i k * v j k = 0 := by
    have a : u i k * v j k ≤ ∑ z, u i z * v j z :=
      single_le_sum (f := fun z => u i z * v j z)
        (fun z _ => mul_nonneg (pos i z) (nonneg j z)) (mem_univ k)
    exact le_antisymm (a.trans h.le) (mul_nonneg (pos i k) (nonneg j k))
  apply Fintype.card_le_of_injective σ
  intro i j e
  by_contra ne
  have hp := mul_pos (ok i) (ok j)
  rw [← e] at hp
  have h : 0 < u i (σ i) * v j (σ i) * (u j (σ i) * v i (σ i)) := by
    convert hp using 1
    ring
  rcases cross i j ne with a | a
  · rw [zero i j (σ i) a, zero_mul] at h
    exact lt_irrefl 0 h
  · rw [zero j i (σ i) a, mul_zero] at h
    exact lt_irrefl 0 h

/-- The partially covered branch can miss at most 9α on the side event.
Here B is the normalization, p the three-crossing probability. -/
theorem residual (B p q α : ℝ) (hB : 0 < B) (le : p ≤ B) (hp : 0 ≤ p)
    (ha : 0 ≤ α) (slack : B ≤ p + 3*α*p) (avoid : 1-6*α ≤ q) :
    1 - p*q/B ≤ 9*α := by
  suffices h : 1 - 9*α ≤ p*q/B by linarith
  apply (le_div_iff₀ hB).mpr
  linarith [mul_le_mul_of_nonneg_left le ha, mul_le_mul_of_nonneg_right avoid hp]

/-- Set x = sqrt(nρ), y = n² p₁. After the low rank estimate on p₃,
the two crossing comparisons give the premises below with bounded K. -/
theorem densities (x y K : ℝ) (hk : 0 ≤ K)
    (area : x*x ≤ 1 + K*x) (winner : y ≤ 1 + K*x) :
    x ≤ K+1 ∧ y ≤ 1 + K*(K+1) := by
  have h : x ≤ K+1 := by
    by_contra bad
    have a := not_le.mp bad
    have b : 1 < x := by linarith
    linarith [mul_lt_mul_of_pos_right a (show 0 < x by linarith)]
  exact ⟨h, winner.trans (by linarith [mul_le_mul_of_nonneg_left h hk])⟩

#print axioms fooling
#print axioms residual
#print axioms densities
end ColumnCertificates
