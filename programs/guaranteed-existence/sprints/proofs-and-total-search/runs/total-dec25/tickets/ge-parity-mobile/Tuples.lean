import Independent

/-! Row changes realizing all independent shifts of a tuple while
preserving the chosen observation cell. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t j : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {S : Submodule K E} {p : Maps S j}

abbrev Rule (t : ℕ) (E : Type) := E → Fin t → Pair → Prop

def candidates (P : Cuts t E) (S : Submodule K E) (ok : Rule t E)
    (x : Input t E) : Set S := {z | ∀ i, ok z i (x i (P i z))}

def directions {V : Type} [AddCommGroup V] [Module K V] (p : Maps V j)
    (z : Fin j → V) := ∃ b : Basis (Fin j) K (Vec j), ∀ i, p (z i) = b i

def clearRows (P : Cuts t E) (S : Submodule K E) (T : Finset (Fin t)) :=
  (T ∪ lost P S)ᶜ

theorem adjust {T : Finset (Fin t)} {z : Fin j → S} (basis : directions p z)
    (i : Fin t) (good : i ∈ clearRows P S T) (l : Fin j) (c : Pair) :
    ∃ y : Input t E, (∀ x, data P (kept p) T (x+y) = data P (kept p) T x) ∧
      y i (P i (z l)) = c ∧
      ∀ r b, (r,b) ≠ (i,l) → y r (P r (z b)) = 0 := by
  obtain ⟨b,eq⟩ := basis
  simp only [clearRows,mem_compl,mem_union,not_or] at good
  let a := (P i).comp S.subtype
  obtain ⟨u,hu⟩ := a.exists_leftInverse_of_injective
    (LinearMap.ker_eq_bot.mpr (intact good.2))
  have inv (v : S) : u (P i v) = v := DFunLike.congr_fun hu v
  let d := ((b.coord l).comp (p.comp u)).smulRight c
  let y : Input t E := fun r => if r = i then d else 0
  have applied (v : S) : y i (P i v) = (b.coord l (p v)) • c := by
    simp [y,d,inv]
  refine ⟨y,?_,?_,?_⟩
  · intro x
    funext r v
    by_cases e : r = i
    · subst r
      by_cases h : v ∈ (kept p).map (P i)
      · obtain ⟨v,mem,rfl⟩ := h
        obtain ⟨w,hw,rfl⟩ := mem
        have hz : p w = 0 := hw
        have van : y i (P i w) = 0 := by rw [applied,hz,map_zero,zero_smul]
        simp only [data,Pi.add_apply,LinearMap.add_apply,Submodule.subtype_apply,van,add_zero]
      simp [data,good.1,h]
    simp [data,y,e]
  · rw [applied,eq,Basis.coord_apply,Basis.repr_self]; simp
  intro r h ne
  by_cases ri : r = i
  · subst r
    have hl : h ≠ l := fun e => ne (by rw [e])
    rw [applied,eq,Basis.coord_apply,Basis.repr_self,Finsupp.single_apply,if_neg hl,zero_smul]
  simp [y,ri]

def indices (G : Finset (Fin t)) (j : ℕ) := G ×ˢ (univ : Finset (Fin j))

def hits (P : Cuts t E) {S : Submodule K E} (ok : Rule t E)
    (z : Fin j → S) (G : Finset (Fin t)) (x : Input t E) :=
  ∀ a ∈ indices G j, ok (z a.2) a.1 (x a.1 (P a.1 (z a.2)))

theorem tuple_bound (P : Cuts t E) (T : Finset (Fin t)) (ok : Rule t E)
    (miss : ∀ v i, ∃ c, ¬ ok v i c) {z : Fin j → S} (basis : directions p z)
    (a : Fin t → E → Pair) :
    (∑ x ∈ fiber (data P (kept p) T) a, bit (hits P ok z (clearRows P S T) x)) ≤
      (3/4)^((clearRows P S T).card*j) * (fiber (data P (kept p) T) a).card := by
  let τ := data P (kept p) T
  let G := clearRows P S T
  let value (x : Input t E) (m : Fin t × Fin j) := x m.1 (P m.1 (z m.2))
  let r (m : Fin t × Fin j) := ok (z m.2) m.1
  have shifts (m : Fin t × Fin j) (h : m ∈ indices G j) (c : Pair) :
      ∃ y, ∀ x, (τ (x+y) = a ↔ τ x = a) ∧ value (x+y) m = value x m + c ∧
        ∀ l ∈ indices G j, l ≠ m → value (x+y) l = value x l := by
    obtain ⟨y,fix,hit,other⟩ := adjust basis m.1 (mem_product.mp h).1 m.2 c
    refine ⟨y,fun x => ⟨by rw [show τ (x+y) = τ x from fix x],?_,?_⟩⟩
    · simp [value,hit]
    intro l _ ne
    simp [value,other l.1 l.2 ne]
  have bound := independent (fun x => τ x = a) value r
    (fun m => miss _ _) (indices G j) shifts
  have left (x : Input t E) : bit (τ x = a ∧ hits P ok z G x) =
      if τ x = a then bit (hits P ok z G x) else 0 := by
    by_cases e : τ x = a <;> simp [bit,e]
  change (∑ x, bit (τ x = a ∧ hits P ok z G x)) ≤
    (3/4)^(indices G j).card * ∑ x, bit (τ x = a) at bound
  simp_rw [left] at bound
  have l (f : Input t E → ℝ) : (∑ x ∈ fiber τ a, f x) =
      ∑ x, if τ x = a then f x else 0 := by
    unfold fiber
    rw [sum_filter]
    apply sum_congr rfl
    intro x _
    by_cases h : τ x = a <;> simp [h]
  have n : (∑ x, bit (τ x = a)) = (fiber τ a).card := by
    have e := l (fun _ => 1)
    rw [sum_const,nsmul_eq_mul,mul_one] at e
    rw [e]
    apply sum_congr rfl
    intro x _
    by_cases h : τ x = a <;> simp [bit,h]
  rw [n,← l,indices,card_product,card_univ,Fintype.card_fin] at bound
  exact bound

#print axioms Mobile.adjust
#print axioms Mobile.tuple_bound
end
end Mobile
