import Mathlib.Data.Nat.Log

namespace BatchCheck

/-- The split-tree part of (2) for the assigned fixed degree.
    End counts include 41. D counts individual incidences. -/
theorem oneCycle (v D links ends core : ℕ)
    (guest : 600000*links ≤ v) (partialBatches : 60000*ends ≤ v)
    (cycles : 1000*core ≤ 3*v) (count : D+1 ≤ links + ends + core) :
    320*(D+1) ≤ v := by omega

/-- The hour-three estimate (1) for the same degree bound on both
    skeletons. Keep the ceiling on the number of blocks. -/
theorem sixtyFour (v D links ends core k r : ℕ)
    (big : 10000000 ≤ v)
    (guest : 40*1024^2*links ≤ v)
    (partialBatches : 120*1024^3*ends ≤ 4*64*1001*v)
    (cycles : 1000*core ≤ r) (positions : 3000*k ≤ r)
    (requests : 5*r ≤ 4*v)
    (count : D+1 ≤ links + ends + 41 + core + 6*((k+63)/64)) :
    1200*(D+1) ≤ v := by omega

/-- No ceiling loss when the bound and the target cap include rank zero. -/
theorem widthFour (v D s : ℕ)
    (big : 10000000 ≤ v)
    (conditions : (s = 14 ∧ 320*(D+1) ≤ v) ∨ (s = 16 ∧ 1200*(D+1) ≤ v)) :
    Nat.clog 2 ((D+4)/4) + s ≤ Nat.clog 2 (16*v) := by
  have room : 2^s ≤ 16*v := by
    rcases conditions with ⟨rfl, _⟩ | ⟨rfl, _⟩ <;> omega
  have hs : s ≤ Nat.clog 2 (16*v) := by
    have h := Nat.clog_mono_right 2 room
    rwa [Nat.clog_pow 2 s (by decide)] at h
  have target := Nat.le_pow_clog (b := 2) (by decide) (16*v)
  have decomp : 2 ^ Nat.clog 2 (16*v) =
      2 ^ (Nat.clog 2 (16*v)-s) * 2 ^ s := by
    rw [← Nat.pow_add, Nat.sub_add_cancel hs]
  rw [decomp] at target
  have cap : (D+1) * 2^s ≤ 4 * (16*v) := by
    rcases conditions with ⟨rfl, _⟩ | ⟨rfl, _⟩ <;> omega
  have h := cap.trans (Nat.mul_le_mul_left 4 target)
  rw [← Nat.mul_assoc] at h
  have h₁ := Nat.le_of_mul_le_mul_right h (Nat.pow_pos (by decide : 0 < 2))
  have h₂ : (D+4)/4 ≤ 2 ^ (Nat.clog 2 (16*v)-s) := by omega
  have := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp h₂
  omega

#print axioms oneCycle
#print axioms sixtyFour
#print axioms widthFour
end BatchCheck
