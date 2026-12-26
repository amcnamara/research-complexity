import Std

/- Capacity of consecutive weight bands. Index 0 is a real band. -/
namespace K3Slack

def span (m t spare : Nat) := m / (spare / t + 1) + 1

theorem fits {m t spare D : Nat} (ht : 0 < t) (hd : 0 < D) :
    t * (m / D) ≤ spare ↔ span m t spare ≤ D := by
  unfold span
  rw [Nat.mul_comm, ← Nat.le_div_iff_mul_le ht,
      ← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hd, Nat.mul_comm]
  exact (Nat.div_lt_iff_lt_mul (Nat.succ_pos (spare / t))).symm

theorem all_fit (m t spare : Nat) (ht : 0 < t) :
    t * (m / span m t spare) ≤ spare :=
  (fits ht (Nat.succ_pos _)).mpr (Nat.le_refl _)

theorem two_halves (m t q : Nat) (ht : 0 < t) :
    t * (m / span m t (2^q)) + (2^q - 1) < 2^(q+1) := by
  rw [Nat.pow_succ]
  have := all_fit m t (2^q) ht
  have := Nat.two_pow_pos q
  omega

-- Fit a sum of local bands into the positive-weight count for a global band.
theorem same_budget (m t d k : Nat) (hm : 0 < m) (ht : 0 < t)
    (cover : t*m ≤ k*d) : t * (m / (d+1)) < k := by
  have h := Nat.div_mul_le_self m (d+1)
  rw [Nat.mul_add, Nat.mul_one] at h
  have small : m / (d+1) * d < m := by
    by_cases z : m / (d+1) = 0
    · rw [z, Nat.zero_mul]; exact hm
    exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right (Nat.pos_of_ne_zero z)) h
  have strict := Nat.mul_lt_mul_of_pos_left small ht
  rw [← Nat.mul_assoc] at strict
  exact Nat.lt_of_mul_lt_mul_right (Nat.lt_of_lt_of_le strict cover)

#print axioms same_budget
#print axioms fits
#print axioms all_fit
#print axioms two_halves
end K3Slack
