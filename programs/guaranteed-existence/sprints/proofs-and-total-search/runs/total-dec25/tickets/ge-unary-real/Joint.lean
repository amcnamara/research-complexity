import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace RealJoint
open Finset

-- Pair up leaves of a signed search where an unread bit remains.
-- Survivors with nonzero value must contain every compulsory mark.
theorem compulsory {V : Type*} [DecidableEq V] (U D : Finset V)
    (f : Finset V → ℝ) (flip : Finset V → Finset V)
    (hd : D ⊆ U)
    (bound : ∀ M ⊆ U, |f M| ≤ 1)
    (stays : ∀ M ⊆ U, flip M ⊆ U)
    (inv : ∀ M ⊆ U, flip (flip M) = M)
    (cancel : ∀ M ⊆ U, ¬D ⊆ M → f (flip M) = -f M) :
    |∑ M ∈ U.powerset, f M| ≤ (2:ℝ)^(U.card - D.card) := by
  let G := U.powerset.filter (D ⊆ ·)
  have gc : G.card ≤ 2^(U.card - D.card) := by
    rw [← card_sdiff hd, ← card_powerset]
    apply card_le_card_of_injOn (fun M => M \ D)
    · intro M hm
      exact mem_powerset.mpr (sdiff_subset_sdiff (mem_powerset.mp (mem_filter.mp hm).1)
        (Subset.refl D))
    · intro M hm N hn eq
      change M \ D = N \ D at eq
      rw [← sdiff_union_of_subset (mem_filter.mp hm).2, eq,
        sdiff_union_of_subset (mem_filter.mp hn).2]
  have eq : ∑ M ∈ U.powerset, f (flip M) = ∑ M ∈ U.powerset, f M := by
    refine sum_bij (fun M _ => flip M) ?_ ?_ ?_ (fun _ _ => rfl)
    · exact fun M h => mem_powerset.mpr (stays M (mem_powerset.mp h))
    · intro M hm N hn e
      exact (inv M (mem_powerset.mp hm)).symm.trans
        ((congrArg flip e).trans (inv N (mem_powerset.mp hn)))
    · intro M hm
      exact ⟨flip M, mem_powerset.mpr (stays M (mem_powerset.mp hm)),
        inv M (mem_powerset.mp hm)⟩
  have restrict :
      (∑ M ∈ G, (f M + f (flip M))) = ∑ M ∈ U.powerset, (f M + f (flip M)) := by
    apply sum_subset (filter_subset _ _)
    intro M hm h
    have neg : ¬D ⊆ M := fun e => h (mem_filter.mpr ⟨hm, e⟩)
    rw [cancel M (mem_powerset.mp hm) neg, add_neg_cancel]
  have est : |∑ M ∈ G, (f M + f (flip M))| ≤ (G.card : ℝ) * 2 := by
    calc
      _ ≤ ∑ M ∈ G, |f M + f (flip M)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ _ ∈ G, (2:ℝ) := by
        apply sum_le_sum
        intro M h
        have sub := mem_powerset.mp (mem_filter.mp h).1
        exact (abs_add_le _ _).trans (by linarith [bound M sub, bound _ (stays M sub)])
      _ = _ := by simp
  rw [restrict, sum_add_distrib, eq, ← two_mul, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)] at est
  have gc' : (G.card : ℝ) ≤ (2:ℝ)^(U.card - D.card) := by exact_mod_cast gc
  linarith

-- The signed test is independent of the full list of real coefficients.
theorem price {I : Type*} (T : Finset I) (weight value : I → ℝ) (n : ℕ)
    (identity : ∑ i ∈ T, weight i * value i = 1)
    (peak : ∀ i ∈ T, |value i| ≤ 1 / (2:ℝ)^n) :
    (2:ℝ)^n ≤ ∑ i ∈ T, |weight i| := by
  have e : (1:ℝ) ≤ (∑ i ∈ T, |weight i|) * (1 / 2^n) := by
    calc
      _ = |∑ i ∈ T, weight i * value i| := by rw [identity, abs_one]
      _ ≤ ∑ i ∈ T, |weight i * value i| := abs_sum_le_sum_abs _ _
      _ ≤ _ := by
        rw [sum_mul]
        apply sum_le_sum
        intro i hi
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (peak i hi) (abs_nonneg _)
  rw [← mul_div_assoc, mul_one, le_div_iff₀ (by positivity), one_mul] at e
  exact e

#print axioms compulsory
#print axioms price
end RealJoint
