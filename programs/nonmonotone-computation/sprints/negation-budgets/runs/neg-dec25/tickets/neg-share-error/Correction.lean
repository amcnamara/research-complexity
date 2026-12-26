import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Ordered correction (13). Use the coefficient 1-norm on the polynomial
space for the application. Only a qualitative simultaneous solution is
needed. No norm bound on that solution appears in the hypotheses.
-/
namespace RowCorrection
open Finset

variable {A : Type*} [NormedAddCommGroup A]

def update (P : ℕ → A →+ A) (target : ℕ → A) (x : A) : ℕ → A
  | 0 => x
  | i + 1 =>
    let y := update P target x i
    y + P i (target i - y)

variable {P : ℕ → A →+ A} {target : ℕ → A} {t : ℕ}

/-- Truncation in the next variable keeps a multiple of each previous
factor in the corresponding ideal. No commutation assumption is used. -/
def Triangular (P : ℕ → A →+ A) (t : ℕ) : Prop :=
  ∀ i < t, ∀ j < i, ∀ z, P j z = 0 → P j (P i z) = 0

theorem exact_of_compatible (x u : A)
    (consistent : ∀ i < t, P i (target i - u) = 0)
    (idem : ∀ i < t, ∀ z, P i (P i z) = P i z)
    (tri : Triangular P t) (n : ℕ) (hn : n ≤ t) :
    ∀ j < n, P j (u - update P target x n) = 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hnt : n < t := hn
    have rewriteStep :
        u - update P target x (n+1) =
        (u - update P target x n) - P n (u - update P target x n) := by
      have h : P n (target n - update P target x n) =
          P n (u - update P target x n) := by
        rw [← sub_add_sub_cancel (target n) u (update P target x n),
          map_add, consistent n hnt, zero_add]
      rw [update, sub_add_eq_sub_sub, h]
    intro j hj
    rw [rewriteStep, map_sub]
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with hj | rfl
    · have h := ih hnt.le j hj
      rw [tri n hnt j hj _ h, h, sub_zero]
    · rw [idem _ hnt, sub_self]

/-- Bound the change by the original discrepancies times a geometric
sum. This is polynomial in B for fixed t. -/
theorem small_change (x : A) (B e : ℝ) (hB : 0 ≤ B)
    (bound : ∀ i < t, ∀ z, ‖P i z‖ ≤ B * ‖z‖)
    (initial : ∀ i < t, ‖P i (target i - x)‖ ≤ e)
    (n : ℕ) (hn : n ≤ t) :
    ‖update P target x n - x‖ ≤ e * ∑ i ∈ range n, (1+B)^i := by
  induction n with
  | zero => simp [update]
  | succ n ih =>
    have hnt : n < t := hn
    let y := update P target x n
    have step : ‖P n (target n - y)‖ ≤ e + B * ‖y - x‖ := by
      rw [← sub_add_sub_cancel (target n) x y, map_add, ← norm_sub_rev x y]
      exact (norm_add_le _ _).trans (add_le_add (initial n hnt) (bound n hnt _))
    have h : ‖y - x‖ ≤ _ := ih hnt.le
    have h' := mul_le_mul_of_nonneg_left h hB
    calc
      _ = ‖(y - x) + P n (target n - y)‖ := by
        change ‖y + P n (target n - y) - x‖ = _
        rw [add_sub_right_comm]
      _ ≤ ‖y - x‖ + ‖P n (target n - y)‖ := norm_add_le _ _
      _ ≤ (e * ∑ i ∈ range n, (1+B)^i) +
          (e + B * (e * ∑ i ∈ range n, (1+B)^i)) :=
        add_le_add h (step.trans (add_le_add le_rfl h'))
      _ = _ := by
        rw [sum_range_succ', show (∑ i ∈ range n, (1+B)^(i+1)) =
          (∑ i ∈ range n, (1+B)^i) * (1+B) by
            simp_rw [pow_succ, sum_mul]]
        ring

theorem correction (x : A) (B e : ℝ) (hB : 0 ≤ B)
    (compatible : ∃ u, ∀ i < t, P i (target i - u) = 0)
    (idem : ∀ i < t, ∀ z, P i (P i z) = P i z)
    (tri : Triangular P t)
    (bound : ∀ i < t, ∀ z, ‖P i z‖ ≤ B * ‖z‖)
    (initial : ∀ i < t, ‖P i (target i - x)‖ ≤ e) :
    ∃ y : A, (∀ i < t, P i (target i - y) = 0) ∧
      ‖y - x‖ ≤ e * ∑ i ∈ range t, (1+B)^i := by
  obtain ⟨u, hu⟩ := compatible
  refine ⟨update P target x t, ?_, small_change x B e hB bound initial t le_rfl⟩
  intro i hi
  rw [← sub_add_sub_cancel (target i) u (update P target x t),
    map_add, hu i hi, zero_add]
  exact exact_of_compatible x u hu idem tri t le_rfl i hi

#print axioms correction

end RowCorrection
