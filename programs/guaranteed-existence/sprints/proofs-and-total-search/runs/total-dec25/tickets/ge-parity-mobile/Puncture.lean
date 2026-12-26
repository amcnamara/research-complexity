import Threshold

/-! Binary rows are linear maps to two bits. For each puncture, all
other punctures fix its kernel pointwise. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite

abbrev Pair := K × K
abbrev Input (t : ℕ) (E : Type) [AddCommGroup E] [Module K E] := Fin t → E →ₗ[K] Pair
abbrev Freq (t : ℕ) (E : Type) := Fin t → Bool → E
abbrev Cuts (t : ℕ) (E : Type) [AddCommGroup E] [Module K E] := Fin t → E →ₗ[K] E

instance finiteInput (t : ℕ) (E : Type) [AddCommGroup E] [Module K E] [Finite E] :
    Finite (Input t E) := by
  have : Finite (E →ₗ[K] Pair) :=
    Finite.of_injective (fun f : E →ₗ[K] Pair => (f : E → Pair)) (fun _ _ e => LinearMap.ext (congrFun e))
  unfold Input
  infer_instance

variable {t k s j : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]

def Separate (P : Cuts t E) :=
  ∀ i l : Fin t, i ≠ l → ∀ x, P i x = 0 → P l x = x

def lost (P : Cuts t E) (S : Submodule K E) :=
  univ.filter fun i => ∃ v : S, v ≠ 0 ∧ P i v = 0

theorem lost_le {P : Cuts t E} (sep : Separate P) (S : Submodule K E) :
    (lost P S).card ≤ finrank K S := by
  have each (i : ↥(lost P S)) : ∃ v : S, v ≠ 0 ∧ P i v = 0 := (mem_filter.mp i.2).2
  choose v nz van using each
  have lin : LinearIndependent K v := by
    apply Fintype.linearIndependent_iff.mpr
    intro g total i
    let p := S.subtype - (P i).comp S.subtype
    have applied := congrArg p total
    rw [map_sum,map_zero,sum_eq_single i] at applied
    · rw [map_smul] at applied
      have e : p (v i) = (v i : E) := by simp [p,van]
      rw [e] at applied
      exact (smul_eq_zero.mp applied).resolve_right (by simpa using nz i)
    · intro l _ ne
      have fix := sep l i (fun h => ne (Subtype.ext h)) (v l) (van l)
      rw [map_smul]
      simp [p,fix]
    simp
  simpa using lin.fintype_card_le_finrank

theorem intact {i : Fin t} {P : Cuts t E} {S : Submodule K E} (h : i ∉ lost P S) :
    Function.Injective ((P i).comp S.subtype) := by
  apply LinearMap.ker_eq_bot.mp
  apply bot_unique
  intro v hv
  change v = 0
  exact Classical.byContradiction fun ne => h (mem_filter.mpr ⟨mem_univ _,v,ne,hv⟩)

def Seen (P : Cuts t E) (S : Submodule K E) (T : Finset (Fin t)) (ξ : Freq t E) :=
  ∀ i ∉ T, ∀ b, ξ i b ∈ S.map (P i)

def data (P : Cuts t E) (S : Submodule K E) (T : Finset (Fin t)) (x : Input t E)
    (i : Fin t) (u : E) : Pair := if i ∈ T ∨ u ∈ S.map (P i) then x i u else 0

def kept {S : Submodule K E} (p : Maps S j) := (LinearMap.ker p).map S.subtype

theorem common {P : Cuts t E} (sep : Separate P) {S W : Submodule K E}
    (dimS : finrank K S ≤ k) (dimW : finrank K W ≤ k) {ξ : Freq t E}
    {T T' : Finset (Fin t)} (hT : T.card ≤ s) (hT' : T'.card ≤ s)
    (e : Seen P S T ξ) (e' : Seen P W T' ξ) {p : Maps S j}
    (kills : W.comap S.subtype ≤ LinearMap.ker p) :
    ∃ r : Rows t (k+s), Seen P (kept p) r.1 ξ := by
  let bad := lost P (S ⊔ W)
  have h : bad.card ≤ 2*k := by
    have eq := Submodule.finrank_sup_add_finrank_inf_eq S W
    exact (lost_le sep _).trans (by omega)
  have size : (T ∪ T' ∪ bad).card ≤ 2*(k+s) := by
    have a := card_union_le T T'
    exact (card_union_le _ _).trans (by omega)
  refine ⟨⟨_,size⟩,?_⟩
  intro i hi b
  simp only [mem_union,not_or] at hi
  obtain ⟨x,hx,ex⟩ := e i hi.1.1 b
  obtain ⟨y,hy,ey⟩ := e' i hi.1.2 b
  have eq : x = y := by
    let u : ↥(S ⊔ W) := ⟨x,(le_sup_left : S ≤ S ⊔ W) hx⟩
    let v : ↥(S ⊔ W) := ⟨y,(le_sup_right : W ≤ S ⊔ W) hy⟩
    have same : u = v := intact (P := P) (S := S ⊔ W) (i := i) hi.2 (ex.trans ey.symm)
    exact congrArg Subtype.val same
  subst y
  exact ⟨x,⟨⟨x,hx⟩,kills hy,rfl⟩,ex⟩

#print axioms Mobile.lost_le
#print axioms Mobile.common
end
end Mobile
