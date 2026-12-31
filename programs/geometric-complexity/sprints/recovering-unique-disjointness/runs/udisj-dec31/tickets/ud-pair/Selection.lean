import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

/-! Local statements for the disjoint sums and interval tests. -/

namespace PairSelection
open Finset

/-- The 2k equally likely choices are k copies of zero and the k
unit vectors. Even after a shift, a support of size l gives at most
2k-l hits. The nonzero coefficients can coincide. -/
theorem hits {J : Type*} [Fintype J] (c : J → ℝ) (u : ℝ) :
    (if u = 0 then Fintype.card J else 0) +
        (univ.filter fun i => u + c i = 0).card +
        (univ.filter fun i => c i ≠ 0).card ≤ 2 * Fintype.card J := by
  have f := card_filter_le univ (fun i => u + c i = 0)
  have g := card_filter_le univ (fun i => c i ≠ 0)
  rw [card_univ] at f g
  by_cases h : u = 0
  · subst u
    simp only [if_true, zero_add]
    have a : (univ.filter fun i => c i = 0).card +
        (univ.filter fun i => c i ≠ 0).card = Fintype.card J := by
      rw [card_filter, card_filter, ← sum_add_distrib]
      calc
        _ = ∑ _ : J, (1 : ℕ) := by
          apply sum_congr rfl
          intro j _
          by_cases z : c j = 0 <;> simp [z]
        _ = _ := by simp
    omega
  · rw [if_neg h]
    omega

variable {I J E F : Type*} [Fintype I] [LinearOrder I] [Fintype J]
    [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

/-- Each test kills the earlier rows and sees independent columns
in its own row. Hence one common family of disjoint right sums
passing those tests yields independent entries in the original quotient. -/
theorem joint (z : I → J → E) (test : I → E →ₗ[ℝ] F)
    (prior : ∀ i a, a < i → ∀ j, test i (z a j) = 0)
    (ind : ∀ i, LinearIndependent ℝ (fun j => test i (z i j))) :
    LinearIndependent ℝ (fun p : I × J => z p.1 p.2) := by
  classical
  apply Fintype.linearIndependent_iff.mpr
  intro c hc p
  by_contra bad
  let s := univ.filter fun i => ∃ j, c (i, j) ≠ 0
  have hs : s.Nonempty := ⟨p.1, mem_filter.mpr ⟨mem_univ _, p.2, bad⟩⟩
  obtain ⟨i, hi, last⟩ := s.exists_max_image id hs
  obtain ⟨j, hj⟩ := (mem_filter.mp hi).2
  have eq := congrArg (test i) hc
  rw [Fintype.sum_prod_type] at eq
  simp only [map_sum, map_smul, map_zero] at eq
  rw [Fintype.sum_eq_single i] at eq
  · exact hj (Fintype.linearIndependent_iff.mp (ind i) (fun b => c (i, b)) eq j)
  · intro a h
    apply sum_eq_zero
    intro b _
    rcases lt_or_gt_of_ne h with hlt | hgt
    · rw [prior i a hlt, smul_zero]
    · have zero : c (a, b) = 0 := by
        by_contra hne
        exact (not_le_of_gt hgt) (last a (mem_filter.mpr ⟨mem_univ _, b, hne⟩))
      rw [zero, zero_smul]

/-- The full box over a fixed decomposition splits coordinatewise. -/
theorem boxes {T : Type*} (a b z : T → ℝ) (ha : ∀ i, 0 ≤ a i)
    (hb : ∀ i, 0 ≤ b i) (hz : ∀ i, 0 ≤ z i ∧ z i ≤ a i + b i) :
    ∃ x y : T → ℝ, x + y = z ∧
      (∀ i, 0 ≤ x i ∧ x i ≤ a i) ∧ (∀ i, 0 ≤ y i ∧ y i ≤ b i) := by
  refine ⟨fun i => min (z i) (a i), fun i => z i - min (z i) (a i), ?_, ?_, ?_⟩
  · funext i
    simp
  · exact fun i => ⟨le_min (hz i).1 (ha i), min_le_right _ _⟩
  · intro i
    refine ⟨sub_nonneg.mpr (min_le_left _ _), ?_⟩
    change z i - min (z i) (a i) ≤ b i
    rcases le_total (z i) (a i) with h | h
    · rw [min_eq_left h, sub_self]
      exact hb i
    · rw [min_eq_right h]
      linarith [(hz i).2]

#print axioms hits
#print axioms joint
#print axioms boxes
end PairSelection
