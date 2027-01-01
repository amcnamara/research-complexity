import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace NearWinner
open Finset Module

-- From a minimal cover choose one private column for each row.
-- Evaluating that private point at all other prices gives the support
-- numbers. At its own price it has a strictly positive deficit.
theorem privateRows {J V : Type} [Fintype J] [AddCommGroup V] [Module ℝ V]
    (w : J → V) (mass : V →ₗ[ℝ] ℝ) (one : ∀ j, mass (w j) = 1)
    (h : J → ℝ) (read : J → V →ₗ[ℝ] ℝ)
    (loss : ∀ i, 0 < h i - read i (w i))
    (other : ∀ i j, j ≠ i → h j = read i (w j)) :
    LinearIndependent ℝ w := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro a ha
  have eval_zero (L : V →ₗ[ℝ] ℝ) : ∑ i, a i * L (w i) = 0 := by
    simpa only [map_sum, map_smul, smul_eq_mul, map_zero] using congrArg L ha
  have zero : ∑ i, a i = 0 := by simpa only [one, mul_one] using eval_zero mass
  let u := ∑ j, a j * h j
  have calc_u (i : J) : u = a i * (h i - read i (w i)) := by
    calc
      u = u - ∑ j, a j * read i (w j) := by rw [eval_zero, sub_zero]
      _ = ∑ j, (a j * h j - a j * read i (w j)) := sum_sub_distrib.symm
      _ = _ := by
        rw [sum_eq_single i, mul_sub]
        · intro j _ hji
          rw [other i j hji, sub_self]
        · simp
  have same (i : J) : 0 ≤ a i * u := by
    rw [calc_u i, ← mul_assoc]
    exact mul_nonneg (mul_self_nonneg _) (loss i).le
  have vanish : ∑ i, a i * u = 0 := by rw [← sum_mul, zero, zero_mul]
  intro i
  have hi : a i * u = 0 :=
    (sum_eq_zero_iff_of_nonneg (fun j _ => same j)).mp vanish i (mem_univ _)
  rw [calc_u i, ← mul_assoc] at hi
  exact mul_self_eq_zero.mp ((mul_eq_zero.mp hi).resolve_right (loss i).ne')

-- The price space has dimension d. A common positive mass allows d*r+1
-- copies even when the extra support-value coordinate is independent.
theorem selectNormalized {A I V : Type} [Fintype I] [AddCommGroup V]
    [Module ℝ V] [Module.Finite ℝ V]
    (w : A → V) (mass : V →ₗ[ℝ] ℝ) (one : ∀ a, mass (w a) = 1)
    (h : A → ℝ) (read : I → V →ₗ[ℝ] ℝ) (r : ℕ)
    (upper : ∀ a i, read i (w a) ≤ h a)
    (sparse : ∀ a, (univ.filter (fun i => read i (w a) < h a)).card ≤ r)
    (many : finrank ℝ V * r < Fintype.card I) :
    ∃ i, ∀ a, h a = read i (w a) := by
  classical
  by_contra! hall
  choose f hf using hall
  let cover (s : Finset A) := ∀ i, ∃ a ∈ s, h a ≠ read i (w a)
  have hex : ∃ n : ℕ, ∃ s : Finset A, cover s ∧ s.card = n :=
    ⟨_, univ.image f, fun i => ⟨f i, mem_image_of_mem f (mem_univ i), hf i⟩, rfl⟩
  obtain ⟨s, hs, size⟩ := Nat.find_spec hex
  have unique (a : ↥s) : ∃ i, 0 < h a - read i (w a) ∧
      ∀ b : ↥s, b ≠ a → h b = read i (w b) := by
    have no : ¬cover (s.erase a.val) := by
      intro he
      have bound := Nat.find_min' hex ⟨s.erase a.val, he, rfl⟩
      rw [← size] at bound
      exact (Nat.not_le_of_lt (card_erase_lt_of_mem a.property)) bound
    unfold cover at no
    push_neg at no
    obtain ⟨i, hi⟩ := no
    obtain ⟨b, hb, hne⟩ := hs i
    have eq : b = a.val := by
      by_contra hba
      exact hne (hi b (mem_erase.mpr ⟨hba, hb⟩))
    rw [eq] at hne
    refine ⟨i, sub_pos.mpr (lt_of_le_of_ne (upper a i) (Ne.symm hne)), ?_⟩
    exact fun j hj => hi j (mem_erase.mpr ⟨fun e => hj (Subtype.ext e), j.property⟩)
  choose ix hix using unique
  have ind := privateRows (fun a : ↥s => w a) mass (fun a => one a)
    (fun a => h a) (fun a => read (ix a)) (fun a => (hix a).1) (fun a => (hix a).2)
  have dim : s.card ≤ finrank ℝ V := by simpa using ind.fintype_card_le_finrank
  let lost (a : A) := univ.filter (fun i => read i (w a) < h a)
  have sub : (univ : Finset I) ⊆ s.biUnion lost := by
    intro i _
    obtain ⟨a, ha, neq⟩ := hs i
    exact mem_biUnion.mpr ⟨a, ha, mem_filter.mpr
      ⟨mem_univ _, lt_of_le_of_ne (upper a i) (Ne.symm neq)⟩⟩
  apply (Nat.not_le_of_lt many)
  calc
    _ = (univ : Finset I).card := card_univ.symm
    _ ≤ (s.biUnion lost).card := card_le_card sub
    _ ≤ ∑ a ∈ s, (lost a).card := card_biUnion_le
    _ ≤ ∑ _a ∈ s, r := sum_le_sum fun a _ => sparse a
    _ = s.card * r := by simp
    _ ≤ _ := Nat.mul_le_mul_right r dim

#print axioms privateRows
#print axioms selectNormalized
end NearWinner
