import Std

namespace HostSample

/- b counts large vertices. If two components merge, the jump in
   this count is bounded by twice the size cutoff. -/
def large (h n : Nat) : Nat := if h ≤ n then n else 0

theorem jump (h a b : Nat) :
    large h a + large h b ≤ large h (a+b) ∧
    large h (a+b) ≤ large h a + large h b + 2*h := by
  unfold large
  split <;> split <;> split <;> omega

/- K times the weight is the reference. This branch of a positive
   threshold test is nontrivial on just one input layer. -/
theorem layer (K w r t b : Nat) (bd : b ≤ K)
    (lo : K*r < t) (hi : t ≤ K*(r+1))
    (on : Prop) (good : w = r+1 → (on ↔ t+b ≤ K*w)) :
    (r+1 < w ∨ (r+1 ≤ w ∧ on)) ↔
      t ≤ K*w-b := by
  by_cases eq : w = r+1
  · rw [good eq]
    omega
  · by_cases e : r+1 < w
    · have step := Nat.mul_le_mul_left K (show r+1+1 ≤ w by omega)
      rw [Nat.mul_succ K (r+1)] at step
      omega
    · have := Nat.mul_le_mul_left K (show w ≤ r by omega)
      omega

/- The numerical increment condition alone gives monotonicity.
   The layer construction above uses the stronger absolute bound. -/
theorem credit (K w b b' : Nat) (change : b' ≤ b+K) :
    K*w-b ≤ K*(w+1)-b' := by
  rw [Nat.mul_succ]
  omega

/- B = 8a. The coarse weight correction is x and its nonnegative
   truncation error is z. H is the true credit and e its estimate. -/
theorem window (a x z H e b r : Nat) (error : z < a)
    (ref : H+b = x+z) (upper : e ≤ H+a) (lower : H ≤ e+a)
    (band : r < 4*a) :
    ∃ j, j < 8*a ∧ e+b+r+a = x+j := by
  exact ⟨e+b+r+a-x, by omega, by omega⟩

theorem cut (x j rest bit a : Nat) (val : rest+bit+a = x+j) :
    (x+j ≤ rest+a ↔ bit = 0) := by omega

theorem recover (x j rest r test a : Nat) (val : rest+r+a = x+j) :
    (test ≤ r ∧ x+j ≤ rest+a+test ↔ test = r) := by omega

theorem bucket (s k w i : Nat) (lo : s*k ≤ w)
    (test : w < s*(i+1)) : k ≤ i := by
  by_cases bad : i+1 ≤ k
  · have := Nat.mul_le_mul_left s bad
    omega
  · omega

/- For one Bernoulli trial of probability 1/D, the D equiprobable
   outcomes have centred errors (D-1)x once and -x otherwise. -/
theorem trial (d x : Nat) :
    (d*x)^2 + d*x^2 = (d+1)*(d*x^2) := by
  simp only [Nat.pow_two, Nat.add_mul, Nat.one_mul]
  rw [Nat.mul_mul_mul_comm]
  simp only [Nat.mul_assoc]

/- This is the numerical Chebyshev step after clearing the number
   of equally weighted outcomes. The cap failure has its own count. -/
theorem losses (mass oversize deviations a energy : Nat)
    (positive : 0 < a)
    (cap : 8*oversize ≤ mass)
    (bad : deviations * a ≤ energy)
    (bound : 8*energy ≤ mass*a) :
    4*(oversize + deviations) ≤ mass := by
  have tmp : 8*deviations * a ≤ mass*a := by
    rw [Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left 8 bad) bound
  have := Nat.le_of_mul_le_mul_right tmp positive
  omega

#print axioms trial
#print axioms losses
#print axioms jump
#print axioms layer
#print axioms credit
#print axioms window
#print axioms cut
#print axioms recover
#print axioms bucket
end HostSample
