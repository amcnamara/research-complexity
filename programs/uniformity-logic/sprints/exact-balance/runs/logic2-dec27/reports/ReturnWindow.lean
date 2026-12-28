import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ReturnWindow

def Period (x : ℕ → Bool) (p t : ℕ) : Prop :=
  ∀ j, j+t < p → x j = x (j+t)

theorem sameBit (x : ℕ → Bool) (p r t : ℕ)
    (hr : 0 < r) (ht : 0 < t) (limit : r+t ≤ p)
    (pr : Period x p r) (pt : Period x p t) :
    x (p-r) = x (p-t) := by
  have u := pr (p-r-t) (by omega)
  have v := pt (p-r-t) (by omega)
  rw [show p-r-t+r = p-t by omega] at u
  rw [show p-r-t+t = p-r by omega] at v
  exact v.symm.trans u

-- A copy shifted by t starts with the common history x again.
theorem forced (x y : ℕ → Bool) (p t : ℕ)
    (ht : 0 < t) (short : 2*t ≤ p)
    (prefixEq : ∀ j, j < p → y j = x j)
    (shiftEq : ∀ j, j < p → y (j+t) = x j) :
    Period x p t ∧ y p = x (p-t) := by
  constructor
  · intro j hj
    exact (shiftEq j (by omega)).symm.trans (prefixEq (j+t) hj)
  · simpa only [show p-t+t = p by omega] using shiftEq (p-t) (by omega)

def Step (x y : ℚ) : Prop :=
  (2*x-3 ≤ y ∧ y ≤ 2*x+3) ∨ (x-3 ≤ 3*y ∧ 3*y ≤ x+3)

-- Five digit totals over P consecutive cells.
theorem shortGap (P a b c d e : ℚ)
    (hp : 5 ≤ P)
    (ha : a ≤ 6*P) (hb : b ≤ 6*P) (hc : c ≤ 6*P)
    (hd : d ≤ 6*P) (he : e ≤ 6*P)
    (ab : Step a b) (bc : Step b c) (cd : Step c d) (de : Step d e) :
    a < 2*P ∨ b < 2*P ∨ c < 2*P ∨ d < 2*P ∨ e < 2*P := by
  by_contra! h
  rcases ab with (⟨_,_⟩|⟨_,_⟩) <;> rcases bc with (⟨_,_⟩|⟨_,_⟩) <;>
    rcases cd with (⟨_,_⟩|⟨_,_⟩) <;> rcases de with (⟨_,_⟩|⟨_,_⟩) <;> linarith

theorem residual (S : Finset ℕ) (x : ℕ → ℚ) (b : ℚ)
    (budget : (S.card : ℚ)*b ≤ 1/2)
    (entries : ∀ i ∈ S, -b ≤ x i) :
    0 < 1 + ∑ i ∈ S, x i := by
  have h := Finset.sum_le_sum entries
  rw [Finset.sum_const, nsmul_eq_mul] at h
  linarith

#print axioms sameBit
#print axioms forced
#print axioms shortGap
#print axioms residual
end ReturnWindow
