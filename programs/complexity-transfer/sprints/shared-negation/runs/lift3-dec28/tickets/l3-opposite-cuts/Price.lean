import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace OppositeCuts
open Finset Real

/-- The second input is encoded by the set it excludes. A common
    transcript for two disjoint pairs must reject both cross pairs. -/
theorem diagonal {J F T : Type} (f : (J → Bool) → F) (msg : (J → Bool) → T)
    (cross : ∀ x y, f x = f y → msg x = msg y →
      ∀ i, x i = true → y i = true) :
    Function.Injective (fun x => (f x, msg x)) := by
  intro x y eq
  have e : f x = f y := congrArg Prod.fst eq
  have t : msg x = msg y := congrArg Prod.snd eq
  funext i
  have a := cross x y e t i
  have b := cross y x e.symm t.symm i
  cases hx : x i <;> cases hy : y i <;> simp_all

/-- One term of the elementary relative entropy estimate. -/
theorem log_cost (p a : ℝ) (hp : 0 < p) (ha : 0 < a) :
    p * (log a - log p) ≤ a - p := by
  have h := log_le_sub_one_of_pos (div_pos ha hp)
  rw [log_div ha.ne' hp.ne'] at h
  calc
    _ ≤ p * (a / p - 1) := mul_le_mul_of_nonneg_left h hp.le
    _ = _ := by field_simp

noncomputable def entropy (p : ℝ) := (1 - p) * (-log (1 - p)) + p * (-log p)

/-- If the free observation ties on an edge, the two actual conditional
    prefix probabilities must split one unit of probability. -/
theorem edge {F : Type} [DecidableEq F] (p a b : ℝ) (left right : F)
    (hp : 0 < p) (hp' : p < 1) (ha : 0 < a) (hb : 0 < b)
    (ua : a ≤ 1) (ub : b ≤ 1) (split : left = right → a + b ≤ 1) :
    (if left = right then entropy p else 0) ≤
      (1 - p) * (-log a) + p * (-log b) := by
  have h : 0 < 1 - p := sub_pos.mpr hp'
  split
  next he =>
    unfold entropy
    linarith [log_cost _ _ h ha, log_cost _ _ hp hb, split he]
  next =>
    exact add_nonneg (mul_nonneg h.le (neg_nonneg.mpr (log_nonpos ha.le ua)))
      (mul_nonneg hp.le (neg_nonneg.mpr (log_nonpos hb.le ub)))

variable {A I J F : Type} [Fintype A] [Fintype I] [Fintype J] [DecidableEq F]

/-- A finite form of the biased edge calculation, in natural log units.
    Each coordinate partitions the words into pairs. The total cost is
    the expected log loss of the actual first-side prefix code. -/
theorem price (p : ℝ) (hp : 0 < p) (hp' : p < 1)
    (f : A → F) (wt : A → ℝ) (l r : I → J → A) (m : I → J → ℝ)
    (hm : ∀ i j, 0 ≤ m i j)
    (pairs : ∀ i (g : A → ℝ), ∑ x, wt x * g x =
      ∑ j, m i j * ((1 - p) * g (l i j) + p * g (r i j)))
    (q : I → A → ℝ) (pos : ∀ i x, 0 < q i x) (atMost : ∀ i x, q i x ≤ 1)
    (splits : ∀ i j, f (l i j) = f (r i j) →
      q i (l i j) + q i (r i j) ≤ 1)
    (loss : A → ℝ) (code : ∀ x, ∑ i, -log (q i x) = loss x) :
    (∑ i, ∑ j, m i j * (if f (l i j) = f (r i j) then entropy p else 0)) ≤
      ∑ x, wt x * loss x := by
  calc
    _ ≤ ∑ i, ∑ j, m i j * ((1 - p) * (-log (q i (l i j))) +
        p * (-log (q i (r i j)))) := by
      apply sum_le_sum
      intro i _
      apply sum_le_sum
      intro j _
      exact mul_le_mul_of_nonneg_left (edge _ _ _ _ _ hp hp' (pos _ _) (pos _ _)
        (atMost _ _) (atMost _ _) (splits i j)) (hm _ _)
    _ = ∑ i, ∑ x, wt x * (-log (q i x)) :=
      sum_congr rfl fun i _ => (pairs i fun x => -log (q i x)).symm
    _ = _ := by
      rw [sum_comm]
      exact sum_congr rfl fun x _ => by rw [← mul_sum, code]

/-- Prefix masses telescope from the free fiber to the actual word. -/
theorem telescope (n : ℕ) (mass : ℕ → ℝ) (pos : ∀ i, 0 < mass i) :
    ∑ i ∈ range n, -log (mass (i+1) / mass i) = log (mass 0 / mass n) := by
  induction n with
  | zero => simp [div_self (pos 0).ne']
  | succ n ih =>
    rw [sum_range_succ, ih, log_div (pos 0).ne' (pos n).ne',
      log_div (pos (n+1)).ne' (pos n).ne', log_div (pos 0).ne' (pos (n+1)).ne']
    ring

omit [Fintype A] in
/-- On one fiber of total weight W with at most B transcript values,
    the weighted log loss is at most W log B. -/
theorem upper (s : Finset A) (wt : A → ℝ)
    (pos : ∀ x ∈ s, 0 < wt x) (W B : ℝ) (wpos : 0 < W) (bpos : 0 < B)
    (total : ∑ x ∈ s, wt x = W) (small : (s.card : ℝ) ≤ B) :
    ∑ x ∈ s, wt x * log (W / wt x) ≤ W * log B := by
  have bound (x : A) (hx : x ∈ s) :
      wt x * log (W / wt x) ≤ W / B - wt x + wt x * log B := by
    have g := log_cost (wt x) (W / B) (pos x hx) (div_pos wpos bpos)
    rw [log_div wpos.ne' bpos.ne'] at g
    rw [log_div wpos.ne' (pos x hx).ne']
    linarith
  refine (sum_le_sum bound).trans ?_
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, total, sum_const, nsmul_eq_mul]
  have key := mul_le_mul_of_nonneg_right small (div_pos wpos bpos).le
  have cancel : B * (W / B) = W := by field_simp
  linarith

#print axioms diagonal
#print axioms log_cost
#print axioms edge
#print axioms price
#print axioms telescope
#print axioms upper

end OppositeCuts
