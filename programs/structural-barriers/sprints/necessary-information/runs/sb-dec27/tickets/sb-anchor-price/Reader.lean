import Cuts

/-! Local correctness at a fixed covered question. Comparisons need
guarantees only when incident to one true tile covering this question. -/
noncomputable section
namespace Anchor
open Classical
variable {I Y Z : Type*}
variable (active : I → Y → Prop) (M : I → Y → Bool)
variable (R : I → Z → Prop) (Q : Z → Prop) (vote : I → I → Bool)

def compared (i j : I) : Prop := i ≠ j ∧ ∃ z, Q z ∧ R i z ∧ R j z

def kept (J : Finset I) (y : Y) : Finset I :=
  J.filter fun i => active i y ∧
    ∀ j ∈ J, active j y → compared R Q i j → vote i j = M i y

def read (defaultSign : Bool) (listed : Finset I) (z : Z) : Bool :=
  if ∃ i ∈ listed, R i z then !defaultSign else defaultSign

/-- The observer chooses the report before the reader's question. -/
theorem report (J : Finset I) (y : Y) (t : ℕ) (cost : small active M t J) :
    ∃ (b : Bool) (listed : Finset I), listed.card ≤ t ∧
      ∀ h ∈ J, active h y →
        (∀ j ∈ J, active j y → compared R Q h j →
          vote h j = M h y ∧ vote j h = M h y) →
        ∀ z, Q z → R h z → read R b listed z = M h y := by
  obtain ⟨s, hs⟩ := cost y
  let K := kept active M R Q vote J y
  let L := side active M K y s
  have sub : L ⊆ side active M J y s := by
    intro i hi
    obtain ⟨hk, ha⟩ := Finset.mem_filter.mp hi
    exact Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hk).1, ha⟩
  refine ⟨!s, L, (Finset.card_le_card sub).trans hs, ?_⟩
  intro h hj ha good z hq hz
  have hk : h ∈ K := Finset.mem_filter.mpr ⟨hj, ha, fun j jj ja e => (good j jj ja e).1⟩
  unfold read
  split
  · rename_i hit
    obtain ⟨i, il, iz⟩ := hit
    obtain ⟨ik, ia, isign⟩ := Finset.mem_filter.mp il
    rw [Bool.not_not, ← isign]
    by_cases same : i = h
    · rw [same]
    obtain ⟨ij, _, valid⟩ := Finset.mem_filter.mp ik
    have edge : compared R Q h i := ⟨Ne.symm same, z, hq, hz, iz⟩
    exact (valid h hj ha ⟨same, z, hq, iz, hz⟩).symm.trans (good i ij ia edge).2
  · rename_i miss
    have neq : M h y ≠ s :=
      fun e => miss ⟨h, Finset.mem_filter.mpr ⟨hk, ha, e⟩, hz⟩
    cases s <;> cases hh : M h y <;> simp_all only [Bool.not_false, Bool.not_true, ne_eq,
      not_true_eq_false]

#print axioms report
end Anchor
