import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite packing duality for disjoint switching intervals. -/

namespace SelectorSwitch

/-- A plan on slots 0 through t. The final interval is open at u.
The prefix ends by u, so all slots are disjoint. -/
inductive Pack (w : ℕ → ℕ → ℝ) : ℕ → ℝ → Prop where
  | empty : Pack w 0 0
  | skip {n v} : Pack w n v → Pack w (n+1) v
  | take {u n v} : u ≤ n → Pack w u v → Pack w (n+1) (v + w u (n+1))

variable {w : ℕ → ℕ → ℝ} {D : ℕ → ℝ}

/-- Any cumulative budget paying each interval bounds every disjoint family. -/
theorem upper (init : D 0 = 0) (mono : Monotone D)
    (cover : ∀ u t, u < t → D u + w u t ≤ D t)
    {t : ℕ} {v : ℝ} (p : Pack w t v) : v ≤ D t := by
  induction p with
  | empty => exact init.ge
  | skip _ ih => exact ih.trans (mono (Nat.le_succ _))
  | take h _ ih =>
    exact (add_le_add ih le_rfl).trans (cover _ _ (Nat.lt_succ_of_le h))

/-- Attainment by disjoint intervals if a maximizing predecessor is used at
each prefix. This is an equality of charges for finite ordered lists. -/
theorem attained (init : D 0 = 0)
    (step : ∀ t, D (t+1) = D t ∨ ∃ u, u ≤ t ∧ D (t+1) = D u + w u (t+1))
    (t : ℕ) : Pack w t (D t) := by
  induction t using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero =>
      rw [init]
      exact Pack.empty
    | succ k =>
      rcases step k with e | ⟨u, hu, e⟩
      · rw [e]
        exact Pack.skip (ih k (Nat.lt_succ_self k))
      · rw [e]
        exact Pack.take hu (ih u (Nat.lt_succ_of_le hu))

/-- Fractional interval weights also obey the budget. -/
theorem fractional {I J : Type*} [Fintype I] [Fintype J]
    (amount x : I → ℝ) (fee : J → ℝ) (use : I → J → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hf : ∀ j, 0 ≤ fee j)
    (hcover : ∀ i, amount i ≤ ∑ j, use i j * fee j)
    (capacity : ∀ j, ∑ i, x i * use i j ≤ 1) :
    (∑ i, x i * amount i) ≤ ∑ j, fee j := by
  calc
    _ ≤ ∑ i, x i * ∑ j, use i j * fee j :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hcover i) (hx i)
    _ = ∑ j, (∑ i, x i * use i j) * fee j := by
      simp only [Finset.mul_sum, Finset.sum_mul, mul_assoc]
      exact Finset.sum_comm
    _ ≤ _ := Finset.sum_le_sum fun j _ => by
      simpa using mul_le_mul_of_nonneg_right (capacity j) (hf j)

/-- A level paid by the last zero cannot be live at the endpoint. -/
theorem strip {old stop pay : ℝ} (h : old + pay ≤ stop) :
    pay ≤ stop - old := by linarith

/-- After a level first becomes available its live set can only shrink. -/
theorem nesting {a b t z z' : ℝ} (reach : t ≤ a) (later : z' < t ∧ t ≤ b)
    (prior : z ≤ z') : z < t ∧ t ≤ a :=
  ⟨prior.trans_lt later.1, reach⟩

/-- Under decreasing multipliers a positive end payment is covered by
the actual crossed loss at a start with target zero. -/
theorem crosses {start finish val loss : ℝ} (order : finish ≤ start)
    (hv : 0 ≤ val) (positive : 0 < finish * val) (budget : start * val ≤ loss) :
    finish * val ≤ loss ∧ 0 < loss := by
  have h := (mul_le_mul_of_nonneg_right order hv).trans budget
  exact ⟨h, positive.trans_le h⟩

/-- A positive negative-side payment must switch on from zero. -/
theorem switchOn {a b c : ℝ} (ha : 0 ≤ a) (zero : a * b = 0)
    (pos : 0 < a * c) : b = 0 ∧ 0 < c := by
  have hn : a ≠ 0 := by intro e; simp [e] at pos
  exact ⟨(mul_eq_zero.mp zero).resolve_left hn, pos_of_mul_pos_right pos ha⟩

theorem threshold {p t m b h : ℝ} (demand : p*t*m / 8 ≤ 8 * (b + h)) :
    p*t*m / 64 - b ≤ h := by linarith

#print axioms upper
#print axioms attained
#print axioms fractional
#print axioms strip
#print axioms nesting
#print axioms crosses
#print axioms switchOn
#print axioms threshold
end SelectorSwitch
