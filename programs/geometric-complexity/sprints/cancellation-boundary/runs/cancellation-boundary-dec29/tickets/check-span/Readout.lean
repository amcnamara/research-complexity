import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace SpanCheck
variable {I V : Type} [AddCommGroup V] [Module ℝ V]

/-- Decide a whole family of switches while maintaining independence
    in a single vector space. We use this with the quotient by W. -/
theorem switches [Fintype I] (v c : I → V) (hv : LinearIndependent ℝ v) :
    ∃ b : I → Bool, LinearIndependent ℝ (fun i => if b i then c i + v i else c i) := by
  classical
  let pick (s : Finset I) (b : I → Bool) (i : I) :=
    if i ∈ s then (if b i then c i + v i else c i) else v i
  have stage (s : Finset I) : ∃ b : I → Bool, LinearIndependent ℝ (pick s b) := by
    induction s using Finset.induction_on with
    | empty =>
      refine ⟨fun _ => false,?_⟩
      simpa [pick] using hv
    | @insert i s hi ih =>
      obtain ⟨b,ind⟩ := ih
      let t : Set I := {j | j ≠ i}
      have ni : i ∉ t := by simp [t]
      have allI : insert i t = Set.univ := by ext j; simp [t]; tauto
      have old := ind.linearIndepOn
      rw [← allI, linearIndepOn_insert ni] at old
      let L := Submodule.span ℝ (pick s b '' t)
      have outside : v i ∉ L := by simpa [pick,hi,L] using old.2
      have choice : ∃ e : Bool, (if e then c i + v i else c i) ∉ L := by
        by_cases h : c i ∈ L
        · refine ⟨true,?_⟩
          simp only [ite_true]
          exact fun hh => outside (by simpa using L.sub_mem hh h)
        · exact ⟨false,h⟩
      obtain ⟨e,he⟩ := choice
      let b' := Function.update b i e
      have same : Set.EqOn (pick s b) (pick (insert i s) b') t := by
        intro j hj
        have ne : j ≠ i := hj
        simp [pick,b',ne]
      refine ⟨b',?_⟩
      rw [← linearIndepOn_univ, ← allI, linearIndepOn_insert ni]
      refine ⟨old.1.congr same,?_⟩
      rw [← same.image_eq]
      have changeI : pick (insert i s) b' i = (if e then c i + v i else c i) := by
        simp [pick,b']
      rw [changeI]
      exact he
  obtain ⟨b,hb⟩ := stage Finset.univ
  exact ⟨b,by simpa [pick] using hb⟩

/-- A single quotient works for the switch choice. The resulting
    unquotiented coefficient map is injective modulo W. -/
theorem transverse [Fintype I] (W : Submodule ℝ V) (v c : I → V)
    (ind : LinearIndependent ℝ (W.mkQ ∘ v)) :
    ∃ b : I → Bool,
      let A := Fintype.linearCombination ℝ (fun i => if b i then c i + v i else c i)
      ∀ x, A x ∈ W → x = 0 := by
  obtain ⟨b,hb⟩ := switches (W.mkQ ∘ v) (W.mkQ ∘ c) ind
  refine ⟨b,?_⟩
  intro A x hx
  have z : W.mkQ (A x) = 0 := by simpa using hx
  rw [Fintype.linearCombination_apply] at z
  rw [Fintype.linearIndependent_iff] at hb
  ext i
  apply hb x _ i
  simpa only [map_sum,map_smul, apply_ite W.mkQ, map_add,Function.comp_apply] using z

variable {X Z : Type} [AddCommGroup X] [Module ℝ X]

/-- The chart on the first exposed face and a direction space for
    the second one produce a decoder on the lifted output. We keep
    every point over the exposed sum, imposing just one equation.
    No compactness of the lift and no linearity of its output g are
    needed for the set equality. In the application g is affine. -/
theorem readout (P Q : Set V) (C : Set X) (L : Set Z) (g : Z → V)
    (onto : g '' L = {z | ∃ x ∈ P, ∃ y ∈ Q, z = x + y})
    (w : V →ₗ[ℝ] ℝ) (a b : ℝ)
    (hiP : ∀ x ∈ P, w x ≤ a) (hiQ : ∀ y ∈ Q, w y ≤ b)
    (c y₀ : V) (yQ : y₀ ∈ Q) (topQ : w y₀ = b)
    (A : X →ₗ[ℝ] V) (chart : {x ∈ P | w x = a} = (fun x => c + A x) '' C)
    (B W : Submodule ℝ V)
    (dir : ∀ y ∈ Q, w y = b → y - y₀ ∈ B)
    (capture : ∀ x, A x ∈ B → A x ∈ W) (inj : ∀ x, A x ∈ W → x = 0) :
    ∃ H : V →ₗ[ℝ] X, (fun z => H (g z - (c + y₀))) '' {z ∈ L | w (g z) = a+b} = C := by
  have ker : LinearMap.ker (B.mkQ.comp A) = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    exact inj x (capture x (by simpa using hx))
  obtain ⟨J,hJ⟩ := (B.mkQ.comp A).exists_leftInverse_of_injective ker
  let H := J.comp B.mkQ
  have recover (x : X) : H (A x) = x := LinearMap.congr_fun hJ x
  have value (x : X) (y : V) (hy : y - y₀ ∈ B) :
      H (c + A x + y - (c + y₀)) = x := by
    have hy' : B.mkQ (y - y₀) = 0 := by
      change y - y₀ ∈ LinearMap.ker B.mkQ
      rwa [Submodule.ker_mkQ]
    have vanish : H (y-y₀) = 0 := by simp only [H,LinearMap.comp_apply,hy',map_zero]
    rw [show c + A x + y - (c + y₀) = A x + (y - y₀) by abel, map_add, recover,
      vanish, add_zero]
  refine ⟨H,?_⟩
  ext u
  constructor
  · rintro ⟨z,⟨hz,h⟩,rfl⟩
    have mem : g z ∈ g '' L := ⟨z,hz,rfl⟩
    rw [onto] at mem
    obtain ⟨x,hx,y,hy,eq⟩ := mem
    rw [eq,map_add] at h
    have xt : x ∈ {x ∈ P | w x = a} := ⟨hx,by linarith [hiP x hx,hiQ y hy]⟩
    have yt : w y = b := by linarith [hiP x hx,hiQ y hy]
    rw [chart] at xt
    obtain ⟨p,hp,ep⟩ := xt
    change H (g z - (c + y₀)) ∈ C
    change c + A p = x at ep
    rw [eq,← ep,value p y (dir y hy yt)]
    exact hp
  · intro hu
    have h : c + A u ∈ {x ∈ P | w x = a} := by rw [chart]; exact ⟨u,hu,rfl⟩
    have mem : c + A u + y₀ ∈ g '' L := by
      rw [onto]
      exact ⟨_,h.1,_,yQ,rfl⟩
    obtain ⟨z,hz,ez⟩ := mem
    refine ⟨z,⟨hz,?_⟩,?_⟩
    · rw [ez,map_add,h.2,topQ]
    · change H (g z - (c + y₀)) = u
      rw [ez,value u y₀ (dir _ yQ topQ)]

#print axioms switches
#print axioms transverse
#print axioms readout
end SpanCheck
