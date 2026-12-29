import Mathlib.Tactic

namespace LiftThree.Guard.Dimensions

/-- A local alternative fits on the selected bin only at the true dimension.
    Outside contributions may include an arbitrary unweighted remainder. -/
theorem exact_label (lo w rest d e : ℕ)
    (inside : lo ≤ rest + w * d) (under : rest + w * d < lo + w)
    (sub : e ≤ d) : lo ≤ rest + w * e ↔ e = d := by
  constructor
  · intro h
    by_contra hne
    have hstep := Nat.mul_le_mul_left w (show e + 1 ≤ d by omega)
    rw [Nat.mul_add, Nat.mul_one] at hstep
    omega
  · rintro rfl
    exact inside

/-- Summing odd local choices cannot leave the common affine relation.
    The finite sums below are the odd subsets of columns over the binary field. -/
theorem odd (α : Type) [AddCommGroup α] (s : Finset α)
    (c : α) (H : AddSubgroup α) (hh : ∀ x ∈ s, x - c ∈ H)
    (hc : c + c = 0) (hs : Odd s.card) :
    (∑ x ∈ s, x) - c ∈ H := by
  have h : ∑ x ∈ s, (x - c) ∈ H := H.sum_mem hh
  rw [Finset.sum_sub_distrib, Finset.sum_const] at h
  obtain ⟨n, hn⟩ := hs
  rw [hn, add_smul, one_smul, mul_comm 2, mul_smul, two_smul, hc,
    smul_zero, zero_add] at h
  exact h

/-- The data propagation update is positive. -/
theorem support_mono {ι α : Type} (p q : ι → α → Prop) (pq : ∀ i a, p i a → q i a)
    (test : ι → α → Prop) (h : ∀ i, ∃ a, p i a ∧ test i a) :
    ∀ i, ∃ a, q i a ∧ test i a := by
  intro i
  obtain ⟨a, ha, t⟩ := h i
  exact ⟨a, pq i a ha, t⟩

#print axioms exact_label
#print axioms odd
#print axioms support_mono

end LiftThree.Guard.Dimensions
