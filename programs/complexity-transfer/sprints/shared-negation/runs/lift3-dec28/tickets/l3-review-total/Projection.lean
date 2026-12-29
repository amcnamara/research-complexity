import Mathlib.Tactic

/-! An independent count of the possible flip sets in one record. -/

namespace FlipSets
open Finset

variable {X E : Type} [Fintype E] [DecidableEq E]

private def bit (s : Finset E) (e : E) : ZMod 2 := if e ∈ s then 1 else 0

private lemma orthogonal (F : X → Finset E)
    (parity : ∀ x y, Even (F x \ F y).card) (x y z : X) :
    ∑ e, (bit (F x) e - bit (F y) e) * bit (F z) e = 0 := by
  have aux (w : X) : ∑ e, bit (F z \ F w) e = 0 := by
    unfold bit
    rw [sum_boole, show univ.filter (· ∈ F z \ F w) = F z \ F w by ext; simp]
    exact (ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mpr (even_iff_two_dvd.mp (parity z w))
  calc
    _ = ∑ e, (bit (F z \ F y) e - bit (F z \ F x) e) := by
      refine sum_congr rfl fun e _ => ?_
      by_cases a : e ∈ F x <;> by_cases b : e ∈ F y <;> by_cases c : e ∈ F z <;>
        simp [bit, a, b, c]
    _ = 0 := by rw [sum_sub_distrib, aux, aux, sub_self]

private def separates (F : X → Finset E) (s : Finset E) : Prop :=
  ∀ x y, (∀ e ∈ s, bit (F x) e = bit (F y) e) → x = y

/-- If a minimum distinguishing set misses a difference on its complement,
the one remaining coordinate of a minimality witness contradicts orthogonality. -/
private lemma both_sides (F : X → Finset E) (inj : Function.Injective F)
    (parity : ∀ x y, Even (F x \ F y).card) :
    ∃ s, separates F s ∧ separates F sᶜ := by
  classical
  have all : separates F univ := by
    intro x y h
    apply inj
    ext e
    have eq := h e (mem_univ e)
    by_cases a : e ∈ F x <;> by_cases b : e ∈ F y <;> simp_all only [bit, a, b,
      if_true, if_false, zero_ne_one, one_ne_zero, iff_self]
  let choices := (univ : Finset E).powerset.filter (separates F)
  obtain ⟨s, hs, minimal⟩ := exists_min_image choices card
    ⟨univ, mem_filter.mpr ⟨mem_powerset.mpr (Subset.refl _), all⟩⟩
  have sep := (mem_filter.mp hs).2
  refine ⟨s, sep, ?_⟩
  intro x y h
  apply sep
  intro i hi
  by_contra hne
  have smaller : separates F (s.erase i) := by
    intro u v he
    apply sep
    intro j hj
    by_cases hji : j = i
    · subst j
      have orth : ∑ e, (bit (F x) e - bit (F y) e) * (bit (F u) e - bit (F v) e) = 0 := by
        simp_rw [mul_sub, sum_sub_distrib, orthogonal F parity, sub_self]
      rw [sum_eq_single i] at orth
      · exact eq_of_sub_eq_zero ((mul_eq_zero.mp orth).resolve_left (sub_ne_zero.mpr hne))
      · intro e _ hne'
        by_cases mem : e ∈ s
        · rw [he e (mem_erase.mpr ⟨hne', mem⟩), sub_self, mul_zero]
        · rw [h e (mem_compl.mpr mem), sub_self, zero_mul]
      · simp
    · exact he j (mem_erase.mpr ⟨hji, hj⟩)
  exact not_le_of_gt (card_erase_lt_of_mem hi)
    (minimal _ (mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), smaller⟩))

private noncomputable def pad (q : ℕ) (s : Finset E) (i : Fin q) : Option E :=
  s.toList[i.val]?

omit [Fintype E] in
private lemma unpad {q : ℕ} {s t : Finset E} (hs : s.card ≤ q) (ht : t.card ≤ q)
    (h : pad q s = pad q t) : s = t := by
  have lists : s.toList = t.toList := by
    apply List.ext_getElem?
    intro i
    by_cases hi : i < q
    · exact congrFun h ⟨i, hi⟩
    · rw [List.getElem?_eq_none (by rw [length_toList]; omega),
          List.getElem?_eq_none (by rw [length_toList]; omega)]
  simpa using congrArg List.toFinset lists

/-- A side bit and a padded list encode a member using its shorter projection. -/
theorem count [Fintype X] (F : X → Finset E) (inj : Function.Injective F)
    (k : ℕ) (size : ∀ x, (F x).card = k) (parity : ∀ x y, Even (F x \ F y).card) :
    Fintype.card X ≤ 2 * (Fintype.card E + 1) ^ (k / 2) := by
  obtain ⟨s, hs, hc⟩ := both_sides F inj parity
  let side (b : Bool) := if b then s else sᶜ
  have sep (b) : separates F (side b) := by cases b <;> simp [side, hs, hc]
  let flag (x : X) := decide ((F x ∩ s).card ≤ k / 2)
  let small (x : X) := F x ∩ side (flag x)
  have short (x) : (small x).card ≤ k / 2 := by
    have h := card_sdiff_add_card_inter (F x) s
    rw [size, sdiff_eq_inter_compl] at h
    simp only [small, side, flag, decide_eq_true_eq]
    split <;> omega
  let enc (x : X) := (flag x, pad (k / 2) (small x))
  have unique : Function.Injective enc := by
    intro x y eq
    obtain ⟨b, p⟩ := Prod.mk.inj eq
    have same := unpad (short x) (short y) p
    apply sep (flag x)
    intro e he
    have h := Finset.ext_iff.mp same e
    unfold small at h
    rw [← b] at h
    simp only [mem_inter, he, and_true] at h
    simp [bit, h]
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective enc unique

#print axioms count

end FlipSets
