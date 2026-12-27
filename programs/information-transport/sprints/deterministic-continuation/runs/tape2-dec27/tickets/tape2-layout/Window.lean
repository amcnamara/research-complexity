import Std

/- Window starts at address i and covers q slots of width w.
   In one chunk, x runs from 0 through q-1. -/
namespace TapeWindow

def active (base width x edge : Nat) : Prop :=
  base + x + x * width ≤ edge ∧ edge < base + x + x * width + width

theorem one_per_chunk (base width x y edge : Nat)
    (hx : active base width x edge) (hy : active base width y edge) : x = y := by
  unfold active at hx hy
  by_cases h : x < y
  · have := Nat.mul_le_mul_right width (show x + 1 ≤ y by omega)
    rw [Nat.add_mul, Nat.one_mul] at this
    omega
  · by_cases k : y < x
    · have := Nat.mul_le_mul_right width (show y + 1 ≤ x by omega)
      rw [Nat.add_mul, Nat.one_mul] at this
      omega
    · omega

theorem chunk_span (first last width q edge : Nat)
    (left : ∃ x, x < q ∧ active (first*q) width x edge)
    (right : ∃ y, y < q ∧ active (last*q) width y edge) :
    last ≤ first + width := by
  obtain ⟨x, hx, ha⟩ := left
  obtain ⟨y, _, hb⟩ := right
  unfold active at ha hb
  have upper := Nat.mul_le_mul_right width (show x + 1 ≤ q by omega)
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm q width] at upper
  apply Nat.le_of_not_lt
  intro h
  have lower := Nat.mul_le_mul_right q (show first + width + 1 ≤ last by omega)
  rw [Nat.add_mul, Nat.add_mul, Nat.one_mul] at lower
  omega

#print axioms one_per_chunk
#print axioms chunk_span
end TapeWindow
