import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Prod
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith

/-! A signed linear state update plus one positive part. Scratch coordinates can
retain all earlier values, so a wire is evaluated once irrespective of fan-out.
A pure linear step has test zero and never contributes a strict comparison.
The last theorem transports *any* two strict lower bounds to one scalar sum. -/

namespace StrictWork
noncomputable section

def strict (z : ℝ) : ℕ := if z = 0 then 0 else 1

theorem stable (a b : ℝ) (ha : a ≠ 0) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      (0 < a → 0 < a + t*b) ∧ (a < 0 → a + t*b < 0) := by
  have h : 0 < |b| + 1 := by linarith [abs_nonneg b]
  refine ⟨|a| / (|b| + 1), div_pos (abs_pos.mpr ha) h, ?_⟩
  intro t ht hd
  have lt : |t * b| < |a| := by
    rw [abs_mul, abs_of_pos ht]
    linarith [(lt_div_iff₀ h).mp hd]
  obtain ⟨h₁, h₂⟩ := abs_lt.mp lt
  constructor
  · intro hp
    rw [abs_of_pos hp] at h₁
    linarith
  · intro hn
    rw [abs_of_neg hn] at h₂
    linarith

variable {V : Type} [AddCommGroup V] [Module ℝ V]

structure Step (V : Type) [AddCommGroup V] [Module ℝ V] where
  lin : V →ₗ[ℝ] V
  test : V →ₗ[ℝ] ℝ
  wire : V

def Step.run (p : Step V) (x : V) : V :=
  p.lin x + max 0 (p.test x) • p.wire

def Step.freeze (p : Step V) (x : V) : Step V :=
  if p.test x = 0 then p
  else if 0 < p.test x then ⟨p.lin + p.test.smulRight p.wire, 0, 0⟩
       else ⟨p.lin, 0, 0⟩

theorem step_germ (p : Step V) (x y : V) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      p.run (x + t • y) = p.run x + t • (p.freeze x).run y ∧
      strict (p.test (x + t • y)) =
        strict (p.test x) + strict ((p.freeze x).test y) := by
  by_cases hz : p.test x = 0
  · refine ⟨1, one_pos, ?_⟩
    intro t ht _
    have scale : max 0 (t * p.test y) = t * max 0 (p.test y) := by
      rcases le_total (p.test y) 0 with hn | hp
      · rw [max_eq_left hn, max_eq_left (mul_nonpos_of_nonneg_of_nonpos ht.le hn), mul_zero]
      · rw [max_eq_right hp, max_eq_right (mul_nonneg ht.le hp)]
    constructor
    · simp [Step.run, Step.freeze, hz, smul_eq_mul, scale, smul_add, mul_smul, add_assoc]
    · simp [strict, Step.freeze, hz, smul_eq_mul, ht.ne']
  obtain ⟨δ, pos, sign⟩ := stable (p.test x) (p.test y) hz
  refine ⟨δ, pos, ?_⟩
  intro t ht hd
  rcases lt_or_gt_of_ne hz with hn | hp
  · have hn' := (sign t ht hd).2 hn
    simp [Step.run, Step.freeze, hz, not_lt.mpr hn.le, smul_eq_mul, max_eq_left hn.le,
      max_eq_left hn'.le, strict, hn'.ne]
  · have hp' := (sign t ht hd).1 hp
    constructor
    · simp [Step.run, Step.freeze, hz, hp, smul_eq_mul, max_eq_right hp.le,
        max_eq_right hp'.le, add_smul, mul_smul, smul_add, add_assoc, add_comm, add_left_comm]
    · simp [strict, Step.freeze, hz, hp, smul_eq_mul, hp'.ne']

def run : List (Step V) → V → V
  | [], x => x
  | p :: ps, x => run ps (p.run x)

def count : List (Step V) → V → ℕ
  | [], _ => 0
  | p :: ps, x => strict (p.test x) + count ps (p.run x)

def freeze : List (Step V) → V → List (Step V)
  | [], _ => []
  | p :: ps, x => p.freeze x :: freeze ps (p.run x)

/-- Exact local evaluation and the strict comparison identity hold
on the same interval, without any genericity requirement. -/
theorem germ (ps : List (Step V)) (x y : V) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      run ps (x + t • y) = run ps x + t • run (freeze ps x) y ∧
      count ps (x + t • y) = count ps x + count (freeze ps x) y := by
  induction ps generalizing x y with
  | nil => exact ⟨1, one_pos, fun _ _ _ => ⟨rfl, rfl⟩⟩
  | cons p ps ih =>
    obtain ⟨a, ha, head⟩ := step_germ p x y
    obtain ⟨b, hb, tail⟩ := ih (p.run x) ((p.freeze x).run y)
    refine ⟨min a b, lt_min ha hb, ?_⟩
    intro t ht h
    obtain ⟨front, cost⟩ := head t ht (lt_min_iff.mp h).1
    obtain ⟨back, rest⟩ := tail t ht (lt_min_iff.mp h).2
    simp only [run, freeze, count, front, cost, back, rest]
    ac_rfl

variable {X Y : Type} [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

/-- A strict lower bound for any state space, input map and linear readout. -/
def Bound (f : X → ℝ) (s : ℕ) : Prop :=
  ∀ (V : Type) [AddCommGroup V] [Module ℝ V] (J : X →ₗ[ℝ] V)
    (ps : List (Step V)) (L : V →ₗ[ℝ] ℝ),
    (∀ x, L (run ps (J x)) = f x) → ∃ x, s ≤ count ps (J x)

/-- The two charges occur on a single input even for mixed linear tests.
Only the second function needs positive homogeneity. -/
theorem sum_bound {f : X → ℝ} {g : Y → ℝ} {s r : ℕ}
    (hf : Bound f s) (hg : Bound g r) (g0 : g 0 = 0)
    (hom : ∀ (t : ℝ) (y : Y), 0 < t → g (t • y) = t * g y) :
    Bound (fun z : X × Y => f z.1 + g z.2) (s + r) := by
  intro W _ _ J ps L correct
  let A := J.comp (LinearMap.inl ℝ X Y)
  let B := J.comp (LinearMap.inr ℝ X Y)
  have first (x : X) : L (run ps (A x)) = f x := by
    simpa [A, g0] using correct (x, 0)
  obtain ⟨x, sx⟩ := hf W A ps L first
  have splitInput (t : ℝ) (y : Y) : J (x, t • y) = A x + t • B y := by
    change J (x, t • y) = J (x, 0) + t • J (0, y)
    rw [← J.map_smul, ← J.map_add]
    simp
  have second (y : Y) : L (run (freeze ps (A x)) (B y)) = g y := by
    obtain ⟨δ, pos, move⟩ := germ ps (A x) (B y)
    obtain ⟨t, ht, hd⟩ := exists_between pos
    have value : L (run ps (J (x, t • y))) = f x + g (t • y) := correct _
    rw [splitInput, (move t ht hd).1, map_add, map_smul, first, smul_eq_mul, hom t y ht] at value
    exact mul_left_cancel₀ ht.ne' (add_left_cancel value)
  obtain ⟨y, ry⟩ := hg W B (freeze ps (A x)) L second
  obtain ⟨δ, pos, move⟩ := germ ps (A x) (B y)
  obtain ⟨t, ht, hd⟩ := exists_between pos
  refine ⟨(x, t • y), ?_⟩
  rw [splitInput, (move t ht hd).2]
  exact Nat.add_le_add sx ry

#print axioms step_germ
#print axioms germ
#print axioms sum_bound
end
end StrictWork
