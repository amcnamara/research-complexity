import Spaces

/-! Obstruction for the sum of arbitrary supported subspaces. No common
row set or common choice of intersection over the active spectrum. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t k s : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}

theorem other (B : Finset (Submodule K E))
    {g f : Input t E → ℝ} (hg : g ∈ B.sup (layer P ok s)) (eq : f+g = 1)
    (ξ : Freq t E) (active : cf (walsh ξ) f ≠ 0) :
    ∃ W, (W ∈ B ∨ W = ⊥) ∧ ∃ U, U.card ≤ s ∧ Seen P W U ξ := by
  let L := form (walsh ξ)
  by_cases h : L 1 ≠ 0
  · exact ⟨⊥,Or.inr rfl,∅,by simp,support_cf (f := 1) (fun _ _ _ => rfl) h⟩
  apply Classical.byContradiction
  intro none
  have le : B.sup (layer P ok s) ≤ LinearMap.ker L := by
    apply Finset.sup_le
    intro W hw v hv
    show L v = 0
    exact Classical.byContradiction fun nz => none ⟨W,Or.inl hw,hv.2 ξ nz⟩
  have zero : L g = 0 := le hg
  apply active
  show L f = 0
  rw [← add_zero (L f),← zero,← map_add,eq,zero]
  exact not_not.mp h

theorem no_identity (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (zero : ∀ x, ¬ (candidates P ⊥ ok x).Nonempty) (pos : 1 ≤ k+s)
    (A : Finset (Submodule K E)) (size : ∀ S ∈ A, finrank K S ≤ k)
    (one : (1 : Input t E → ℝ) ∈ A.sup (layer P ok s)) : t < 64*(k+s) := by
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    have ne : A.Nonempty := by
      apply Classical.byContradiction
      intro hempty
      have e : A = ∅ := not_nonempty_iff_eq_empty.mp hempty
      rw [e,sup_empty,Submodule.mem_bot] at one
      exact one_ne_zero (α := Input t E → ℝ) one
    obtain ⟨S,mem⟩ := ne
    let B := A.erase S
    let N := B.sup (layer P ok s)
    have small (W) (hw : W ∈ B) := size W (mem_erase.mp hw).2
    by_cases here : (1 : Input t E → ℝ) ∈ N
    · exact ih B (erase_ssubset mem) small here
    have split : (1 : Input t E → ℝ) ∈ layer P ok s S ⊔ N := by
      unfold N B
      rw [← Finset.sup_insert,insert_erase mem]
      exact one
    obtain ⟨f₀,h₀,g₀,hg₀,add⟩ := Submodule.mem_sup.mp split
    obtain ⟨z,hz,orth⟩ := orthogonal (layer P ok s S ⊓ N) f₀
    let f := f₀-z
    let g := g₀+z
    have hf : f ∈ layer P ok s S := (layer P ok s S).sub_mem h₀ hz.1
    have hg : g ∈ N := N.add_mem hg₀ hz.2
    have eq : f+g = 1 := by unfold f g; rw [← add]; abel
    have nz : ∃ x, f x ≠ 0 := by
      apply Classical.byContradiction
      intro none
      have vanished (x) : f x = 0 := Classical.byContradiction fun h => none ⟨x,h⟩
      rw [show f = 0 from funext vanished,zero_add] at eq
      exact here (eq ▸ hg)
    have alt (ξ : Freq t E) : ∃ W, (W ∈ B ∨ W = ⊥) ∧
        (cf (walsh ξ) f ≠ 0 → ∃ U, U.card ≤ s ∧ Seen P W U ξ) := by
      by_cases h : cf (walsh ξ) f ≠ 0
      · obtain ⟨W,hW,H⟩ := other B hg eq ξ h
        exact ⟨W,hW,fun _ => H⟩
      exact ⟨⊥,Or.inr rfl,fun e => (h e).elim⟩
    choose W hw seen using alt
    let C (ξ) := (W ξ).comap S.subtype
    have card : 0 < (Fintype.card (Freq t E) : ℝ) := by positivity
    refine obstruction (walsh_iso t E) card (candidates P S ok) f C nz (size S mem)
      hf.1 ?_ (fun _ p r => data P (kept p) r.1) ?_ ?_ pos (by omega)
    · intro ξ active
      obtain ⟨T,ht,a⟩ := hf.2 ξ active
      obtain ⟨U,hu,b⟩ := seen ξ active
      have both := in_both (ok := ok) ht hu a b
      have hn : overlap P S (W ξ) ok ξ ∈ N := by
        rcases hw ξ with w | w
        · exact (Finset.le_sup (f := layer P ok s) w) both.2
        have empty : overlap P S (W ξ) ok ξ = 0 := by
          funext x
          apply Classical.byContradiction
          intro non
          have h := both.2.1 x non
          rw [w] at h
          exact zero x h
        rw [empty]; exact N.zero_mem
      have h := orth _ ⟨both.1,hn⟩
      simpa only [cf,overlap,joint,ite_mul,zero_mul] using h
    · intro d _ p ξ active kills
      obtain ⟨T,ht,a⟩ := hf.2 ξ active
      obtain ⟨U,hu,b⟩ := seen ξ active
      have dim : finrank K (W ξ) ≤ k := by
        rcases hw ξ with w | w
        · exact small _ w
        rw [w,finrank_bot]; omega
      obtain ⟨r,h⟩ := common sep (size S mem) dim ht hu a b kills
      exact ⟨r,seen_reads h⟩
    exact fun _ _ p r => projected_count sep ok miss (size S mem) (by omega) p r

#print axioms Mobile.no_identity
end
end Mobile
