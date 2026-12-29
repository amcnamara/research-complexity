import Std

/- Denominator-cleared core of the list-to-circuit argument.
   Counts p i of successful prefixes out of p 0 equal-weight trials.
   D is twice the padded list size. -/
namespace Lists

private theorem product (p : Nat → Nat) (n : Nat)
    (bad : ∀ i, i < n → 4 * p (i+1) < 3 * p i) :
    4^n * p n ≤ 3^n * p 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e := ih (fun i h => bad i (by omega))
    calc
      4^(n+1) * p (n+1) = 4^n * (4 * p (n+1)) := by rw [Nat.pow_succ, Nat.mul_assoc]
      _ ≤ 4^n * (3 * p n) := Nat.mul_le_mul_left _ (Nat.le_of_lt (bad n (by omega)))
      _ = 3 * (4^n * p n) := by ac_rfl
      _ ≤ 3 * (3^n * p 0) := Nat.mul_le_mul_left _ e
      _ = 3^(n+1) * p 0 := by rw [Nat.pow_succ]; ac_rfl

theorem good_prefix (p : Nat → Nat) (D n : Nat) (pos : 0 < p 0)
    (many : p 0 ≤ D * p n) (large : D * 3^n < 4^n) :
    ∃ i, i < n ∧ 3 * p i ≤ 4 * p (i+1) := by
  apply Classical.byContradiction
  intro fail
  have e := product p n (by
    intro i h
    apply Nat.lt_of_not_le
    exact fun r => fail ⟨i,h,r⟩)
  have wrong : 4^n * p 0 ≤ D * 3^n * p 0 := by
    calc
      _ ≤ 4^n * (D * p n) := Nat.mul_le_mul_left _ many
      _ = D * (4^n * p n) := by ac_rfl
      _ ≤ D * (3^n * p 0) := Nat.mul_le_mul_left _ e
      _ = _ := by ac_rfl
  exact Nat.not_le_of_gt (Nat.mul_lt_mul_of_pos_right large pos) wrong

/-- Two trials per sample for the fair fallback. C is the resulting
    correct count out of 2T. The advantage is at least 1/(4D). -/
theorem gain (T D a b C : Nat) (many : T ≤ D * a) (good : 3 * a ≤ 4 * b)
    (correct : C + a = 2 * b + T) : 2 * D * T + T ≤ 2 * D * C := by
  have h : 2 * T + a ≤ 2 * C := by omega
  have h' := Nat.mul_le_mul_left D h
  rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm D 2] at h'
  omega

#print axioms good_prefix
#print axioms gain

end Lists
