import Maximum

/- Exact identities for the two different uses of a cover. Terms may
   overlap or coincide. No discretization or positive margin at quota. -/
namespace MassReview
open Finset
noncomputable section
variable {I X : Type} [Fintype I] [DecidableEq X]
variable (e : I → Finset X) (w d : I → ℝ) (A : Finset X)

def score (Y : Finset X) := ∑ i, if e i ⊆ Y then w i else 0

theorem grow (hw : ∀ i, 0 ≤ w i) : Monotone (score e w) := by
  intro S T sub
  apply sum_le_sum
  intro i _
  by_cases hit : e i ⊆ S
  · rw [if_pos hit, if_pos (hit.trans sub)]
  rw [if_neg hit]
  split
  · exact hw i
  exact le_rfl

theorem separate (Y : Finset X) :
    score e w Y = score e d Y + score e (fun i => w i - d i) Y := by
  unfold score
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  split <;> ring

/-- A residual coefficient has one owner. The owner's variable is
    removed, leaving a constant if the support was a singleton. -/
def child (owner : I → X) (x : X) (Y : Finset X) :=
  ∑ i, if owner i = x ∧ (e i).erase x ⊆ Y then w i - d i else 0

theorem oneOwner (owner : I → X) (box : ∀ i, d i ≤ w i)
    (own : ∀ i, d i < w i → owner i ∈ A ∧ owner i ∈ e i) (Y : Finset X) :
    score e w Y = score e d Y +
      ∑ x ∈ A, if x ∈ Y then child e w d owner x Y else 0 := by
  rw [separate e w d]
  congr 1
  have expand (x : X) : (if x ∈ Y then child e w d owner x Y else 0) =
      ∑ i, if x ∈ Y then
        (if owner i = x ∧ (e i).erase x ⊆ Y then w i - d i else 0) else 0 := by
    by_cases h : x ∈ Y <;> simp [child,h]
  simp_rw [expand]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : d i < w i
  · obtain ⟨ha,he⟩ := own i h
    rw [sum_eq_single_of_mem (owner i) ha]
    · by_cases here : owner i ∈ Y
      · have eq : e i ⊆ Y ↔ (e i).erase (owner i) ⊆ Y := by
          refine ⟨fun sub => (erase_subset _ _).trans sub, ?_⟩
          intro sub x hx
          by_cases same : x = owner i
          · exact same.symm ▸ here
          exact sub (mem_erase.mpr ⟨same,hx⟩)
        simp [here, eq]
      have no : ¬ e i ⊆ Y := fun sub => here (sub he)
      simp [here,no]
    intro v _ ne
    simp [Ne.symm ne]
  have eq := le_antisymm (box i) (le_of_not_gt h)
  simp [eq]

omit [Fintype I] in
theorem lowerRank {E : Finset X} {x : X} {r : ℕ} (hx : x ∈ E)
    (hr : E.card ≤ r) : x ∉ E.erase x ∧ (E.erase x).card < r := by
  exact ⟨by simp, (card_erase_lt_of_mem hx).trans_le hr⟩

/-- Forcing the whole cover to one shortens every residual support at once. -/
theorem allCover (box : ∀ i, d i ≤ w i) (Y : Finset X) :
    let upper := score e d Y + score (fun i => e i \ A) (fun i => w i - d i) Y
    score e w Y ≤ upper ∧ (A ⊆ Y → score e w Y = upper) := by
  rw [separate e w d]
  have exactAt : score (fun i => e i \ A) (fun i => w i - d i) Y =
      score e (fun i => w i - d i) (Y ∪ A) := by
    refine sum_congr rfl fun i _ => ?_
    have eq : e i \ A ⊆ Y ↔ e i ⊆ Y ∪ A := by
      constructor
      · intro sub x hx
        by_cases ha : x ∈ A
        · exact mem_union_right _ ha
        exact mem_union_left _ (sub (mem_sdiff.mpr ⟨hx,ha⟩))
      · intro sub x hx
        exact (mem_union.mp (sub (mem_sdiff.mp hx).1)).resolve_right (mem_sdiff.mp hx).2
    simp [eq]
  dsimp only
  rw [exactAt]
  have g := grow e (fun i => w i - d i) (fun i => sub_nonneg.mpr (box i))
  have h : Y ⊆ Y ∪ A := subset_union_left
  refine ⟨add_le_add le_rfl (g h), ?_⟩
  intro sub
  rw [union_eq_left.mpr sub]

omit [Fintype I] in
theorem coverRank {E : Finset X} {r : ℕ} (meet : ∃ v ∈ E, v ∈ A)
    (hr : E.card ≤ r) : (E \ A).card < r := by
  obtain ⟨v,he,ha⟩ := meet
  have sub : E \ A ⊆ E.erase v := by
    intro y hy
    obtain ⟨mem,no⟩ := mem_sdiff.mp hy
    exact mem_erase.mpr ⟨fun eq => no (eq.symm ▸ ha),mem⟩
  exact (card_le_card sub).trans_lt (lowerRank he hr).2

#print axioms grow
#print axioms separate
#print axioms oneOwner
#print axioms lowerRank
#print axioms allCover
#print axioms coverRank
end
end MassReview
