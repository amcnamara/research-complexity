import Travel

/-!
Count a prefix label, one traversal offset, and one eighth-row
chunk. The remaining phase and bounded counters are polynomial.
-/
namespace DegreeRows

theorem discounted (d k : ℕ) : 16^d * dim d k ≤ 17^d * 16^k := by
  induction d generalizing k with
  | zero => simp [monomialZero]; exact Nat.one_le_pow _ _ (by decide)
  | succ d ih =>
    cases k with
    | zero =>
      simp only [onlyStart,pow_zero,mul_one]
      exact Nat.pow_le_pow_left (by decide) _
    | succ k =>
      rw [pascal,pow_succ,pow_succ,pow_succ]
      have h := ih (k+1)
      rw [pow_succ 16 k] at h
      linarith only [h,ih k]

theorem increase (k : ℕ) : Monotone (fun d => dim d k) := by
  apply monotone_nat_of_le_succ
  intro d
  cases k with
  | zero => simp [onlyStart]
  | succ k => rw [pascal]; exact Nat.le_add_right _ _

theorem labels {d k a : ℕ} (len : d ≤ 8*a) (budget : 4*k ≤ a) :
    dim d k ≤ 2^(2*a) := by
  apply le_trans (increase k len)
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 16^(8*a) by positivity)
  apply le_trans (discounted (8*a) k)
  have h : 17^(8*a) ≤ 16^(8*a)*2^a := by
    rw [pow_mul,pow_mul,← mul_pow]
    exact Nat.pow_le_pow_left (by decide) a
  have g : 16^k ≤ 2^a := by
    have up := Nat.pow_le_pow_right (by decide : 0 < 2) budget
    rwa [pow_mul] at up
  rw [two_mul,pow_add,← mul_assoc]
  exact Nat.mul_le_mul h g

theorem control {d k a p : ℕ} (len : d ≤ 8*a) (budget : 4*k ≤ a)
    (poly : p ≤ 2^(3*a)) : p * dim d k * dim d k * 2^a ≤ 2^(8*a) := by
  have h := labels len budget
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul (Nat.mul_le_mul poly h) h))
  rw [← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

end DegreeRows
#print axioms DegreeRows.discounted
#print axioms DegreeRows.increase
#print axioms DegreeRows.labels
#print axioms DegreeRows.control
