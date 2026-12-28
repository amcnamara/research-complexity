import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Growth of the counter block against the entire product alphabet. -/
namespace CellBudget

/-- q old states, A joint scan tuples, m old indexed instructions,
G geometry and all per-tape fields, k counter bits. -/
def tags (q A m k : ℕ) := m + 1 + q*A*(k+8)
def cell (G q A m k : ℕ) := 91 + 8*G*tags q A m k
def upper (G q A m k : ℕ) := 91 + 8*G*(q*(k+5))*tags q A m k
def coeff (G q A m : ℕ) := 91 + 8*G*q*(m+1+q*A)

private lemma quadratic (u : ℕ) (hu : 16 ≤ u) : (2*u+8)^2 ≤ 2^u := by
  induction u, hu using Nat.le_induction with
  | base => decide
  | succ u hu ih =>
    rw [pow_succ (2 : ℕ) u]
    nlinarith [Nat.zero_le (u*u)]

private lemma cap (G q A m k : ℕ) :
    upper G q A m k ≤ coeff G q A m * (k+8)^2 := by
  have ht : tags q A m k ≤ (m+1+q*A)*(k+8) := by
    unfold tags
    rw [Nat.add_mul (m+1)]
    gcongr
    exact Nat.le_mul_of_pos_right _ (by omega)
  calc
    upper G q A m k ≤ 91*((k+8)^2) + 8*G*(q*(k+8))*((m+1+q*A)*(k+8)) := by
      unfold upper
      have : 91 ≤ 91*((k+8)^2) := Nat.le_mul_of_pos_right _ (by positivity)
      gcongr
      omega
    _ = coeff G q A m * (k+8)^2 := by unfold coeff; ring

theorem margin {G q A m u : ℕ} (hG : 0 < G) (hq : 0 < q) (hA : 0 < A)
    (hu : 16 ≤ u) (bound : coeff G q A m < 2^u) :
    let k := 2*u
    q*(k+5) ≤ cell G q A m k ∧ cell G q A m k ≤ upper G q A m k ∧
    upper G q A m k < 2^k ∧ 4*cell G q A m k < 4*2^k + 2*k + 1 := by
  let k := 2*u
  have lo : q*(k+5) ≤ cell G q A m k := by
    have scan := Nat.le_mul_of_pos_right q hA
    have tag : q*(k+5) ≤ q*A*(k+8) := by gcongr; omega
    have ht : q*(k+5) ≤ tags q A m k :=
      le_trans tag (Nat.le_add_left _ (m+1))
    have hg := Nat.le_mul_of_pos_left (tags q A m k) (show 0 < 8*G by positivity)
    unfold cell
    omega
  have mid : cell G q A m k ≤ upper G q A m k := by
    unfold cell upper
    exact Nat.add_le_add_left (Nat.mul_le_mul_right _
       (Nat.le_mul_of_pos_right _ (by positivity))) _
  have hi : upper G q A m k < 2^k := by
    refine lt_of_le_of_lt (cap _ _ _ _ _) ?_
    have lt := Nat.mul_lt_mul_of_pos_right bound (show 0 < (k+8)^2 by positivity)
    have up := Nat.mul_le_mul_left (2^u) (quadratic u hu)
    rw [← pow_add, ← two_mul] at up
    exact lt_of_lt_of_le lt up
  exact ⟨lo, mid, hi, show 4*cell G q A m k < 4*2^k + 2*k + 1 by omega⟩

#print axioms margin
end CellBudget
