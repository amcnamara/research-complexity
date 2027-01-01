import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Split

variable {I X Q H : Type} [Fintype I] [Fintype X] [Fintype H]

-- The polar test for M. Its atom factors need not be normalized.
def Test (M z : I → X → ℝ) : Prop :=
  ∀ (u : I → ℝ) (v : X → ℝ), (∀ i, 0 ≤ u i) → (∀ x, 0 ≤ v x) →
    (∀ i x, u i * v x ≤ M i x) →
    (∑ i, ∑ x, z i x * (u i * v x)) ≤ 1

-- A minorant of the split column at a fixed factor. The winning
-- vertex is a function of the entire mixture, independent of the word.
theorem atom {M z : I → X → ℝ} (test : Test M z) (q : I → Q)
    (u : I → ℝ) (V : X → Q → ℝ) (hu : ∀ i, 0 ≤ u i)
    (contact : ∀ i x, u i * V x (q i) ≤ M i x)
    (v : X → ℝ) (w : Q → ℝ) (hv : ∀ x, 0 ≤ v x) (hw : ∀ y, 0 ≤ w y)
    (minor : ∀ x y, v x * w y ≤ V x y) :
    ∑ i, ∑ x, z i x * (u i * (v x * w (q i))) ≤ 1 := by
  have h i x : (u i * w (q i)) * v x ≤ M i x := by
    rw [mul_assoc, mul_comm (w (q i))]
    exact le_trans (mul_le_mul_of_nonneg_left (minor x (q i)) (hu i)) (contact i x)
  have b := test (fun i => u i * w (q i)) v (fun i => mul_nonneg (hu i) (hw _)) hv h
  simp only [mul_assoc] at b
  simpa only [mul_comm (w _) (v _)] using b

-- A dual expectation bound on a selected set of cheap factors.
theorem tail (t mass : H → ℝ) (cheap : Finset H) (B L : ℝ)
    (ht : ∀ i, 0 ≤ t i) (budget : ∑ i, t i ≤ B) (hL : 0 ≤ L)
    (cap : ∀ i ∈ cheap, mass i ≤ L) :
    ∑ i ∈ cheap, t i * mass i ≤ B * L := by
  calc
    _ ≤ ∑ i ∈ cheap, t i * L :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (cap i hi) (ht i)
    _ = (∑ i ∈ cheap, t i) * L := (Finset.sum_mul ..).symm
    _ ≤ _ := mul_le_mul_of_nonneg_right
      ((Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ cheap)
          (fun i _ _ => ht i)).trans budget) hL

-- At the adversarial dilation, the error is nonnegative and small
-- *relative to the actual slack*, even at a tie.
theorem approximate (M Ht T C L δ : ℝ) (hm : 0 ≤ M) (ht : 0 ≤ T)
    (lo : Ht - M ≤ C*T) (hi : M - Ht ≤ C*T)
    (hd : 0 ≤ δ) (scale : 2*C ≤ δ*L) :
    Ht + (L-C)*T ≤ M + L*T ∧ (1-δ)*(M + L*T) ≤ Ht + (L-C)*T := by
  constructor
  · linarith
  · linarith [mul_nonneg hd hm, mul_le_mul_of_nonneg_right scale ht]

omit [Fintype H] in
theorem monomial (s : Finset H) (r : ℝ) (hr : 0 ≤ r) (Y S : H → ℝ)
    (hs : ∀ i, 0 ≤ S i) (lo : ∀ i, r * S i ≤ Y i) :
    r ^ s.card * ∏ i ∈ s, S i ≤ ∏ i ∈ s, Y i := by
  have h := Finset.prod_le_prod (s := s) (fun i _ => mul_nonneg hr (hs i))
    (fun i _ => lo i)
  simpa only [Finset.prod_mul_distrib, Finset.prod_const] using h

#print axioms atom
#print axioms tail
#print axioms approximate
#print axioms monomial
end Split
