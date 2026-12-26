import Std.Tactic

/- Finite counting for the guessed first discoveries in product.md.
   The state may depend on all previous disclosures. Between guesses the
   simulated oracle uses baselines for unexposed addresses, so the next
   guess cannot depend on any of the still hidden values. -/
namespace BandAdvice
variable {A V S : Type} [DecidableEq A]

structure Plan (A V S : Type) where
  probe : S → Option (A × List V)
  reveal : S → A → V → S

def passes (p : Plan A V S) (w : A → V) : Nat → List A → S → Prop
  | 0, _, _ => True
  | u+1, rest, s =>
    match p.probe s with
    | none => False
    | some (a, choices) =>
        a ∈ rest ∧ w a ∈ choices ∧ passes p w u (rest.erase a) (p.reveal s a (w a))

private def put (a : A) (v : V) (w : A → V) (i : A) : V :=
  if i = a then v else w i

private def fill (values : List V) (base : A → V) : List A → List (A → V)
  | [] => [base]
  | a :: rest => values.flatMap fun v => (fill values base rest).map (put a v)

private def candidates (p : Plan A V S) (values : List V) (base : A → V) :
    Nat → List A → S → List (A → V)
  | 0, rest, _ => fill values base rest
  | u+1, rest, s =>
    match p.probe s with
    | none => []
    | some (a, choices) =>
      if a ∈ rest then
        choices.flatMap fun v =>
          (candidates p values base u (rest.erase a) (p.reveal s a v)).map (put a v)
      else []

private theorem flatBound {α β : Type} (l : List α) (f : α → List β) (m : Nat)
    (b : ∀ x, (f x).length ≤ m) : (l.flatMap f).length ≤ l.length * m := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add ih (b x)

private theorem fillBound (values : List V) (base : A → V) (rest : List A) :
    (fill values base rest).length ≤ values.length ^ rest.length := by
  induction rest with
  | nil => simp [fill]
  | cons a rest ih =>
    rw [fill, List.length_cons, Nat.pow_succ']
    exact flatBound _ _ _ (by intro x; simpa only [List.length_map] using ih)

private theorem candidateBound (p : Plan A V S) (values : List V) (base : A → V)
    (m : Nat) (cap : ∀ s a vs, p.probe s = some (a, vs) → vs.length ≤ m)
    (u : Nat) (rest : List A) (s : S) :
    (candidates p values base u rest s).length ≤ m^u * values.length^(rest.length-u) := by
  induction u generalizing rest s with
  | zero => simpa [candidates] using fillBound values base rest
  | succ u ih =>
    rw [candidates]
    cases hp : p.probe s with
    | none => simp
    | some z =>
      rcases z with ⟨a, vs⟩
      simp only
      split
      next ha =>
        rw [Nat.pow_succ', Nat.mul_assoc]
        refine Nat.le_trans (flatBound _ _ _ ?_) (Nat.mul_le_mul_right _ (cap _ _ _ hp))
        intro v
        rw [List.length_map]
        have h := ih (rest.erase a) (p.reveal s a v)
        rw [List.length_erase_of_mem ha, Nat.sub_sub, Nat.add_comm 1 u] at h
        exact h
      next => simp

private theorem fillAgree (values : List V) (base w : A → V) (ok : ∀ i, w i ∈ values)
    (rest : List A) : ∃ z ∈ fill values base rest, ∀ i ∈ rest, z i = w i := by
  induction rest with
  | nil => exact ⟨base, by simp [fill], by simp⟩
  | cons a rest ih =>
    obtain ⟨z, hz, agree⟩ := ih
    refine ⟨put a (w a) z, ?_, ?_⟩
    · rw [fill, List.mem_flatMap]
      exact ⟨w a, ok a, List.mem_map.mpr ⟨z, hz, rfl⟩⟩
    · intro i hi
      by_cases he : i = a
      · simp [put, he]
      · exact (if_neg he).trans (agree i ((List.mem_cons.mp hi).resolve_left he))

private theorem cover (p : Plan A V S) (values : List V) (base w : A → V)
    (ok : ∀ i, w i ∈ values) (u : Nat) (rest : List A) (s : S) (h : passes p w u rest s) :
    ∃ z ∈ candidates p values base u rest s, ∀ i ∈ rest, z i = w i := by
  induction u generalizing rest s with
  | zero => exact fillAgree values base w ok rest
  | succ u ih =>
    rw [passes] at h
    rw [candidates]
    cases hp : p.probe s with
    | none => simp [hp] at h
    | some z =>
      rcases z with ⟨a, vs⟩
      simp only [hp] at h
      obtain ⟨ha, hv, ht⟩ := h
      obtain ⟨w', hw', eq⟩ := ih _ _ ht
      refine ⟨put a (w a) w', ?_, ?_⟩
      · simp only [if_pos ha, List.mem_flatMap]
        exact ⟨w a, hv, List.mem_map.mpr ⟨w', hw', rfl⟩⟩
      · intro i hi
        by_cases he : i = a
        · simp [put, he]
        · exact (if_neg he).trans (eq i ((List.mem_erase_of_ne he).mpr hi))

private theorem lengthBound {α : Type} (xs ys : List α) (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx := sub List.mem_cons_self
    obtain ⟨notin, tail⟩ := List.nodup_cons.mp nd
    have sub' : xs ⊆ ys.erase x := by
      intro i hi
      have ne : i ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem x hi))
    have h := ih _ tail sub'
    rw [List.length_erase_of_mem hx] at h
    have pos := List.length_pos_of_mem hx
    rw [List.length_cons]
    omega

/-- With at most m compatible secrets per fresh query, u discoveries cost
    a factor (m / alphabet size)^u on the uniform product space.
    The list of addresses contains every unknown address once. -/
theorem freshHits (p : Plan A V S) (values : List V) (base : A → V)
    (m : Nat) (cap : ∀ s a vs, p.probe s = some (a, vs) → vs.length ≤ m)
    (u : Nat) (rest : List A) (all : ∀ i, i ∈ rest) (s : S)
    (worlds : List (A → V)) (nd : worlds.Nodup)
    (ok : ∀ w ∈ worlds, ∀ i, w i ∈ values)
    (hit : ∀ w ∈ worlds, passes p w u rest s) :
    worlds.length ≤ m^u * values.length^(rest.length-u) := by
  apply Nat.le_trans _ (candidateBound p values base m cap u rest s)
  apply lengthBound _ _ nd
  intro w hw
  obtain ⟨z, hz, eq⟩ := cover p values base w (ok w hw) u rest s (hit w hw)
  have e : z = w := funext fun i => eq i (all i)
  exact e ▸ hz

#print axioms freshHits
end BandAdvice
