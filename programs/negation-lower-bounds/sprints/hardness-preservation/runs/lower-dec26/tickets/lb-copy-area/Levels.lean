import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith

namespace OrbitLevels

section Action
variable {E : Type} [AddCommGroup E]
variable (g f : E → E) (u : E) (digit : ℕ → E)

/-- Translate by the next small digit at the current level, then go out. -/
def outward : ℕ → E
  | 0 => u
  | i+1 => f (outward i + digit i)

/-- The location in the initial square after pulling the level back. -/
def shadow : ℕ → E
  | 0 => u
  | i+1 => shadow i + g^[i] (digit i)

theorem pullback (additive : ∀ x y, g (x+y) = g x + g y)
    (undo : ∀ x, g (f x) = x) (i : ℕ) :
    g^[i] (outward f u digit i) = shadow g u digit i := by
  have lin (j : ℕ) (x y : E) : g^[j] (x+y) = g^[j] x + g^[j] y := by
    induction j generalizing x y with
    | zero => rfl
    | succ j h => simp only [Function.iterate_succ_apply, additive, h]
  induction i with
  | zero => rfl
  | succ i h =>
    rw [outward, Function.iterate_succ_apply, undo, lin, h, shadow]

end Action

noncomputable section

/-- Contributions already projected onto the transverse axis, before
    applying the successive powers of its contraction ratio. -/
def transverse (rho : ℝ) : List ℝ → ℝ
  | [] => 0
  | a :: tail => a + rho * transverse rho tail

theorem transverse_bound (rho : ℝ) (scale : |rho| ≤ 1/2) (ds : List ℝ)
    (digits : ∀ x ∈ ds, |x| ≤ 2) : |transverse rho ds| ≤ 4 := by
  induction ds with
  | nil => simp [transverse]
  | cons a tail ih =>
    have ha := digits a (by simp)
    have ht := ih (fun x h => digits x (List.mem_cons_of_mem _ h))
    rw [transverse]
    apply (abs_add_le _ _).trans
    rw [abs_mul]
    have m := mul_le_mul scale ht (abs_nonneg _) (by norm_num)
    linarith

/-- For fixed level and move type, the recovered location determines
    the unchanged row, even before the wrap bit is specified. -/
theorem row (a b : ℕ) (y u v e d : ℝ)
    (p : y = u + e) (q : y = v + d)
    (ra : |u - 20 * (a : ℝ)| ≤ 1) (rb : |v - 20 * (b : ℝ)| ≤ 1)
    (ea : |e| ≤ 4) (eb : |d| ≤ 4) : a = b := by
  rw [abs_le] at ra rb ea eb
  have aux (i j : ℕ) (h : i < j) : (i : ℝ) + 1 ≤ (j : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt h
  rcases lt_trichotomy a b with h|h|h
  · linarith [aux a b h]
  · exact h
  · linarith [aux b a h]

end
#print axioms pullback
#print axioms transverse_bound
#print axioms row
end OrbitLevels
