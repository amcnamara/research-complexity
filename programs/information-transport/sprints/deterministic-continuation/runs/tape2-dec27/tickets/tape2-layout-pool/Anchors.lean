import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Fintype.BigOperators

namespace PoolAnchors

open Finset

variable {X I : Type} [Fintype X] [Fintype I] {r : ℕ}

theorem common_on (bit : X → I → Bool) (inj : Function.Injective bit)
    (f : Fin r) (s : Finset I) [DecidableEq I] :
    #{a : Fin r → X | ∀ i ∈ s, ∀ j, bit (a j) i = bit (a f) i}
      ≤ 2 ^ s.card * (2 ^ (Fintype.card I - s.card)) ^ r := by
  classical
  let P := fun a : Fin r → X => ∀ i ∈ s, ∀ j, bit (a j) i = bit (a f) i
  let code : {a // P a} → (↥s → Bool) × (Fin r → ↥(sᶜ : Finset I) → Bool) :=
    fun a => (fun i => bit (a.val f) i.val, fun j i => bit (a.val j) i.val)
  have separate : Function.Injective code := by
    intro x y eq
    apply Subtype.ext
    funext j
    apply inj
    funext i
    by_cases hi : i ∈ s
    · rw [x.property i hi j, y.property i hi j]
      exact congrArg (fun pair => pair.1 ⟨i,hi⟩) eq
    · exact congrArg (fun pair => pair.2 j ⟨i,mem_compl.mpr hi⟩) eq
  have h := Fintype.card_le_of_injective code separate
  rw [Fintype.card_subtype] at h
  simpa only [P, Fintype.card_prod, Fintype.card_fun, Fintype.card_bool,
    Fintype.card_coe, Fintype.card_fin, card_compl] using h

theorem choose_samples (bit : X → I → Bool) (inj : Function.Injective bit)
    (f : Fin r) (e : ℕ)
    (room : (Fintype.card I).choose e * (2 ^ e * (2 ^ (Fintype.card I - e)) ^ r)
      < (Fintype.card X) ^ r) :
    ∃ a : Fin r → X, #{i : I | ∀ j, bit (a j) i = bit (a f) i} < e := by
  classical
  let bad : Finset I → Finset (Fin r → X) := fun s : Finset I =>
    {a : Fin r → X | ∀ i ∈ s, ∀ j, bit (a j) i = bit (a f) i}
  let sets := univ.powersetCard e (α := I)
  by_contra! h
  have cover : (univ : Finset (Fin r → X)) ⊆ sets.biUnion bad := by
    intro a _
    obtain ⟨s, hs, size⟩ := exists_subset_card_eq (h a)
    exact mem_biUnion.mpr ⟨s, mem_powersetCard.mpr ⟨subset_univ _, size⟩,
      mem_filter.mpr ⟨mem_univ _, fun i hi => (mem_filter.mp (hs hi)).2⟩⟩
  have impossible : (Fintype.card X) ^ r < (Fintype.card X) ^ r := by
    calc
      _ = (univ : Finset (Fin r → X)).card := by simp [Fintype.card_fun]
      _ ≤ (sets.biUnion bad).card := card_le_card cover
      _ ≤ ∑ s ∈ sets, (bad s).card := card_biUnion_le
      _ ≤ ∑ _s ∈ sets, 2 ^ e * (2 ^ (Fintype.card I - e)) ^ r := by
        apply sum_le_sum
        intro s hs
        simpa only [bad, (mem_powersetCard.mp hs).2] using common_on bit inj f s
      _ = (Fintype.card I).choose e * (2 ^ e * (2 ^ (Fintype.card I - e)) ^ r) := by
        simp [sets, card_powersetCard]
      _ < _ := room
  exact (Nat.lt_irrefl _) impossible

/-- Each sampled mask must give the same menu position for the two
    descriptions being compared. One extra mask h covers coordinates on
    which the first sample is constant but the chosen subfamily disagrees
    with that constant. Only the value actually used by the donor matters. -/
theorem code_at {A K Γ : Type} (f : A) (sample : A → Bool) (h d : Bool)
    (fix : (∀ a, sample a = sample f) → h = d)
    (left right : Bool → Γ) (read : A → K → Γ) (extra : K → Γ)
    (u v : A → K) (s t : K)
    (choices : ∀ a, u a = v a) (lastChoice : s = t)
    (p : ∀ a, left (sample a) = read a (u a))
    (q : ∀ a, right (sample a) = read a (v a))
    (p' : left h = extra s) (q' : right h = extra t) :
    left d = right d := by
  by_cases hd : ∃ a, sample a = d
  · obtain ⟨a, ha⟩ := hd
    rw [← ha, p a, q a, choices a]
  · push_neg at hd
    have eq : ∀ a, sample a = sample f := by
      intro a
      have x := hd a
      have y := hd f
      cases ha : sample a <;> cases hf : sample f <;> cases d <;> simp_all
    rw [← fix eq, p', q', lastChoice]

#print axioms code_at
#print axioms common_on
#print axioms choose_samples
end PoolAnchors
