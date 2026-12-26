import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace CountCheck

/-- Integer slopes through the same target cannot share another row. -/
theorem lines {x y u v j k : ℤ} (hj : v-y = j*(u-x))
    (hk : v-y = k*(u-x)) (diff : j ≠ k) : u = x ∧ v = y := by
  have e : (j-k)*(u-x) = 0 := by rw [sub_mul, ← hj, ← hk, sub_self]
  have h := (mul_eq_zero.mp e).resolve_left (sub_ne_zero.mpr diff)
  rw [h, mul_zero] at hj
  exact ⟨sub_eq_zero.mp h, sub_eq_zero.mp hj⟩

/-- If all subset counts are dominated, at least one neighborhood
has unchanged subtotal. Complement queries then force agreement on
all its rows, so line domination rules out a missing target bit.
The two totals in the drift premise use the neighborhood partition. -/
theorem reflect {J R Q M : Type} (S : Finset J) (W : J → Finset R)
    (X Y : R → Q) (weight column : Q → ℕ) (query : Q → M → ℕ)
    (targetX targetY restX restY g : ℕ)
    (many : S.card = g+1)
    (detect : ∀ x y, (∀ k, query x k = query y k) → x = y)
    (sub : ∀ x k, query x k ≤ weight x)
    (dom : ∀ r k, query (X r) k ≤ query (Y r) k)
    (dual : ∀ r k, weight (X r) - query (X r) k ≤ weight (Y r) - query (Y r) k)
    (rows : ∀ r, weight (X r) ≤ weight (Y r))
    (rest : restX ≤ restY)
    (drift : restY + (∑ j ∈ S, ∑ r ∈ W j, weight (Y r)) ≤
       restX + (∑ j ∈ S, ∑ r ∈ W j, weight (X r)) + g)
    (cols : ∀ j ∈ S, targetX + ∑ r ∈ W j, column (X r) ≤
                      targetY + ∑ r ∈ W j, column (Y r)) :
    targetX ≤ targetY := by
  have fixed : ∃ j ∈ S, (∑ r ∈ W j, weight (X r)) =
      ∑ r ∈ W j, weight (Y r) := by
    by_contra none
    have step : ∀ j ∈ S, (∑ r ∈ W j, weight (X r)) + 1 ≤
        ∑ r ∈ W j, weight (Y r) := by
      intro j hj
      have mono := sum_le_sum (s := W j) fun r _ => rows r
      have ne : (∑ r ∈ W j, weight (X r)) ≠ ∑ r ∈ W j, weight (Y r) :=
        fun eq => none ⟨j, hj, eq⟩
      omega
    have all := sum_le_sum step
    simp only [sum_add_distrib, sum_const, many, Nat.nsmul_eq_mul, Nat.mul_one] at all
    omega
  obtain ⟨j, hj, eq⟩ := fixed
  have same : ∀ r ∈ W j, X r = Y r := by
    intro r hr
    have row : weight (X r) = weight (Y r) := by
      apply Classical.byContradiction
      intro unequal
      have lt := lt_of_le_of_ne (rows r) unequal
      exact (ne_of_lt (sum_lt_sum (fun u _ => rows u) ⟨r, hr, lt⟩)) eq
    apply detect
    intro k
    have dd := dom r k
    have cc := dual r k
    have yy := sub (Y r) k
    omega
  have sameCol := sum_congr (s₁ := W j) rfl fun r hr => congrArg column (same r hr)
  have h := cols j hj
  omega

/-- A pair of positive thresholds gives an exact-count flag.
Only the correct neighborhood subtotal is required here. -/
theorem flag (inside outside t k : ℕ) (correct : inside + outside = t) :
    (k ≤ inside ∧ t - k ≤ outside) ↔ k = inside := by omega

/-- Each neighbor supplies one to the column count plus claimed zeros.
No neighbor is required on a singleton line. -/
theorem lineTest {R : Type} (W : Finset R) (col zero : R → ℕ) (b : ℕ)
    (exactZero : ∀ r ∈ W, col r + zero r = 1) :
    (W.card + 1 ≤ (b + ∑ r ∈ W, col r) + ∑ r ∈ W, zero r) ↔ 1 ≤ b := by
  have h := sum_congr (s₁ := W) rfl exactZero
  simp only [sum_add_distrib, sum_const, Nat.nsmul_eq_mul, Nat.mul_one] at h
  omega

#print axioms lines
#print axioms reflect
#print axioms flag
#print axioms lineTest
end CountCheck
