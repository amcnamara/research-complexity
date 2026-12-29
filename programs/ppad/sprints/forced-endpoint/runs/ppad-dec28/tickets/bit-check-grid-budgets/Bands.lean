import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Local sign conventions and the vote and charge bounds for the last
nonempty stripe. m a counts pairs of faces at level a+1. -/

namespace GridAudit
open Finset

inductive Label where
  | A | B | blank
open Label

def flux : Label → Label → ℤ
  | A, B => 1
  | B, A => -1
  | _, _ => 0

def face : Label → Label → Label → ℤ
  | A, B, blank | B, blank, A | blank, A, B => 1
  | A, blank, B | blank, B, A | B, A, blank => -1
  | _, _, _ => 0

def cell (sw se ne nw : Label) : ℤ × ℤ := (face sw se ne, face sw ne nw)

theorem oriented (x y z : Label) :
    face x y z = flux x y + flux y z + flux z x := by
  cases x <;> cases y <;> cases z <;> decide

/-- Adjacent uniform rows inside the stripe may also be blank. -/
theorem borders (x y : Label) :
    cell blank x y blank = (flux x y, 0) ∧
    cell x blank blank y = (0, -flux x y) ∧
    cell x x y y = (0, 0) := by
  cases x <;> cases y <;> decide

theorem bottom :
    cell A B blank blank = (1, 0) ∧ cell B blank blank blank = (0, 0) ∧
    cell A B A A = (0, 0) ∧ cell B blank A A = (1, 0) := by decide

def earlier (m : ℕ → ℕ) (a : ℕ) := 1 + 2 * ∑ i ∈ range a, m i

private theorem bound (m : ℕ → ℕ) (L a : ℕ) (hl : 1 ≤ L)
    (limit : ∀ i < a, m i ≤ 2^((i+1)*L)) : earlier m a ≤ 4*2^(a*L) := by
  induction a with
  | zero => simp [earlier]
  | succ a ih =>
    have prev := ih (fun i hi => limit i (by omega))
    have curr := limit a (by omega)
    have step : 2^(a*L) * 2 ≤ 2^((a+1)*L) := by
      rw [← pow_succ, Nat.succ_mul]
      exact Nat.pow_le_pow_right (by decide) (by omega)
    unfold earlier at prev ⊢
    rw [sum_range_succ]
    omega

/-- For a nonempty highest band, both box totals are nonzero. The
minority estimate is in integer form and allows arbitrary earlier votes. -/
theorem dominates (m : ℕ → ℕ) (L a ν : ℕ) (gap : ν+3 ≤ L)
    (limit : ∀ i < a, m i ≤ 2^((i+1)*L))
    (mass : 2^((a+1)*L-ν) ≤ m a)
    (z : Bool) (v₀ v₁ : ℕ) (left right : ℤ)
    (total : v₀ + v₁ = earlier m a + 2*m a)
    (lastBand : 2*m a ≤ if z then v₁ else v₀)
    (unit : left+right = 1) (diff : (v₁:ℤ)-v₀ = right-left) :
    2 * min v₀ v₁ * 2^(L-ν-2) ≤ v₀+v₁ ∧
    (v₀ < v₁ ↔ z = true) ∧ (0 < right ↔ z = true) ∧ left ≠ 0 ∧ right ≠ 0 := by
  have big : earlier m a * 2^(L-ν-2) ≤ m a := by
    apply (Nat.mul_le_mul_right _ (bound m L a (by omega) limit)).trans
    rw [show 4 = (2:ℕ)^2 by decide, ← pow_add, ← pow_add,
        show 2+a*L+(L-ν-2) = (a+1)*L-ν by rw [Nat.succ_mul]; omega]
    exact mass
  have lo : 2^1 ≤ 2^(L-ν-2) := Nat.pow_le_pow_right (by decide) (by omega)
  have lead := (Nat.mul_le_mul_left (earlier m a) lo).trans big
  have one : 0 < earlier m a := by unfold earlier; omega
  have small : min v₀ v₁ ≤ earlier m a := by
    cases z <;> simp at lastBand <;> omega
  have ratio := (Nat.mul_le_mul_right _ small).trans big
  constructor
  · rw [mul_assoc]
    omega
  · cases z <;> simp at lastBand ⊢ <;> omega

#print axioms oriented
#print axioms borders
#print axioms bottom
#print axioms dominates
end GridAudit
