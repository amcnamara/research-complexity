import Std

/- Core inequalities of the paired-cut construction. No external lower bound. -/
namespace FairCuts

/-- In one pair, the common odd count is rounded down and both even counts
    are rounded up. The variables A, B, C stand for the three ideal counts
    scaled by the common denominator d. A true word gains g votes. -/
theorem round_pair (A B C d o e f g : Int)
    (hodd : d * o ≤ A) (hodd' : A < d * o + d)
    (hprev' : d * e < B + d)
    (hnext : C ≤ d * f) (gain : 2 * d ≤ d * g) :
    A - B < d * (o + g - e) ∧ d * (o - f) ≤ A - C := by
  rw [Int.mul_sub, Int.mul_add, Int.mul_sub]
  omega

/-- Carve two prefix blocks out of an interior threshold. The rejections
    in the first block are D. In the second they number r. -/
theorem allocate (G M L D : Nat) (hm : 0 < M) (hd : D ≤ M)
    (low : 2 * M ≤ L) (high : L + 3 * M ≤ G * M) :
    ∃ p r : Nat, 1 ≤ p ∧ p + 3 ≤ G ∧ r < M ∧ L = p * M + D + r := by
  let p := (L - D) / M
  let r := (L - D) % M
  have hr : r < M := Nat.mod_lt _ hm
  have decomp : p * M + r = L - D := by
    rw [Nat.mul_comm, Nat.add_comm]
    exact Nat.mod_add_div _ _
  have hp : 1 ≤ p := by
    exact (Nat.le_div_iff_mul_le hm).mpr (by omega)
  have hg : p + 3 ≤ G := by
    apply Nat.le_of_mul_le_mul_right _ hm
    rw [Nat.add_mul]
    omega
  exact ⟨p, r, hp, hg, hr, by omega⟩

/-- When the same row contains the boundaries at zero and one, removing
    the baseline from the bottom exactly pays for adding it at the top. -/
theorem endpoints (H J g : Nat) (h : J ≤ H) :
    H - J + (J + g) = H + g := by omega

/-- If the first g positions in an upward prefix order were rejected,
    positive principal terms for two incomparable positions give the
    desired partial rows. Every later position is unconditional. -/
theorem guarded (g r : Nat) (a b : Prop)
    (u v : Prop) (uAbove : u → g ≤ r) (vAbove : v → g + 1 ≤ r)
    (uAt : r = g → u) (vAt : r = g + 1 → v)
    (incomp : r = g + 1 → ¬u) :
    (g + 2 ≤ r ∨ (u ∧ a) ∨ (v ∧ b)) ↔
    (g + 2 ≤ r ∨ (r = g ∧ a) ∨ (r = g + 1 ∧ b)) := by
  constructor
  · rintro (later | ⟨hu, ha⟩ | ⟨hv, hb⟩)
    · exact Or.inl later
    · have h := uAbove hu
      have h' : r ≠ g + 1 := fun heq => incomp heq hu
      rcases (show g + 2 ≤ r ∨ r = g by omega) with endp | eq
      · exact Or.inl endp
      · exact Or.inr (Or.inl ⟨eq, ha⟩)
    · have h := vAbove hv
      rcases (show g + 2 ≤ r ∨ r = g + 1 by omega) with endp | eq
      · exact Or.inl endp
      · exact Or.inr (Or.inr ⟨eq, hb⟩)
  · rintro (later | ⟨eq, ha⟩ | ⟨eq, hb⟩)
    · exact Or.inl later
    · exact Or.inr (Or.inl ⟨uAt eq, ha⟩)
    · exact Or.inr (Or.inr ⟨vAt eq, hb⟩)

#print axioms round_pair
#print axioms allocate
#print axioms endpoints
#print axioms guarded
end FairCuts
