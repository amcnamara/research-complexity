import Std

/- Bookkeeping for the local-oracle bound. Lists allow arbitrary multiplicity.
   A positive witness is a subset of forced ones. At a negative the extreme
   response has ones exactly outside the forced zeros. -/
namespace HallOracle
open Classical

variable {P N I : Type}

noncomputable def mass (a : P → Prop) : List P → Nat
  | [] => 0
  | p :: ps => (if a p then 1 else 0) + mass a ps

noncomputable def pairs (a : P → N → Prop) : List P → List N → Nat
  | [], _ => 0
  | p :: ps, ns => mass (a p) ns + pairs a ps ns

theorem product (a : P → Prop) (b : N → Prop) (ps : List P) (ns : List N) :
    mass a ps * mass b ns = pairs (fun p n => a p ∧ b n) ps ns := by
  induction ps with
  | nil => simp [mass, pairs]
  | cons p ps ih =>
    rw [mass, Nat.add_mul, ih, pairs]
    by_cases h : a p
    · simp [h]
    · have zero : mass (fun _ : N => False) ns = 0 := by
        clear ih
        induction ns with
        | nil => rfl
        | cons n ns ih => simp [mass, ih]
      simp [h, zero]

theorem cover (a b c : P → Prop) (h : ∀ p, a p → b p ∨ c p) (ps : List P) :
    mass a ps ≤ mass b ps + mass c ps := by
  induction ps with
  | nil => simp [mass]
  | cons p ps ih =>
    simp only [mass]
    by_cases ha : a p
    · rcases h p ha with hb | hc
      · simp only [if_pos ha, if_pos hb]; omega
      · simp only [if_pos ha, if_pos hc]; omega
    · simp only [if_neg ha]; omega

theorem pairCover (a b c : P → N → Prop)
    (h : ∀ p n, a p n → b p n ∨ c p n) (ps : List P) (ns : List N) :
    pairs a ps ns ≤ pairs b ps ns + pairs c ps ns := by
  induction ps with
  | nil => simp [pairs]
  | cons p ps ih =>
    have step := cover _ _ _ (h p) ns
    simp only [pairs]
    omega

/-- The union of rectangles is charged once, irrespective of overlaps.
    The second term counts rejection at frozen positive certificates. -/
theorem rectangle (ps : List P) (ns : List N)
    (a : P → Prop) (ones : P → I → Prop) (zeros : N → I → Prop)
    (cert : P → I → Prop) (run : N → (I → Prop) → Prop)
    (forced : ∀ p, a p → ∀ i, cert p i → ones p i)
    (mono : ∀ n u v, (∀ i, u i → v i) → run n u → run n v) :
    mass a ps * mass (fun n => ¬ run n (fun i => ¬ zeros n i)) ns ≤
      pairs (fun p n => ∃ i, ones p i ∧ zeros n i) ps ns +
      pairs (fun p n => a p ∧ ¬ run n (cert p)) ps ns := by
  rw [product]
  apply pairCover
  intro p n hp
  rcases hp with ⟨ha, rejected⟩
  by_cases conflict : ∃ i, ones p i ∧ zeros n i
  · exact Or.inl conflict
  right
  refine ⟨ha, fun yes => rejected (mono n (cert p) _ ?_ yes)⟩
  intro i hi hz
  exact conflict ⟨i, forced p ha i hi, hz⟩

/-- Common denominators. A good rejected board has a successful
    leaf with conditional probability at least a half. -/
theorem couple (rejected badTree reached actual tv closure : Nat)
    (success : rejected ≤ badTree + 2 * reached)
    (comparison : reached ≤ actual + tv)
    (sound : actual ≤ closure) :
    rejected ≤ badTree + 2 * (closure + tv) := by
  omega

#print axioms rectangle
#print axioms couple
end HallOracle
