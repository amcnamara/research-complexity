import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

/-! A node uses one signed list, constrained only when its two
subtrees disagree. Sum over actual words of tagged step witnesses. -/
namespace FreeDisjoint

def bit (v : Bool) : ℤ := if v then 1 else 0

theorem affine_or (x y : Bool) (a : ℤ) (h : x ≠ y → a = bit y) :
    (1 - a) * bit x + a * bit y = bit (x || y) := by
  cases x <;> cases y <;> simp [bit] at h ⊢ <;> omega

variable {W X : Type}

-- none is the extra constant term. Each actual word has a pair of
-- opposite signed copies. A zero score represents a rejected code.
abbrev Letter (W : Type) := Option (Bool × W)

def side : Letter W → Bool
  | none => false
  | some (b, _) => b

def sign (r : W → ℤ) : Letter W → ℤ
  | none => 1
  | some (b, w) => if b then r w else -r w

theorem split [Fintype W] (r : W → ℤ) (v : Bool → ℤ) :
    ∑ z : Letter W, sign r z * v (side z) =
      (1 - ∑ w, r w) * v false + (∑ w, r w) * v true := by
  rw [Fintype.sum_option, Fintype.sum_prod_type, Fintype.sum_bool]
  simp only [sign, side, Bool.false_eq_true, ↓reduceIte, one_mul, neg_mul,
    Finset.sum_neg_distrib, ← Finset.sum_mul]
  ring

variable (child : X → Bool → X) (leaf : X → Bool) (red : ℕ → X → W → ℤ)

def live : ℕ → X → Bool
  | 0, x => leaf x
  | n + 1, x => live n (child x false) || live n (child x true)

def score : (n : ℕ) → X → (Fin n → Letter W) → ℤ
  | 0, x, _ => bit (leaf x)
  | n + 1, x, t => sign (red n x) (t 0) * score n (child x (side (t 0))) (Fin.tail t)

theorem score_unit (hr : ∀ n x w, (red n x w).natAbs ≤ 1)
    (n : ℕ) (x : X) (t : Fin n → Letter W) :
    (score child leaf red n x t).natAbs ≤ 1 := by
  induction n generalizing x with
  | zero => cases h : leaf x <;> simp [score, bit, h]
  | succ n ih =>
    rw [score, Int.natAbs_mul]
    have h : (sign (red n x) (t 0)).natAbs ≤ 1 := by
      cases t 0 with
      | none => simp [sign]
      | some a =>
        rcases a with ⟨b, w⟩
        cases b <;> simpa [sign] using hr n x w
    exact (Nat.mul_le_mul h (ih _ (Fin.tail t))).trans (by decide)

theorem sum_score [Fintype W]
    (agree : ∀ n x, live child leaf n (child x false) ≠ live child leaf n (child x true) →
      (∑ w, red n x w) = bit (live child leaf n (child x true)))
    (n : ℕ) (x : X) :
    ∑ t : Fin n → Letter W, score child leaf red n x t = bit (live child leaf n x) := by
  induction n generalizing x with
  | zero => simp [score, live]
  | succ n ih =>
    rw [← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (n+1) => Letter W)),
      Fintype.sum_prod_type]
    have tail_eq (z : Letter W) (t : Fin n → Letter W) :
        Fin.tail ((Fin.consEquiv (fun _ : Fin (n+1) => Letter W)) (z,t)) = t := by
      funext i
      rfl
    simp only [Fin.consEquiv_apply, score, Fin.cons_zero, tail_eq,
      ← Finset.mul_sum, ih]
    exact (split (red n x) (fun b => bit (live child leaf n (child x b)))).trans
      (affine_or _ _ _ (agree n x))

#print axioms affine_or
#print axioms split
#print axioms score_unit
#print axioms sum_score
end FreeDisjoint
