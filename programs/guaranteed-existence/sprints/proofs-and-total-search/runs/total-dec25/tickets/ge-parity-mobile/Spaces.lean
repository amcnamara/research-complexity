import Walsh

/-! Real supported subspaces. Transfer their overlap to the orthogonal
complement before inspecting any individual Fourier coefficient. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {X : Type} [Fintype X]

def form (u : X → ℝ) : (X → ℝ) →ₗ[ℝ] ℝ where
  toFun f := cf u f
  map_add' f g := by simp [cf,mul_add,sum_add_distrib]
  map_smul' a f := by simp [cf,mul_left_comm,smul_eq_mul,mul_sum]

def restrictForm (U : Submodule ℝ (X → ℝ)) (f : X → ℝ) : Module.Dual ℝ U :=
  (form f).comp U.subtype

theorem orthogonal (U : Submodule ℝ (X → ℝ)) (f : X → ℝ) :
    ∃ h ∈ U, ∀ g ∈ U, cf g (f-h) = 0 := by
  let r : U →ₗ[ℝ] Module.Dual ℝ U :=
    { toFun := fun h => restrictForm U h
      map_add' := by
        intro u v; apply LinearMap.ext; intro w
        change cf (u.val+v.val) w.val = cf u.val w.val + cf v.val w.val
        simp [cf,add_mul,sum_add_distrib]
      map_smul' := by
        intro a u; apply LinearMap.ext; intro w
        change cf (a • u.val) w.val = a * cf u.val w.val
        simp [cf,mul_sum,mul_assoc] }
  have inj : Function.Injective r := by
    apply LinearMap.ker_eq_bot.mp
    apply bot_unique
    intro v hv
    have zero : cf (v : X → ℝ) v = 0 := DFunLike.congr_fun (show r v = 0 from hv) v
    change v = 0
    apply Subtype.ext; funext x
    change v.val x = 0
    have h := single_le_sum (s := univ) (f := fun y => v.val y * v.val y)
      (fun y _ => mul_self_nonneg _) (mem_univ x)
    unfold cf at zero
    change v.val x * v.val x ≤ ∑ x, v.val x * v.val x at h
    rw [zero] at h
    exact mul_self_eq_zero.mp (le_antisymm h (mul_self_nonneg _))
  have dim : finrank ℝ U = finrank ℝ (Module.Dual ℝ U) := by
    change finrank ℝ U = finrank ℝ (U →ₗ[ℝ] ℝ)
    rw [finrank_linearMap ℝ ℝ]; simp
  obtain ⟨h,eq⟩ := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp inj
    (restrictForm U f)
  refine ⟨h,h.2,?_⟩
  intro g hg
  have e : cf h.val g = cf f g := DFunLike.congr_fun eq ⟨g,hg⟩
  unfold cf at *
  simp only [Pi.sub_apply,mul_sub,sum_sub_distrib]
  rw [sub_eq_zero]
  simpa only [mul_comm] using e.symm

variable {t s : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]

def layer (P : Cuts t E) (ok : Rule t E) (s : ℕ) (S : Submodule K E) :
    Submodule ℝ (Input t E → ℝ) where
  carrier := {f | (∀ x, f x ≠ 0 → (candidates P S ok x).Nonempty) ∧
    ∀ ξ, cf (walsh ξ) f ≠ 0 → ∃ T, T.card ≤ s ∧ Seen P S T ξ}
  zero_mem' := by simp [cf]
  add_mem' := by
    intro f g hf hg
    constructor
    · intro x nz
      by_cases e : f x = 0
      · exact hg.1 x (by simpa [e] using nz)
      exact hf.1 x e
    intro ξ nz
    by_cases e : cf (walsh ξ) f = 0
    · exact hg.2 ξ (by simpa [cf,mul_add,sum_add_distrib,show (∑ x, walsh ξ x * f x) = 0 from e] using nz)
    exact hf.2 ξ e
  smul_mem' := by
    intro a f hf
    constructor
    · intro x nz
      exact hf.1 x (fun h => nz (by simp [h]))
    intro ξ nz
    apply hf.2 ξ
    intro h
    apply nz
    change form (walsh ξ) (a • f) = 0
    rw [map_smul,show form (walsh ξ) f = 0 from h,smul_zero]

variable {P : Cuts t E} {ok : Rule t E} {S W : Submodule K E} {f : Input t E → ℝ}

theorem of_reads {T : Finset (Fin t)} (size : T.card ≤ s) (reads : Reads (data P S T) f)
    (supp : ∀ x, f x ≠ 0 → (candidates P S ok x).Nonempty) : f ∈ layer P ok s S :=
  ⟨supp,fun _ nz => ⟨T,size,support_cf reads nz⟩⟩

def joint (P : Cuts t E) (S W : Submodule K E) (ok : Rule t E) (x : Input t E) :=
  (candidates P S ok x ∩ W.comap S.subtype).Nonempty

omit [Finite E] in
theorem swap (x : Input t E) : joint P S W ok x → joint P W S ok x := by
  rintro ⟨v,good,h⟩
  exact ⟨⟨v,h⟩,good,v.2⟩

omit [Finite E] in
theorem consistent {T : Finset (Fin t)} {x y : Input t E}
    (h : data P S T x = data P S T y) : joint P S W ok x → joint P S W ok y := by
  rintro ⟨v,good,hv⟩
  refine ⟨v,?_,hv⟩
  intro i
  have mem : P i v ∈ S.map (P i) := ⟨v,v.2,rfl⟩
  have e := congrFun (congrFun h i) (P i v)
  simp only [data,mem,or_true,if_true] at e
  rw [← e]
  exact good i

def overlap (P : Cuts t E) (S W : Submodule K E) (ok : Rule t E) (ξ : Freq t E)
    (x : Input t E) : ℝ := if joint P S W ok x then walsh ξ x else 0

theorem in_both {ξ : Freq t E} {T U : Finset (Fin t)}
    (ht : T.card ≤ s) (hu : U.card ≤ s) (a : Seen P S T ξ) (b : Seen P W U ξ) :
    overlap P S W ok ξ ∈ layer P ok s S ⊓ layer P ok s W := by
  constructor
  · apply of_reads ht
    · intro x y h
      have e : joint P S W ok x ↔ joint P S W ok y := ⟨consistent h,consistent h.symm⟩
      simp only [overlap,e,seen_reads a _ _ h]
    intro x h
    by_cases e : joint P S W ok x
    · exact e.imp fun _ hz => hz.1
    simp [overlap,e] at h
  apply of_reads hu
  · intro x y h
    have e : joint P S W ok x ↔ joint P S W ok y :=
      ⟨fun m => swap _ (consistent h (swap _ m)),fun m => swap _ (consistent h.symm (swap _ m))⟩
    simp only [overlap,e,seen_reads b _ _ h]
  intro x h
  by_cases e : joint P S W ok x
  · exact (swap _ e).imp fun _ hz => hz.1
  simp [overlap,e] at h

#print axioms Mobile.orthogonal
#print axioms Mobile.in_both
end
end Mobile
