import Mathlib.Data.Rat.BigOperators
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContinuationMoment

-- Finite product expectation, inserting the next bit at the front.
def mean (p : ℚ) : ℕ → (List Bool → ℚ) → ℚ
  | 0, f => f []
  | n+1, f => (1-p)*mean p n (fun z => f (false :: z)) +
                    p*mean p n (fun z => f (true :: z))

variable {p q a : ℚ}

theorem avg_bounds (hp : 0 < p) (lp : p < 1) (n : ℕ)
    (f g : List Bool → ℚ)
    (edge : ∀ z, 0 < f z ∧ f z ≤ g z ∧ g z ≤ a * f z) :
    0 < mean p n f ∧ mean p n f ≤ mean p n g ∧ mean p n g ≤ a * mean p n f := by
  induction n generalizing f g with
  | zero => exact edge []
  | succ n ih =>
    have hl := sub_pos.mpr lp
    have e0 := ih (fun z => f (false :: z)) (fun z => g (false :: z))
      (fun z => edge (false :: z))
    have e1 := ih (fun z => f (true :: z)) (fun z => g (true :: z))
      (fun z => edge (true :: z))
    simp only [mean]
    refine ⟨add_pos (mul_pos hl e0.1) (mul_pos hp e1.1),
      add_le_add (mul_le_mul_of_nonneg_left e0.2.1 hl.le)
        (mul_le_mul_of_nonneg_left e1.2.1 hp.le), ?_⟩
    exact (add_le_add (mul_le_mul_of_nonneg_left e0.2.2 hl.le)
      (mul_le_mul_of_nonneg_left e1.2.2 hp.le)).trans (le_of_eq (by ring))

theorem combine (hp : 0 < p) (lp : p < 1) (hq : 0 < q) (lq : q < 1)
    (rate : a*p*(1-q) ≤ q*(1-p)) (x y u v : ℚ)
    (bounds : 0 < x ∧ x ≤ y ∧ y ≤ a*x)
    (low : x*u ≤ 1) (high : y*v ≤ 1) :
    ((1-p)*x+p*y)*((1-q)*u+q*v) ≤ 1 := by
  obtain ⟨hx, xy, cap⟩ := bounds
  have hy := hx.trans_le xy
  have left := add_pos (mul_pos (sub_pos.mpr lp) hx) (mul_pos hp hy)
  have aux : p*(1-q)*y ≤ q*(1-p)*x := by
    linarith only [mul_le_mul_of_nonneg_left cap (mul_pos hp (sub_pos.mpr lq)).le,
                   mul_le_mul_of_nonneg_right rate hx.le]
  apply le_of_mul_le_mul_right _ (mul_pos hx hy)
  have row : ((1-q)*u+q*v)*(x*y) ≤ (1-q)*y+q*x := by
    linarith only [mul_le_mul_of_nonneg_left low (mul_pos (sub_pos.mpr lq) hy).le,
                   mul_le_mul_of_nonneg_left high (mul_pos hq hx).le]
  rw [mul_assoc]
  apply (mul_le_mul_of_nonneg_left row left.le).trans
  linarith only [mul_le_mul_of_nonneg_left aux (sub_nonneg.mpr xy)]

-- Take f = a^nullity. Requiring the hypotheses on lists of all lengths
-- can be achieved by setting f = 1 away from the desired length.
theorem product_bound (hp : 0 < p) (lp : p < 1) (hq : 0 < q) (lq : q < 1)
    (rate : a*p*(1-q) ≤ q*(1-p)) (n : ℕ) (f : List Bool → ℚ)
    (pos : ∀ w, 0 < f w)
    (edge : ∀ left right : List Bool,
      f (left ++ false :: right) ≤ f (left ++ true :: right) ∧
      f (left ++ true :: right) ≤ a * f (left ++ false :: right)) :
    mean p n f * mean q n (fun z => (f z)⁻¹) ≤ 1 := by
  induction n generalizing f with
  | zero =>
    simp only [mean]
    exact le_of_eq (mul_inv_cancel₀ (pos []).ne')
  | succ n ih =>
    have e0 := ih (fun z => f (false :: z)) (fun z => pos _)
      (fun l r => edge (false :: l) r)
    have e1 := ih (fun z => f (true :: z)) (fun z => pos _)
      (fun l r => edge (true :: l) r)
    have b := avg_bounds (a := a) hp lp n (fun z => f (false :: z)) (fun z => f (true :: z))
      (fun z => ⟨pos _, edge [] z⟩)
    exact combine hp lp hq lq rate _ _ _ _ b e0 e1

#print axioms avg_bounds
#print axioms combine
#print axioms product_bound
end ContinuationMoment
