import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Disjoint quotas for prefix scores and exact support on an earlier price. -/
namespace RegisterCut

/-- For each recipient choose its own interval of the common order.
A unit upper bound on the jumps of each prefix optimum suffices. -/
theorem quotas {ι : Type} (D : ι → ℕ → ℝ) (g : ι → ℝ)
    (pos : ∀ i, 0 < g i) (step : ∀ i k, D i (k + 1) ≤ D i k + 1)
    (s : Finset ι) (lo hi : ℕ) (ord : lo ≤ hi)
    (budget : ∀ i ∈ s, (s.card : ℝ) * (g i + 1) ≤ D i hi - D i lo) :
    ∃ L R : ι → ℕ,
      (∀ i ∈ s, lo ≤ L i ∧ L i < R i ∧ R i ≤ hi ∧ g i ≤ D i (R i) - D i (L i)) ∧
      ∀ i ∈ s, ∀ j ∈ s, i ≠ j → R i ≤ L j ∨ R j ≤ L i := by
  classical
  induction s using Finset.strongInductionOn generalizing lo with
  | _ s ih =>
    by_cases h : s.Nonempty
    · let P := fun k => lo ≤ k ∧ ∃ i ∈ s, g i ≤ D i k - D i lo
      have top : P hi := by
        obtain ⟨i, hi'⟩ := (show ∃ i, i ∈ s from h)
        refine ⟨ord, i, hi', ?_⟩
        have one : (1 : ℝ) ≤ s.card := by
          exact_mod_cast (Finset.card_pos.mpr h)
        linarith [budget i hi', mul_le_mul_of_nonneg_right one
          (show 0 ≤ g i + 1 by linarith [pos i])]
      have hex : ∃ k, P k := ⟨hi, top⟩
      let k := Nat.find hex
      obtain ⟨hl, i, his, hit⟩ : P k := Nat.find_spec hex
      have hhi : k ≤ hi := Nat.find_min' hex top
      have hlk : lo < k := by
        rcases hl.eq_or_lt with eq | lt
        · rw [eq] at hit
          linarith [pos i]
        · exact lt
      have cheaper : ∀ j ∈ s, D j k - D j lo ≤ g j + 1 := by
        intro j hj
        have before : D j (k-1) - D j lo < g j := by
          apply lt_of_not_ge
          intro opp
          exact Nat.find_min hex (show k-1 < k by omega) ⟨by omega, j, hj, opp⟩
        have inc := step j (k-1)
        rw [show k-1+1 = k by omega] at inc
        linarith
      have rem : ∀ j ∈ s.erase i,
          ((s.erase i).card : ℝ) * (g j + 1) ≤ D j hi - D j k := by
        intro j hj
        have js := Finset.mem_of_mem_erase hj
        have card : ((s.erase i).card : ℝ) + 1 = s.card := by
          exact_mod_cast (Finset.card_erase_add_one his)
        have old := budget j js
        rw [← card, add_mul, one_mul] at old
        linarith [cheaper j js]
      obtain ⟨L,R,loc,sep⟩ := ih (s.erase i) (Finset.erase_ssubset his) k hhi rem
      refine ⟨fun j => if j = i then lo else L j, fun j => if j = i then k else R j, ?_, ?_⟩
      · intro j hj
        by_cases e : j = i
        · subst j
          simpa only [if_true] using And.intro (le_refl lo) ⟨hlk,hhi,hit⟩
        · obtain ⟨a,b,c,d⟩ := loc j (Finset.mem_erase.mpr ⟨e,hj⟩)
          simp only [if_neg e]
          exact ⟨hl.trans a,b,c,d⟩
      · intro j hj l h' ne
        by_cases e : j = i
        · subst j
          left
          simp only [if_true, if_neg (Ne.symm ne)]
          exact (loc l (Finset.mem_erase.mpr ⟨Ne.symm ne,h'⟩)).1
        · by_cases f : l = i
          · subst l
            right
            simp only [if_true, if_neg e]
            exact (loc j (Finset.mem_erase.mpr ⟨e,hj⟩)).1
          · simp only [if_neg e, if_neg f]
            exact sep j (Finset.mem_erase.mpr ⟨e,hj⟩) l (Finset.mem_erase.mpr ⟨f,h'⟩) ne
    · exact ⟨fun _ => lo, fun _ => lo, fun i hi' => (h ⟨i,hi'⟩).elim,
        fun i hi' => (h ⟨i,hi'⟩).elim⟩

/-- A level strip bounds even a single truncated payment. -/
theorem strip (p z e a b : ℝ) (pay : e ≤ p)
    (append : a + min p z ≤ b) (bin : b < a + e) : z < e := by
  rcases lt_or_ge z e with done | big
  · exact done
  · linarith [le_min pay big]

/-- Earlier support vanishes either by the shared end support color
or by an amplified later test on the same lifted column. -/
theorem earlierZero (p q z : ℝ) (pp : 0 ≤ p)
    (shared : 0 < p → 0 < q) (win : q * z = 0) : p * z = 0 := by
  rcases pp.eq_or_lt with e | e
  · rw [← e, zero_mul]
  · have h := (mul_eq_zero.mp win).resolve_left (shared e).ne'
    rw [h,mul_zero]

theorem amplifiedZero (early late : ℝ) (nn : 0 ≤ early)
    (amplify : 0 < early → 1 ≤ late) (small : late < 1) : early = 0 := by
  rcases nn.eq_or_lt with e | e
  · exact e.symm
  · exact (not_le.mpr small (amplify e)).elim

#print axioms quotas
#print axioms strip
#print axioms earlierZero
#print axioms amplifiedZero
end RegisterCut
