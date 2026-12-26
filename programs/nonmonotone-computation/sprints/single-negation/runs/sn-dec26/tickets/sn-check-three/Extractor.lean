import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- An arbitrary finite real-weight law. The bottom value of each guard
   selects a single positive cofactor once for all words of a fresh block. -/
namespace ThreeCheck

theorem stop {A B C : Type} (u : A → B → C → ℝ)
    (a : A) (b : B) (c : C) (ha : 0 ≤ u a b c) (cap : ∀ x y z, u x y z ≤ 1)
    (f : A → Bool) (g : B → Bool) (h : C → Bool) :
    (∀ x, f x = false → u x b c ≤ u a b c + 1/3) ∨
    (∃ x, f x = false ∧ ∀ y, g y = false → u x y c ≤ u x b c + 1/3) ∨
    (∃ x y, f x = false ∧ g y = false ∧ ∀ z, h z = false → u x y z ≤ u x y c + 1/3) := by
  by_cases hx : ∃ x, f x = false ∧ u a b c + 1/3 < u x b c
  · obtain ⟨x, fx, px⟩ := hx
    by_cases hy : ∃ y, g y = false ∧ u x b c + 1/3 < u x y c
    · obtain ⟨y, gy, py⟩ := hy
      exact .inr (.inr ⟨x,y,fx,gy,fun z _ => by linarith [cap x y z]⟩)
    · exact .inr (.inl ⟨x,fx,fun y gy => le_of_not_gt fun p => hy ⟨y,gy,p⟩⟩)
  · exact .inl fun x fx => le_of_not_gt fun p => hx ⟨x,fx,p⟩

def bit (b : Bool) : ℝ := if b then 1 else 0
def run (guard low high : Bool) : Bool := if guard then low else high

theorem cofactor (base guard low high : Bool) (hg : base ≤ guard) (hz : low ≤ high) :
    bit (run guard low high) ≤ bit (run base low high) ∧
    bit (run base low high) ≤ bit (run guard low high) + bit guard - bit base := by
  cases base <;> cases guard <;> cases low <;> cases high <;>
    norm_num [run, bit, show ¬ (true ≤ false) by decide] at *

variable {I : Type} [Fintype I]

def mean (w : I → ℝ) (y : I → Bool) := ∑ i, w i * bit (y i)

-- The same w and base apply at every input. The other data can vary.
theorem extract (w : I → ℝ) (hw : ∀ i, 0 ≤ w i)
    (base guard low high : I → Bool)
    (hg : ∀ i, base i ≤ guard i) (hz : ∀ i, low i ≤ high i)
    (f : Bool) (e : ℝ)
    (small : f = false → mean w guard ≤ mean w base + 1/3)
    (win : f = true → 2/3 + e ≤ mean w (fun i => run (guard i) (low i) (high i)))
    (lose : f = false → mean w (fun i => run (guard i) (low i) (high i)) ≤ 1/3 - e) :
    let p := 1/6 + mean w (fun i => run (base i) (low i) (high i)) / 2
    (f = true → 1/2 + e/2 ≤ p) ∧ (f = false → p ≤ 1/2 - e/2) := by
  let a i := run (guard i) (low i) (high i)
  let b i := run (base i) (low i) (high i)
  have left : mean w a ≤ mean w b := by
    exact Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (cofactor _ _ _ _ (hg i) (hz i)).1 (hw i)
  have right : mean w b ≤ mean w a + mean w guard - mean w base := by
    unfold mean
    rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← mul_add, ← mul_sub]
    exact mul_le_mul_of_nonneg_left (cofactor _ _ _ _ (hg i) (hz i)).2 (hw i)
  change (f = true → 1/2 + e/2 ≤ 1/6 + mean w b / 2) ∧
    (f = false → 1/6 + mean w b / 2 ≤ 1/2 - e/2)
  constructor
  · intro t
    have h : 2/3 + e ≤ mean w a := win t
    linarith
  · intro t
    have h : mean w a ≤ 1/3 - e := lose t
    linarith [small t]

theorem price (w size cost : I → ℝ) (hw : ∀ i, 0 ≤ w i) (hc : ∀ i, cost i ≤ size i) :
    ∑ i, w i / 2 * cost i ≤ (∑ i, w i * size i) / 2 := by
  rw [div_eq_mul_inv, Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [div_mul_eq_mul_div, ← div_eq_mul_inv]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (hc i) (hw i)) (by norm_num)

-- Independent check of the price for four real-weight atoms.
theorem light (a b c d e : ℝ) (total : a+b+c+d=1)
    (hb : b ≤ 1/3-e) (hc : c ≤ 1/3-e) (hd : d ≤ 1/3-e) (pos : 0 < e) :
    3*e ≤ a ∧ 1/3-e < a+b := by
  constructor <;> linarith

theorem seven (a b c d : Bool) :
    ((a && b && (c || d)) || ((a || b) && c && d)) =
      decide (3 ≤ a.toNat + b.toNat + c.toNat + d.toNat) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem fourPrice (M b u e : ℝ) (hp : 0 < e) (hu : 0 ≤ u) (hb : 0 ≤ b)
    (caseSplit : (M ≤ b ∧ M/4 ≤ u) ∨
      ∃ s : ℝ, M ≤ s + 7 ∧ s ≤ 4*b ∧ 3*e*s ≤ u) :
    M ≤ 4*b+7 ∧ min (M/4) (3*e*(M-7)) ≤ u ∧
    M ≤ 8*b+72 ∧ min (M/4) (3*e/2*(M-72)) ≤ u := by
  rcases caseSplit with ⟨mb,mu⟩ | ⟨s,ms,sb,su⟩
  · exact ⟨by linarith, min_le_of_left_le mu, by linarith, min_le_of_left_le mu⟩
  · have q : 3*e*(M-7) ≤ u :=
      le_trans (mul_le_mul_of_nonneg_left (by linarith : M-7 ≤ s) (by linarith)) su
    exact ⟨by linarith, min_le_of_right_le q, by linarith,
      min_le_of_right_le (by linarith)⟩

-- Compute all three complements by two shared inversions.
private def invert (a b c : Bool) :=
  let x := !((a && b) || (b && c) || (c && a))
  let y := !((a && b && c) || (x && (a || b || c)))
  let out (s t : Bool) := (x && (y || s || t)) || (y && s && t)
  (out b c, out c a, out a b)

theorem inversions (a b c : Bool) : invert a b c = (!a, !b, !c) := by
  cases a <;> cases b <;> cases c <;> decide

#print axioms stop
#print axioms cofactor
#print axioms extract
#print axioms price
#print axioms light
#print axioms seven
#print axioms fourPrice
#print axioms inversions

end ThreeCheck
