import Survival
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Linarith

namespace Recompute

/-- The order at this position uses only the minimum data,
the prescribed expression and the two reference scores. -/
noncomputable def masked (m : Data) (e : Expr) (d : ℝ) : ℝ := by
  classical
  exact if flag m e then d else 0

variable {V : Type} [DecidableEq V] {X Y : Graph V} {m : Data}

theorem transfer (step : Step X Y m) (e : Expr) (f : Graph V → ℝ)
    (mono : Monotone f) (d : ℝ) (bound : f X + d ≤ f Y) :
    f (run X e) + masked m e d ≤ f (run Y e) := by
  classical
  have cert := dichotomy step e
  by_cases h : flag m e
  · rw [(cert.1 h).1, (cert.1 h).2]
    simpa [masked, h] using bound
  simpa [masked, h] using mono (cert.2 h)

/-- At each summand allow a different expression. The deletion and
insertion can use different indicators. The rest are compared at zero. -/
theorem paid {E : Type} [Fintype E] (step : Step X Y m)
    (e : E → Expr) (f : E → Graph V → ℝ) (mono : ∀ i, Monotone (f i))
    (a b : E) (ne : a ≠ b) (delta : E → ℝ)
    (loss : f a X ≤ f a Y + delta a) (gain : f b X + delta b ≤ f b Y)
    (rest : ∀ i, i ≠ a → i ≠ b → f i X ≤ f i Y)
    (preorder : masked m (e a) (delta a) ≤ masked m (e b) (delta b)) :
    (∑ i, f i (run X (e i))) ≤ ∑ i, f i (run Y (e i)) := by
  classical
  let L := masked m (e a) (delta a)
  let G := masked m (e b) (delta b)
  have h : ∀ i, f i (run X (e i)) + (if i = b then G else 0) ≤
                f i (run Y (e i)) + (if i = a then L else 0) := by
    intro i
    by_cases ha : i = a
    · subst i
      have aux := transfer step (e a) (f a) (mono a) (-delta a) (by linarith)
      have neg : masked m (e a) (-delta a) = -L := by
        by_cases h : flag m (e a) <;> simp [L, masked, h]
      rw [neg] at aux
      simp only [if_neg ne, if_true, add_zero]
      linarith
    by_cases hb : i = b
    · subst i
      simpa [G, ha] using transfer step (e b) (f b) (mono b) (delta b) gain
    have aux := transfer step (e i) (f i) (mono i) 0 (by simpa using rest i ha hb)
    simpa [ha, hb, masked] using aux
  have total := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
  simp only [Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, if_true] at total
  change L ≤ G at preorder
  linarith

/-- At every position in a block, the three matched indices contribute
one each to the two old windows, even at the center itself. -/
theorem windows (r x u : ℕ) (pos : 0 < r) (fit : r ≤ u)
    (left : x < u+r) (right : u < x+r) :
    let L := fun y => if x ≤ y+r ∧ y < x then 1 else 0
    let R := fun y => if x < y ∧ y ≤ x+r then 1 else 0
    L (u-r) + L u + L (u+r) = 1 ∧ R (u-r) + R u + R (u+r) = 1 := by
  dsimp
  split_ifs <;> omega

/-- d = 24w. Bounds for both ranges, the missing slots,
the two omitted dummy indices and the constant correction. -/
theorem offsets (w r t x y : ℕ) (big : 2 ≤ w)
    (lower : 6*w ≤ r) (upper : r ≤ 7*w)
    (eligible : 9*w ≤ t ∧ t < 10*w)
    (first : 9*w ≤ x ∧ x < 10*w) (second : 15*w ≤ y ∧ y < 17*w) :
    0 < t-r ∧ t+2*r < 24*w ∧ t+r < 24*w-2 ∧
    15*w ≤ t+r ∧ t+r < 17*w ∧
    (r ≤ x ∧ x+r < 24*w ∧ x < t+r ∧ t < x+r) ∧
    (r ≤ y ∧ y+r < 24*w ∧ y < t+r+r ∧ t+r < y+r) ∧
    4*(x+y)+(8*r+9) = 1+4*(1+x+r+1+y+r) := by omega

#print axioms transfer
#print axioms paid
#print axioms windows
#print axioms offsets
end Recompute
