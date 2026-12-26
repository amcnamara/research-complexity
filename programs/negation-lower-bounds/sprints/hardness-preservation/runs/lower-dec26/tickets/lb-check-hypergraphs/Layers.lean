import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Rich degree levels without assigning edges. Small levels are nested,
   and all edges inside their union can be counted by simplicity. -/
namespace HyperReview
open Finset
variable {V : Type} [DecidableEq V] [Fintype V]
    (H : Finset (Finset V))

def deg (x : V) := (H.filter (x ∈ ·)).card
def inside (S : Finset V) := H.filter (· ⊆ S)
def level (i : ℕ) := univ.filter (fun x => i < deg H x)

omit [Fintype V] in
theorem countSmall (A : Finset V) (s r : ℕ) (hs : A.card < s)
    (rank : ∀ e ∈ H, e.card ≤ r) :
    (inside H A).card ≤ (r+1) * s^r := by
  have sub : inside H A ⊆ (range (r+1)).biUnion (fun i => A.powersetCard i) := by
    intro e he
    have h := mem_filter.mp he
    exact mem_biUnion.mpr ⟨e.card, mem_range.mpr (Nat.lt_succ_of_le (rank e h.1)),
      mem_powersetCard.mpr ⟨h.2,rfl⟩⟩
  apply (card_le_card sub).trans
  apply card_biUnion_le.trans
  refine (sum_le_sum (g := fun _ => s^r) ?_).trans (le_of_eq (by simp))
  intro i hi
  rw [card_powersetCard]
  exact (Nat.choose_le_pow _ _).trans ((Nat.pow_le_pow_left hs.le _).trans
    (Nat.pow_le_pow_right (by omega) (Nat.le_of_lt_succ (mem_range.mp hi))))

omit [Fintype V] in
theorem splitCount (S A : Finset V) :
    (inside H S).card ≤ (inside H A).card + ∑ x ∈ S \ A, deg H x := by
  have sub : inside H S ⊆ inside H A ∪
      (S \ A).biUnion (fun x => H.filter (x ∈ ·)) := by
    intro e he
    obtain ⟨he,sub⟩ := mem_filter.mp he
    by_cases h : e ⊆ A
    · exact mem_union_left _ (mem_filter.mpr ⟨he,h⟩)
    obtain ⟨x,hx,hna⟩ := not_subset.mp h
    exact mem_union_right _ (mem_biUnion.mpr
      ⟨x, mem_sdiff.mpr ⟨sub hx,hna⟩, mem_filter.mpr ⟨he,hx⟩⟩)
  exact (card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add_left card_biUnion_le _))

theorem total (r : ℕ) (rank : ∀ e ∈ H, e.card ≤ r) :
    ∑ x, deg H x ≤ r * H.card := by
  simp only [deg, card_filter]
  rw [sum_comm]
  have term (e : Finset V) : (∑ x : V, if x ∈ e then 1 else 0 : ℕ) = e.card := by
    rw [← card_filter]
    simp
  simp_rw [term]
  exact (sum_le_sum rank).trans (le_of_eq (by simp [mul_comm]))

theorem layers (S : Finset V) (a : ℕ) :
    ∑ i ∈ range a, (S ∩ level H i).card = ∑ x ∈ S, min a (deg H x) := by
  simp only [level, inter_filter, inter_univ, card_filter]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [← card_filter]
  have h : (range a).filter (fun i => i < deg H x) = range (min a (deg H x)) := by
    ext; simp
  rw [h,card_range]

/-- Use degrees on the complement of the first level of size below s.
    All earlier levels have size at least s. -/
theorem richLevel (S : Finset V) (s r : ℕ) (θ : ℝ)
    (hs : 0 < s) (hr : 0 < r) (ht : 0 < θ)
    (rank : ∀ e ∈ H, e.card ≤ r)
    (scale : 4 * (((r+1)*s^r : ℕ) : ℝ) ≤ θ * H.card)
    (mass : θ * H.card ≤ (inside H S).card) :
    ∃ i, s ≤ (level H i).card ∧
      θ * (level H i).card < 2 * r * ((S ∩ level H i).card : ℝ) := by
  have ex : ∃ a, (level H a).card < s := by
    have h : level H H.card = ∅ := by
      ext x
      simp [level, deg, not_lt.mpr (card_filter_le H (x ∈ ·))]
    exact ⟨H.card, by simpa [h]⟩
  let a := Nat.find ex
  let A := level H a
  have small : A.card < s := Nat.find_spec ex
  by_contra no
  have term : ∀ i ∈ range a, 2 * (r : ℝ) * ((S ∩ level H i).card : ℝ)
      ≤ θ * (level H i).card := by
    intro i hi
    exact le_of_not_gt fun h => no ⟨i, le_of_not_gt (Nat.find_min ex (mem_range.mp hi)), h⟩
  have lim := sum_le_sum term
  have tot : ∑ i ∈ range a, (level H i).card ≤ r * H.card := by
    have h := layers H univ a
    simp only [univ_inter] at h
    rw [h]
    exact (sum_le_sum fun x _ => min_le_right _ _).trans (total H r rank)
  have low : ∑ x ∈ S \ A, deg H x ≤ ∑ i ∈ range a, (S ∩ level H i).card := by
    rw [layers]
    refine le_trans ?_ (sum_le_sum_of_subset (show S \ A ⊆ S from sdiff_subset))
    refine sum_le_sum fun x hx => le_min ?_ le_rfl
    exact le_of_not_gt fun h => (mem_sdiff.mp hx).2 (mem_filter.mpr ⟨mem_univ x,h⟩)
  have bound := (splitCount H S A).trans
    (Nat.add_le_add (countSmall H A s r small rank) low)
  rw [← mul_sum, ← mul_sum, ← Nat.cast_sum, ← Nat.cast_sum] at lim
  have h1 := lim.trans (mul_le_mul_of_nonneg_left (Nat.cast_le (α := ℝ) |>.mpr tot) ht.le)
  rw [Nat.cast_mul] at h1
  have h2 : 2 * ((∑ i ∈ range a, (S ∩ level H i).card : ℕ) : ℝ) ≤ θ * H.card := by
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < r by exact_mod_cast hr)
    linarith
  have pos : (0:ℝ) < (((r+1)*s^r : ℕ) : ℝ) := by positivity
  have h3 := Nat.cast_le (α := ℝ) |>.mpr bound
  rw [Nat.cast_add] at h3
  linarith

#print axioms countSmall
#print axioms splitCount
#print axioms total
#print axioms layers
#print axioms richLevel
end HyperReview
