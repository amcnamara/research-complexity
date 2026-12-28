import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace ClockShell
open Finset

-- A single failing table per length suffices for the premise. The bound
-- counts lengths, independent of the number of choices of witness tables.
theorem shiftedFailures (bad shifts horizons : Finset ℕ)
    (cost : ℕ → ℝ) (p : ℕ) (t : ℝ) (hp : 0 < p)
    (nonneg : ∀ h ∈ horizons, 0 ≤ cost h)
    (inside : ∀ r ∈ bad, ∀ u ∈ shifts, p*r+u ∈ horizons)
    (fail : ∀ r ∈ bad, t ≤ ∑ u ∈ shifts, cost (p*r+u)) :
    bad.card * t ≤ (shifts.card : ℝ) * ∑ h ∈ horizons, cost h := by
  calc
    _ = ∑ _r ∈ bad, t := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ r ∈ bad, ∑ u ∈ shifts, cost (p*r+u) := sum_le_sum fail
    _ = ∑ u ∈ shifts, ∑ r ∈ bad, cost (p*r+u) := sum_comm
    _ ≤ ∑ _u ∈ shifts, ∑ h ∈ horizons, cost h := by
      refine sum_le_sum ?_
      intro u hu
      have subset : bad.image (fun r => p*r+u) ⊆ horizons := by
        intro h hh
        obtain ⟨r, hr, rfl⟩ := mem_image.mp hh
        exact inside r hr u hu
      have inj : ∀ x ∈ bad, ∀ y ∈ bad, p*x+u = p*y+u → x = y :=
        fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_left hp (Nat.add_right_cancel h)
      have key := sum_le_sum_of_subset_of_nonneg subset (f := cost)
        (fun h hh _ => nonneg h hh)
      rw [sum_image inj] at key
      exact key
    _ = _ := by rw [sum_const, nsmul_eq_mul]

-- The error at band ell is only used at horizons h ≥ p*ell. A finite
-- nonnegative kernel budget on the delays suffices for any set of horizons.
theorem pastBands (bands horizons delays : Finset ℕ) (p : ℕ)
    (a kernel : ℕ → ℝ) (ha : ∀ i ∈ bands, 0 ≤ a i)
    (hk : ∀ m ∈ delays, 0 ≤ kernel m)
    (fits : ∀ h ∈ horizons, ∀ i ∈ bands, p*i ≤ h → h-p*i ∈ delays) :
    (∑ h ∈ horizons, ∑ i ∈ bands, if p*i ≤ h then a i * kernel (h-p*i) else 0)
      ≤ (∑ i ∈ bands, a i) * ∑ m ∈ delays, kernel m := by
  rw [sum_comm, sum_mul]
  refine sum_le_sum ?_
  intro i hi
  let late := horizons.filter (fun h => p*i ≤ h)
  have subset : late.image (fun h => h-p*i) ⊆ delays := by
    intro m hm
    obtain ⟨h, hh, rfl⟩ := mem_image.mp hm
    obtain ⟨hh, order⟩ := mem_filter.mp hh
    exact fits h hh i hi order
  have inj : ∀ x ∈ late, ∀ y ∈ late, x-p*i = y-p*i → x = y := by
    intro x hx y hy h
    have left := (mem_filter.mp hx).2
    have right := (mem_filter.mp hy).2
    omega
  have key := sum_le_sum_of_subset_of_nonneg subset (f := kernel)
    (fun m hm _ => hk m hm)
  rw [sum_image inj] at key
  rw [← sum_filter, ← mul_sum]
  exact mul_le_mul_of_nonneg_left key (ha i hi)

-- Both the union over short descriptions and the shift from exceptional
-- data lengths to mixed bands are instances of this bound.
theorem sparseUnion (bad : Finset ℕ) (tests : Finset ℕ)
    (miss : ℕ → Finset ℕ) (budget : ℕ)
    (cover : ∀ r ∈ bad, ∃ i ∈ tests, r ∈ miss i)
    (size : ∀ i ∈ tests, (miss i).card ≤ budget) :
    bad.card ≤ tests.card * budget := by
  calc
    _ ≤ (tests.biUnion miss).card :=
      card_le_card (fun _ h => mem_biUnion.mpr (cover _ h))
    _ ≤ ∑ i ∈ tests, (miss i).card := card_biUnion_le
    _ ≤ ∑ _i ∈ tests, budget := sum_le_sum size
    _ = _ := by rw [sum_const, smul_eq_mul]

theorem badBands (badR offsets badL : Finset ℕ)
    (hit : ∀ l ∈ badL, ∃ r ∈ badR, ∃ u ∈ offsets, l = 2*r+u) :
    badL.card ≤ offsets.card * badR.card := by
  apply sparseUnion badL offsets (fun u => badR.image (fun r => 2*r+u))
  · intro l hl
    obtain ⟨r, hr, u, hu, rfl⟩ := hit l hl
    exact ⟨u, hu, mem_image.mpr ⟨r, hr, rfl⟩⟩
  · exact fun _ _ => card_image_le

theorem seam (N r : ℕ) (lo : N ≤ r) (hi : r < 2*N) :
    (4*N ≤ 4*(r+1) ∧ 4*(r+1) < 8*N) ∨
    (4*(r+1) = 8*N ∧ r+1 = 2*N) := by
  omega

#print axioms shiftedFailures
#print axioms pastBands
#print axioms sparseUnion
#print axioms badBands
#print axioms seam
end ClockShell
