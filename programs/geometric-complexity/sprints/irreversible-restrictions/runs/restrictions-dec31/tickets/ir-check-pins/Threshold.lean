import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independent block test with a tie at every address, including the endpoints. -/
namespace PinCheck
open Finset

private theorem triangular (p t : ℕ) (ht : t ≤ p) :
    2 * ∑ i ∈ range p, (↑(t - i) : ℤ) = (t : ℤ) * (t + 1) := by
  induction t generalizing p with
  | zero => simp
  | succ t ih =>
    cases p with
    | zero => omega
    | succ p =>
      rw [sum_range_succ']
      simp only [Nat.succ_sub_succ_eq_sub, Nat.sub_zero, Nat.cast_succ]
      rw [mul_add, ih p (by omega)]
      ring

variable {p : ℕ}

def block (a : Equiv.Perm (Fin p)) (t : Fin p) (x : Fin p → Bool) : ℤ :=
  ∑ i, if x i then (t.val : ℤ) - (a i).val else 0

def height {n : ℕ} (t : Fin n) : ℤ := (t.val : ℤ) * (t.val + 1)

private theorem total (a : Equiv.Perm (Fin p)) (t : Fin p) :
    2 * ∑ i, (↑(t.val - (a i).val) : ℤ) = height t := by
  rw [Equiv.sum_comp a (fun i : Fin p => (↑(t.val - i.val) : ℤ)),
      Fin.sum_univ_eq_sum_range (fun i => (↑(t.val - i) : ℤ))]
  exact triangular p t.val t.isLt.le

theorem upper (a : Equiv.Perm (Fin p)) (t : Fin p) (x : Fin p → Bool) :
    2 * block a t x ≤ height t := by
  rw [← total a t]
  apply mul_le_mul_of_nonneg_left _ (by decide)
  apply sum_le_sum
  intro i _
  split <;> omega

/-- Some maximizing word can set position j exactly when its threshold is
at most t. We do not choose a uniform convention at ties. -/
theorem canSelect (a : Equiv.Perm (Fin p)) (t j : Fin p) :
    (∃ x : Fin p → Bool, x j = true ∧ 2 * block a t x = height t) ↔ a j ≤ t := by
  constructor
  · rintro ⟨x, hx, top⟩
    by_contra bad
    have lt : block a t x < ∑ i, (↑(t.val - (a i).val) : ℤ) := by
      apply sum_lt_sum
      · intro i _
        split <;> omega
      · refine ⟨j, mem_univ _, ?_⟩
        rw [if_pos hx]
        omega
    linarith [total a t]
  · intro h
    refine ⟨fun i => decide (a i ≤ t), by simp [h], ?_⟩
    rw [← total a t]
    congr 1
    apply sum_congr rfl
    intro i _
    simp only [decide_eq_true_eq]
    split <;> omega

theorem recoverOrder (a b : Equiv.Perm (Fin p))
    (same : ∀ t x, 2 * block a t x = height t ↔ 2 * block b t x = height t) :
    a = b := by
  ext j
  have h (t : Fin p) : a j ≤ t ↔ b j ≤ t := by
    rw [← canSelect, ← canSelect]
    exact exists_congr fun x => and_congr_right fun _ => same t x
  exact le_antisymm ((h _).mpr le_rfl) ((h _).mp le_rfl)

#print axioms upper
#print axioms canSelect
#print axioms recoverOrder
end PinCheck
