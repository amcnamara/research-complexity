import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max

/-!
The objects here are actual integer intervals (lo,hi]. No cost oracle
or witness selection is assumed in the interval packing argument.
-/
namespace Drops

abbrev Window := ℕ × ℕ
def Hits (I : Window) (c : ℕ) : Prop := I.1 < c ∧ c ≤ I.2
def Packed (S : Finset Window) : Prop :=
  ∀ I ∈ S, ∀ J ∈ S, ∀ c, Hits I c → Hits J c → I = J
def Covers (C : Finset ℕ) (S : Finset Window) : Prop :=
  ∀ I ∈ S, ∃ c ∈ C, Hits I c

theorem weak_duality {C : Finset ℕ} {P S : Finset Window}
    (hp : Packed P) (hsub : P ⊆ S) (hc : Covers C S) : P.card ≤ C.card := by
  classical
  have h : ∀ I : {I // I ∈ P}, ∃ c ∈ C, Hits I.val c :=
    fun I => hc _ (hsub I.property)
  choose f hf hg using h
  have hinj : Function.Injective f := by
    intro I J e
    apply Subtype.ext
    exact hp _ I.property _ J.property (f J) (e ▸ hg I) (hg J)
  have hmap : P.attach.image f ⊆ C := by
    intro c hmem
    obtain ⟨I, _, rfl⟩ := Finset.mem_image.mp hmem
    exact hf I
  have hle := Finset.card_le_card hmap
  rwa [Finset.card_image_of_injective _ hinj, Finset.card_attach] at hle

/-- The minimum right endpoint hits every window dropped in this step.
    The selected witness lies strictly to the left of every retained point. -/
theorem greedy (S : Finset Window) (good : ∀ I ∈ S, I.1 < I.2) :
    ∃ P ⊆ S, ∃ C, Packed P ∧ Covers C S ∧ P.card = C.card := by
  classical
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases hn : S.Nonempty
    · obtain ⟨I, hi, hfirst⟩ := Finset.exists_min_image S Prod.snd hn
      let T := S.filter fun J => I.2 ≤ J.1
      have ht : T ⊆ S := Finset.filter_subset _ _
      have hright (J) (hj : J ∈ T) : I.2 ≤ J.1 := (Finset.mem_filter.mp hj).2
      have hnot : I ∉ T := fun h => Nat.not_le.mpr (good I hi) (hright I h)
      have hs : T ⊂ S := ⟨ht, fun h => hnot (h hi)⟩
      obtain ⟨P, hpt, C, hp, hc, heq⟩ := ih T hs (fun J hj => good J (ht hj))
      let C' := C.filter fun c => I.2 < c
      have hc' : Covers C' T := by
        intro J hj
        obtain ⟨c, hmem, hm⟩ := hc J hj
        exact ⟨c, Finset.mem_filter.mpr ⟨hmem, lt_of_le_of_lt (hright J hj) hm.1⟩, hm⟩
      have hceq : C'.card = P.card :=
        le_antisymm (le_trans (Finset.card_le_card (Finset.filter_subset _ _)) heq.ge)
          (weak_duality hp hpt hc')
      refine ⟨insert I P, Finset.insert_subset hi (hpt.trans ht), insert I.2 C', ?_, ?_, ?_⟩
      · intro J hj K hk c hJ hK
        have aux (W) (hw : W ∈ P) (h : Hits W c) : I.2 < c :=
          lt_of_le_of_lt (hright _ (hpt hw)) h.1
        rcases Finset.mem_insert.mp hj with rfl | hjP
        · rcases Finset.mem_insert.mp hk with rfl | hkP
          · rfl
          · exact False.elim (not_lt_of_ge hJ.2 (aux K hkP hK))
        · rcases Finset.mem_insert.mp hk with rfl | hkP
          · exact False.elim (not_lt_of_ge hK.2 (aux J hjP hJ))
          · exact hp _ hjP _ hkP c hJ hK
      · intro J hj
        by_cases h : I.2 ≤ J.1
        · obtain ⟨c, hmem, hm⟩ := hc' J (Finset.mem_filter.mpr ⟨hj, h⟩)
          exact ⟨c, Finset.mem_insert_of_mem hmem, hm⟩
        · exact ⟨I.2, Finset.mem_insert_self _ _, lt_of_not_ge h, hfirst J hj⟩
      · have hiP : I ∉ P := fun h => hnot (hpt h)
        have hiC : I.2 ∉ C' := by simp [C']
        rw [Finset.card_insert_of_not_mem hiP, Finset.card_insert_of_not_mem hiC, hceq]
    · refine ⟨∅, Finset.empty_subset _, ∅, ?_, ?_, rfl⟩
      · simp [Packed]
      · simp [Covers, Finset.not_nonempty_iff_eq_empty.mp hn]

/-- Distinct attained positive predecessors force disjoint windows. -/
theorem predecessor {X : ℕ → Prop} {a b c : ℕ}
    (maximal : ∀ z, X z → z < b → z ≤ a)
    (hc : X c) (hac : a < c) : b ≤ c := by
  by_contra! h
  exact Nat.not_le.mpr hac (maximal c hc h)

/-- Counting the common interval of covered labels does not require that
    the negative witness itself uses this branch. -/
theorem routed_range {base H lo hi top t j : ℕ}
    (hlo : base ≤ lo) (hhi : hi ≤ top) (htop : top = base + t)
    (hh : t < H) (hit : Hits (lo, hi) j) : base < j ∧ j < base + H := by
  change lo < j ∧ j ≤ hi at hit
  omega

theorem crossing {a b c d step x y : ℕ}
    (rise : x < y)
    (contained : a ≤ c ∧ d ≤ b)
    (inner : c < step * (x+1) ∧ step * y ≤ d) :
    Hits (a, b) (step * y) ∧ Hits (c, d) (step * y) := by
  have h := Nat.mul_le_mul_left step rise
  change step * (x+1) ≤ step * y at h
  exact ⟨⟨lt_of_lt_of_le (lt_of_le_of_lt contained.1 inner.1) h, le_trans inner.2 contained.2⟩,
         ⟨lt_of_lt_of_le inner.1 h, inner.2⟩⟩

#print axioms weak_duality
#print axioms greedy
#print axioms predecessor
#print axioms routed_range
#print axioms crossing
end Drops
