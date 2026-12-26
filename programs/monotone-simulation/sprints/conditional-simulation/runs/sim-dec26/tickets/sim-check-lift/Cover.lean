import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

/- The covering hypothesis can be invoked anew on the remaining set.
   A member of the admissible family represents the entire acceptance set
   of a sound copy, including any accepted words outside the target layer. -/
namespace LiftCheck
open Finset

variable {W : Type} [DecidableEq W]

theorem residual (U : Finset W) (F : Finset W → Prop) (δ : ℝ)
    (step : ∀ V ⊆ U, V.Nonempty →
      ∃ A, F A ∧ (V.card : ℝ)*(δ/16) ≤ (V ∩ A).card)
    (m : ℕ) :
    ∃ G : Finset (Finset W), G.card ≤ m ∧ (∀ A ∈ G, F A) ∧
      ((U \ G.biUnion id).card : ℝ) ≤ U.card * Real.exp (-(m:ℝ)*(δ/16)) := by
  induction m with
  | zero => exact ⟨∅, by simp, by simp, by simp⟩
  | succ m ih =>
    obtain ⟨G, hc, hf, he⟩ := ih
    let V := U \ G.biUnion id
    by_cases hn : V.Nonempty
    · obtain ⟨A, ha, h⟩ := step V sdiff_subset hn
      refine ⟨insert A G, (card_insert_le A G).trans (Nat.succ_le_succ hc), ?_, ?_⟩
      · exact fun B hb => (mem_insert.mp hb).elim (fun e => e.symm ▸ ha) (hf B)
      have eq : U \ (insert A G).biUnion id = V \ A := by
        rw [biUnion_insert]
        ext x
        simp only [V, mem_sdiff, mem_union, id_eq]
        tauto
      have cnt : ((V \ A).card : ℝ) + (V ∩ A).card = V.card := by
        exact_mod_cast card_sdiff_add_card_inter V A
      rw [eq]
      calc
        _ ≤ (V.card : ℝ) * (1 - δ/16) := by linarith
        _ ≤ (V.card : ℝ) * Real.exp (-(δ/16)) :=
          mul_le_mul_of_nonneg_left (by linarith [Real.add_one_le_exp (-(δ/16))])
            (by positivity)
        _ ≤ (U.card : ℝ) * Real.exp (-(m:ℝ)*(δ/16)) * Real.exp (-(δ/16)) :=
          mul_le_mul_of_nonneg_right he (Real.exp_pos _).le
        _ = _ := by rw [mul_assoc, ← Real.exp_add, Nat.cast_succ]; ring_nf
    · refine ⟨G, hc.trans (Nat.le_succ m), hf, ?_⟩
      have hz : U \ G.biUnion id = ∅ := not_nonempty_iff_eq_empty.mp hn
      rw [hz, card_empty, Nat.cast_zero]
      positivity

theorem cover (U : Finset W) (F : Finset W → Prop) (δ : ℝ)
    (step : ∀ V ⊆ U, V.Nonempty →
      ∃ A, F A ∧ (V.card : ℝ)*(δ/16) ≤ (V ∩ A).card)
    (r m : ℕ) (size : U.card ≤ 2^r) (price : 16*((r:ℝ)+1) ≤ m*δ) :
    ∃ G : Finset (Finset W), G.card ≤ m ∧ (∀ A ∈ G, F A) ∧ U ⊆ G.biUnion id := by
  obtain ⟨G, hc, hf, he⟩ := residual U F δ step m
  have cap : (U.card : ℝ) ≤ Real.exp 1 ^ r :=
    (show (U.card:ℝ) ≤ (2:ℝ)^r by exact_mod_cast size).trans
      (pow_le_pow_left₀ (by norm_num) (by linarith [Real.add_one_le_exp 1]) _)
  have small : ((U \ G.biUnion id).card : ℝ) < 1 := by
    apply he.trans_lt
    apply (mul_le_mul_of_nonneg_right cap (Real.exp_pos _).le).trans_lt
    rw [← Real.exp_nat_mul, ← Real.exp_add, Real.exp_lt_one_iff]
    linarith
  have sn : (U \ G.biUnion id).card < 1 := by exact_mod_cast small
  exact ⟨G, hc, hf, sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp (by omega))⟩

#print axioms residual
#print axioms cover
end LiftCheck
