import Adaptive

/-! A bad cell with actual rank and row charges only at nonroot reporting
endpoints. No assumption about the output of the last call is needed. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t k s q a r l : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {V : Type} [Fintype V] {tag : V → E}

omit [Finite E] in
theorem on_space {L : Log t E} {x y : Input t E} (h : Matches P L x y)
    (v : space L) (i : Fin t) : x i (P i v) = y i (P i v) := by
  exact LinearMap.eqOn_span (f := (x i).comp (P i)) (g := (y i).comp (P i))
    (s := (L.1 : Set E)) (fun w hw => h.1 w hw i) v.2

def Valid (P : Cuts t E) (ok : Rule t E) (x : Input t E) (u : E) :=
  ∀ i, ok u i (x i (P i u))

theorem invalid_span (S D : Pointer P tag a q) (H : Call P tag E l r)
    {ok : Rule t E} (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (zero : ∀ x, ¬ (candidates P ⊥ ok x).Nonempty) (root : V)
    (source : ∀ x, flux S D root x = -1) (pos : 1 ≤ k+s) (large : 64*(k+s) ≤ t)
    (budget : ∀ v, v ≠ root → ∀ x, flux S D v x ≠ 0 →
      finrank K (space (bundle S D H v x)) ≤ k ∧ (bundle S D H v x).2.card ≤ s) :
    ∃ v, v ≠ root ∧ ∃ x, flux S D v x ≠ 0 ∧
      (∀ y, Matches P (bundle S D H v x) x y →
        flux S D v y = flux S D v x ∧
        ¬ (candidates P (space (bundle S D H v x)) ok y).Nonempty) ∧
      ∀ u, ∃ y, Matches P (bundle S D H v x) x y ∧ ¬ Valid P ok y u := by
  let f (v : V) (x : Input t E) := if v = root then 0 else flux S D v x
  have active (v x) (nz : f v x ≠ 0) : v ≠ root ∧ flux S D v x ≠ 0 := by
    by_cases e : v = root
    · simp [f,e] at nz
    exact ⟨e,by simpa [f,e] using nz⟩
  have bad : ∃ v x, f v x ≠ 0 ∧
      ¬ (candidates P (space (bundle S D H v x)) ok x).Nonempty := by
    apply Classical.byContradiction
    intro none
    apply (not_lt_of_ge large)
    refine rank_bound sep miss zero pos (bundle S D H) f ?_ ?_ ?_ ?_
    · intro v x nz
      obtain ⟨ne,sign⟩ := active v x nz
      exact budget v ne x sign
    · intro v x y h
      obtain ⟨m,g,_⟩ := bundle_replay S D H v x y h
      exact ⟨m,by simp [f,g]⟩
    · intro v x nz
      exact Classical.byContradiction fun h => none ⟨v,x,nz,h⟩
    intro x
    have e (v : V) : f v x = flux S D v x + if v = root then 1 else 0 := by
      by_cases h : v = root
      · simp [h,f,source x]
      simp [f,h]
    simp only [e,sum_add_distrib,total_flux]
    simp
  obtain ⟨v,x,nz,empty⟩ := bad
  obtain ⟨ne,sign⟩ := active v x nz
  refine ⟨v,ne,x,sign,?_,?_⟩
  · intro y matchxy
    refine ⟨(bundle_replay S D H v x y matchxy).2.1.symm,?_⟩
    rintro ⟨z,hz⟩
    apply empty
    refine ⟨z,?_⟩
    intro i
    rw [on_space matchxy z i]
    exact hz i
  intro u
  apply Classical.byContradiction
  intro none
  have valid (y) (h : Matches P (bundle S D H v x) x y) : Valid P ok y u :=
    Classical.byContradiction fun no => none ⟨y,h,no⟩
  obtain ⟨rk,rows⟩ := budget v ne x sign
  have mem := forced sep miss (bundle S D H v x) (by omega) x u valid
  exact empty ⟨⟨u,mem⟩,valid x ⟨fun _ _ _ => rfl,fun _ _ => rfl⟩⟩

#print axioms Mobile.invalid_span
end
end Mobile
