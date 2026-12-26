import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace ShallowSwitch

/-- A decoded endpoint set suffices to recover the next block's queries.
    'past' includes vertices already named, while 'asked' records queried edges. -/
theorem queries {E V : Type} (ends : E → Set V) (live past fresh : Set V)
    (term asked : Set E) (hp : past ⊆ live) (hf : fresh ⊆ live)
    (cover : ∀ e ∈ term, e ∉ asked → ends e ⊆ live → ends e ⊆ past ∪ fresh) :
    {e | e ∈ term ∧ e ∉ asked ∧ ends e ⊆ live} =
    {e | e ∈ term ∧ e ∉ asked ∧ ends e ⊆ past ∪ fresh} := by
  ext e
  constructor
  · rintro ⟨ht, ha, he⟩
    exact ⟨ht, ha, cover e ht ha he⟩
  · rintro ⟨ht, ha, he⟩
    exact ⟨ht, ha, he.trans (Set.union_subset hp hf)⟩

/-- Weighted encoding, allowing many random completions per source.
    Each target (including its code) decodes to at most one source. -/
theorem weighted {A B : Type} [Fintype A] [Fintype B]
    (source : A → ℝ) (target : B → ℝ) (charge : A → B → ℝ)
    (decode : B → Option A) (scale : ℝ)
    (row : ∀ a, scale * source a ≤ ∑ b, charge a b)
    (nonneg : ∀ b, 0 ≤ target b)
    (price : ∀ a b, charge a b ≤ target b)
    (unique : ∀ a b, decode b ≠ some a → charge a b = 0) :
    scale * (∑ a, source a) ≤ ∑ b, target b := by
  classical
  rw [Finset.mul_sum]
  refine le_trans (Finset.sum_le_sum (fun a _ => row a)) ?_
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro b _
  cases h : decode b with
  | none =>
    rw [Finset.sum_eq_zero (fun a _ => unique a b (by simp [h]))]
    exact nonneg b
  | some a =>
    rw [Finset.sum_eq_single a]
    · exact price a b
    · intro a' _ ne
      exact unique a' b (by simp [h, Ne.symm ne])
    · simp

#print axioms queries
#print axioms weighted

end ShallowSwitch
