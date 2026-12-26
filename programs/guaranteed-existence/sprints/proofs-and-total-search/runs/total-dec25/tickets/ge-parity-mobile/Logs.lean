import Certificate

/-! Every fixed output valid on a whole observation cell lies in the
lifted span when one independent row is available. A replay condition
then permits arbitrary adaptive observation sets and signed values. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t k s : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}

abbrev Log (t : ℕ) (E : Type) := Finset E × Finset (Fin t)
def space (L : Log t E) := Submodule.span K (L.1 : Set E)
def Matches (P : Cuts t E) (L : Log t E) (x y : Input t E) :=
  (∀ v ∈ L.1, ∀ i, x i (P i v) = y i (P i v)) ∧ ∀ i ∈ L.2, x i = y i

omit [Finite E] in
theorem agree {L : Log t E} {x y : Input t E}
    (h : data P (space L) L.2 x = data P (space L) L.2 y) : Matches P L x y := by
  constructor
  · intro v hv i
    have mem : P i v ∈ (space L).map (P i) := ⟨v,Submodule.subset_span hv,rfl⟩
    simpa [data,mem] using congrFun (congrFun h i) (P i v)
  intro i hi
  apply LinearMap.ext; intro v
  simpa [data,hi] using congrFun (congrFun h i) v

theorem forced (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (L : Log t E) (room : L.1.card + L.2.card + 1 < t) (x : Input t E) (v : E)
    (valid : ∀ y, Matches P L x y → ∀ i, ok v i (y i (P i v))) : v ∈ space L := by
  let S := Submodule.span K (↑(insert v L.1) : Set E)
  have small : finrank K S ≤ L.1.card + 1 :=
    (finrank_span_finset_le_card _).trans (card_insert_le _ _)
  have existsRow : (clearRows P S L.2).Nonempty := by
    apply card_pos.mp
    unfold clearRows
    rw [card_compl,Fintype.card_fin]
    have := (card_union_le L.2 (lost P S)).trans (Nat.add_le_add_left (lost_le sep S) _)
    omega
  obtain ⟨i,good⟩ := existsRow
  simp only [clearRows,mem_compl,mem_union,not_or] at good
  have incl : space L ≤ S := Submodule.span_mono (by
    intro w hw
    exact mem_insert_of_mem hw)
  have vS : v ∈ S := Submodule.subset_span (mem_insert_self _ _)
  apply Classical.byContradiction
  intro outside
  have independent : P i v ∉ (space L).map (P i) := by
    rintro ⟨u,hu,e⟩
    have eq : (⟨u,incl hu⟩ : S) = ⟨v,vS⟩ := intact good.2 e
    have e' : u = v := congrArg Subtype.val eq
    exact outside (e' ▸ hu)
  obtain ⟨l,nz,kills⟩ := Submodule.exists_dual_map_eq_bot_of_nmem independent inferInstance
  obtain ⟨c,no⟩ := miss v i
  let d := l.smulRight (c - x i (P i v))
  let y : Input t E := fun j => if j = i then x j + d else x j
  have matchxy : Matches P L x y := by
    constructor
    · intro w hw j
      by_cases e : j = i
      · subst j
        have z : l (P i w) = 0 := by
          have mem : l (P i w) ∈ ((space L).map (P i)).map l :=
            ⟨_,⟨w,Submodule.subset_span hw,rfl⟩,rfl⟩
          rw [kills] at mem
          exact mem
        simp [y,d,z]
      simp [y,e]
    intro j hj
    have ne : j ≠ i := fun h => good.1 (h ▸ hj)
    simp [y,ne]
  have one : l (P i v) = 1 := (show ∀ a : K, a ≠ 0 → a = 1 by decide) _ nz
  apply no
  simpa [y,d,one] using valid y matchxy i

/-- Replay on signed paths. The logs are finite sets, so the theorem
also allows several different queries to contribute the same reply. -/
theorem log_bound (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (zero : ∀ x, ¬ (candidates P ⊥ ok x).Nonempty) (pos : 1 ≤ k+s)
    {I : Type} [Fintype I] (L : I → Input t E → Log t E) (f : I → Input t E → ℝ)
    (v : I → Input t E → E)
    (budget : ∀ i x, (L i x).1.card ≤ k ∧ (L i x).2.card ≤ s)
    (replay : ∀ i x y, Matches P (L i x) x y →
        L i x = L i y ∧ f i x = f i y ∧ v i x = v i y)
    (correct : ∀ i x, f i x ≠ 0 → ∀ b, ok (v i x) b (x b (P b (v i x))))
    (total : ∀ x, ∑ i, f i x = 1) : t < 64*(k+s) := by
  by_cases large : 64*(k+s) ≤ t
  swap
  · omega
  let B : Finset (Log t E) := univ.filter fun a => a.1.card ≤ k ∧ a.2.card ≤ s
  let A := B.image space
  have size : ∀ S ∈ A, finrank K S ≤ k := by
    intro S hS
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hS
    exact (finrank_span_finset_le_card a.1).trans (mem_filter.mp ha).2.1
  apply no_identity sep miss zero pos A size
  let part (i : I) (a : Log t E) (x : Input t E) := if L i x = a then f i x else 0
  have decomp : (1 : Input t E → ℝ) = ∑ i, ∑ a ∈ B, part i a := by
    funext x
    simp only [sum_apply,Pi.one_apply]
    rw [← total x]
    apply sum_congr rfl
    intro i _
    have mem : L i x ∈ B := mem_filter.mpr ⟨mem_univ _,budget i x⟩
    simp [part,mem]
  rw [decomp]
  apply Submodule.sum_mem
  intro i _
  apply Submodule.sum_mem
  intro a ha
  have lim := (mem_filter.mp ha).2
  apply (Finset.le_sup (f := layer P ok s) (mem_image_of_mem space ha))
  apply of_reads lim.2
  · intro x y h
    by_cases e : L i x = a
    · obtain ⟨logs,sign,_⟩ := replay i x y (e.symm ▸ agree h)
      simp [part,e,logs.symm.trans e,sign]
    have e' : L i y ≠ a := by
      intro eq
      exact e ((replay i y x (eq.symm ▸ agree h.symm)).1.symm.trans eq)
    simp [part,e,e']
  intro x h
  have e : L i x = a := by
    by_contra ne
    simp [part,ne] at h
  have nz : f i x ≠ 0 := by simpa [part,e] using h
  have mem : v i x ∈ space a := by
    apply forced sep miss a (by omega) x
    intro y matchxy
    obtain ⟨_,sign,out⟩ := replay i x y (e.symm ▸ matchxy)
    rw [out]
    exact correct i y (sign ▸ nz)
  exact ⟨⟨_,mem⟩,correct i x nz⟩

#print axioms Mobile.forced
#print axioms Mobile.log_bound
end
end Mobile
