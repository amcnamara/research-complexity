import Mathlib.Tactic

/-! Integral padding gap after multiplying out the denominator.
The construction, route counts and promise lower bound are hand proofs. -/
namespace LiftThree.Imbalance
open Finset

/-- An imbalanced component can only receive the smaller of its two budgets. -/
theorem pad_gap (w m a b z E : ℕ) (hw : 4 ≤ w)
    (hex : w * z ≤ 2*w*m*b + E)
    (hsize : w * z ≤ (2*w-6)*m*a + 6*m*b + E) :
    w*z + (2*w-6)*m*(b-a) ≤ 2*w*m*b + E := by
  by_cases h : b ≤ a
  · simpa [Nat.sub_eq_zero_of_le h] using hex
  have hsplit : 2*w*m*b = (2*w-6)*m*a + 6*m*b + (2*w-6)*m*(b-a) := by
    have hl : 6 ≤ 2*w := by omega
    calc
      _ = ((2*w-6)+6)*m*b := by rw [Nat.sub_add_cancel hl]
      _ = (2*w-6)*m*b + 6*m*b := by ring
      _ = _ := by
        rw [Nat.mul_sub]
        have hle := Nat.mul_le_mul_left ((2*w-6)*m) (show a ≤ b by omega)
        omega
  omega

/-- Sum the disjoint charges of any finite component partition. -/
theorem all_gap {I : Type*} (U : Finset I) (w m : ℕ) (a b z E : I → ℕ) (hw : 4 ≤ w)
    (he : ∀ i ∈ U, w*z i ≤ 2*w*m*b i + E i)
    (hs : ∀ i ∈ U, w*z i ≤ (2*w-6)*m*a i + 6*m*b i + E i) :
    w*(∑ i ∈ U, z i) + (2*w-6)*m*(∑ i ∈ U, (b i-a i)) ≤
      2*w*m*(∑ i ∈ U, b i) + ∑ i ∈ U, E i := by
  simp only [mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun i hi => pad_gap _ _ _ _ _ _ hw (he i hi) (hs i hi)

theorem bias (w m n gap score E : ℕ) (hw : 4 ≤ w)
    (hd : w*n ≤ w*gap + 4*n)
    (hs : w*score + (2*w-6)*m*gap ≤ 2*w*m*n + E)
    (he : E ≤ m*n) : w*score ≤ 15*m*n := by
  have l : 6 ≤ 2*w := by omega
  have h0 := Nat.mul_le_mul_left (2*w-6) (Nat.mul_le_mul_left m hd)
  have h1 := Nat.mul_le_mul_left w hs
  have h2 := Nat.mul_le_mul_left w he
  have h3 : 2*w-6+6 = 2*w := Nat.sub_add_cancel l
  generalize hx : 2*w-6 = x at h0 h1 h3
  apply Nat.le_of_mul_le_mul_left _ (show 0 < w by omega)
  have h4 := congrArg (fun j => j*w*m*n) h3
  have h5 := congrArg (fun j => 4*j*m*n) h3
  nlinarith [Nat.zero_le (m*n)]

#print axioms pad_gap
#print axioms all_gap
#print axioms bias
end LiftThree.Imbalance
