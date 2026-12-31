import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace RegisterRestriction
open Finset

variable {ι : Type*} [DecidableEq ι]

/-- Squarefree multiplication by a linear form. The ambient set may
contain variables of weight zero. The support alone pays for injectivity. -/
theorem weighted_up (w : ι → ℝ) (r : ℕ)
    (V N : Finset ι) (sub : N ⊆ V) (nz : ∀ i ∈ N, w i ≠ 0)
    (many : 2 * r < N.card) (g : Finset ι → ℝ)
    (ker : ∀ U ⊆ V, U.card = r+1 → ∑ x ∈ U, w x * g (U.erase x) = 0)
    (T : Finset ι) (ht : T ⊆ V) (sz : T.card = r) : g T = 0 := by
  induction r generalizing V N g T with
  | zero =>
    obtain ⟨a, ha⟩ := card_pos.mp (show 0 < N.card by omega)
    have h := ker {a} (singleton_subset_iff.mpr (sub ha)) (by simp)
    rw [card_eq_zero.mp sz]
    simpa [nz a ha] using h
  | succ r ih =>
    obtain ⟨j, jN, jT⟩ := not_subset.mp
      (show ¬ N ⊆ T from fun h => by have := card_le_card h; omega)
    have jV := sub jN
    have equal : ∀ i ∈ T, w i * g (insert j (T.erase i)) = w j * g T := by
      intro i hi
      have iV := ht hi
      let h : Finset ι → ℝ := fun U => w i * g (insert j U) - w j * g (insert i U)
      have hker : ∀ U ⊆ (V.erase i).erase j, U.card = r+1 →
          ∑ x ∈ U, w x * h (U.erase x) = 0 := by
        intro U hu cu
        have ui : i ∉ U := fun hi' => not_mem_erase _ _ (mem_of_mem_erase (hu hi'))
        have uj : j ∉ U := fun hj => not_mem_erase _ _ (hu hj)
        have uv : U ⊆ V := fun _ hx => mem_of_mem_erase (mem_of_mem_erase (hu hx))
        have expand (a : ι) (av : a ∈ V) (au : a ∉ U) :
            ∑ x ∈ U, w x * g (insert a (U.erase x)) = -(w a * g U) := by
          have ha := ker (insert a U) (insert_subset av uv) (by rw [card_insert_of_not_mem au, cu])
          rw [sum_insert au, erase_insert au] at ha
          have ha' := (neg_eq_of_add_eq_zero_right ha).symm
          exact (sum_congr rfl (fun x hx => by
            rw [erase_insert_of_ne (ne_of_mem_of_not_mem hx au).symm])).trans ha'
        calc
          _ = w i * (∑ x ∈ U, w x * g (insert j (U.erase x))) -
              w j * (∑ x ∈ U, w x * g (insert i (U.erase x))) := by
            rw [mul_sum, mul_sum, ← sum_sub_distrib]
            exact sum_congr rfl fun _ _ => by dsimp [h]; ring
          _ = 0 := by rw [expand i iV ui, expand j jV uj]; ring
      have less : 2*r < ((N.erase i).erase j).card := by
        have b := pred_card_le_card_erase (s := N) (a := i)
        have c := pred_card_le_card_erase (s := N.erase i) (a := j)
        omega
      have hit : T.erase i ⊆ (V.erase i).erase j := by
        intro a ha
        have ha' := mem_of_mem_erase ha
        exact mem_erase.mpr ⟨ne_of_mem_of_not_mem ha' jT,
          mem_erase.mpr ⟨(mem_erase.mp ha).1, ht ha'⟩⟩
      have z := ih _ _ (erase_subset_erase j (erase_subset_erase i sub))
        (fun a ha => nz a (mem_of_mem_erase (mem_of_mem_erase ha))) less
        h hker (T.erase i) hit (by rw [card_erase_of_mem hi]; omega)
      simpa [h, insert_erase hi, sub_eq_zero] using z
    have k := ker (insert j T) (insert_subset jV ht) (by rw [card_insert_of_not_mem jT, sz])
    rw [sum_insert jT, erase_insert jT] at k
    have ss : ∑ i ∈ T, w i * g ((insert j T).erase i) = T.card • (w j * g T) := by
      rw [← sum_const]
      exact sum_congr rfl fun i hi => by
        rw [erase_insert_of_ne (ne_of_mem_of_not_mem hi jT).symm, equal i hi]
    rw [ss, nsmul_eq_mul, ← one_add_mul] at k
    exact (mul_eq_zero.mp ((mul_eq_zero.mp k).resolve_left (by positivity))).resolve_left (nz j jN)

#print axioms weighted_up

/-- On the higher field set the central bit to zero, and on the lower
field set it to one. For score maximization the feasible sets are disjoint. -/
theorem half (Y : Finset ι) (lo hi : ι → ℝ)
    (order : ∀ a ∈ Y, lo a < hi a) :
    2 * (Y.filter (fun a => 0 ≤ lo a)).card ≤ Y.card ∨
    2 * (Y.filter (fun a => hi a ≤ 0)).card ≤ Y.card := by
  let L := Y.filter (fun a => 0 ≤ lo a)
  let H := Y.filter (fun a => hi a ≤ 0)
  have disj : Disjoint L H := by
    apply disjoint_left.mpr
    intro a ha hb
    obtain ⟨hy, l⟩ := mem_filter.mp ha
    exact (not_lt.mpr (le_trans (mem_filter.mp hb).2 l)) (order a hy)
  have cost := card_le_card
    (show L ∪ H ⊆ Y from union_subset (filter_subset _ _) (filter_subset _ _))
  rw [card_union_of_disjoint disj] at cost
  change 2 * L.card ≤ Y.card ∨ 2 * H.card ≤ Y.card
  omega

/-- h high-degree deletions spend one unit of the exponent each.
The next low-degree star and the recursive call share the rest. -/
theorem budget (d h e d' rest : ℕ) (spent : h + e = d) (alive : 1 ≤ e)
    (smaller : 1 ≤ d') (split : 2 * d' ≤ d) (ih : rest ≤ 8 * (d' - 1)) :
    h + (4 * (e - 1) + 1) + rest ≤ 8 * (d - 1) := by omega

#print axioms half
#print axioms budget

end RegisterRestriction
