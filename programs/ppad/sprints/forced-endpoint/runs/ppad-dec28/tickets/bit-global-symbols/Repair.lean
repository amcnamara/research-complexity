import Std

namespace WitnessRepair

variable {I D : Type}

def Apart (w z : I → D) : Prop := ∀ i, w i ≠ z i

def Possible (A : (I → D) → Prop) (z : I → D) : Prop :=
  ∃ u, A u ∧ Apart u z

def Repairs (A : (I → D) → Prop) (R : (I → D) → I → D) : Prop :=
  ∀ w, A (R w) ∧ ∀ z, Apart w z → Possible A z → Apart (R w) z

def Hull (A : (I → D) → Prop) (w : I → D) : Prop :=
  ∀ i a, (∀ u, A u → u i = a) → w i = a

variable (A : (I → D) → Prop)
  (third : ∀ a b : D, ∃ c, a ≠ c ∧ b ≠ c)

include third in
theorem changed (R) (hr : Repairs A R) (w : I → D) (i : I)
    (diff : w i ≠ R w i) : ∀ u, A u → u i = R w i := by
  classical
  intro u hu
  apply Classical.byContradiction
  intro ne
  let z := fun j => if j = i then R w i else Classical.choose (third (w j) (u j))
  have both (j : I) : w j ≠ z j ∧ u j ≠ z j := by
    by_cases h : j = i
    · subst j
      simpa only [z, if_true] using And.intro diff ne
    · simpa only [z, if_neg h] using Classical.choose_spec (third (w j) (u j))
  exact (hr w).2 z (fun j => (both j).1) ⟨u,hu,fun j => (both j).2⟩ i
    (by simp [z])

include third in
theorem criterion (inh : ∃ u, A u) :
    (∃ R, Repairs A R) ↔ ∀ w, Hull A w → A w := by
  classical
  constructor
  · rintro ⟨R,hr⟩ w hw
    have h : w = R w := by
      funext i
      apply Classical.byContradiction
      intro diff
      exact diff (hw i (R w i) (changed A third R hr w i diff))
    rw [h]
    exact (hr w).1
  · intro closed
    obtain ⟨v,hv⟩ := inh
    let R := fun (w : I → D) i => if ∀ u, A u → u i = v i then v i else w i
    refine ⟨R, fun w => ⟨closed _ ?_, ?_⟩⟩
    · intro i a forced
      have eq : v i = a := forced v hv
      have fixed : ∀ u, A u → u i = v i := fun u hu => (forced u hu).trans eq.symm
      simpa only [R, if_pos fixed] using eq
    · rintro z legal ⟨u,hu,valid⟩ i
      by_cases fixed : ∀ x, A x → x i = v i
      · simpa only [R, if_pos fixed, fixed u hu] using valid i
      · simpa only [R, if_neg fixed] using legal i

#print axioms changed
#print axioms criterion
end WitnessRepair
