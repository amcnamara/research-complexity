import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Partial exposure of a finite partition, as in split.md. -/
namespace DenseSplit
open Finset

variable {I : Type} [DecidableEq I]

def mass (w : I → ℝ) (S : Finset I) := ∑ j ∈ S, w j

/-- At least a quarter of all mark sets leave i unmarked and reveal
at least half the mass of any row on columns avoiding i. -/
theorem markedShare (V C : Finset I) (i : I) (w : I → ℝ)
    (hi : i ∈ V) (hc : C ⊆ V.erase i) :
    V.powerset.card ≤ 4 * (V.powerset.filter fun M =>
      i ∉ M ∧ mass w C ≤ 2 * mass w (C ∩ M)).card := by
  let W := V.erase i
  let A := W.powerset
  let G := A.filter fun M => mass w C ≤ 2 * mass w (C ∩ M)
  have hc' : C ⊆ W := hc
  have ss : G ⊆ A := filter_subset _ _
  have onW (M : Finset I) (h : M ∈ A \ G) : M ⊆ W :=
    mem_powerset.mp (mem_sdiff.mp h).1
  have less : (A \ G).card ≤ G.card := by
    apply card_le_card_of_injOn (fun M => W \ M)
    · intro M hm
      have miss : ¬ mass w C ≤ 2 * mass w (C ∩ M) :=
        fun h => (mem_sdiff.mp hm).2 (mem_filter.mpr ⟨(mem_sdiff.mp hm).1, h⟩)
      refine mem_filter.mpr ⟨mem_powerset.mpr sdiff_subset, ?_⟩
      have he : C ∩ (W \ M) = C \ (C ∩ M) := by
        ext x
        by_cases hx : x ∈ C
        · simp [hx, hc' hx]
        · simp [hx]
      rw [he]
      unfold mass at *
      linarith [sum_sdiff (f := w) (inter_subset_left (s₁ := C) (s₂ := M))]
    · intro M hm N hn he
      change W \ M = W \ N at he
      simpa only [sdiff_sdiff_eq_self (onW M hm), sdiff_sdiff_eq_self (onW N hn)]
        using congrArg (fun L => W \ L) he
  have larger : G ⊆ V.powerset.filter (fun M =>
      i ∉ M ∧ mass w C ≤ 2 * mass w (C ∩ M)) := by
    intro M hm
    obtain ⟨ha, hb⟩ := mem_filter.mp hm
    have hM : M ⊆ V.erase i := mem_powerset.mp ha
    exact mem_filter.mpr ⟨mem_powerset.mpr (hM.trans (erase_subset i V)),
      fun hiM => (mem_erase.mp (hM hiM)).1 rfl, hb⟩
  have twice : V.powerset.card = A.card * 2 := by
    change V.powerset.card = (V.erase i).powerset.card * 2
    rw [card_powerset, card_powerset, ← pow_succ, card_erase_add_one hi]
  have := card_sdiff_add_card_eq_card ss
  have := card_le_card larger
  omega

omit [DecidableEq I] in
/-- Correlations between bad rows are allowed. If each succeeds on a
quarter of the trials, at least one eighth of trials show an eighth
of the bad rows simultaneously. -/
theorem many {J : Type} (bad : Finset I) (trials : Finset J)
    (win : I → J → Prop) [∀ i, DecidablePred (win i)]
    (pos : 0 < bad.card)
    (share : ∀ i ∈ bad, trials.card ≤ 4 * (trials.filter (win i)).card) :
    trials.card ≤ 8 * (trials.filter fun t =>
      bad.card ≤ 8 * (bad.filter fun i => win i t).card).card := by
  let Y := fun t => (bad.filter fun i => win i t).card
  have lo : bad.card * trials.card ≤ 4 * ∑ t ∈ trials, Y t := by
    have a := sum_le_sum share
    simp only [sum_const, smul_eq_mul, ← mul_sum] at a
    simp only [card_filter] at a
    rw [sum_comm] at a
    simpa only [Y, card_filter] using a
  have hi : 8 * (∑ t ∈ trials, Y t) ≤
      trials.card * bad.card + 8 * (trials.filter fun t =>
        bad.card ≤ 8 * Y t).card * bad.card := by
    rw [card_filter, mul_sum, mul_sum, sum_mul, ← smul_eq_mul, ← sum_const,
        ← sum_add_distrib]
    apply sum_le_sum
    intro t _
    have : Y t ≤ bad.card := card_filter_le _ _
    split <;> simp <;> omega
  apply Nat.le_of_mul_le_mul_right _ pos
  change trials.card * bad.card ≤
    8 * (trials.filter fun t => bad.card ≤ 8 * Y t).card * bad.card
  nlinarith

/-- U and V are the two unremoved classes, M the marks, A the unmarked
bad rows which see half their mass, and P a prefix of at most |A| rows
in the order by marked mass. If A lies within P it fills P. Otherwise an
A-row outside P forces every companion of P to qualify for that row. -/
theorem scarce (U V M A P : Finset I) (w : I → I → ℝ) (k : ℕ)
    (nonneg : ∀ i z, 0 ≤ w i z)
    (sep : Disjoint U V) (sub : A ⊆ U) (unseen : Disjoint A M)
    (small : P.card ≤ A.card) (pos : 0 < k)
    (order : ∀ p ∈ P, ∀ i ∈ A, i ∉ P →
      mass (w i) (U ∩ M) ≤ mass (w p) (U ∩ M))
    (exposed : ∀ i ∈ A, mass (w i) (U.erase i) ≤ 2 * mass (w i) (U ∩ M))
    (bad : ∀ i ∈ A, (V.filter fun p =>
      mass (w i) (U.erase i) ≤ 2 * mass (w p) (U.erase i)).card < k) :
    (P ∩ V).card < k := by
  by_cases hall : A ⊆ P
  · have he := eq_of_subset_of_card_le hall small
    have empty : A ∩ V = ∅ :=
      disjoint_iff_inter_eq_empty.mp (Disjoint.mono_left sub sep)
    rw [← he, empty, card_empty]
    exact pos
  · obtain ⟨i, hi, hp⟩ := not_subset.mp hall
    have sub' : U ∩ M ⊆ U.erase i := by
      intro z hz
      obtain ⟨hu, hm⟩ := mem_inter.mp hz
      exact mem_erase.mpr ⟨fun h => disjoint_left.mp unseen hi (h ▸ hm), hu⟩
    refine lt_of_le_of_lt (card_le_card ?_) (bad i hi)
    intro p h
    obtain ⟨pP, pV⟩ := mem_inter.mp h
    have le : mass (w p) (U ∩ M) ≤ mass (w p) (U.erase i) :=
      sum_le_sum_of_subset_of_nonneg sub' fun z _ _ => nonneg p z
    exact mem_filter.mpr ⟨pV, (exposed i hi).trans
      (mul_le_mul_of_nonneg_left ((order p pP i hi hp).trans le) (by norm_num))⟩

/-- For a fixed coloring with enough bad rows, at least an eighth of
all marks force a full prefix with fewer than k companions. For the
probabilistic application the prefix rule must use only the marks and
the revealed colors. This last independence requirement is external. -/
theorem exposure (W U V bad : Finset I) (w : I → I → ℝ)
    (k l : ℕ) (front : Finset I → Finset I)
    (nonneg : ∀ i z, 0 ≤ w i z) (sep : Disjoint U V)
    (main : U ⊆ W) (sub : bad ⊆ U) (pos : 0 < k)
    (enough : 8 * (l - 1) < bad.card)
    (few : ∀ i ∈ bad, (V.filter fun p =>
      mass (w i) (U.erase i) ≤ 2 * mass (w p) (U.erase i)).card < k)
    (length : ∀ M ⊆ W, l ≤ (W \ M).card → (front M).card = l)
    (sorted : ∀ M ⊆ W, ∀ p ∈ front M, ∀ i ∈ W \ M, i ∉ front M →
      mass (w i) (U ∩ M) ≤ mass (w p) (U ∩ M)) :
    W.powerset.card ≤ 8 * (W.powerset.filter fun M =>
      (front M).card = l ∧ (front M ∩ V).card < k).card := by
  classical
  let win := fun i M => i ∉ M ∧
    mass (w i) (U.erase i) ≤ 2 * mass (w i) (U.erase i ∩ M)
  have share (i) (hi : i ∈ bad) :
      W.powerset.card ≤ 4 * (W.powerset.filter (win i)).card :=
    markedShare W (U.erase i) i (w i) (main (sub hi))
      (fun _ h => mem_erase.mpr ⟨(mem_erase.mp h).1, main (mem_erase.mp h).2⟩)
  refine (many bad W.powerset win (by omega) share).trans
    (Nat.mul_le_mul_left _ (card_le_card ?_))
  intro M hm
  obtain ⟨hM, big⟩ := mem_filter.mp hm
  let A := bad.filter fun i => win i M
  have aux : A ⊆ U := (filter_subset _ _).trans sub
  have un (i) (hi : i ∈ A) : i ∉ M := (mem_filter.mp hi).2.1
  have hidden (i) (hi : i ∈ A) : i ∈ W \ M :=
    mem_sdiff.mpr ⟨main (aux hi), un i hi⟩
  have count : l ≤ A.card := by
    change bad.card ≤ 8 * A.card at big
    omega
  have hm' := mem_powerset.mp hM
  have len := length M hm' (count.trans (card_le_card fun i => hidden i))
  refine mem_filter.mpr ⟨hM, len, scarce U V M A (front M) w k nonneg sep aux
    (disjoint_left.mpr un) (len.le.trans count) pos
    (fun p hp i hi => sorted M hm' p hp i (hidden i hi)) ?_
    (fun i hi => few i (mem_filter.mp hi).1)⟩
  intro i hi
  have le : mass (w i) (U.erase i ∩ M) ≤ mass (w i) (U ∩ M) :=
    sum_le_sum_of_subset_of_nonneg (inter_subset_inter (erase_subset _ _) Subset.rfl)
      fun z _ _ => nonneg i z
  exact (mem_filter.mp hi).2.2.trans (mul_le_mul_of_nonneg_left le (by norm_num))

#print axioms markedShare
#print axioms many
#print axioms scarce
#print axioms exposure
end DenseSplit
