import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local implications for nested tests by complementary mismatch facets.
The face arguments, the available directions and the family of masks in
which a small set of rows can occur are geometric inputs to the note. -/

namespace PartnerTests
open Finset

/-- Two nonnegative readings of an actual mismatch on bits. -/
theorem calibrated (c s y : ℤ) (hc : c = 0 ∨ c = 1)
    (hs : s = 0 ∨ s = 1) (hy : y = 0 ∨ y = 1) :
    let g := (c-s)*(y-s)
    let h := (c-s)*(1-y-s)
    0 ≤ g ∧ 0 ≤ h ∧ g + h = (c-s)^2 ∧
      (g = 0 ↔ c = s ∨ y = s) := by
  rcases hc with rfl | rfl <;> rcases hs with rfl | rfl <;>
    rcases hy with rfl | rfl <;> decide

/-- The same change of optimizer contributes the same excess in both
marginals, even when the two boundary optima are incompatible. -/
theorem twoMargins (g h m u v s excess : ℝ)
    (target : g + h = m) (negative : u + v = s + excess)
    (nz : 0 ≤ u) (nv : 0 ≤ v) (best : s = 0) :
    (g+u) + (h+v) = (m+s) + excess ∧
      0 ≤ excess ∧ (excess = 0 ↔ u = 0 ∧ v = 0) := by
  refine ⟨by linarith, by linarith, ?_⟩
  constructor
  · intro he
    constructor <;> linarith
  · rintro ⟨hu, hv⟩
    linarith

/-- A price that distinguishes two words differing in the new bit
cannot annihilate a direction of a different mask that isolates this bit. -/
theorem pin (J : Type) [DecidableEq J] (s t : ℝ) (k : J)
    (coords : Finset J) (hk : k ∈ coords) (beta w : J → ℝ)
    (changed : (1-2*s)*beta k ≠ 0)
    (unit : ∀ l ∈ coords, w l = if l = k then 1 else 0)
    (flat : (t-s) * ∑ l ∈ coords, beta l * w l = 0) :
    t = s := by
  have h : ∑ l ∈ coords, beta l * w l = beta k := by
    rw [sum_eq_single_of_mem k hk]
    · simp [unit k hk]
    · intro i hi ne
      simp [unit i hi, ne]
  rw [h] at flat
  rcases mul_eq_zero.mp flat with hts | hb
  · exact sub_eq_zero.mp hts
  · exact (changed (by rw [hb, mul_zero])).elim

/-- A single positive change with all named bank entries zero defeats
any nonzero predetermined fraction to that bank at any finite capacity. -/
theorem noFraction {I B : Type} (marks : Finset I) (bank : Finset B)
    (z : I → ℝ) (d : B → ℝ) (share : I → ℝ) (M : ℝ)
    (nonneg : ∀ i ∈ marks, 0 ≤ share i * z i)
    (empty : ∀ j ∈ bank, d j = 0)
    (budget : ∑ i ∈ marks, share i * z i ≤ M * ∑ j ∈ bank, d j)
    (i : I) (hi : i ∈ marks) (hz : 0 < z i) : share i ≤ 0 := by
  have hh := single_le_sum nonneg hi
  rw [sum_eq_zero empty, mul_zero] at budget
  exact le_of_not_gt (fun h => (not_lt_of_ge (hh.trans budget)) (mul_pos h hz))

/-- One label and bit witnessing a failure is enough to force a
Hamming-ball bound on every other certificate for the same list. -/
theorem ball {J : Type} [Fintype J] (base other : J → Bool)
    (good : Finset J) (r : ℕ) (size : Fintype.card J ≤ good.card + r)
    (agree : ∀ i ∈ good, base i = other i) :
    (univ.filter (fun i => base i ≠ other i)).card ≤ r := by
  classical
  have h := card_le_card (show univ.filter (fun i => base i ≠ other i) ⊆
      univ \ good by
    intro j hj
    exact mem_sdiff.mpr ⟨mem_univ _, fun hg => (mem_filter.mp hj).2 (agree j hg)⟩)
  rw [card_sdiff (subset_univ _), card_univ] at h
  omega

/-- Only disjointly paid capacity can be converted into row cost. -/
theorem load {I B : Type} [DecidableEq B] [Fintype B] (stages : Finset I)
    (S : I → Finset B) (capacity k : ℕ)
    (lower : ∀ i ∈ stages, k ≤ (S i).card)
    (upper : ∀ j : B, (stages.filter (fun i => j ∈ S i)).card ≤ capacity) :
    stages.card * k ≤ Fintype.card B * capacity := by
  calc
    _ = ∑ _i ∈ stages, k := by simp
    _ ≤ ∑ i ∈ stages, (S i).card := sum_le_sum lower
    _ = ∑ i ∈ stages, ∑ j : B, if j ∈ S i then 1 else 0 := by
      apply sum_congr rfl
      intro i _
      rw [← sum_filter]
      simp
    _ = ∑ j : B, ∑ i ∈ stages, if j ∈ S i then 1 else 0 := sum_comm
    _ ≤ ∑ _j : B, capacity := by
      apply sum_le_sum
      intro j _
      rw [← sum_filter]
      simpa using upper j
    _ = _ := by simp

#print axioms calibrated
#print axioms twoMargins
#print axioms pin
#print axioms noFraction
#print axioms ball
#print axioms load
end PartnerTests
