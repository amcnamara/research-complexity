import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/-! A ternary difference encodes a bit on just the second part of a join.
The anchor sum is A, bounded by q. The switch indicator for a negative
difference is exactly z*(z-1)/2. -/
namespace WallReversals

def switchCost (q A z : ℤ) := (q + 1) * (z * (z - 1) / 2) + z*A

theorem switchSpec {q A z : ℤ} (hA : 0 ≤ A) (hq : A ≤ q)
    (hz : -1 ≤ z ∧ z ≤ 1) :
    0 ≤ switchCost q A z ∧
    (switchCost q A z = 0 ↔ z = 0 ∨ (z = 1 ∧ A = 0)) := by
  have h : z = -1 ∨ z = 0 ∨ z = 1 := by omega
  rcases h with h | h | h <;> subst z <;> simp [switchCost] <;> omega

theorem dataSpec {d z : ℤ}
    (hd : -1 ≤ d ∧ d ≤ 1) (hz : -1 ≤ z ∧ z ≤ 1) :
    0 ≤ d*(d-z) ∧ (d*(d-z) = 0 ↔ d = 0 ∨ d = z) := by
  have h : d = -1 ∨ d = 0 ∨ d = 1 := by omega
  rcases h with h | h | h <;> subst d <;> simp <;> omega

theorem zeroModes {ι : Type*} (s : Finset ι) (d : ι → ℤ)
    {q A z : ℤ} (hA : 0 ≤ A) (hq : A ≤ q) (hz : -1 ≤ z ∧ z ≤ 1)
    (hd : ∀ i ∈ s, -1 ≤ d i ∧ d i ≤ 1) :
    let H := switchCost q A z + ∑ i ∈ s, d i * (d i - z)
    0 ≤ H ∧ (H = 0 ↔
      (z = 0 ∧ ∀ i ∈ s, d i = 0) ∨
      (z = 1 ∧ A = 0 ∧ ∀ i ∈ s, d i = 0 ∨ d i = 1)) := by
  have hs := switchSpec hA hq hz
  have ht : ∀ i ∈ s, 0 ≤ d i * (d i - z) :=
    fun i hi => (dataSpec (hd i hi) hz).1
  have hn := Finset.sum_nonneg ht
  refine ⟨add_nonneg hs.1 hn, ?_⟩
  dsimp only
  rw [add_eq_zero_iff_of_nonneg hs.1 hn, hs.2, Finset.sum_eq_zero_iff_of_nonneg ht]
  constructor
  · rintro ⟨h | ⟨h, hA0⟩, ht0⟩
    · subst z
      exact Or.inl ⟨rfl, fun i hi => by
        simpa using (dataSpec (hd i hi) hz).2.mp (ht0 i hi)⟩
    · subst z
      exact Or.inr ⟨rfl, hA0, fun i hi => (dataSpec (hd i hi) hz).2.mp (ht0 i hi)⟩
  · rintro (⟨h, h0⟩ | ⟨h, hA0, h1⟩)
    · exact ⟨Or.inl h, fun i hi => (dataSpec (hd i hi) hz).2.mpr (Or.inl (h0 i hi))⟩
    · subst z
      exact ⟨Or.inr ⟨rfl, hA0⟩, fun i hi => (dataSpec (hd i hi) hz).2.mpr (h1 i hi)⟩

#print axioms switchSpec
#print axioms dataSpec
#print axioms zeroModes

end WallReversals
