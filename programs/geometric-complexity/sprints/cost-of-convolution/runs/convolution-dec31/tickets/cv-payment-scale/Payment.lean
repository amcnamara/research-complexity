import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Component transfer, quantitative prefix rigidity, and the two threshold
    inequalities in stability.md. We use real-valued error bounds throughout. -/
namespace Payment
open Finset
noncomputable section
variable {I X V : Type*}

/-- Repair a distinguished row by subtracting the other readings from the
    prescribed total. The bound for this row works simultaneously at every cell. -/
theorem repairError (rest : Finset I) (P Y : I → X → ℝ) (e : I → ℝ)
    (own total : X → ℝ) (eps : ℝ)
    (exactSum : ∀ x, total x = own x + ∑ i ∈ rest, Y i x)
    (close : ∀ i ∈ rest, ∀ x, |P i x - Y i x| ≤ e i)
    (small : ∑ i ∈ rest, e i ≤ eps) :
    (∀ x, |total x - (∑ i ∈ rest, P i x) - own x| ≤ ∑ i ∈ rest, e i) ∧
      (∑ i ∈ rest, e i) + (∑ i ∈ rest, e i) ≤ 2 * eps := by
  refine ⟨?_, by linarith⟩
  intro x
  have h : total x - (∑ i ∈ rest, P i x) - own x = ∑ i ∈ rest, (Y i x - P i x) := by
    rw [exactSum, sum_sub_distrib]
    ring
  rw [h]
  exact (abs_sum_le_sum_abs _ _).trans
    (sum_le_sum fun i hi => by rw [abs_sub_comm]; exact close i hi x)

/-- On either contrast space the repaired reading stays in the original span. -/
theorem repairSpan {E : Type*} [AddCommGroup E] [Module ℝ E]
    (A : Submodule ℝ E) (rest : Finset I) (d : I → E)
    (hold : ∀ i ∈ rest, d i ∈ A) :
    -(∑ i ∈ rest, d i) ∈ A :=
  A.neg_mem (A.sum_mem hold)

/-- In (7) both columns of the true component are zero at the same anchor. -/
theorem commonColumn (F L : X → V → ℝ) (x x₀ : X) (q v : V) (η : ℝ)
    (zero : F x₀ q = 0) (other : F x₀ v = 0)
    (err : ∀ z u, |F z u - L z u| ≤ η)
    (mixed : L x q - L x₀ q - L x v + L x₀ v = 0) :
    |F x q - F x v| ≤ 4 * η := by
  have A := abs_le.mp (err x q)
  have B := abs_le.mp (err x₀ q)
  have C := abs_le.mp (err x v)
  have D := abs_le.mp (err x₀ v)
  apply abs_le.mpr
  constructor <;> linarith

/-- Six noisy increments at the first label of a fixed triple.
    All constant and single-position terms are unconstrained in magnitude. -/
theorem sixOrders (u a₁ a₂ a₃ b₁ b₂ b₃ c₁ c₂ c₃ ab ac η : ℝ)
    (abc : |u + a₁ + b₂ + c₃| ≤ 2 * η)
    (acb : |u + a₁ + b₃ + c₂| ≤ 2 * η)
    (bac : |u + a₂ + b₁ + c₃ + ab| ≤ 2 * η)
    (bca : |u + a₃ + b₁ + c₂ + ab + ac| ≤ 2 * η)
    (cab : |u + a₂ + b₃ + c₁ + ac| ≤ 2 * η)
    (cba : |u + a₃ + b₂ + c₁ + ab + ac| ≤ 2 * η) :
    |ac - ab| ≤ 12 * η := by
  simp only [abs_le] at *
  constructor <;> linarith

lemma sumBound (s : Finset I) (a : I → ℝ) (M : ℝ) (ha : ∀ i ∈ s, |a i| ≤ M) :
    |∑ i ∈ s, a i| ≤ s.card * M := by
  calc
    _ ≤ ∑ i ∈ s, |a i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, M := sum_le_sum ha
    _ = _ := by simp

/-- The run differences and the inversion pairs can have unrelated index types. -/
theorem runBound {J : Type*} (runs : Finset I) (inv : Finset J)
    (Δ : I → ℝ) (cost : J → ℝ) (a c η g : ℝ)
    (pos : 0 ≤ η) (lose : 1 ≤ inv.card)
    (count : runs.card ≤ inv.card + 1)
    (base : |a| ≤ η) (seg : ∀ i ∈ runs, |Δ i| ≤ 2 * η)
    (deviation : ∀ j ∈ inv, |cost j - c| ≤ 24 * η)
    (value : g = a + (∑ i ∈ runs, Δ i) - ∑ j ∈ inv, cost j) :
    |g + c * inv.card| ≤ 29 * inv.card * η := by
  have h : (1 : ℝ) ≤ inv.card := by exact_mod_cast lose
  have r : (runs.card : ℝ) ≤ (inv.card : ℝ) + 1 := by exact_mod_cast count
  have hc := abs_le.mp (sumBound inv (fun j => cost j - c) _ deviation)
  simp only [sum_sub_distrib, sum_const, nsmul_eq_mul] at hc
  have hr := abs_le.mp (sumBound runs Δ _ seg)
  have ha := abs_le.mp base
  have h₁ := mul_le_mul_of_nonneg_right h pos
  have h₂ := mul_le_mul_of_nonneg_right r pos
  apply abs_le.mpr
  constructor <;> linarith

/-- Compare any nonprefix with the second-position singleton, then transfer
    to the comparison column chosen using only the original support. -/
theorem loser (g₁ g M c h η f : ℝ)
    (one : |g₁ + c| ≤ 29 * η) (mass : |g₁ - M| ≤ η)
    (many : |g + c * h| ≤ 29 * h * η) (bridge : |f - g| ≤ 5 * η)
    (count : 1 ≤ h) (small : 128 * η ≤ M) : M / 2 ≤ f := by
  simp only [abs_le] at one mass many bridge
  have hc : M + c ≤ 30 * η := by linarith
  have h₁ := mul_le_mul_of_nonneg_right hc (show 0 ≤ h by linarith)
  have h₂ := mul_le_mul_of_nonneg_right count (show 0 ≤ M - 59 * η by linarith)
  linarith

/-- The same membership bits, decided by μ alone, work at every x.
    Only the original normalized functions p appear in the unweighted score. -/
theorem keptBounds (s : Finset I) (μ p : I → ℝ) (τ K : ℝ)
    (mass : ∀ i ∈ s, 0 ≤ μ i ∧ μ i ≤ K)
    (unit : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1) (pos : 0 ≤ τ) :
    let P := ∑ i ∈ s with τ ≤ μ i, p i
    let F := ∑ i ∈ s, μ i * p i
    τ * P ≤ F ∧ F ≤ K * P + s.card * τ := by
  dsimp only
  rw [sum_filter, mul_sum, mul_sum, ← nsmul_eq_mul, ← sum_const, ← sum_add_distrib]
  constructor
  · apply sum_le_sum
    intro i hi
    split
    · next active => exact mul_le_mul_of_nonneg_right active (unit i hi).1
    · rw [mul_zero]
      exact mul_nonneg (mass i hi).1 (unit i hi).1
  · apply sum_le_sum
    intro i hi
    split
    · exact (mul_le_mul_of_nonneg_right (mass i hi).2 (unit i hi).1).trans
        (le_add_of_nonneg_right pos)
    · next dropped =>
        rw [mul_zero, zero_add]
        exact (mul_le_of_le_one_right (mass i hi).1 (unit i hi).2).trans
          (le_of_not_ge dropped)

/-- The bounds used in (11), including the strict separation from zero. -/
theorem classify (P F τ K cut eps C : ℝ)
    (pos : 0 < τ) (large : 0 < K) (quarter : K * cut = 1/4)
    (error : 16 * eps ≤ τ * cut) (width : C * τ ≤ 1/4)
    (bounds : τ * P ≤ F ∧ F ≤ K * P + C * τ) :
    (F ≤ 8 * eps → P < cut) ∧ (1/2 ≤ F → cut ≤ P) := by
  have hc : 0 < cut := pos_of_mul_pos_right (by linarith : 0 < K * cut) large.le
  constructor
  · intro tight
    by_contra! missed
    linarith only [tight, bounds.1, error, mul_le_mul_of_nonneg_left missed pos.le,
      mul_pos pos hc]
  · intro paid
    by_contra! missed
    linarith only [paid, bounds.2, width, quarter, mul_lt_mul_of_pos_left missed large]

theorem thresholds (b n eps C : ℝ) (hb : 1 ≤ b) (hn : 1 ≤ n)
    (size : C ≤ b) (err : eps ≤ 1 / (1024 * b^2 * n^2)) :
    let τ := 1 / (4*b)
    let K := 4*b*n^2
    let cut := 1 / (16*b*n^2)
    K * cut = 1/4 ∧ 16 * eps ≤ τ * cut ∧ C * τ ≤ 1/4 := by
  have bpos : 0 < b := by linarith
  have npos : 0 < n := by linarith
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · field_simp
    ring
  · calc
      16 * eps ≤ 16 * (1 / (1024 * b^2 * n^2)) := by linarith
      _ = _ := by field_simp; ring
  · calc
      C * (1 / (4*b)) ≤ b * (1 / (4*b)) :=
        mul_le_mul_of_nonneg_right size (by positivity)
      _ = _ := by field_simp; ring

end
end Payment

#print axioms Payment.repairError
#print axioms Payment.repairSpan
#print axioms Payment.commonColumn
#print axioms Payment.sixOrders
#print axioms Payment.runBound
#print axioms Payment.loser
#print axioms Payment.keptBounds
#print axioms Payment.classify
#print axioms Payment.thresholds
