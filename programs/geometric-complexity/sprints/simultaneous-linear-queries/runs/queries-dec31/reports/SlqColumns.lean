import SlqGates

/- Recursive price extraction. The straight directions form a subspace
   on which the two opposite rays have opposite answers. The extraction
   need only vanish on this subspace. -/
namespace SlqColumns
open SlqGates Finset Filter
noncomputable section

variable {E U V : Type} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup U] [Module ℝ U] [AddCommGroup V] [Module ℝ V]

theorem factor (B : E →ₗ[ℝ] U) (X : E →ₗ[ℝ] V) (h : LinearMap.ker B ≤ LinearMap.ker X) :
    ∃ J : U →ₗ[ℝ] V, ∀ x, J (B x) = X x := by
  let H := ((LinearMap.ker B).liftQ X h).comp B.quotKerEquivRange.symm.toLinearMap
  obtain ⟨J,hJ⟩ := H.exists_extend
  refine ⟨J, fun x => ?_⟩
  have hx := LinearMap.congr_fun hJ (B.rangeRestrict x)
  change J (B x) = (LinearMap.ker B).liftQ X h
    (B.quotKerEquivRange.symm ⟨B x, _⟩) at hx
  rw [LinearMap.quotKerEquivRange_symm_apply_image] at hx
  exact hx

def left (g : E →ₗ[ℝ] ℝ) (K : Submodule ℝ (E × ℝ)) : Submodule ℝ E :=
  LinearMap.ker g ⊓ K.comap (LinearMap.inl ℝ E ℝ)

theorem split (g : E →ₗ[ℝ] ℝ) (K : Submodule ℝ (E × ℝ))
    (X : E →ₗ[ℝ] V) (h : left g K ≤ LinearMap.ker X) :
    ∃ (Y : E × ℝ →ₗ[ℝ] V) (d : V), K ≤ LinearMap.ker Y ∧
      ∀ x, X x = Y (x,0) + g x • d := by
  let B := g.prod (K.mkQ.comp (LinearMap.inl ℝ E ℝ))
  have hb : LinearMap.ker B ≤ LinearMap.ker X := by
    intro v hv
    have eq : (g v, K.mkQ (v,0)) = (0,0) := hv
    have h₁ := congrArg Prod.fst eq
    have h₂ : K.mkQ (v,0) = 0 := congrArg Prod.snd eq
    exact h ⟨h₁, (Submodule.Quotient.mk_eq_zero K).mp h₂⟩
  obtain ⟨J,hJ⟩ := factor B X hb
  let Y := (J.comp (LinearMap.inr ℝ ℝ _)).comp K.mkQ
  refine ⟨Y, J (1,0), ?_, fun x => ?_⟩
  · intro v hv
    have hz : K.mkQ v = 0 := (Submodule.Quotient.mk_eq_zero K).mpr hv
    change J (0, K.mkQ v) = 0
    rw [hz]
    exact map_zero J
  · rw [← hJ, ← map_smul]
    change J (g x, K.mkQ (x,0)) = J (0,K.mkQ (x,0)) + _
    rw [← map_add]
    congr 1
    ext <;> simp

theorem recover (g : E →ₗ[ℝ] ℝ) (X : E →ₗ[ℝ] V) (Y : E × ℝ →ₗ[ℝ] V) (d : V)
    (eq : ∀ x, X x = Y (x,0) + g x • d) (x : E) :
    X x = Y (x,max (g x) 0) + g x • (if 0 < g x then d - Y (0,1) else d) := by
  rw [eq]
  by_cases h : 0 < g x
  · rw [if_pos h, max_eq_left h.le, show (x,g x) = (x,0) + g x • ((0,1) : E × ℝ) by ext <;> simp,
        map_add, map_smul, smul_sub]
    abel
  · rw [if_neg h, max_eq_right (le_of_not_gt h)]

/-- A single dictionary before the base price. At each base price the
    common charge plus the cost of its entire tangent is at most n. -/
def Pays (n : ℕ) (f : E → ℝ) (X : E →ₗ[ℝ] V) :=
  ∃ D : Finset V, D.card ≤ 2*n ∧ ∀ x : E, ∃ (S : Finset V) (m : ℕ) (F : E → ℝ),
    S ⊆ D ∧ X x ∈ Submodule.span ℝ (S : Set V) ∧ m + S.card ≤ n ∧
    Hinges E m F ∧ Tangent f x F

theorem prepend {n : ℕ} {F : E × ℝ → ℝ} (g : E →ₗ[ℝ] ℝ) (X : E →ₗ[ℝ] V)
    (Y : E × ℝ →ₗ[ℝ] V) (d : V) (eq : ∀ x, X x = Y (x,0) + g x • d)
    (pay : Pays n F Y) : Pays (n+1) (fun x => F (x,max (g x) 0)) X := by
  classical
  obtain ⟨D,cap,spec⟩ := pay
  let D' := insert d (insert (d - Y (0,1)) D)
  have sub : D ⊆ D' := fun i hi => mem_insert_of_mem (mem_insert_of_mem hi)
  have count : D'.card ≤ 2 * (n+1) := by
    have h₁ := card_insert_le (d - Y (0,1)) D
    have h₂ := card_insert_le d (insert (d - Y (0,1)) D)
    unfold D'
    omega
  refine ⟨D',count,fun x => ?_⟩
  obtain ⟨S,m,H,hs,hm,bill,prog,ray⟩ := spec (x,max (g x) 0)
  have step := recover g X Y d eq x
  by_cases hz : g x = 0
  · rw [hz, zero_smul, add_zero] at step
    rw [hz] at hm
    refine ⟨S,m+1,_,hs.trans sub,step.symm ▸ hm,by omega,tied prog g x hz,?_⟩
    exact SlqGates.append g x ray
  · let b := if 0 < g x then d - Y (0,1) else d
    have hb : b ∈ D' := by unfold b; split <;> simp [D']
    have hsub : insert b S ⊆ D' := insert_subset hb (hs.trans sub)
    refine ⟨insert b S,m,_,hsub,?_,by have := card_insert_le b S; omega,
      strict prog g x hz,SlqGates.append g x ray⟩
    rw [step]
    apply Submodule.add_mem
    · exact Submodule.span_mono (show (S : Set V) ⊆ (↑(insert b S) : Set V) from
        fun _ hi => mem_insert_of_mem hi) hm
    · exact Submodule.smul_mem _ _ (Submodule.subset_span (mem_insert_self b S))

theorem dictionary {n : ℕ} {f : E → ℝ} (p : Hinges E n f) (V : Type)
    [AddCommGroup V] [Module ℝ V] :
    ∃ K : Submodule ℝ E, (∀ x ∈ K, f x + f (-x) = 0) ∧
      ∀ X : E →ₗ[ℝ] V, K ≤ LinearMap.ker X → Pays n f X := by
  classical
  induction p with
  | last l =>
    refine ⟨⊤,fun x _ => by simp,fun X h => ⟨∅,by simp,fun x => ?_⟩⟩
    have hx : X x = 0 := h (Submodule.mem_top)
    refine ⟨∅,0,l,Subset.rfl,by simp [hx],by simp,.last l,?_⟩
    intro v
    exact Eventually.of_forall fun t => by simp
  | gate g _ ih =>
    obtain ⟨K,hK,pay⟩ := ih
    refine ⟨left g K,fun x hx => ?_,fun X h => ?_⟩
    · have hz : g x = 0 := hx.1
      have h := hK (x,0) hx.2
      simpa [hz] using h
    · obtain ⟨Y,d,hY,eq⟩ := split g K X h
      exact prepend g X Y d eq (pay Y hY)

#print axioms factor
#print axioms split
#print axioms recover
#print axioms prepend
#print axioms dictionary
end
end SlqColumns
