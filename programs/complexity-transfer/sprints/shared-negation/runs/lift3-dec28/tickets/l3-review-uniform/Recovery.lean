import CheckFlags
import Mathlib.Data.Fintype.Basic

/-!
From small-set expansion to contraction, for an actual incidence graph.
The sets tracking faults occur only in the proof.
-/
namespace UniformCheck
open Finset

variable {I J : Type} [DecidableEq I] [DecidableEq J]
  (G : I → Finset J)

def hit (U : Finset I) (c : J) := U.filter fun i => c ∈ G i

omit [DecidableEq I] in
theorem incidences (U : Finset I) (N : Finset J) (all : ∀ i ∈ U, G i ⊆ N) :
    ∑ c ∈ N, (hit G U c).card = ∑ i ∈ U, (G i).card := by
  unfold hit
  simp_rw [card_filter]
  rw [sum_comm]
  refine sum_congr rfl fun i hi => ?_
  rw [← card_filter]
  apply congrArg Finset.card
  ext c
  rw [mem_filter]
  exact ⟨fun h => h.2, fun h => ⟨all i hi h, h⟩⟩

def tainted (E : Finset I) (i : I) :=
  (G i).filter fun c => (hit G (E.erase i) c).Nonempty

variable [Fintype I]

def exposed (E : Finset I) :=
  univ.filter fun i => 32 ≤ (tainted G E i).card

theorem expandStep (s : ℕ)
    (degree : ∀ i, (G i).card = 64)
    (expands : ∀ U : Finset I, U.card ≤ 2*s → 60*U.card ≤ (U.biUnion G).card)
    (E : Finset I) (small : E.card ≤ s) :
    3*(exposed G E).card ≤ E.card := by
  apply JointCheck.shrink E (exposed G E) s small
  · intro h
    simp [exposed, tainted, hit, card_eq_zero.mp h]
  intro R sub lim
  let U := E ∪ R
  let N := U.biUnion G
  have all : ∀ i ∈ U, G i ⊆ N :=
    fun i hi _ hc => mem_biUnion.mpr ⟨i, hi, hc⟩
  have touched : ∀ c ∈ N, 0 < (hit G U c).card := by
    intro c hc
    obtain ⟨i, hi, edge⟩ := mem_biUnion.mp hc
    exact card_pos.mpr ⟨i, mem_filter.mpr ⟨hi, edge⟩⟩
  have total : ∑ c ∈ N, (hit G U c).card = 64 * U.card := by
    rw [incidences G U N all]
    simp [degree, Nat.mul_comm]
  refine JointCheck.collisions N (fun c => (hit G U c).card) U.card R.card touched total (expands U lim) ?_
  have count : ∑ _i ∈ R, 32 ≤ ∑ i ∈ R, (tainted G E i).card :=
    sum_le_sum fun i hi => (mem_filter.mp (sub hi)).2
  have contained : ∀ i ∈ R, tainted G E i ⊆ N := by
    intro i hi c hc
    exact all i (mem_union_right _ hi) (mem_filter.mp hc).1
  rw [sum_const, ← incidences _ R N contained] at count
  rw [Nat.mul_comm 32]
  refine le_trans count (sum_le_sum ?_)
  intro c _
  have subset : hit (tainted G E) R c ⊆ hit G U c := by
    intro i hi
    obtain ⟨hr, hu⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨mem_union_right _ hr, (mem_filter.mp hu).1⟩
  by_cases some : (hit (tainted G E) R c).Nonempty
  · obtain ⟨i, hi⟩ := some
    obtain ⟨j, hj⟩ := (mem_filter.mp (mem_filter.mp hi).2).2
    obtain ⟨he, hc⟩ := mem_filter.mp hj
    obtain ⟨ne, mem⟩ := mem_erase.mp he
    have two : 1 < (hit G U c).card :=
      one_lt_card.mpr ⟨j, mem_filter.mpr ⟨mem_union_left _ mem, hc⟩, i, subset hi, ne⟩
    rw [if_pos (show 2 ≤ (hit G U c).card from two)]
    exact card_le_card subset
  · rw [not_nonempty_iff_eq_empty.mp some, card_empty]
    exact Nat.zero_le _

variable {V : Type} [AddCommMonoid V]

/-- Positions other than the predicted one at this check. -/
def others (i : I) (c : J) := (hit G univ c).erase i

/-- Adding sets of flags, including the empty sum. -/
def claim (r : I → V → Prop) (i : I) (v : V) (c : J) : Prop :=
  ∃ y : I → V, (∀ j ∈ others G i c, r j (y j)) ∧
    ∑ j ∈ others G i c, y j = v

open scoped Classical in
noncomputable def votes (r : I → V → Prop) (i : I) (v : V) :=
  (G i).filter (claim G r i v)

def oneRound (r : I → V → Prop) (i : I) (v : V) : Prop :=
  33 ≤ (votes G r i v).card

def correct (full : Prop) (x : I → V) (r : I → V → Prop) (E : Finset I) :=
  ∀ i, i ∉ E → (∀ v, r i v → x i = v) ∧ (full → r i (x i))

/-- The hypothesis on the word is the parity check identity over binary
    symbols. It is enough to ask for the sum on the other coordinates. -/
theorem advance (degree : ∀ i, (G i).card = 64) (full : Prop)
    (x : I → V) (checks : ∀ i, ∀ c ∈ G i, ∑ j ∈ others G i c, x j = x i)
    (r : I → V → Prop) (E : Finset I) (old : correct full x r E) :
    correct full x (oneRound G r) (exposed G E) := by
  classical
  intro i hi
  let safe := G i \ tainted G E i
  have enough : 33 ≤ safe.card := by
    have few : ¬ 32 ≤ (tainted G E i).card :=
      fun h => hi (mem_filter.mpr ⟨mem_univ _, h⟩)
    have h := le_card_sdiff (tainted G E i) (G i)
    rw [degree] at h
    unfold safe
    omega
  have avoid (c : J) (hc : c ∈ safe) (j : I) (hj : j ∈ others G i c) :
      j ∉ E := by
    obtain ⟨edge, clean⟩ := mem_sdiff.mp hc
    obtain ⟨ne, incident⟩ := mem_erase.mp hj
    intro bad
    exact clean (mem_filter.mpr ⟨edge, j,
      mem_filter.mpr ⟨mem_erase.mpr ⟨ne, bad⟩, (mem_filter.mp incident).2⟩⟩)
  have fact (v : V) : (33 ≤ (votes G r i v).card → x i = v) ∧
      ((x i = v → safe ⊆ votes G r i v) →
        (33 ≤ (votes G r i v).card ↔ x i = v)) := by
    refine JointCheck.predict (G i) safe (votes G r i v) (x i = v)
      (degree i) enough sdiff_subset (filter_subset _ _) ?_
    intro c hc yes
    obtain ⟨edge, y, trusted, sum⟩ := mem_filter.mp yes
    rw [← checks i c edge, ← sum]
    exact sum_congr rfl fun j hj => (old j (avoid c hc j hj)).1 _ (trusted j hj)
  refine ⟨fun v => (fact v).1, ?_⟩
  intro all
  refine ((fact (x i)).2 ?_).mpr rfl
  intro _ c hc
  have edge := (mem_sdiff.mp hc).1
  exact mem_filter.mpr ⟨edge, x, fun j hj => (old j (avoid c hc j hj)).2 all,
    checks i c edge⟩

def run (r : I → V → Prop) : ℕ → I → V → Prop
  | 0 => r
  | h+1 => oneRound G (run r h)

theorem recovery (s : ℕ) (degree : ∀ i, (G i).card = 64)
    (expands : ∀ U : Finset I, U.card ≤ 2*s → 60*U.card ≤ (U.biUnion G).card)
    (full : Prop) (x : I → V)
    (checks : ∀ i, ∀ c ∈ G i, ∑ j ∈ others G i c, x j = x i)
    (r : I → V → Prop) (E : Finset I) (small : E.card ≤ s)
    (initial : correct full x r E) (h : ℕ) (enough : s < 3^h) :
    correct full x (run G r h) ∅ := by
  have each (k : ℕ) : ∃ D, correct full x (run G r k) D ∧ 3^k * D.card ≤ s := by
    induction k with
    | zero => exact ⟨E, initial, by simpa using small⟩
    | succ k ih =>
      obtain ⟨D, good, lim⟩ := ih
      have size : D.card ≤ s :=
        le_trans (Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide : 0 < 3))) lim
      refine ⟨exposed G D, advance G degree full x checks _ D good, ?_⟩
      rw [pow_succ, mul_assoc]
      exact le_trans (Nat.mul_le_mul_left _ (expandStep G s degree expands D size)) lim
  obtain ⟨D, good, lim⟩ := each h
  have empty : D = ∅ := by
    apply card_eq_zero.mp
    by_contra neq
    have le := Nat.le_mul_of_pos_right (3^h) (Nat.pos_of_ne_zero neq)
    exact (not_lt_of_ge (le_trans le lim)) enough
  rw [empty] at good
  exact good

#print axioms incidences
#print axioms expandStep
#print axioms advance
#print axioms recovery
end UniformCheck
