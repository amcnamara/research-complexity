import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Truncation, tensor norm multiplication as an upper bound, and the exact
    factor obstruction in factor.md. Use squared, unnormalized bounds. -/

namespace CircuitCover
open Finset
variable {I : Type} [DecidableEq I]

noncomputable def term (S : Finset I) (D : I → ℝ) (A : Finset I) : ℝ :=
  (∏ i ∈ A, D i) * ∏ i ∈ S \ A, (1 - D i)

noncomputable def trunc (S : Finset I) (T : ℕ) (D : I → ℝ) : ℝ :=
  ∑ A ∈ S.powerset.filter (fun A ↦ A.card < T), term S D A

/-- For any weights zero off the hits, the truncated tensor expansion
    is exactly one on a word with fewer than T hits. -/
theorem agreement (S hits : Finset I) (T : ℕ) (D : I → ℝ)
    (supp : ∀ i ∈ S, i ∉ hits → D i = 0) (small : hits.card < T) :
    trunc S T D = 1 := by
  have agree : trunc S T D = ∑ A ∈ S.powerset, term S D A := by
    unfold trunc
    apply sum_subset (filter_subset _ _)
    intro A hA hex
    have ns : ¬ A ⊆ hits := fun ha ↦ hex (mem_filter.mpr
      ⟨hA, lt_of_le_of_lt (card_le_card ha) small⟩)
    obtain ⟨i, hi, hnot⟩ := not_subset.mp ns
    unfold term
    rw [prod_eq_zero hi (supp i (mem_powerset.mp hA hi) hnot), zero_mul]
  rw [agree]
  unfold term
  rw [← Finset.prod_add]
  simp

/-- Enough hits imply acceptance when the gate accounting is met.
    used counts actual gates. budget is the true circuit threshold.
    overhead counts the row losses, address control and shared libraries. -/
theorem gate_budget (d gap U used budget overhead hits T : ℕ)
    (pos : 0 < d) (saving : U + d*overhead ≤ d*budget + T*gap)
    (packed : d*used + hits*gap ≤ U + d*overhead) (many : T ≤ hits) :
    used ≤ budget := by
  apply Nat.le_of_mul_le_mul_left _ pos
  have aux := Nat.mul_le_mul_right gap many
  exact Nat.le_of_add_le_add_right (packed.trans
    (saving.trans (Nat.add_le_add_left aux _)))

variable {X Y A B K : Type} [Fintype X] [Fintype Y] [Fintype A] [Fintype B] [Fintype K]

def Bound (W : X → Y → ℝ) (r : ℝ) : Prop :=
  ∀ u : X → ℝ, (∑ y, (∑ x, u x * W x y)^2) ≤ r * ∑ x, (u x)^2

theorem tensor (F : X → Y → ℝ) (G : A → B → ℝ)
    (r s : ℝ) (hs : 0 ≤ s) (hf : Bound F r) (hg : Bound G s) :
    Bound (fun (i : X × A) (j : Y × B) ↦ F i.1 j.1 * G i.2 j.2) (s*r) := by
  intro u
  let v (y : Y) (a : A) := ∑ x, u (x,a) * F x y
  have inner (y : Y) (b : B) :
      (∑ i : X × A, u i * (F i.1 y * G i.2 b)) = ∑ a, v y a * G a b := by
    rw [Fintype.sum_prod_type, sum_comm]
    simp only [v, sum_mul, mul_assoc]
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type]
  simp_rw [inner]
  calc
    _ ≤ ∑ y, s * ∑ a, (v y a)^2 := sum_le_sum fun y _ ↦ hg (v y)
    _ = s * ∑ a, ∑ y, (v y a)^2 := by rw [← mul_sum, sum_comm]
    _ ≤ s * ∑ a, r * ∑ x, (u (x,a))^2 :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun a _ ↦ hf (fun x ↦ u (x,a))) hs
    _ = _ := by rw [← mul_sum, sum_comm, mul_assoc]

noncomputable def dot (x y : K → ℝ) : ℝ := ∑ k, x k * y k

/-- If the matrix of dot products is supported where W is one, its
    squared total is bounded by the two factor energies times the
    squared operator bound. No dimension or sign restrictions. -/
theorem dual (W : X → Y → ℝ) (r : ℝ) (op : Bound W r)
    (a : X → K → ℝ) (b : Y → K → ℝ)
    (exact_on : ∀ x y, dot (a x) (b y) ≠ 0 → W x y = 1) :
    (∑ y, ∑ x, dot (a x) (b y))^2 ≤
      (r * ∑ x, ∑ k, (a x k)^2) * ∑ y, ∑ k, (b y k)^2 := by
  let f (u : Y × K) := ∑ x, a x u.2 * W x u.1
  let g (u : Y × K) := b u.1 u.2
  have bound : (∑ u, f u ^ 2) ≤ r * ∑ x, ∑ k, (a x k)^2 := by
    rw [Fintype.sum_prod_type, sum_comm, sum_comm (f := fun x k ↦ (a x k)^2), mul_sum]
    exact sum_le_sum fun k _ ↦ op (fun x ↦ a x k)
  have ident (x : X) (y : Y) : dot (a x) (b y) = W x y * dot (a x) (b y) := by
    by_cases h : dot (a x) (b y) = 0
    · simp [h]
    simp [exact_on x y h]
  have rewrite_sum : (∑ y, ∑ x, dot (a x) (b y)) = ∑ u, f u * g u := by
    rw [Fintype.sum_prod_type]
    refine sum_congr rfl fun y _ ↦ ?_
    simp only [f,g,sum_mul]
    rw [sum_comm]
    refine sum_congr rfl fun x _ ↦ ?_
    rw [ident x y]
    simp only [dot, mul_sum]
    exact sum_congr rfl fun k _ ↦ by ring
  rw [rewrite_sum]
  refine (sum_mul_sq_le_sq_mul_sq univ f g).trans ?_
  have aux : (∑ u, g u ^ 2) = ∑ y, ∑ k, (b y k)^2 := by rw [Fintype.sum_prod_type]
  rw [aux]
  exact mul_le_mul_of_nonneg_right bound
    (sum_nonneg fun _ _ ↦ sum_nonneg fun _ _ ↦ sq_nonneg _)

/-- Combine the gate inequality, support of D, exact rejection and operator
    bound. cost can be the minimum gate count of the joined word. -/
theorem obstruction (S : Finset I) (d gap U budget overhead T : ℕ)
    (pos : 0 < d) (saving : U + d*overhead ≤ d*budget + T*gap)
    (hits : X → Y → Finset I) (cost : X → Y → ℕ)
    (D : X → Y → I → ℝ) (r : ℝ)
    (packed : ∀ x y, d*cost x y + (hits x y).card*gap ≤ U + d*overhead)
    (supp : ∀ x y, ∀ i ∈ S, i ∉ hits x y → D x y i = 0)
    (op : Bound (fun x y ↦ trunc S T (D x y)) r)
    (a : X → K → ℝ) (b : Y → K → ℝ)
    (reject : ∀ x y, dot (a x) (b y) ≠ 0 → budget < cost x y) :
    (∑ y, ∑ x, dot (a x) (b y))^2 ≤
      (r * ∑ x, ∑ k, (a x k)^2) * ∑ y, ∑ k, (b y k)^2 := by
  apply dual _ r op a b
  intro x y h
  apply agreement S (hits x y) T _ (supp x y)
  exact lt_of_not_ge (fun many ↦ (not_le_of_gt (reject x y h))
    (gate_budget _ _ _ _ _ _ _ _ pos saving (packed x y) many))

#print axioms agreement
#print axioms gate_budget
#print axioms tensor
#print axioms dual
#print axioms obstruction
end CircuitCover
