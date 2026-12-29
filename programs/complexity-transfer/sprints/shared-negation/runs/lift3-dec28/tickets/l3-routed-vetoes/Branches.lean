import Mathlib.Tactic

namespace LiftThree.Guard.Branches

variable {E : Type} [Fintype E] [DecidableEq E]

abbrev K := ZMod 2

def unitEdge (e : E) : E → K := fun f => if f = e then 1 else 0

/-- The image of local homogeneous moves can repair all the
    indicated equality errors simultaneously. -/
theorem repair (W : Submodule K (E → K)) (S : E → Prop)
    (single : ∀ e, S e → unitEdge e ∈ W)
    (z : E → K) (outside : ∀ e, ¬ S e → z e = 0) : z ∈ W := by
  have h : z = ∑ e : E, z e • unitEdge e := by
    ext f
    simp [Finset.sum_apply, unitEdge]
  rw [h]
  refine W.sum_mem fun e _ => ?_
  by_cases he : S e
  · exact W.smul_mem _ (single e he)
  · simp [outside e he]

/-- A new mark is valid even if older repairs use overlapping stars. -/
theorem extend (W : Submodule K (E → K)) (S : E → Prop)
    (single : ∀ e, S e → unitEdge e ∈ W)
    (e : E) (z : E → K) (localMove : z ∈ W) (toggle : z e = 1)
    (others : ∀ f, f ≠ e → ¬ S f → z f = 0) :
    unitEdge e ∈ W := by
  have h : z - unitEdge e ∈ W := by
    apply repair W S single
    intro f hf
    by_cases eq : f = e
    · subst f
      simp [unitEdge, toggle]
    · simp [unitEdge, eq, others f eq hf]
  simpa using W.sub_mem localMove h

/-- A relation supporting both input values, with no independent
    right toggle and both output values, has a unique parity. -/
theorem parity (R : K → K → Prop)
    (left : ∀ i, ∃ j, R i j) (right : ∀ j, ∃ i, R i j)
    (unique : ∀ i j k, R i j → R i k → j = k) :
    ∃ c : K, ∀ i j, R i j ↔ j = i + c := by
  obtain ⟨c, hc⟩ := left 0
  obtain ⟨d, hd⟩ := left 1
  have bit : ∀ x : K, x = 0 ∨ x = 1 := by decide
  have ne : d ≠ c := by
    intro eq
    obtain ⟨i, hi⟩ := right (1+c)
    have h : 1+c = c := by
      rcases bit i with rfl | rfl
      · exact unique 0 _ _ hi hc
      · exact (unique 1 _ _ hi hd).trans eq
    have bad := add_right_cancel (h.trans (zero_add c).symm)
    exact one_ne_zero bad
  have next : d = 1+c := by
    revert ne
    clear hd hc left right unique R bit
    revert d c
    decide
  refine ⟨c, fun i j => ?_⟩
  have good : R i (i+c) := by
    rcases bit i with rfl | rfl
    · simpa
    · rwa [← next]
  exact ⟨fun h => unique i _ _ h good, fun eq => eq.symm ▸ good⟩

/-- A branch score yields the complementary rail from all other flags. -/
theorem omitted {I : Type} [Fintype I] [DecidableEq I] (b : I → ℕ)
    (j : I) (s : ℕ) (exactSum : ∑ i, b i = s) :
    (s ≤ ∑ i ∈ Finset.univ.erase j, b i) ↔ b j = 0 := by
  have h := Finset.add_sum_erase Finset.univ b (Finset.mem_univ j)
  omega

/-- With a shared rank, only the jump just beyond the selected
    count is needed to identify that count. -/
theorem sparse (f : ℕ → ℕ) (mon : Monotone f)
    (s g q j : ℕ) (step : f s < f (s+1)) (rank : j = q + f g) :
    (s ≤ g ∧ j ≤ q + f s) ↔ g = s := by
  constructor
  · rintro ⟨h, k⟩
    by_contra wrong
    have h' := mon (show s+1 ≤ g by omega)
    omega
  · rintro rfl
    omega

#print axioms sparse
#print axioms repair
#print axioms extend
#print axioms parity
#print axioms omitted

end LiftThree.Guard.Branches
