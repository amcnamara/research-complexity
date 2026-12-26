import Std

/- Label the components of the forest by naturals. One pair of labels per
   copy, smaller first. Copies may give repeated pairs. -/
namespace ForestCut

abbrev Pair := Nat × Nat
abbrev Colour := Nat → Bool

def gain (c : Colour) (p : Pair) : Nat :=
  if c p.1 = c p.2 then 0 else 1

def hits (c : Colour) : List Pair → Nat
  | [] => 0
  | p :: ps => gain c p + hits c ps

/-- Twice the cut count on decided pairs plus one per undecided pair. -/
def score (n : Nat) (c : Colour) : List Pair → Nat
  | [] => 0
  | p :: ps => (if p.2 < n then 2 * gain c p else 1) + score n c ps

def paint (n : Nat) (b : Bool) (c : Colour) : Colour :=
  fun i => if i = n then b else c i

theorem average (n : Nat) (c : Colour) (ps : List Pair)
    (ordered : ∀ p ∈ ps, p.1 < p.2) :
    score (n+1) (paint n true c) ps + score (n+1) (paint n false c) ps =
      2 * score n c ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    obtain ⟨i, j⟩ := p
    have h : i < j := ordered (i, j) (by simp)
    specialize ih (fun p hp => ordered p (List.mem_cons_of_mem _ hp))
    by_cases a : j < n
    · have b : j < n+1 := by omega
      have hi : i ≠ n := by omega
      have hj : j ≠ n := by omega
      simp only [score, gain, paint, if_pos a, if_pos b, if_neg hi, if_neg hj] at *
      omega
    · by_cases b : j = n
      · subst j
        have hi : i ≠ n := by omega
        cases hc : c i <;> simp [score, gain, paint, hi, hc] at * <;> omega
      · have d : ¬ j < n+1 := by omega
        simp only [score, if_neg d, if_neg a]
        omega

theorem potential (n : Nat) (ps : List Pair) (ordered : ∀ p ∈ ps, p.1 < p.2) :
    ∃ c, ps.length ≤ score n c ps := by
  induction n with
  | zero =>
    refine ⟨fun _ => false, ?_⟩
    induction ps with
    | nil => exact Nat.le_refl _
    | cons p ps ih =>
      specialize ih (fun e he => ordered e (List.mem_cons_of_mem _ he))
      simp [score, Nat.add_comm] at *
      omega
  | succ n ih =>
    obtain ⟨c, hc⟩ := ih
    have h := average n c ps ordered
    by_cases h' : ps.length ≤ score (n+1) (paint n true c) ps
    · exact ⟨_, h'⟩
    · exact ⟨paint n false c, by omega⟩

/-- A single bipartition separates the two marked leaves of at least
    half the copies. Parallel pairs are counted with multiplicity. -/
theorem half (n : Nat) (ps : List Pair) (ordered : ∀ p ∈ ps, p.1 < p.2)
    (bounded : ∀ p ∈ ps, p.2 < n) :
    ∃ c, ps.length ≤ 2 * hits c ps := by
  obtain ⟨c, hc⟩ := potential n ps ordered
  have h : ∀ es : List Pair, (∀ p ∈ es, p.2 < n) → score n c es = 2 * hits c es := by
    intro es
    induction es with
    | nil => intro; rfl
    | cons p es ih =>
      intro hb
      have hp := hb p (by simp)
      specialize ih (fun e he => hb e (List.mem_cons_of_mem _ he))
      simp [score, hits, hp, ih, Nat.mul_add]
  exact ⟨c, (h ps bounded) ▸ hc⟩

#print axioms half
end ForestCut
