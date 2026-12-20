import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProjectedIntegers

/-- An information set for every successive quotient determines the
whole vector modulo the target power of two. The input is a difference. -/
theorem recover {ι : Type*} (I : Set ι) (J : ℕ) (z : ι → ℤ)
    (off : ∀ i ∈ I, z i = 0)
    (test : ∀ j < J, (∀ i, (2:ℤ)^j ∣ z i) →
      (∀ i ∈ I, 2 ∣ z i / (2:ℤ)^j) → ∀ i, 2 ∣ z i / (2:ℤ)^j) :
    ∀ i, (2:ℤ)^J ∣ z i := by
  suffices all : ∀ k ≤ J, ∀ i, (2:ℤ)^k ∣ z i from all J le_rfl
  intro k
  induction k with
  | zero => simp
  | succ j ih =>
    intro hj i
    have div := ih (Nat.le_of_succ_le hj)
    have even := test j hj div (by
      intro t ht
      simp [off t ht]) i
    obtain ⟨b,hb⟩ := even
    refine ⟨b, ?_⟩
    rw [pow_succ, mul_assoc, ← hb]
    exact (Int.mul_ediv_cancel' (div i)).symm

/-- Distance of each translate from the nearest representative,
in units where its absolute value is at most half a period. -/
theorem shift (r m i : ℤ) (hm : 0 ≤ m) (hr : -m ≤ 2*r) (hi : 1 ≤ i) :
    m*i ≤ 2*(r+m*i) := by
  nlinarith

#print axioms recover
#print axioms shift
end ProjectedIntegers
