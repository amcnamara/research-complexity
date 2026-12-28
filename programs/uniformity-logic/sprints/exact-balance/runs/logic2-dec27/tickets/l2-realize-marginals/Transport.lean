import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Transport of the uniform parity laws to bounded observations.
The hypotheses supplied by hand are the choice of defects in nested
components, existence of a solution for one defect, and the dependence
sets for the output functions. There is no machine or graph search.
-/

namespace HistoryMarginals

abbrev Bit := ZMod 2

variable {V E I A : Type} [DecidableEq V] [DecidableEq E]

def charge (c : V → Bit) (u v : V) : Bit :=
  c v + if v = u then 1 else 0

def Fits (star : V → Finset E) (c : V → Bit) (u : V) (x : E → Bit) : Prop :=
  ∀ v, ∑ e ∈ star v, x e = charge c u v

def Step (star : V → Finset E) (F : Finset E) (u w : V) : Prop :=
  u ≠ w ∧ ∃ e ∉ F, ∀ v, e ∈ star v ↔ v = u ∨ v = w

def flipEdge (e : E) (x : E → Bit) : E → Bit :=
  fun j => x j + if j = e then 1 else 0

private theorem twice (z : Bit) : z + 1 + 1 = z := by
  have h : (1 : Bit) + 1 = 0 := by decide
  rw [add_assoc, h, add_zero]

theorem cancelFlip (e : E) (x : E → Bit) : flipEdge e (flipEdge e x) = x := by
  funext j
  by_cases h : j = e <;> simp [flipEdge, h, twice]

theorem cross {star : V → Finset E} {c : V → Bit} {u w : V} {x : E → Bit}
    {e : E} (ne : u ≠ w) (inc : ∀ v, e ∈ star v ↔ v = u ∨ v = w)
    (hx : Fits star c u x) : Fits star c w (flipEdge e x) := by
  intro v
  unfold flipEdge
  rw [Finset.sum_add_distrib, hx v, Finset.sum_ite_eq']
  simp only [inc v]
  by_cases a : v = u
  · subst v
    simp [charge, ne, twice]
  by_cases b : v = w
  · simp [charge, a, b, Ne.symm ne]
  · simp [charge, a, b]

variable [Fintype E]

noncomputable def samples (star : V → Finset E) (c : V → Bit) (u : V)
    (P : (E → Bit) → Prop) : Finset (E → Bit) := by
  classical
  exact Finset.univ.filter (fun x => Fits star c u x ∧ P x)

theorem memSamples {star : V → Finset E} {c : V → Bit} {u : V}
    {P : (E → Bit) → Prop} {x : E → Bit} :
    x ∈ samples star c u P ↔ Fits star c u x ∧ P x := by
  classical
  simp [samples]

def Reads (F : Finset E) (P : (E → Bit) → Prop) : Prop :=
  ∀ x y, (∀ e ∈ F, x e = y e) → P x → P y

theorem moveOne {star : V → Finset E} {F : Finset E} {c : V → Bit} {u w : V}
    {P : (E → Bit) → Prop} (step : Step star F u w) (read : Reads F P) :
    (samples star c u P).card = (samples star c w P).card := by
  obtain ⟨ne, e, he, inc⟩ := step
  have keep (x : E → Bit) : P x → P (flipEdge e x) := by
    apply read
    intro j hj
    have hjne : j ≠ e := fun h => he (h ▸ hj)
    simp [flipEdge, hjne]
  apply Finset.card_bij' (fun x _ => flipEdge e x) (fun x _ => flipEdge e x)
  · intro x hx
    obtain ⟨hx, hp⟩ := memSamples.mp hx
    exact memSamples.mpr ⟨cross ne inc hx, keep x hp⟩
  · intro x hx
    obtain ⟨hx, hp⟩ := memSamples.mp hx
    have rev (v : V) : e ∈ star v ↔ v = w ∨ v = u := (inc v).trans or_comm
    exact memSamples.mpr ⟨cross (Ne.symm ne) rev hx, keep x hp⟩
  · intro x _
    exact cancelFlip e x
  · intro x _
    exact cancelFlip e x

theorem movePath {star : V → Finset E} {F : Finset E} {c : V → Bit} {u w : V}
    {P : (E → Bit) → Prop} (path : Relation.ReflTransGen (Step star F) u w)
    (read : Reads F P) :
    (samples star c u P).card = (samples star c w P).card := by
  induction path with
  | refl => rfl
  | tail _ last ih => exact ih.trans (moveOne last read)

/-- The observation sites can be cells or roots of labelled neighbourhoods. -/
def Local (dep : I → Finset E) (out : I → (E → Bit) → A) : Prop :=
  ∀ i x y, (∀ e ∈ dep i, x e = y e) → out i x = out i y

def cylinder (out : I → (E → Bit) → A) (S : Finset I) (a : I → A)
    (x : E → Bit) : Prop := ∀ i ∈ S, out i x = a i

omit [Fintype E] in
theorem observedCost (dep : I → Finset E) (S : Finset I)
    {B k : ℕ} (h : ∀ i, (dep i).card ≤ B) (hs : S.card ≤ k) :
    (S.biUnion dep).card ≤ k * B := by
  refine Finset.card_biUnion_le.trans ?_
  have bound := Finset.sum_le_card_nsmul S (fun i => (dep i).card) B (fun i _ => h i)
  rw [smul_eq_mul] at bound
  exact bound.trans (Nat.mul_le_mul_right B hs)

/-- Equal numerators and denominators for the uniform probability of
the same pattern on S, whether sampled using the defect for S or T. -/
theorem nestedCounts {star : V → Finset E} {c : V → Bit}
    {dep : I → Finset E} {out : I → (E → Bit) → A} {S T : Finset I}
    {pick : Finset E → V} {limit B k : ℕ}
    (connected : ∀ F G : Finset E, F ⊆ G → G.card ≤ limit →
      Relation.ReflTransGen (Step star F) (pick F) (pick G))
    (locality : Local dep out) (h : ∀ i, (dep i).card ≤ B)
    (hst : S ⊆ T) (ht : T.card ≤ k) (budget : k * B ≤ limit) (a : I → A) :
    let count := fun W P => (samples star c (pick (Finset.biUnion W dep)) P).card
    count S (cylinder out S a) = count T (cylinder out S a) ∧
    count S (fun _ => True) = count T (fun _ => True) := by
  have path := connected _ _ (Finset.biUnion_subset_biUnion_of_subset_left dep hst)
    ((observedCost dep T h ht).trans budget)
  refine ⟨movePath path ?_, movePath path ?_⟩
  · intro x y hxy hx i hi
    have eq := locality i x y (fun e he =>
      hxy e (Finset.mem_biUnion.mpr ⟨i, hi, he⟩))
    exact eq.symm.trans (hx i hi)
  · intro _ _ _ _
    trivial

omit [DecidableEq E] [Fintype E] in
theorem coveredStar {star : V → Finset E} {c : V → Bit} {F : Finset E}
    {u v : V} {x : E → Bit} (hx : Fits star c u x)
    (nontrivial : ∃ w, Step star F u w) (seen : star v ⊆ F) :
    ∑ e ∈ star v, x e = c v := by
  obtain ⟨w, _, e, he, inc⟩ := nontrivial
  have hv : v ≠ u := fun h => he (seen ((inc v).mpr (.inl h)))
  simpa [charge, hv] using hx v

#print axioms movePath
#print axioms observedCost
#print axioms nestedCounts
#print axioms coveredStar
end HistoryMarginals
