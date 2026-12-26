import Std

/- Work pointwise at one active word of weight k. The response H t is the
   positive certificate on this word and the t-th prefix of the ignored bits.
   Only the low yes and high no constraints on this chain are assumed. -/

namespace BandLayers

def shift (p u a t : Nat) := min p (t + u - a)

theorem translate {k p u v a t : Nat} (low : k ≤ u) (high : v ≤ p)
    (start : a ≤ k + t) (stop : k + t + u ≤ a + v) :
    shift p u a t ≤ p ∧ u - k ≤ shift p u a t ∧ shift p u a t ≤ v - k := by
  unfold shift
  omega

theorem shiftedBand {k p u v a t : Nat} (low : k ≤ u) (high : v ≤ p)
    (start : a ≤ k + t) (stop : k + t + u ≤ a + v)
    (value : Prop) (H : Nat → Prop)
    (positive : ∀ i j, i ≤ j → j ≤ p → H i → H j)
    (accept : value → H (u - k)) (reject : H (v - k) → value) :
    H (shift p u a t) ↔ value := by
  obtain ⟨hp, lo, hi⟩ := translate low high start stop
  exact ⟨fun b => reject (positive _ _ hi (by omega) b),
    fun b => positive _ _ lo hp (accept b)⟩

/-- Fixing the ignored bits works for each interval on active weights alone. -/
theorem fixedBlock {k p u v a : Nat} (low : k ≤ u) (high : v ≤ p)
    (start : a ≤ k) (stop : k + u ≤ a + v)
    (value : Prop) (H : Nat → Prop)
    (positive : ∀ i j, i ≤ j → j ≤ p → H i → H j)
    (accept : value → H (u - k)) (reject : H (v - k) → value) :
    H (u - a) ↔ value := by
  have h := shiftedBand (t := 0) (a := a) low high (by omega) (by omega)
    value H positive accept reject
  have eq : shift p u a 0 = u - a := by unfold shift; omega
  rwa [eq] at h

/-- One guarded union of possibly incompatible active block circuits works
    throughout the total band. The active input can have weight zero. -/
theorem liftBlocks {k r u v t : Nat} (active : k ≤ r) (low : r ≤ u)
    (start : u ≤ k + t) (stop : k + t ≤ v)
    (value : Prop) (nonzero : value → 0 < k)
    (B : Nat → Prop)
    (cert : ∀ i, 0 < i → i ≤ k → k + u ≤ i + v → (B i ↔ value)) :
    (∃ i, 0 < i ∧ i ≤ r ∧ i ≤ k ∧ u - i ≤ t ∧ B i) ↔ value := by
  constructor
  · rintro ⟨i, pos, _, le, enough, on⟩
    exact (cert i pos le (by omega)).mp on
  · intro on
    exact ⟨k, nonzero on, active, (Nat.le_refl k), by omega, (cert k (nonzero on) (Nat.le_refl k)
      (by omega)).mpr on⟩

/-- On any full interval, each reached active mask falls in its own
    clipped promise. The actual dummy weight gives a live term on yes. -/
theorem clipped {k p a b t : Nat} (h : t ≤ p)
    (start : a ≤ k + t) (stop : k + t ≤ b)
    (value : Prop) (nonzero : value → 0 < k)
    (B : Nat → Prop)
    (cert : ∀ j, j ≤ p → 0 < k → a ≤ k + j → k + j ≤ b → (B j ↔ value)) :
    (∃ j, j ≤ p ∧ j ≤ t ∧ max 1 (a - j) ≤ k ∧ B j) ↔ value := by
  constructor
  · rintro ⟨j, hp, ht, lo, on⟩
    exact (cert j hp (by omega) (by omega) (by omega)).mp on
  · intro on
    have hk := nonzero on
    exact ⟨t, h, Nat.le_refl _, by omega, (cert t h hk start stop).mpr on⟩

/-- The paid slots are floor((Q-a)/D)+1, since both endpoints count.
    This is arithmetic, with no external lower-bound hypothesis in Lean. -/
theorem rootWidth {Q a D L : Nat} (hd : 0 < D) :
    2^L < (Q-a)/D + 1 ↔ D ≤ (Q-a)/(2^L) := by
  have pos : 0 < 2^L := Nat.pow_pos (by decide)
  rw [Nat.lt_succ_iff, Nat.le_div_iff_mul_le hd, Nat.le_div_iff_mul_le pos,
    Nat.mul_comm D]

#print axioms shiftedBand
#print axioms fixedBlock
#print axioms liftBlocks
#print axioms clipped
#print axioms rootWidth

end BandLayers
