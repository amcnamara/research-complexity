import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Finite-sum identities for the marker construction, over a coefficient ring.
   A set records the flags present in one monomial. Other variables remain formal. -/
namespace DegreeTransfer
open Finset

variable {R F I J P V : Type} [CommRing R] [DecidableEq F]

def bit (R : Type) [CommRing R] (T : Finset F) (m : F) : R :=
  if m ∈ T then 1 else 0

theorem minimum (T U : Finset F) (c : R) :
    (if (T ∪ U).card = T.card then c else 0) = c * ∏ m ∈ U, bit R T m := by
  have h : (T ∪ U).card = T.card ↔ ∀ m ∈ U, m ∈ T := by
    constructor
    · intro eq
      have same := eq_of_subset_of_card_le (subset_union_left (s₁ := T) (s₂ := U))
        (le_of_eq eq)
      intro m hm
      rw [same]
      exact mem_union_right T hm
    · intro sub
      rw [union_eq_left.mpr (show U ⊆ T from fun _ hU => sub _ hU)]
  simp only [bit, prod_boole, h]
  split <;> simp

/-- All pairs of expanded monomials, including zero coefficients and collisions. -/
theorem extract (rows : Finset I) (terms : Finset J) (T : I → Finset F)
    (U : J → Finset F) (a : I → R) (b : J → R)
    (d : ℕ) (h : ∀ i ∈ rows, (T i).card = d) :
    (∑ i ∈ rows, ∑ j ∈ terms,
      if (T i ∪ U j).card = d then a i * b j else 0) =
    ∑ i ∈ rows, a i * ∑ j ∈ terms, b j * ∏ m ∈ U j, bit R (T i) m := by
  refine sum_congr rfl fun i hi => ?_
  rw [mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [← h i hi, minimum, mul_assoc]

theorem hit (T L : Finset F) (x : R) :
    1 + (x - 1) * (1 - ∏ m ∈ L, (1 - bit R T m)) =
    if ∃ m ∈ L, m ∈ T then x else 1 := by
  split
  · next h =>
    obtain ⟨m, hm, hm'⟩ := h
    rw [prod_eq_zero hm (show 1 - bit R T m = 0 by simp [bit, hm'])]
    simp [add_comm]
  · next h =>
    rw [prod_eq_one (fun m hm => show 1 - bit R T m = 1 by
      simp [bit, show m ∉ T from fun h' => h ⟨m, hm, h'⟩])]
    simp

theorem support (T : Finset F) (vars : Finset I) (L : I → Finset F) (x : I → R) :
    (∏ i ∈ vars, (1 + (x i - 1) * (1 - ∏ m ∈ L i, (1 - bit R T m)))) =
    ∏ i ∈ vars.filter (fun i => ∃ m ∈ L i, m ∈ T), x i := by
  simp only [hit, prod_filter]

/- At a selected receiving option its one active summand counts matching
    pointers. Equal budgets force coefficient one, even in characteristic two. -/
open scoped Classical in
theorem pointers [Fintype P] [Fintype V] (dest : P → V) (ok : P → Prop)
    (budget : Fintype.card P = Fintype.card V) :
    (∏ v : V, ∑ p : P, if dest p = v ∧ ok p then (1 : R) else 0) =
      if Function.Bijective dest ∧ ∀ p, ok p then 1 else 0 := by
  classical
  by_cases h : ∀ v, ∃ p, dest p = v ∧ ok p
  · have bij := (Fintype.bijective_iff_surjective_and_card dest).mpr
      ⟨fun v => (h v).imp fun _ hp => hp.1, budget⟩
    have allOk : ∀ p, ok p := by
      intro p
      obtain ⟨q, hq, hq'⟩ := h (dest p)
      exact bij.1 hq ▸ hq'
    rw [if_pos ⟨bij, allOk⟩]
    refine prod_eq_one fun v _ => ?_
    obtain ⟨p, hp, hp'⟩ := h v
    rw [sum_eq_single p]
    · exact if_pos ⟨hp, hp'⟩
    · exact fun q _ he => if_neg fun hq => he (bij.1 (hq.1.trans hp.symm))
    · simp
  · have bad : ¬(Function.Bijective dest ∧ ∀ p, ok p) := by
      rintro ⟨bij, allOk⟩
      exact h fun v => (bij.2 v).imp fun p hp => ⟨hp, allOk p⟩
    rw [if_neg bad]
    obtain ⟨v, hv⟩ := not_forall.mp h
    exact prod_eq_zero (mem_univ v) (sum_eq_zero fun p _ => if_neg fun hp => hv ⟨p, hp⟩)

#print axioms extract
#print axioms support
#print axioms pointers
end DegreeTransfer
