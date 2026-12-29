import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Fix the centre first. For each successful seed at the centre, pick any
    accepted name of the centre colour. Its tree checks that very conjunction.
    No distribution on names on the other inputs is involved. -/
namespace BadSeeds
open Finset
open scoped Classical
noncomputable section

inductive Tree (I : Type) where
  | leaf (b : Bool)
  | ask (i : I) (k : Bool → Tree I)

variable {I R : Type}

def run (x : I → Bool) : Tree I → Bool
  | .leaf b => b
  | .ask i k => run x (k (x i))

def seen (x : I → Bool) : Tree I → Finset I
  | .leaf _ => ∅
  | .ask i k => insert i (seen x (k (x i)))

theorem replay (x y : I → Bool) (t : Tree I)
    (same : ∀ i ∈ seen x t, x i = y i) : run x t = run y t := by
  induction t with
  | leaf _ => rfl
  | ask i k ih =>
    simp only [seen] at same
    have eq := same i (mem_insert_self _ _)
    rw [run, run, ← eq]
    exact ih _ fun j h => same j (mem_insert_of_mem h)

variable (x : I → Bool) (good : Finset R) (mass : R → ℝ) (test : R → Tree I)

def load (i : I) : ℝ :=
  ∑ r ∈ good, if i ∈ seen x (test r) then mass r else 0

/-- Every sensitive singleton is hit with the claimed unconditional mass.
    'error' only bounds the mass of seeds that replay that name successfully
    with the old label on the opposite input. -/
theorem hit (i : I) (y : I → Bool) (ε : ℝ)
    (same : ∀ j, j ≠ i → x j = y j)
    (pos : ∀ r ∈ good, 0 ≤ mass r)
    (chosen : ∀ r ∈ good, run x (test r) = true)
    (error : (∑ r ∈ good, if run y (test r) then mass r else 0) ≤ ε) :
    (∑ r ∈ good, mass r) - ε ≤ load x good mass test i := by
  rw [sub_le_iff_le_add]
  unfold load
  refine le_trans ?_ (add_le_add_left error _)
  rw [← sum_add_distrib]
  refine sum_le_sum fun r hr => ?_
  by_cases hi : i ∈ seen x (test r)
  · rw [if_pos hi]
    have hp := pos r hr
    split <;> linarith
  · have eq := replay x y (test r) fun j hj => same j (fun e => hi (e ▸ hj))
    rw [if_neg hi, ← eq, chosen r hr]
    simp

theorem sumLoads (vary : Finset I) (pos : ∀ r ∈ good, 0 ≤ mass r) :
    ∑ i ∈ vary, load x good mass test i ≤
      ∑ r ∈ good, (seen x (test r)).card * mass r := by
  unfold load
  rw [sum_comm]
  refine sum_le_sum fun r hr => ?_
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  apply mul_le_mul_of_nonneg_right _ (pos r hr)
  have sub : (vary.filter fun i => i ∈ seen x (test r)) ⊆ seen x (test r) :=
    fun _ h => (mem_filter.mp h).2
  exact Nat.cast_le.mpr (card_le_card sub)

/-- The left side uses the mass of successful seeds at x, before conditioning. -/
theorem total (vary : Finset I) (y : I → I → Bool) (ε : ℝ)
    (same : ∀ i ∈ vary, ∀ j, j ≠ i → x j = y i j)
    (pos : ∀ r ∈ good, 0 ≤ mass r)
    (chosen : ∀ r ∈ good, run x (test r) = true)
    (error : ∀ i ∈ vary, (∑ r ∈ good, if run (y i) (test r) then mass r else 0) ≤ ε) :
    (vary.card : ℝ) * ((∑ r ∈ good, mass r) - ε) ≤
      ∑ r ∈ good, (seen x (test r)).card * mass r := by
  refine le_trans ?_ (sumLoads x good mass test vary pos)
  rw [← nsmul_eq_mul, ← sum_const]
  exact sum_le_sum fun i hi => hit x good mass test i (y i) ε (same i hi) pos chosen (error i hi)

theorem half (vary : Finset I) (y : I → I → Bool) (B : ℕ)
    (same : ∀ i ∈ vary, ∀ j, j ≠ i → x j = y i j)
    (pos : ∀ r ∈ good, 0 ≤ mass r)
    (chosen : ∀ r ∈ good, run x (test r) = true)
    (error : ∀ i ∈ vary, (∑ r ∈ good, if run (y i) (test r) then mass r else 0) ≤ 1/3)
    (success : 2/3 ≤ ∑ r ∈ good, mass r)
    (budget : ∀ r ∈ good, (seen x (test r)).card ≤ B) :
    vary.card ≤ 2 * B := by
  have lower := total x good mass test vary y (1/3) same pos chosen error
  have upper : ∑ r ∈ good, (seen x (test r)).card * mass r ≤
      (B : ℝ) * ∑ r ∈ good, mass r := by
    rw [mul_sum]
    exact sum_le_sum fun r hr =>
      mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (budget r hr)) (pos r hr)
  have hp : 0 < ∑ r ∈ good, mass r := by linarith
  have hD : (0 : ℝ) ≤ vary.card := Nat.cast_nonneg _
  have h := mul_le_mul_of_nonneg_left success hD
  apply (Nat.cast_le (α := ℝ)).mp
  rw [Nat.cast_mul, Nat.cast_ofNat]
  apply le_of_mul_le_mul_right _ hp
  linarith

#print axioms replay
#print axioms hit
#print axioms sumLoads
#print axioms total
#print axioms half
end
end BadSeeds
