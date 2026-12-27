import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Vector
import Mathlib.Data.List.Pairwise
import Mathlib.Data.Fin.Tuple.Basic

/-! A short description of each distinct trace by excluded positions,
    used both for the coloring and for bounding the list of overrides. -/

namespace WeightedTrace
variable {X Z : Type} {r : ℕ}

def Bound (P : X → Z → Prop) (C : Z → Prop) (r : ℕ) : Prop :=
  ∀ w : List (X × Z), (∀ p ∈ w, C p.2 ∧ P p.1 p.2) →
    w.Pairwise (fun u v => ¬ P u.1 v.2) → w.length ≤ r

def Avoid (P : X → Z → Prop) (code : Fin r → Option X) (z : Z) : Prop :=
  ∀ i x, code i = some x → ¬ P x z

theorem certificate (P : X → Z → Prop) (C : Z → Prop)
    (bound : Bound P C r) (z : Z) (cz : C z) :
    ∃ code : Fin r → Option X, Avoid P code z ∧
      ∀ u, C u → Avoid P code u → ∀ x, P x u → P x z := by
  classical
  induction r generalizing C with
  | zero =>
    refine ⟨fun _ => none, fun i => Fin.elim0 i, ?_⟩
    intro u cu _ x hit
    have bad := bound [(x,u)] (by simp [cu, hit]) (by simp)
    simp at bad
  | succ r ih =>
    by_cases pick : ∃ x u, ¬ P x z ∧ C u ∧ P x u
    · obtain ⟨x,u,out,cu,hit⟩ := pick
      have next : Bound P (fun v => C v ∧ ¬ P x v) r := by
        intro w valid pw
        have h := bound ((x,u)::w) (by
          intro p hp
          rcases List.mem_cons.mp hp with rfl | hw
          · exact ⟨cu, hit⟩
          · exact ⟨(valid p hw).1.1, (valid p hw).2⟩)
          (List.pairwise_cons.mpr ⟨fun p hp => (valid p hp).1.2, pw⟩)
        exact Nat.le_of_succ_le_succ h
      obtain ⟨code, avoid, maximal⟩ := ih _ next ⟨cz,out⟩
      let add : Fin (r+1) → Option X := Fin.cons (some x) code
      have h0 : add 0 = some x := Fin.cons_zero _ _
      have hs (i : Fin r) : add i.succ = code i := Fin.cons_succ _ _ _
      refine ⟨add, ?_, ?_⟩
      · intro i y he
        cases i using Fin.cases with
        | zero =>
          have : x = y := Option.some.inj (h0.symm.trans he)
          exact this ▸ out
        | succ j => exact avoid j y ((hs j).symm.trans he)
      · intro v cv av
        exact maximal v ⟨cv,av 0 x h0⟩ (fun i y he => av i.succ y ((hs i).trans he))
    · refine ⟨fun _ => none, by simp [Avoid], ?_⟩
      intro u cu _ x hit
      exact Classical.byContradiction fun no => pick ⟨x,u,no,cu,hit⟩

theorem trace_count [Fintype X] [Fintype Z] (P : X → Z → Prop)
    (bound : Bound P (fun _ => True) r)
    (distinct : ∀ u v, (∀ x, P x u ↔ P x v) → u = v) :
    Fintype.card Z ≤ (Fintype.card X + 1)^r := by
  classical
  choose code avoid maximal using fun z => certificate P _ bound z trivial
  have inj : Function.Injective code := by
    intro u v he
    have hu : Avoid P (code v) u := he ▸ avoid u
    have hv : Avoid P (code u) v := he.symm ▸ avoid v
    exact distinct u v fun x =>
      ⟨maximal v u trivial hu x, maximal u v trivial hv x⟩
  simpa only [Fintype.card_fun, Fintype.card_option, Fintype.card_fin] using
    Fintype.card_le_of_injective code inj

#print axioms certificate
#print axioms trace_count

end WeightedTrace
