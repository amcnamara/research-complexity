import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Tauto

namespace ThresholdTruncation
open Finset
variable {α : Type*} [DecidableEq α]

def flip (S J : Finset α) := (S \ J) ∪ (J \ S)

theorem width (S J : Finset α) : (flip S J).card ≤ S.card + J.card := by
  exact (card_union_le _ _).trans (Nat.add_le_add
    (card_le_card sdiff_subset) (card_le_card sdiff_subset))

theorem undo (S J : Finset α) : flip (flip S J) J = S := by
  ext i
  simp only [flip, mem_union, mem_sdiff]
  tauto

/-- A multiplier with nonzero character coefficients only on A. -/
def mix (A : Finset (Finset α)) (a f : Finset α → ℝ) (S : Finset α) :=
  ∑ J ∈ A, a J * f (flip S J)

def keep (K : ℕ) (f : Finset α → ℝ) (T : Finset α) :=
  if T.card ≤ K then f T else 0

/-- Truncation before multiplication preserves the entire low band. -/
theorem low (A : Finset (Finset α)) (a f : Finset α → ℝ)
    (R w : ℕ) (hw : ∀ J ∈ A, J.card ≤ w) (S : Finset α) (hs : S.card ≤ R) :
    mix A a (keep (R+w) f) S = mix A a f S := by
  apply sum_congr rfl
  intro J hj
  have h := (width S J).trans (Nat.add_le_add hs (hw J hj))
  simp [keep, h]

/-- No coefficient of the multiplier times the truncated test is outside
the interpolation range. -/
theorem high (A : Finset (Finset α)) (a f : Finset α → ℝ)
    (R w : ℕ) (hw : ∀ J ∈ A, J.card ≤ w) (S : Finset α)
    (hs : R+w+w < S.card) : mix A a (keep (R+w) f) S = 0 := by
  apply sum_eq_zero
  intro J hj
  have bound := width (flip S J) J
  rw [undo] at bound
  have hj' := hw J hj
  have off : ¬(flip S J).card ≤ R+w := by omega
  simp [keep, off]

theorem exponent (R d t : ℕ) (hd : d ≤ R) (ht : R < t) :
    7*d + 4*R + 11 ≤ 11*t := by omega

#print axioms low
#print axioms high
#print axioms exponent
end ThresholdTruncation
