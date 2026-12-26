import Mutual

/-! The three-bit word model. Rows may carry ignored diagonal blocks.
The initial vector is homogeneous with leading bit one. The lower bound
even permits paid observations at arbitrary homogeneous vectors and
reading ignored diagonal entries in paid rows. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
abbrev Word := Fin 3 → K
abbrev Ambient (t : ℕ) := K × (Fin t → Word)
variable {t a q l r : ℕ}

def punch (t : ℕ) : Cuts t (Ambient t) := fun i =>
  { toFun := fun x => (x.1,fun j => if j = i then 0 else x.2 j)
    map_add' := by
      intro x y
      apply Prod.ext
      · rfl
      funext j
      by_cases h : j = i <;> simp [h]
    map_smul' := by
      intro c x
      apply Prod.ext
      · rfl
      funext j
      by_cases h : j = i <;> simp [h] }

theorem separate_punch (t : ℕ) : Separate (punch t) := by
  intro i j ne v van
  apply Prod.ext
  · rfl
  funext h
  by_cases e : h = j
  · subst h
    have z := congrFun (congrArg Prod.snd van) j
    simpa [punch,Ne.symm ne] using z.symm
  simp [punch,e]

def accepts (t : ℕ) : Rule t (Ambient t) := fun v i c =>
  v.1 = 1 ∧ (v.2 i ≠ 0 ↔ c = 0)

theorem rejects (v : Ambient t) (i : Fin t) : ∃ c, ¬ accepts t v i c := by
  by_cases e : v.2 i = 0
  · exact ⟨0,by simp [accepts,e]⟩
  exact ⟨(1,0),by simp [accepts,e]⟩

theorem empty_origin (pos : 0 < t) (x : Input t (Ambient t)) :
    ¬ (candidates (punch t) ⊥ (accepts t) x).Nonempty := by
  rintro ⟨v,h⟩
  have e : v.val = 0 := v.2
  have impossible := (h ⟨0,pos⟩).1
  simp [e] at impossible

def liftTag (w : Fin t → Word) : Ambient t := (1,w)

theorem mobile_bound (pos : 0 < t) {V : Type} [Fintype V]
    (tags : V → Fin t → Word)
    (S D : Pointer (punch t) (liftTag ∘ tags) a q)
    (H : Call (punch t) (liftTag ∘ tags) (Ambient t) l r)
    (root : V) (source : ∀ x, flux S D root x = -1)
    (correct : ∀ v, v ≠ root → ∀ x, flux S D v x ≠ 0 →
      ∀ i, accepts t (H.out v x) i (x i (punch t i (H.out v x)))) :
    t < 64*(4*q+4*a+r+l+3) ∧ t < 256*(q+a+r+l+1) := by
  have := endpoint_bound S D H (separate_punch t) rejects (empty_origin pos) root source correct
  omega

#print axioms Mobile.mobile_bound
end
end Mobile
