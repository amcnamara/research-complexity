import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Fix the first message and all fresh backgrounds except one. Weights
on supplier sets are arbitrary and need not form a probability measure. -/

noncomputable section
open Finset
namespace MarkedSets

variable {I : Type} [DecidableEq I] [Fintype I]

def avoid (F : Finset (Finset I)) (μ : Finset I → ℝ) (Z : Finset I) : ℝ :=
  ∑ S ∈ F, if Disjoint Z S then μ S else 0

def mass (F : Finset (Finset I)) (μ : Finset I → ℝ) (Z : Finset I) (i : I) : ℝ :=
  ∑ S ∈ F, if Disjoint Z S ∧ i ∈ S then μ S else 0

omit [Fintype I] in
private lemma splitMass (F : Finset (Finset I)) (μ : Finset I → ℝ)
    (Z : Finset I) (i : I) :
    avoid F μ Z = mass F μ Z i + avoid F μ (insert i Z) := by
  unfold avoid mass
  rw [← sum_add_distrib]
  refine sum_congr rfl fun S _ => ?_
  by_cases hi : i ∈ S <;> by_cases hz : Disjoint Z S <;>
    simp [disjoint_insert_left, hi, hz]

/-- Change the counting order for a queried index. For fixed i, the
backgrounds contributing to the sum inject into enlarged sets listing i. -/
private theorem addIndex (ℓ : ℕ) (i : I) (L : Finset I → Finset I)
    (W : Finset I → ℝ) (hw : ∀ G, 0 ≤ W G) (A : Finset (Finset I))
    (ha : ∀ Z ∈ A, Z.card = ℓ ∧ i ∉ Z ∧ i ∈ L (insert i Z)) :
    ∑ Z ∈ A, W (insert i Z) ≤
      ∑ G ∈ powersetCard (ℓ+1) univ, if i ∈ L G then W G else 0 := by
  rw [← sum_filter]
  have inj : ∀ Z ∈ A, ∀ U ∈ A, insert i Z = insert i U → Z = U := by
    intro Z hZ U hU e
    simpa only [erase_insert (ha Z hZ).2.1, erase_insert (ha U hU).2.1] using
      congrArg (fun G : Finset I => G.erase i) e
  rw [← sum_image (f := W) (g := fun Z : Finset I => insert i Z) inj]
  refine sum_le_sum_of_subset_of_nonneg ?_ (fun G _ _ => hw G)
  intro G hG
  obtain ⟨Z, hZ, rfl⟩ := mem_image.mp hG
  obtain ⟨size, out, hit⟩ := ha Z hZ
  exact mem_filter.mpr ⟨mem_powersetCard.mpr
    ⟨subset_univ _, by rw [card_insert_of_not_mem out, size]⟩, hit⟩

def light (F : Finset (Finset I)) (μ : Finset I → ℝ) (τ : ℝ) (ℓ : ℕ)
    (L : Finset I → Finset I) (i : I) : Finset (Finset I) :=
  (powersetCard ℓ univ).filter fun Z =>
    i ∉ Z ∧ i ∈ L (insert i Z) ∧ mass F μ Z i ≤ τ * avoid F μ Z

/-- Unnormalized bound for the probability of listing a light index.
There is no factor for the number of possible first messages. -/
theorem lightCharge (F : Finset (Finset I)) (μ : Finset I → ℝ)
    (hμ : ∀ S ∈ F, 0 ≤ μ S) (τ C : ℝ) (hτ : 0 ≤ τ)
    (ℓ : ℕ) (L : Finset I → Finset I) (cap : ∀ G, ((L G).card : ℝ) ≤ C) :
    (1-τ) * (∑ i, ∑ Z ∈ light F μ τ ℓ L i, mass F μ Z i) ≤
      τ * C * ∑ G ∈ powersetCard (ℓ+1) univ, avoid F μ G := by
  have pos (G : Finset I) : 0 ≤ avoid F μ G := by
    refine sum_nonneg fun S hS => ?_
    split
    · exact hμ S hS
    · exact le_rfl
  rw [mul_sum]
  calc
    _ ≤ ∑ i, τ * (∑ G ∈ powersetCard (ℓ+1) univ, if i ∈ L G then avoid F μ G else 0) := by
      refine sum_le_sum fun i _ => ?_
      refine le_trans ?_ (mul_le_mul_of_nonneg_left
        (addIndex ℓ i L (avoid F μ) pos (light F μ τ ℓ L i) ?_) hτ)
      · rw [mul_sum, mul_sum]
        refine sum_le_sum fun Z hz => ?_
        have low := (mem_filter.mp hz).2.2.2
        rw [splitMass F μ Z i] at low
        linarith only [low]
      · intro Z h
        obtain ⟨sz, out, hit, _⟩ := mem_filter.mp h
        exact ⟨(mem_powersetCard.mp sz).2, out, hit⟩
    _ ≤ _ := by
      rw [← mul_sum, sum_comm, mul_assoc]
      refine mul_le_mul_of_nonneg_left ?_ hτ
      rw [mul_sum]
      refine sum_le_sum fun G _ => ?_
      rw [← sum_filter, filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (cap G) (pos G)

/-- Total mass at a background size. Divide the counts at consecutive
sizes to get the factor (N-k-ℓ)/(ℓ+1). -/
theorem avoidTotal (F : Finset (Finset I)) (μ : Finset I → ℝ) (k : ℕ)
    (size : ∀ S ∈ F, S.card = k) (ℓ : ℕ) :
    ∑ Z ∈ powersetCard ℓ univ, avoid F μ Z =
      ((Fintype.card I - k).choose ℓ : ℝ) * ∑ S ∈ F, μ S := by
  unfold avoid
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun S hS => ?_
  have eq : (powersetCard ℓ univ).filter (fun Z => Disjoint Z S) =
      powersetCard ℓ (univ \ S) := by
    ext Z
    simp only [mem_filter, mem_powersetCard, subset_sdiff]
    exact and_right_comm
  rw [← sum_filter, eq, sum_const, nsmul_eq_mul, card_powersetCard,
    card_sdiff (subset_univ _), card_univ, size S hS]

#print axioms lightCharge
#print axioms avoidTotal
end MarkedSets
