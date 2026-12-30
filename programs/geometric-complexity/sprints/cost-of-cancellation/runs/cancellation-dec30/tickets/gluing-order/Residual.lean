import Mathlib.Algebra.Module.LinearMap.Prod
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.LinearMap.End
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/-!
A finite list of linear updates and physical hinges on a shared real register
space. A fresh register for each hinge permits unrestricted fan-out and skips.
On any fixed base input we derive a program computing the one-sided variation.
Every strict comparison is replaced by a linear update, including when its
answer is used repeatedly. The last theorem charges a second independent input
only to the remaining comparisons. Local strict lower bounds are hypotheses.
-/

namespace GluingOrder

noncomputable section

inductive Op (M : Type) [AddCommGroup M] [Module ℝ M] where
  | lin (A : M →ₗ[ℝ] M)
  | hinge (p : M →ₗ[ℝ] ℝ) (v : M)

variable {M : Type} [AddCommGroup M] [Module ℝ M]

def Op.eval : Op M → M → M
  | .lin A, x => A x
  | .hinge p v, x => x + max (p x) 0 • v

def Op.cost : Op M → ℕ
  | .lin _ => 0
  | .hinge _ _ => 1

def Op.strict : Op M → M → ℕ
  | .lin _, _ => 0
  | .hinge p _, x => if p x = 0 then 0 else 1

def Op.slope : Op M → M → Op M
  | .lin A, _ => .lin A
  | .hinge p v, x =>
      if p x = 0 then .hinge p v
      else if 0 < p x then .lin (LinearMap.id + p.smulRight v)
      else .lin LinearMap.id

theorem Op.bill (op : Op M) (x : M) :
    op.strict x + (op.slope x).cost = op.cost := by
  cases op with
  | lin => rfl
  | hinge p v =>
    by_cases h : p x = 0
    · simp [strict, slope, h, cost]
    · by_cases s : 0 < p x <;> simp [strict, slope, h, s, cost]

private theorem keepPositive (a b : ℝ) (ha : 0 < a) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ → 0 < a + t*b := by
  by_cases h : b < 0
  · refine ⟨-a / b, div_pos_of_neg_of_neg (neg_neg_of_pos ha) h, ?_⟩
    intro t _ ht
    linarith [(lt_div_iff_of_neg h).mp ht]
  · refine ⟨1, one_pos, ?_⟩
    intro t ht _
    exact add_pos_of_pos_of_nonneg ha (mul_nonneg ht.le (le_of_not_gt h))

theorem Op.ray (op : Op M) (x y : M) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      op.eval (x + t • y) = op.eval x + t • (op.slope x).eval y := by
  cases op with
  | lin A =>
    exact ⟨1, one_pos, fun t _ _ => by simp [eval, slope]⟩
  | hinge p v =>
    rcases lt_trichotomy (p x) 0 with h | h | h
    · obtain ⟨δ, hd, keep⟩ := keepPositive (-p x) (-p y) (neg_pos.mpr h)
      refine ⟨δ, hd, ?_⟩
      intro t ht htd
      have hn : p x + t * p y ≤ 0 := by linarith [keep t ht htd]
      simp [slope, h.ne, not_lt_of_ge h.le, eval, smul_eq_mul, max_eq_right h.le,
        max_eq_right hn]
    · refine ⟨1, one_pos, ?_⟩
      intro t ht _
      have scale : max (t * p y) 0 = t * max (p y) 0 := by
        rcases le_total (p y) 0 with hy | hy
        · rw [max_eq_right hy, max_eq_right (mul_nonpos_of_nonneg_of_nonpos ht.le hy),
              mul_zero]
        · rw [max_eq_left hy, max_eq_left (mul_nonneg ht.le hy)]
      simp [eval, slope, h, smul_eq_mul, scale, smul_add, mul_smul, add_assoc]
    · obtain ⟨δ, hd, keep⟩ := keepPositive (p x) (p y) h
      refine ⟨δ, hd, ?_⟩
      intro t ht htd
      simp [eval, slope, h.ne', h, smul_eq_mul, max_eq_left h.le,
        max_eq_left (keep t ht htd).le, add_smul, mul_smul, smul_add]
      abel

def run : List (Op M) → M → M
  | [], x => x
  | op :: rest, x => run rest (op.eval x)

def size : List (Op M) → ℕ
  | [] => 0
  | op :: rest => op.cost + size rest

def spent : List (Op M) → M → ℕ
  | [], _ => 0
  | op :: rest, x => op.strict x + spent rest (op.eval x)

def residual : List (Op M) → M → List (Op M)
  | [], _ => []
  | op :: rest, x => op.slope x :: residual rest (op.eval x)

theorem account (c : List (Op M)) (x : M) :
    spent c x + size (residual c x) = size c := by
  induction c generalizing x with
  | nil => rfl
  | cons op rest ih =>
    simp only [spent, residual, size]
    rw [add_add_add_comm, op.bill, ih]

theorem variation (c : List (Op M)) (x y : M) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      run c (x + t • y) = run c x + t • run (residual c x) y := by
  induction c generalizing x y with
  | nil => exact ⟨1, one_pos, fun _ _ _ => rfl⟩
  | cons op rest ih =>
    obtain ⟨δ, hd, step⟩ := op.ray x y
    obtain ⟨ε, he, tail⟩ := ih (op.eval x) ((op.slope x).eval y)
    refine ⟨min δ ε, lt_min hd he, ?_⟩
    intro t ht h
    simp only [run, residual, step t ht (lt_min_iff.mp h).1]
    exact tail t ht (lt_min_iff.mp h).2

variable {U V W : Type} [AddCommGroup U] [Module ℝ U] [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]

/-- Add a worst strict charge on the first restriction to an arbitrary
physical size lower bound on the second. The second program has the same
readout and input map as in the original program. -/
theorem independentCharge (c : List (Op M)) (A : U →ₗ[ℝ] M) (B : V →ₗ[ℝ] M)
    (out : M →ₗ[ℝ] W) (f : U → W) (g : V → W) (a b : ℕ)
    (hg : ∀ (t : ℝ), 0 ≤ t → ∀ v, g (t • v) = t • g v)
    (ht : ∀ u v, out (run c (A u + B v)) = f u + g v)
    (first : (∀ u, out (run c (A u)) = f u) → ∃ u, a ≤ spent c (A u))
    (second : ∀ d : List (Op M), (∀ v, out (run d (B v)) = g v) → b ≤ size d) :
    a + b ≤ size c := by
  have hz : g 0 = 0 := by simpa using hg 0 le_rfl 0
  have base : ∀ u, out (run c (A u)) = f u := fun u => by simpa [hz] using ht u 0
  obtain ⟨u, hu⟩ := first base
  suffices hb : b ≤ size (residual c (A u)) by
    exact (Nat.add_le_add hu hb).trans_eq (account c (A u))
  apply second
  intro v
  obtain ⟨δ, hd, slope⟩ := variation c (A u) (B v)
  obtain ⟨t, ht0, htd⟩ := exists_between hd
  have he := ht u (t • v)
  rw [map_smul, slope t ht0 htd, map_add, map_smul, base, hg t ht0.le] at he
  have he' := congrArg (fun w : W => t⁻¹ • w) (add_left_cancel he)
  simpa [smul_smul, ht0.ne'] using he'

#print axioms account
#print axioms variation
#print axioms independentCharge

end
end GluingOrder
