import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic

/-! Keep the full physical H part of each column payable in H.
Outside H retain only rows in the large-neighbor set. -/
open Matrix
namespace CutReadout

variable {L J : Type} [Fintype L] [Fintype J]

noncomputable def keep (Y : Matrix L J ℝ) (H N : Set L) : Matrix L J ℝ := by
  classical
  exact Matrix.of fun l j =>
    if l ∈ H then (if ∃ k ∈ H, 1 ≤ Y k j then Y l j else 0)
    else if l ∈ N then Y l j else 0

theorem selective_rank (Y : Matrix L J ℝ) (H N : Set L)
    (nonneg : ∀ l j, 0 ≤ Y l j)
    (good : ∀ l j, 1 ≤ Y l j → l ∈ N)
    (robust : ∀ R : Matrix L J ℝ, (∀ l j, |R l j - Y l j| ≤ 1) →
      R.rank = Fintype.card J) :
    (keep Y H N).rank = Fintype.card J := by
  classical
  apply robust
  intro l j
  have zero_ok (h : ¬1 ≤ Y l j) : |(0 : ℝ) - Y l j| ≤ 1 := by
    rw [zero_sub, abs_neg, abs_of_nonneg (nonneg _ _)]
    exact (lt_of_not_ge h).le
  simp only [keep, of_apply]
  split
  · rename_i hl
    split
    · simp
    · rename_i no
      exact zero_ok fun hi => no ⟨l, hl, hi⟩
  · split
    · simp
    · rename_i hn
      exact zero_ok fun hi => hn (good l j hi)

#print axioms selective_rank
end CutReadout
