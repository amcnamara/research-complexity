import Std

/- Exact integer prices for the whole-weight construction in schedule.md.
   L is the floor of log2 N and r the floor of log2 L.
   The hypotheses model only the integer bounds needed from these logs.
   These are arithmetic lemmas. Circuit comparisons and asymptotics stay external. -/
namespace Schedule

def groups (K T : Nat) := 1 + (K*K - 1) / T

/-- Up to three times as many ballots fit by reducing the groups per ballot. -/
theorem windows {K T : Nat} (pos : 0 < K) (lo : K ≤ T) (hi : T ≤ 3*K) :
    T * (groups K T - 1) + 1 ≤ K*K ∧
    groups K T ≤ K ∧ K ≤ 3 * groups K T := by
  have ht : 0 < T := by omega
  have hp := Nat.mul_pos pos pos
  have fit : T * (groups K T - 1) + 1 ≤ K*K := by
    unfold groups
    rw [Nat.add_sub_cancel_left]
    have := Nat.mul_div_le (K*K-1) T
    omega
  have cover : K*K ≤ T * groups K T := by
    unfold groups
    rw [Nat.mul_add, Nat.mul_one]
    have h := Nat.div_add_mod (K*K-1) T
    have := Nat.mod_lt (K*K-1) ht
    omega
  refine ⟨fit, ?_, ?_⟩
  · by_cases u : groups K T ≤ K
    · exact u
    · have h := Nat.mul_le_mul lo (show K ≤ groups K T - 1 by omega)
      omega
  · have h := Nat.le_trans cover (Nat.mul_le_mul_right (groups K T) hi)
    rw [Nat.mul_comm 3 K, Nat.mul_assoc] at h
    exact Nat.le_of_mul_le_mul_left h pos

theorem exact_groups {K : Nat} (pos : 0 < K) : groups K K = K := by
  obtain ⟨_, bound, _⟩ := windows pos (Nat.le_refl _) (by omega)
  have h := Nat.div_add_mod (K*K-1) K
  have := Nat.mod_lt (K*K-1) pos
  have hh : K*K ≤ K * groups K K := by
    unfold groups
    rw [Nat.mul_add, Nat.mul_one]
    omega
  exact Nat.le_antisymm bound (Nat.le_of_mul_le_mul_left hh pos)

/-- If all T disjoint copies together fit K target records, one copy
    cannot require a positive width w at the same cut cost. -/
theorem quota {T K w : Nat} (lo : K ≤ T) (bound : T*w+1 ≤ K) : w = 0 := by
  by_cases h : 1 ≤ w
  · have u := Nat.mul_le_mul_left T h
    rw [Nat.mul_one] at u
    omega
  omega

/-- The excess in Sheshadri (35) is positive already at 3(K-1)+1.
    After clearing the denominator the deficit is truncated at zero. -/
theorem gap {K a b : Nat}
    (bound : (3*(K-1)+1)*(b-3*a) ≤ 3*(K-1)*b) :
    b ≤ 3*(3*(K-1)+1)*a := by
  rw [Nat.mul_sub_left_distrib, Nat.add_mul (3*(K-1)) 1 b, Nat.one_mul,
    Nat.mul_left_comm _ 3, ← Nat.mul_assoc] at bound
  omega


def thickness (L r : Nat) := L / (r+1)
def bits (B L r : Nat) := B * thickness L r - 1

/-- The payment for the layer exponent leaves 2^(2D) for overhead. -/
theorem layer {N L r B : Nat} (hN : 2^L ≤ N) (hr : 2 ≤ r)
    (hl : 2^r ≤ L) (hu : L < 2*2^r) (hb : B ≤ 2^r) (hp : 0 < B) :
    (bits B L r + 2) ^ thickness L r * 2^(2 * thickness L r) ≤ N^2 := by
  let D := thickness L r
  let K := 2^r
  have dpos : 0 < D := by
    change 1 ≤ L / (r+1)
    rw [Nat.le_div_iff_mul_le (by omega), Nat.one_mul]
    exact Nat.le_trans Nat.lt_two_pow_self hl
  have hd : D < K := by
    change L / (r+1) < K
    rw [Nat.div_lt_iff_lt_mul (by omega)]
    have := Nat.mul_le_mul_left K (show 2 ≤ r+1 by omega)
    rw [Nat.mul_comm K 2] at this
    exact Nat.lt_of_lt_of_le hu this
  have small : bits B L r + 2 ≤ K*K := by
    have h₁ := Nat.mul_le_mul_left B (show D+1 ≤ K from hd)
    rw [Nat.mul_add, Nat.mul_one] at h₁
    have h₂ := Nat.mul_le_mul_right K hb
    have h₃ := Nat.mul_pos hp dpos
    change B*D-1+2 ≤ K*K
    change B*K ≤ K*K at h₂
    omega
  have cost : (2*r)*D+2*D ≤ L*2 := by
    have h : (r+1)*D ≤ L := Nat.mul_div_le L (r+1)
    rw [Nat.add_mul, Nat.one_mul] at h
    rw [Nat.mul_assoc]
    omega
  change (bits B L r + 2)^D * 2^(2*D) ≤ N^2
  calc
    _ ≤ (K*K)^D * 2^(2*D) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left small D)
    _ = 2^((2*r)*D+2*D) := by
      rw [Nat.pow_add, Nat.pow_mul 2 (2*r), show 2*r = r+r by omega, Nat.pow_add]
    _ ≤ 2^(L*2) := Nat.pow_le_pow_right (by decide) cost
    _ ≤ N^2 := by rw [Nat.pow_mul]; exact Nat.pow_le_pow_left hN 2

#print axioms windows
#print axioms exact_groups
#print axioms quota
#print axioms gap
#print axioms layer

end Schedule
