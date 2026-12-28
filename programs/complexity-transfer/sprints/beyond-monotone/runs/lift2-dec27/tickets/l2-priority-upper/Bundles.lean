import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

namespace Bundles
open Finset

/-- Each attainable weight determines the second count modulo h. -/
theorem count (h m s : ℕ) (hh : 0 < h) (R : Finset (ℕ × ℕ))
    (hR : ∀ x ∈ R, x.2 ≤ m ∧ h * (x.1+x.2) + x.2 = s) :
    R.card ≤ m/h+1 := by
  rw [← card_range (m/h+1)]
  apply card_le_card_of_injOn (fun x : ℕ × ℕ => x.2 / h)
  · intro x hx
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (hR x hx).1))
  · intro x hx y hy he
    change x.2 / h = y.2 / h at he
    have ex := (hR x hx).2
    have ey := (hR y hy).2
    have residue (a b : ℕ) (eq : h * (a+b) + b = s) : b % h = s % h := by
      rw [← eq, Nat.add_comm, Nat.add_mul_mod_self_left]
    have r := (residue x.1 x.2 ex).trans (residue y.1 y.2 ey).symm
    have byy : x.2 = y.2 := by
      calc
        x.2 = x.2 % h + h * (x.2 / h) := (Nat.mod_add_div _ _).symm
        _ = y.2 % h + h * (y.2 / h) := by rw [r, he]
        _ = y.2 := Nat.mod_add_div _ _
    rw [byy] at ex
    have ba := Nat.eq_of_mul_eq_mul_left hh (Nat.add_right_cancel (ex.trans ey.symm))
    exact Prod.ext (Nat.add_right_cancel ba) byy

/-- Clear probability denominators. H i is the mass reaching round i+1.
A conditional chance at least 1/c of stopping controls the second moment. -/
theorem rounds (H : ℕ → ℕ) (c : ℕ)
    (step : ∀ i, c * H (i+1) + H i ≤ c * H i) (n : ℕ) :
    ∑ i ∈ range n, (2*i+1)*H i ≤ 2*c^2*H 0 := by
  have aux (m : ℕ) :
      (∑ i ∈ range m, (2*i+1)*H i) + c*(2*m+2*c)*H m ≤ 2*c^2*H 0 := by
    induction m with
    | zero => simp; exact le_of_eq (by ring)
    | succ m ih =>
      rw [sum_range_succ, Nat.add_assoc]
      refine le_trans (Nat.add_le_add_left ?_ _) ih
      have hh := Nat.mul_le_mul_left (2*(m+1)+2*c) (step m)
      apply Nat.le_of_add_le_add_right (b := (2*c+1)*H m)
      calc
        _ = (2*(m+1)+2*c) * (c * H (m+1) + H m) := by ring
        _ ≤ (2*(m+1)+2*c) * (c * H m) := hh
        _ ≤ _ := by
          rw [show (2*(m+1)+2*c)*(c*H m) = c*(2*m+2*c)*H m + 2*c*H m by ring]
          exact Nat.add_le_add_left (Nat.mul_le_mul_right _ (Nat.le_succ _)) _
  exact le_trans (Nat.le_add_right _ _) (aux n)

#print axioms count
#print axioms rounds
end Bundles
