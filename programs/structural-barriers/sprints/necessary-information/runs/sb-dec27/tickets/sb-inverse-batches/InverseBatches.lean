import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Sparse tests and the inverse batch theorem. U is the row type and B
is the type of requests. A discrepancy outside a request is set to zero. -/

namespace InverseBatches
open Finset
noncomputable section
open scoped Classical

variable {U B : Type*}

def best (δ : U → B → ℝ) (J : Finset B) (u : U) : ℝ :=
  (insert 0 (J.image (δ u))).max' (insert_nonempty _ _)

lemma best_nonneg (δ : U → B → ℝ) (J : Finset B) (u : U) : 0 ≤ best δ J u :=
  le_max' _ _ (mem_insert_self _ _)

lemma realize (δ : U → B → ℝ) (J : Finset B) (u : U)
    (pos : 0 < best δ J u) : ∃ j ∈ J, δ u j = best δ J u := by
  have hm : best δ J u ∈ insert 0 (J.image (δ u)) := max'_mem _ _
  exact mem_image.mp ((mem_insert.mp hm).resolve_left pos.ne')

lemma best_le_one (δ : U → B → ℝ) (bd : ∀ u j, δ u j ≤ 1)
    (J : Finset B) (u : U) : best δ J u ≤ 1 := by
  by_cases hp : 0 < best δ J u
  · obtain ⟨j, _, he⟩ := realize δ J u hp
    exact he ▸ bd u j
  · exact (le_of_not_gt hp).trans zero_le_one

/-- Adding a request raises the row charge by at least its uncovered part. -/
lemma increase (δ : U → B → ℝ) (J : Finset B) (u : U) (j : B) :
    best δ J u + max (δ u j - best δ J u) 0 ≤ best δ (insert j J) u := by
  have a : δ u j ≤ best δ (insert j J) u :=
    le_max' _ _ (mem_insert_of_mem (mem_image_of_mem (δ u) (mem_insert_self j J)))
  have b : best δ J u ≤ best δ (insert j J) u := by
    by_cases hp : 0 < best δ J u
    · obtain ⟨i,hi,he⟩ := realize δ J u hp
      rw [← he]
      exact le_max' _ _ (mem_insert_of_mem (mem_image_of_mem (δ u) (mem_insert_of_mem hi)))
    · exact (le_of_not_gt hp).trans (best_nonneg _ _ _)
  rcases le_total (δ u j - best δ J u) 0 with h|h
  · simpa [max_eq_right h] using b
  · rw [max_eq_left h]
    linarith only [a]

variable [Fintype U] [Nonempty B]

/-- The sparse premise (8) for disjoint assigned row sets bounds the
sum of row maxima. Zero discrepancies need no assigned batch. -/
lemma sparse_max (δ : U → B → ℝ) (J : Finset B) (budget : ℝ)
    (sparse : ∀ sets : B → Finset U,
      (∀ j ∈ J, ∀ u ∈ sets j, 0 < δ u j) →
      (∀ i ∈ J, ∀ j ∈ J, i ≠ j → Disjoint (sets i) (sets j)) →
      (∑ j ∈ J, ∑ u ∈ sets j, δ u j) ≤ budget) :
    (∑ u, best δ J u) ≤ budget := by
  have pick (u : U) : ∃ j, 0 < best δ J u → j ∈ J ∧ δ u j = best δ J u := by
    by_cases h : 0 < best δ J u
    · obtain ⟨j,hj,e⟩ := realize δ J u h
      exact ⟨j, fun _ => ⟨hj,e⟩⟩
    · exact ⟨Classical.arbitrary B, fun hp => (h hp).elim⟩
  choose f hf using pick
  let sets := fun j => univ.filter fun u => 0 < best δ J u ∧ f u = j
  have pos (j : B) (_ : j ∈ J) (u : U) (hu : u ∈ sets j) : 0 < δ u j := by
    obtain ⟨hp,e⟩ := (mem_filter.mp hu).2
    rw [← e, (hf u hp).2]
    exact hp
  have dj (i : B) (_ : i ∈ J) (j : B) (_ : j ∈ J) (hne : i ≠ j) :
      Disjoint (sets i) (sets j) := by
    apply disjoint_left.mpr
    intro u hi hj
    exact hne ((mem_filter.mp hi).2.2.symm.trans (mem_filter.mp hj).2.2)
  refine le_trans (le_of_eq ?_) (sparse sets pos dj)
  simp only [sets, sum_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro u _
  by_cases hp : 0 < best δ J u
  · simp [hp, (hf u hp).1, (hf u hp).2]
  · have eq := le_antisymm (le_of_not_gt hp) (best_nonneg δ J u)
    simp [eq]

/-- Maximize total row coverage less the cost of including requests.
The selected set is sparse, but the conclusion applies to every request. -/
theorem all_requests [Fintype B] (δ : U → B → ℝ) (price budget : ℝ)
    (cost : 0 < price) (bd : ∀ u j, δ u j ≤ 1)
    (sparse : ∀ J : Finset B, price * J.card ≤ Fintype.card U →
      ∀ sets : B → Finset U,
      (∀ j ∈ J, ∀ u ∈ sets j, 0 < δ u j) →
      (∀ i ∈ J, ∀ j ∈ J, i ≠ j → Disjoint (sets i) (sets j)) →
      (∑ j ∈ J, ∑ u ∈ sets j, δ u j) ≤ budget) :
    ∃ e : U → ℝ, (∀ u, 0 ≤ e u) ∧ (∑ u, e u) ≤ budget ∧
      ∀ j, (∑ u, max (δ u j - e u) 0) ≤ price := by
  let score := fun J : Finset B => (∑ u, best δ J u) - price * J.card
  obtain ⟨J,_,opt⟩ := exists_max_image univ score univ_nonempty
  have base : 0 ≤ score ∅ := by
    simp only [score, card_empty, Nat.cast_zero, mul_zero, sub_zero]
    exact sum_nonneg fun u _ => best_nonneg _ _ u
  have pay : price * J.card ≤ ∑ u, best δ J u :=
    sub_nonneg.mp (base.trans (opt ∅ (mem_univ _)))
  have small : price * J.card ≤ Fintype.card U := by
    calc
      _ ≤ ∑ u, best δ J u := pay
      _ ≤ ∑ _u : U, (1 : ℝ) := sum_le_sum fun u _ => best_le_one δ bd J u
      _ = _ := by simp
  refine ⟨best δ J, best_nonneg _ _, sparse_max δ J budget (sparse J small), ?_⟩
  intro j
  have gain := sum_le_sum (s := univ) fun u _ => increase δ J u j
  rw [sum_add_distrib] at gain
  have add : ((insert j J).card : ℝ) ≤ (J.card : ℝ) + 1 := by
    exact_mod_cast card_insert_le j J
  have paid := mul_le_mul_of_nonneg_left add cost.le
  have opt' := opt (insert j J) (mem_univ _)
  unfold score at opt'
  linarith only [gain, paid, opt']

omit [Nonempty B] in
/-- A conditioned split costs a constant times the raw discrepancy.
The subset can be taken after the exceptional set has been fixed. -/
lemma subset_charge (d e : U → ℝ) (price : ℝ) (U' : Finset U)
    (residual : (∑ u, max (d u - e u) 0) ≤ price) :
    4 * (∑ u ∈ U', d u) ≤ 4 * price + 4 * (∑ u ∈ U', e u) := by
  have gain : (∑ u ∈ U', (d u - e u)) ≤ price := by
    calc
      _ ≤ ∑ u ∈ U', max (d u - e u) 0 := sum_le_sum fun _ _ => le_max_left _ _
      _ ≤ ∑ u, max (d u - e u) 0 :=
        sum_le_univ_sum_of_nonneg fun _ => le_max_right _ _
      _ ≤ _ := residual
  rw [sum_sub_distrib] at gain
  linarith only [gain]

/-- From the disjoint-test bound at each possible node to one fixed
exception set, valid simultaneously for all requests. The weight is the
node's probability of being reached. Its sum bounds the number of splits
in expectation. The set T can be the rows of request j. -/
theorem simultaneous [Fintype B] {N : Type*} [Fintype N]
    (δ : N → U → B → ℝ) (w : N → ℝ) (price budget limit τ : ℝ)
    (cost : 0 < price) (nb : 0 ≤ budget) (nt : 0 ≤ τ)
    (nw : ∀ i, 0 ≤ w i) (reach : (∑ i, w i) ≤ limit)
    (bd : ∀ i u j, δ i u j ≤ 1)
    (sparse : ∀ i, ∀ J : Finset B, price * J.card ≤ Fintype.card U →
      ∀ sets : B → Finset U,
      (∀ j ∈ J, ∀ u ∈ sets j, 0 < δ i u j) →
      (∀ j ∈ J, ∀ k ∈ J, j ≠ k → Disjoint (sets j) (sets k)) →
      (∑ j ∈ J, ∑ u ∈ sets j, δ i u j) ≤ budget) :
    ∃ Z : Finset U, Z.card * τ ≤ limit * budget ∧
      ∀ (j : B) (T : Finset U),
        (∑ i, w i * (4 * ∑ u ∈ T \ Z, δ i u j)) ≤
          4 * limit * price + 4 * T.card * τ := by
  choose e hn ht hr using fun i =>
    all_requests (δ i) price budget cost (bd i) (sparse i)
  let c := fun u => ∑ i, w i * e i u
  have cn (u : U) : 0 ≤ c u := sum_nonneg fun i _ => mul_nonneg (nw i) (hn i u)
  have total : ∑ u, c u ≤ limit * budget := by
    calc
      _ = ∑ i, w i * ∑ u, e i u := by
        simp only [c, mul_sum]
        exact sum_comm
      _ ≤ ∑ i, w i * budget :=
        sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ht i) (nw i)
      _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right reach nb
  let Z := univ.filter fun u => τ < c u
  refine ⟨Z, ?_, ?_⟩
  · calc
      _ = ∑ _u ∈ Z, τ := by simp [nsmul_eq_mul]
      _ ≤ ∑ u ∈ Z, c u := sum_le_sum fun _ hu => (mem_filter.mp hu).2.le
      _ ≤ ∑ u, c u := sum_le_univ_sum_of_nonneg cn
      _ ≤ _ := total
  intro j T
  have tail : ∑ u ∈ T \ Z, c u ≤ T.card * τ := by
    calc
      _ ≤ ∑ _u ∈ T \ Z, τ := by
        apply sum_le_sum
        intro u hu
        exact le_of_not_gt fun h =>
          (mem_sdiff.mp hu).2 (mem_filter.mpr ⟨mem_univ _,h⟩)
      _ ≤ ∑ _u ∈ T, τ := sum_le_sum_of_subset_of_nonneg sdiff_subset (fun _ _ _ => nt)
      _ = _ := by simp [nsmul_eq_mul]
  have weighted : (∑ i, w i * ∑ u ∈ T \ Z, e i u) = ∑ u ∈ T \ Z, c u := by
    simp only [c, mul_sum]
    exact sum_comm
  calc
    _ ≤ ∑ i, w i * (4 * price + 4 * ∑ u ∈ T \ Z, e i u) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
        (subset_charge (fun u => δ i u j) (e i) price (T \ Z) (hr i j)) (nw i)
    _ = ∑ i, (4 * (w i * price) + 4 * (w i * ∑ u ∈ T \ Z, e i u)) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = 4 * ((∑ i, w i) * price) + 4 * (∑ u ∈ T \ Z, c u) := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← sum_mul, weighted]
    _ ≤ _ := by linarith only [mul_le_mul_of_nonneg_right reach cost.le, tail]

section Lists

variable {I Ω : Type*}

/-- A letter separates two lists precisely on this union. -/
def diff (P L : Finset I) := (P \ L) ∪ (L \ P)

lemma directed (P L : Finset I) :
    ((diff P L).card : ℝ) = 2 * ((P \ L).card : ℝ) + L.card - P.card := by
  have dj : Disjoint (P \ L) (L \ P) := by
    apply disjoint_left.mpr
    intro i hp hl
    exact (mem_sdiff.mp hp).2 (mem_sdiff.mp hl).1
  have e := card_sdiff_add_card_inter P L
  have f := card_sdiff_add_card_inter L P
  rw [inter_comm L P] at f
  have g : (diff P L).card + P.card = 2 * (P \ L).card + L.card := by
    unfold diff
    rw [card_union_of_disjoint dj]
    omega
  rw [eq_sub_iff_add_eq]
  exact_mod_cast g

/-- A common list size converts the correction to the difference
of activation probabilities after averaging. No independent lists
or independent rows are assumed. -/
theorem symmetric_price [Fintype Ω] (P L : Ω → Finset I) (w a b : Ω → ℝ)
    (h r : ℝ)
    (pSize : ∀ i, ((P i).card : ℝ) = h - (h-r)*a i)
    (lSize : ∀ i, ((L i).card : ℝ) = h - (h-r)*b i) :
    (∑ i, w i * (diff (P i) (L i)).card) =
      2 * (∑ i, w i * ((P i \ L i).card : ℝ)) +
      (h-r) * ((∑ i, w i * a i) - ∑ i, w i * b i) := by
  rw [← sum_sub_distrib, mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rw [directed, pSize, lSize]
  ring

end Lists

omit [Fintype U] in
/-- Path comparison. Every row missing the witness leaf must disagree
at some split. The chosen path and the batch can both vary with the draw. -/
lemma path_loss {N L : Type*} (T : Finset U) (nodes : Finset N)
    (leaf : U → L) (target : L) (errors : N → Finset U)
    (diverge : ∀ u ∈ T, leaf u ≠ target → ∃ i ∈ nodes, u ∈ errors i) :
    (T.filter fun u => leaf u ≠ target).card ≤ ∑ i ∈ nodes, (errors i).card := by
  apply le_trans _ (card_biUnion_le (s := nodes) (t := errors))
  apply card_le_card
  intro u hu
  obtain ⟨ht, hne⟩ := mem_filter.mp hu
  exact mem_biUnion.mpr (diverge u ht hne)

#print axioms symmetric_price
#print axioms sparse_max
#print axioms all_requests
#print axioms subset_charge
#print axioms simultaneous
#print axioms path_loss

end
end InverseBatches
