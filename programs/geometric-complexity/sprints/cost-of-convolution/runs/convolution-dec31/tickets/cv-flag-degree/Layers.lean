import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Square lifts after imposing the complete-block equalities. -/
namespace FlagDegree

open Finset

abbrev Edge := Bool × Bool

def side (i : Bool) (x : ℝ) : ℝ := if i then 1 - x else x

def slack (e : Edge) (x y : ℝ) : ℝ := side e.2 (if e.1 then x else y)

variable {α κ : Type}

/-- Arbitrary sizes. Each block has its own summands indexed by physical rows. -/
theorem forget_parts [DecidableEq α] (block : κ → Finset α) (I : Finset α)
    (s : κ → ℝ) (hs : ∀ j, 0 ≤ s j) :
    (∃ z : κ → α → ℝ, ∀ j, (∀ i, 0 ≤ z j i) ∧
      (∑ i ∈ block j, z j i) = s j ∧ (∀ i ∈ I, z j i = 0)) ↔
    (∀ j, block j ⊆ I → s j = 0) := by
  constructor
  · rintro ⟨z, hz⟩ j hj
    rw [← (hz j).2.1]
    exact sum_eq_zero fun i hi => (hz j).2.2 i (hj hi)
  intro forced
  have each (j : κ) : ∃ a : α → ℝ, (∀ i, 0 ≤ a i) ∧
      (∑ i ∈ block j, a i) = s j ∧ ∀ i ∈ I, a i = 0 := by
    by_cases all : block j ⊆ I
    · exact ⟨fun _ => 0, fun _ => le_rfl, by simp [forced j all], fun _ _ => rfl⟩
    obtain ⟨p, hp, free⟩ := not_subset.mp all
    refine ⟨fun i => if i = p then s j else 0, ?_, ?_, ?_⟩
    · intro i
      dsimp only
      split
      · exact hs j
      · exact le_rfl
    · simp [hp]
    · intro i hi
      exact if_neg (show i ≠ p from fun e => free (e ▸ hi))
  exact Classical.axiomOfChoice each

structure Rows (α κ : Type) where
  base : Finset α
  upper : Edge → Finset α
  height : Bool → Finset α
  marked : κ → Finset α
  edge : κ → Edge
  level : κ → Bool

/-- Feasibility after forgetting parts. The index type κ lists exactly the layered edges. -/
structure Face (r : Rows α κ) (I : Finset α) (x y w t : ℝ) : Prop where
  low : 0 ≤ w
  high : ∀ e, w ≤ slack e x y
  interval : ∀ i, 0 ≤ side i t
  baseZero : r.base ⊆ I → w = 0
  upperZero : ∀ e, r.upper e ⊆ I → w = slack e x y
  heightZero : ∀ i, r.height i ⊆ I → side i t = 0
  markZero : ∀ j, r.marked j ⊆ I → slack (r.edge j) x y + side (r.level j) t = 0

variable {r : Rows α κ} {I : Finset α} {x y w t : ℝ} {L m : ℕ}

lemma center_slack (e : Edge) : slack e (1/2) (1/2) = 1/2 := by
  rcases e with ⟨a,b⟩
  cases b <;> norm_num [slack, side]

/-- A feasible short list without a completed layered edge contains a point over the center. -/
theorem short_center [DecidableEq α] (f : Face r I x y w t)
    (baseSize : r.base.card = L * m) (upperSize : ∀ e, (r.upper e).card = m)
    (sep : ∀ e, Disjoint r.base (r.upper e))
    (small : I.card < (L+1)*m) (noMark : ∀ j, ¬ r.marked j ⊆ I) :
    ∃ v, Face r I (1/2) (1/2) v t := by
  by_cases h : r.base ⊆ I
  · refine ⟨0, le_rfl, fun e => ?_, f.interval, fun _ => rfl, ?_, f.heightZero,
      fun j hj => (noMark j hj).elim⟩
    · rw [center_slack]
      norm_num
    · intro e he
      have bound := card_le_card (union_subset h he)
      rw [card_union_of_disjoint (sep e), baseSize, upperSize] at bound
      rw [Nat.add_mul, Nat.one_mul] at small
      exact (Nat.not_le_of_lt small bound).elim
  · refine ⟨1/2, by norm_num, fun e => (center_slack e).symm.le, f.interval,
      fun hb => (h hb).elim, fun e _ => (center_slack e).symm, f.heightZero,
      fun j hj => (noMark j hj).elim⟩

/-- A completed mark places the point on the prescribed edge and layer. -/
theorem forced_edge (f : Face r I x y w t) {j : κ} (h : r.marked j ⊆ I) :
    slack (r.edge j) x y = 0 ∧ side (r.level j) t = 0 ∧ w = 0 := by
  have hu := f.high (r.edge j)
  have hl := f.low
  have ht := f.interval (r.level j)
  have hz := f.markZero j h
  exact ⟨by linarith, by linarith, by linarith⟩

/-- Two lists sharing a full layered edge must pay jointly for any further full block. -/
theorem shared_price [DecidableEq α] {J K U : Finset α} {h : ℕ}
    (left : K ⊆ I) (right : K ⊆ J) (extra : U ⊆ I ∪ J)
    (sep : Disjoint K U) (kSize : K.card = 2*m) (uSize : m ≤ U.card)
    (hI : I.card ≤ h) (hJ : J.card ≤ h) :
    2*m + (m+1)/2 ≤ h := by
  have a := card_le_card (show K ⊆ I ∩ J from subset_inter left right)
  have b := card_le_card (show K ∪ U ⊆ I ∪ J from
    union_subset (left.trans subset_union_left) extra)
  rw [card_union_of_disjoint sep] at b
  have c := card_union_add_card_inter I J
  omega

#print axioms forget_parts
#print axioms short_center
#print axioms forced_edge
#print axioms shared_price
end FlagDegree
