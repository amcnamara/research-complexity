import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coupling the raw zero-to-unit minor to two lists of distinct payments.
The probability and geometry inputs are proved separately in result.md. -/
namespace CoupledMinor
open Finset

/-- Choosing the orientation by the eligible bit makes the losing
mismatch cost exactly y and preserves a zero payload until the test. -/
theorem orientation (σ y : ℝ) (bit : σ = 0 ∨ σ = 1) :
    (1 - σ - σ) * (y - σ) * (1 - σ) +
    σ * (1 - σ - σ) * (1 - y - σ) = y := by
  rcases bit with h|h <;> rw [h] <;> ring

/-- The vanishing assumptions on and above the diagonal suffice.
No restrictions on the opposite lower part of the correction are used. -/
theorem minor {n : ℕ} (F G : Matrix (Fin n) (Fin n) ℝ)
    (pay : ∀ i, 0 < F i i)
    (later : ∀ i j, i < j → F i j = 0)
    (kill : ∀ i j, i ≤ j → G i j = 0) :
    0 < (F-G).det := by
  have lo : (F-G).BlockTriangular OrderDual.toDual := by
    intro i j hij
    have h : i < j := hij
    simp [later i j h, kill i j h.le]
  rw [Matrix.det_of_lowerTriangular _ lo]
  exact prod_pos fun i _ => by simpa [kill i i le_rfl] using pay i

/-- Apply on either physical list, preserving the same order of certificates. -/
theorem assign {ι : Type*} [Nonempty ι] [DecidableEq ι] (A : ℕ → Finset ι) (n : ℕ)
    (enough : ∀ i < n, i < (A i).card) :
    ∃ f : ℕ → ι, (∀ i < n, f i ∈ A i) ∧
      (∀ i j, i < j → j < n → f i ≠ f j) := by
  induction n with
  | zero => exact ⟨fun _ => Classical.arbitrary ι, by simp⟩
  | succ n ih =>
    obtain ⟨f, mem, diff⟩ := ih (fun i h => enough i (by omega))
    have h : ((range n).image f).card < (A n).card := by
      exact lt_of_le_of_lt (card_image_le.trans (card_range n).le) (enough n (by omega))
    obtain ⟨a, ha, fresh⟩ := exists_mem_not_mem_of_card_lt_card h
    refine ⟨fun i => if i = n then a else f i, ?_, ?_⟩
    · intro i hi
      dsimp only
      split
      · subst i
        exact ha
      · exact mem i (by omega)
    · intro i j hij hj
      dsimp only
      rw [if_neg (show i ≠ n by omega)]
      split
      · intro eq
        exact fresh (mem_image.mpr ⟨i, mem_range.mpr (by omega), eq⟩)
      · exact diff i j hij (by omega)

/-- Dropping an initial block of depth d covers all later support deficits. -/
theorem available (m h d used slots : ℕ)
    (usedBound : used < (h-d)*m)
    (slotsBound : h*m ≤ slots + d*m) : used < slots := by
  rw [Nat.sub_mul] at usedBound
  omega

/-- All expectations below are in units multiplied by the payload size.
'bits' pays once for the common experiment. -/
theorem prediction {bad b correct err missed length bits dims logs : ℝ}
    (hits : bad ≤ b + 8*(correct+err+missed))
    (code : correct ≤ 2*(length+err))
    (loss : err+missed ≤ dims) (nn : 0 ≤ missed)
    (message : length ≤ bits + dims + 2*logs) :
    bad ≤ b + 16*bits + 40*dims + 32*logs := by linarith

#print axioms orientation
#print axioms minor
#print axioms assign
#print axioms available
#print axioms prediction
end CoupledMinor
