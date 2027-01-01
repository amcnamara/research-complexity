import Mathlib.Data.Nat.Find
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

namespace DenseSigns

open Module

variable {ι κ V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

noncomputable def picked (a : ι → κ → V) (s : Finset ι) (f : ι → κ) : Submodule ℝ V :=
  Submodule.span ℝ ((fun i => a i (f i)) '' (s : Set ι))

/-- A rank bound for every simultaneous choice leaves a small common
    space for ALL comparisons after deleting at most that many groups. -/
theorem delete_groups (a : ι → κ → V) (base : ι → κ) (h : ℕ)
    (bound : ∀ f : ι → κ, finrank ℝ (Submodule.span ℝ
      (Set.range fun i => a i (f i))) ≤ h) :
    ∃ (s : Finset ι) (K : Submodule ℝ V), s.card ≤ h ∧ finrank ℝ K ≤ h ∧
      ∀ i ∉ s, ∀ j, a i j ∈ K := by
  classical
  have small (s : Finset ι) (f : ι → κ) : finrank ℝ (picked a s f) ≤ h := by
    apply le_trans _ (bound f)
    apply Submodule.finrank_mono
    exact Submodule.span_mono (Set.image_subset_range _ _)
  let ok := fun t : ℕ => ∃ (s : Finset ι) (f : ι → κ),
    s.card ≤ t ∧ finrank ℝ (picked a s f) = t
  have start : ok 0 := by
    exact ⟨∅, base, by simp, by simp [picked]⟩
  obtain ⟨s, f, hs, hr⟩ := Nat.findGreatest_spec (P := ok) (Nat.zero_le h) start
  refine ⟨s, picked a s f, hs.trans (hr ▸ small s f), small s f, ?_⟩
  intro i hi j
  by_contra outside
  let g : ι → κ := fun l => if l = i then j else f l
  have sub : picked a s f ≤ picked a (insert i s) g := by
    apply Submodule.span_mono
    rintro _ ⟨l, hl, rfl⟩
    have ne : l ≠ i := fun e => hi (e ▸ hl)
    exact ⟨l, Finset.mem_insert_of_mem hl, by simp [g, ne]⟩
  have mem : a i j ∈ picked a (insert i s) g :=
    Submodule.subset_span ⟨i, Finset.mem_insert_self _ _, by simp [g]⟩
  have lt := Submodule.finrank_lt_finrank_of_lt
    (lt_iff_le_not_le.mpr ⟨sub, fun back => outside (back mem)⟩)
  rw [hr] at lt
  apply Nat.findGreatest_is_greatest (P := ok) lt (small (insert i s) g)
  refine ⟨insert i s, g, ?_, rfl⟩
  rw [Finset.card_insert_of_not_mem hi]
  omega

/-- A comparison on the active twins plus the corrections on the two
    inactive twins is precisely the signed comparison on the readings. -/
theorem twin (x y x' y' : ℝ) : (x - y) - x' + y' = (x - x') - (y - y') := by
  ring

/-- Any nonzero reference fixes all the relative signs in its group. -/
theorem fixed_sign {x y s t : ℝ} (hx : x ≠ 0) (hs : y = s*x)
    (ht : y = t*x) : s = t := mul_right_cancel₀ hx (hs.symm.trans ht)

/-- Rank available for the sign count, including the block deletion loss. -/
theorem retained (p e h t u v : ℕ) (big : 6*e + 4*h ≤ p)
    (drop : t ≤ e+h) (prices : p ≤ u+e+t) (comparisons : u ≤ v+t) : p ≤ 2*v := by
  omega

#print axioms delete_groups
#print axioms twin
#print axioms fixed_sign
#print axioms retained
end DenseSigns
