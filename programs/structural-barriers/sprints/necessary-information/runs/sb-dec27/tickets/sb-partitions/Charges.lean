import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Finite endpoint accounting for the random partition in proof.md.
I indexes letters, N possible split nodes, Ω complete draws, V rows. -/
namespace RowPartitions
open Finset

variable {I N Ω V : Type*}

/-- Equation (2). Good is the set of letters defining balanced cuts. -/
theorem one_cut [DecidableEq I] (A B good : Finset I) (h q : ℝ)
    (pos : 0 < h) (many : h ≤ 2 * (good.card : ℝ))
    (cap : ((A ∪ B).card : ℝ) ≤ q) :
    (((good ∩ ((A \ B) ∪ (B \ A))).card : ℝ) / good.card) ≤
      2 * ((q - A.card) / h + (q - B.card) / h) := by
  have hg : 0 < (good.card : ℝ) := by linarith
  have h₁ : ((A \ B).card : ℝ) + B.card = (A ∪ B).card := by
    exact_mod_cast card_sdiff_add_card A B
  have h₂ : ((B \ A).card : ℝ) + A.card = (A ∪ B).card := by
    rw [union_comm A B]
    exact_mod_cast card_sdiff_add_card B A
  let bad := good ∩ ((A \ B) ∪ (B \ A))
  have sub : (bad.card : ℝ) ≤ ((A \ B).card : ℝ) + (B \ A).card := by
    have hsub : bad ⊆ (A \ B) ∪ (B \ A) := inter_subset_right
    exact_mod_cast (card_le_card hsub).trans
      (card_union_le (A \ B) (B \ A))
  have loss : (bad.card : ℝ) ≤ (q - A.card) + (q - B.card) := by
    linarith
  have hn : 0 ≤ (bad.card : ℝ) := Nat.cast_nonneg _
  change (bad.card : ℝ) / good.card ≤ _
  rw [← add_div, ← mul_div_assoc, div_le_div_iff₀ hg pos]
  nlinarith [mul_le_mul_of_nonneg_left many hn,
    mul_le_mul_of_nonneg_right loss hg.le]

variable [Fintype N] [Fintype Ω]

/-- Average a pointwise bound over complete draws and sum over visited nodes. -/
theorem mean_sum_le (w : Ω → ℝ) (x : Ω → N → ℝ) (a : Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (pointwise : ∀ ω, a ω ≤ ∑ j, x ω j) :
    (∑ ω, w ω * a ω) ≤ ∑ j, ∑ ω, w ω * x ω j := by
  rw [sum_comm (f := fun j ω => w ω * x ω j)]
  simp_rw [← mul_sum]
  exact sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (pointwise ω) (hw ω)

/-- In each draw the split count times the normalized threshold is at most four. -/
theorem reach_budget (w : Ω → ℝ) (visit : Ω → N → ℝ) (t : ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (count : ∀ ω, (∑ j, visit ω j) * t ≤ 4) :
    (∑ j, ∑ ω, w ω * visit ω j) * t ≤ 4 := by
  rw [sum_comm]
  simp_rw [← mul_sum]
  rw [sum_mul]
  calc
    _ ≤ ∑ ω, w ω * 4 := by
      apply sum_le_sum
      intro ω _
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (count ω) (hw ω)
    _ = 4 := by rw [← sum_mul, mass, one_mul]

noncomputable def charge (r : N → ℝ) (loss : N → V → ℝ) (u : V) : ℝ :=
  2 * ∑ j, r j * loss j u

/-- Equation (4) for one edge. 'fresh' says that the crossing mass at
a node factors as reach probability times the local split probability. -/
theorem edge_charge (w : Ω → ℝ) (r p : N → ℝ) (loss : N → V → ℝ)
    (u v : V) (apart : Ω → ℝ) (crossing : Ω → N → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (hr : ∀ j, 0 ≤ r j)
    (first : ∀ ω, apart ω ≤ ∑ j, crossing ω j)
    (fresh : ∀ j, ∑ ω, w ω * crossing ω j = r j * p j)
    (bound : ∀ j, p j ≤ 2 * (loss j u + loss j v)) :
    (∑ ω, w ω * apart ω) ≤ charge r loss u + charge r loss v := by
  apply (mean_sum_le w crossing apart hw first).trans
  simp_rw [fresh]
  unfold charge
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro j _
  linarith [mul_le_mul_of_nonneg_left (bound j) (hr j)]

variable [Fintype V]

/-- Equation (3) with t = T/h. This argument has no degree hypothesis. -/
theorem total_charge (r : N → ℝ) (loss : N → V → ℝ) (L t : ℝ)
    (hr : ∀ j, 0 ≤ r j) (hL : 0 ≤ L) (ht : 0 < t)
    (budget : (∑ j, r j) * t ≤ 4) (node : ∀ j, ∑ u, loss j u ≤ L) :
    (∑ u, charge r loss u) * t ≤ 8 * L := by
  have major : (∑ u, charge r loss u) ≤ 2 * ((∑ j, r j) * L) := by
    unfold charge
    rw [← mul_sum, sum_comm, sum_mul]
    apply mul_le_mul_of_nonneg_left _ (show (0 : ℝ) ≤ 2 by norm_num)
    apply sum_le_sum
    intro j _
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (node j) (hr j)
  apply (mul_le_mul_of_nonneg_right major ht.le).trans
  linarith [mul_le_mul_of_nonneg_right budget hL]

/-- One fixed exceptional set works simultaneously on every surviving edge.
The rows marked by the proof depend only on expected charges. -/
theorem fixed_exceptions (edge : V → V → Prop) (c : V → ℝ)
    (sep : V → V → ℝ) (h L t : ℝ)
    (ht : 0 < t) (nonneg : ∀ u, 0 ≤ c u)
    (scale : 16 * L ≤ h * t^3)
    (total : (∑ u, c u) * t ≤ 8 * L)
    (pair : ∀ u v, edge u v → sep u v ≤ c u + c v) :
    ∃ Z : Finset V, (Z.card : ℝ) ≤ h * t ∧
      ∀ u v, edge u v → u ∉ Z → v ∉ Z → sep u v ≤ t := by
  classical
  let Z := univ.filter (fun u => t/2 < c u)
  have bound : (Z.card : ℝ) * (t/2) ≤ ∑ u, c u := by
    calc
      _ = ∑ _u ∈ Z, t/2 := by simp [nsmul_eq_mul]
      _ ≤ ∑ u ∈ Z, c u := sum_le_sum fun _ hu => (mem_filter.mp hu).2.le
      _ ≤ ∑ u, c u :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) fun u _ _ => nonneg u
  refine ⟨Z, ?_, ?_⟩
  · apply le_of_mul_le_mul_right _ (show 0 < t*t from mul_pos ht ht)
    linarith [mul_le_mul_of_nonneg_right bound ht.le]
  · intro u v huv hu hv
    have small (x : V) (hx : x ∉ Z) : c x ≤ t/2 :=
      le_of_not_gt fun hgt => hx (mem_filter.mpr ⟨mem_univ _, hgt⟩)
    linarith [small u hu, small v hv, pair u v huv]

/-- Given the finite split histories, one and the same Z controls every edge.
The count, reach factorization and first-crossing hypotheses describe the
sampling construction. The local bound is supplied by one_cut at actual edges. -/
theorem from_histories (edge : V → V → Prop) (w : Ω → ℝ)
    (visit : Ω → N → ℝ) (loss : N → V → ℝ) (p : V → V → N → ℝ)
    (apart : V → V → Ω → ℝ) (crossing : V → V → Ω → N → ℝ)
    (h L t : ℝ) (hL : 0 ≤ L) (ht : 0 < t) (scale : 16 * L ≤ h * t^3)
    (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (active : ∀ ω j, 0 ≤ visit ω j) (count : ∀ ω, (∑ j, visit ω j) * t ≤ 4)
    (hn : ∀ j u, 0 ≤ loss j u) (node : ∀ j, ∑ u, loss j u ≤ L)
    (first : ∀ u v, edge u v → ∀ ω, apart u v ω ≤ ∑ j, crossing u v ω j)
    (fresh : ∀ u v, edge u v → ∀ j,
      (∑ ω, w ω * crossing u v ω j) = (∑ ω, w ω * visit ω j) * p u v j)
    (bound : ∀ u v, edge u v → ∀ j, p u v j ≤ 2 * (loss j u + loss j v)) :
    ∃ Z : Finset V, (Z.card : ℝ) ≤ h * t ∧
      ∀ u v, edge u v → u ∉ Z → v ∉ Z → (∑ ω, w ω * apart u v ω) ≤ t := by
  let r (j : N) := ∑ ω, w ω * visit ω j
  have hr (j : N) : 0 ≤ r j :=
    sum_nonneg fun ω _ => mul_nonneg (hw ω) (active ω j)
  have positive (u : V) : 0 ≤ charge r loss u :=
    mul_nonneg (by norm_num) (sum_nonneg fun j _ => mul_nonneg (hr j) (hn j u))
  have total := total_charge r loss L t hr hL ht (reach_budget w visit t hw mass count) node
  apply fixed_exceptions edge (charge r loss) (fun u v => ∑ ω, w ω * apart u v ω)
    h L t ht positive scale total
  intro u v huv
  exact edge_charge w r (p u v) loss u v (apart u v) (crossing u v)
    hw hr (first u v huv) (fresh u v huv) (bound u v huv)

#print axioms one_cut
#print axioms mean_sum_le
#print axioms reach_budget
#print axioms edge_charge
#print axioms total_charge
#print axioms fixed_exceptions
#print axioms from_histories
end RowPartitions
