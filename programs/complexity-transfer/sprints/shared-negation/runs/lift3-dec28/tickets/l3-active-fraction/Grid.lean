import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ActiveBank
open Finset

/-- Good cells only. The range of slots omits the exceptional ones. -/
theorem rectangle {X I : Type} (cells : Finset X) (slots : Finset I)
    (hit : X → I → ℕ) (upper : I → ℕ) (v K : ℕ)
    (paid : ∀ x ∈ cells, v ≤ ∑ i ∈ slots, hit x i)
    (capacity : ∀ i ∈ slots, ∑ x ∈ cells, hit x i ≤ K * upper i) :
    cells.card * v ≤ K * ∑ i ∈ slots, upper i := by
  calc
    _ = ∑ _x ∈ cells, v := by simp
    _ ≤ ∑ x ∈ cells, ∑ i ∈ slots, hit x i := sum_le_sum paid
    _ = ∑ i ∈ slots, ∑ x ∈ cells, hit x i := sum_comm
    _ ≤ ∑ i ∈ slots, K * upper i := sum_le_sum capacity
    _ = _ := by rw [mul_sum]

theorem growth (D M b : ℕ) (cap : D ≤ M^2)
    (charge : b^2 ≤ 8*M^2*D) : (b+D)^2 ≤ 18*M^2*D := by
  have square : 2 * b * D ≤ b^2 + D^2 := by
    rcases le_total b D with h | h
    · nlinarith [Nat.mul_le_mul_left b h, Nat.mul_le_mul_left D h,
        Nat.mul_le_mul_left (D-b) h]
    · nlinarith [Nat.mul_le_mul_left D h, Nat.mul_le_mul_left b h,
        Nat.mul_le_mul_left (b-D) h]
  nlinarith [Nat.mul_le_mul_right D cap]

theorem nextBox (A D t : ℝ) (pos : 0 ≤ t)
    (rise : 8*t ≤ A) (charge : A^2 ≤ 18*D) : t^2 ≤ D := by
  nlinarith [mul_nonneg (sub_nonneg.mpr rise) (show 0 ≤ A + 8*t by linarith)]

theorem enoughCopies (w b M : ℕ) (hm : 0 < M) (mass : b < M*w) :
    1 + b / M ≤ w := by
  rw [Nat.mul_comm] at mass
  have hh := (Nat.div_lt_iff_lt_mul hm).mpr mass
  omega

theorem tile (v u : ℕ → ℕ) (signal : Prop)
    (lower : Prop) (defLower : lower ↔ (∀ i, u i ≤ v i) ∧ ∃ i, u i < v i) :
    (lower ∨ ((∀ i, u i ≤ v i) ∧ signal)) ∧ ¬lower ↔ u = v ∧ signal := by
  constructor
  · rintro ⟨h|⟨hle,hs⟩,hl⟩
    · exact (hl h).elim
    · refine ⟨funext (fun i => le_antisymm (hle i) ?_), hs⟩
      exact le_of_not_gt (fun h => hl (defLower.mpr ⟨hle,i,h⟩))
  · rintro ⟨rfl,hs⟩
    exact ⟨Or.inr ⟨fun _ => le_rfl,hs⟩,fun h => by
      obtain ⟨i,hi⟩ := (defLower.mp h).2
      exact (lt_irrefl _ hi)⟩

#print axioms rectangle
#print axioms growth
#print axioms nextBox
#print axioms enoughCopies
#print axioms tile
end ActiveBank
