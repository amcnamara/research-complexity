import Std

/-!
Local history on a retained tile includes every step based there, even a
stationary write. The initial value is the marker image. A local event may
carry its work letter, state and direction. Only the selected unit departures
count towards the charge. Remote steps project to none.
-/
namespace FirstHit

variable {State Event Step Site : Type}
variable (update : State → Event → State) (weight : State → Nat)
    (s : Nat) (tag : Event → Bool)

/-- Through the transition that first leaves at most s differences. -/
def inclusive : State → List Event → Nat
  | _, [] => 0
  | x, e :: es =>
      if s < weight x then (if tag e then 1 else 0) + inclusive (update x e) es
      else 0

/-- Strictly earlier. A transient dip is absorbing, even if later reversed. -/
def strict : State → List Event → Nat
  | _, [] => 0
  | x, e :: es =>
      if s < weight x ∧ s < weight (update x e) then
        (if tag e then 1 else 0) + strict (update x e) es
      else 0

theorem lose_one (x : State) (xs : List Event) :
    inclusive update weight s tag x xs ≤ strict update weight s tag x xs + 1 := by
  induction xs generalizing x with
  | nil => simp [inclusive, strict]
  | cons e es ih =>
    have h := ih (update x e)
    by_cases lo : s < weight (update x e)
    · simp only [inclusive, strict, lo, and_true]
      split <;> omega
    · have stop : inclusive update weight s tag (update x e) es = 0 := by
        cases es <;> simp [inclusive, lo]
      simp only [inclusive, strict, lo, and_false, ↓reduceIte, stop]
      by_cases h₀ : s < weight x <;> cases v : tag e <;> simp [v, h₀]

theorem extend (x : State) (xs ys : List Event) :
    strict update weight s tag x xs ≤ strict update weight s tag x (xs ++ ys) := by
  induction xs generalizing x with
  | nil => simp [strict]
  | cons e es ih =>
    simp only [List.cons_append, strict]
    split
    · exact Nat.add_le_add_left (ih (update x e)) _
    · exact Nat.le_refl _

private theorem split_at (x : State) (a b : List Event)
    (gap : (a.filter tag).length < strict update weight s tag x (a ++ b)) :
    s < weight (a.foldl update x) ∧
    strict update weight s tag x (a ++ b) ≤ (a.filter tag).length +
      strict update weight s tag (a.foldl update x) b := by
  induction a generalizing x with
  | nil =>
      simp only [List.nil_append, List.filter_nil, List.length_nil] at gap
      have high : s < weight x := by
        by_cases low : s < weight x
        · exact low
        · cases b <;> simp [strict, low] at gap
      simpa using high
  | cons e es ih =>
      simp only [List.cons_append, strict, List.filter_cons, List.foldl_cons] at gap ⊢
      by_cases high : s < weight x ∧ s < weight (update x e)
      · rw [if_pos high] at gap ⊢
        have h : (es.filter tag).length <
            strict update weight s tag (update x e) (es ++ b) := by
          cases v : tag e <;> simp [v] at gap <;> omega
        obtain ⟨keep, count⟩ := ih (update x e) h
        refine ⟨keep, ?_⟩
        cases v : tag e <;> simp [v] <;> omega
      · rw [if_neg high] at gap
        omega

/-- A reference local prefix suffices on another execution, regardless of
    intervening remote steps and with arbitrary subsequent continuation.
    This holds at every early configuration, including pauses. -/
theorem still_due (project : Step → Option Event) (x : State)
    (front rest : List Step) (seen later : List Event) (q : Nat)
    (same : (front ++ rest).filterMap project = seen ++ later)
    (credit : q + 1 ≤ inclusive update weight s tag x seen)
    (early : 2 * ((front.filterMap project).filter tag).length < q) :
    let now := (front.filterMap project).foldl update x
    s < weight now ∧ q < 2 * strict update weight s tag now (rest.filterMap project) := by
  have h := lose_one update weight s tag x seen
  have z := extend update weight s tag x seen later
  rw [List.filterMap_append] at same
  rw [← same] at z
  have gap : ((front.filterMap project).filter tag).length <
      strict update weight s tag x (front.filterMap project ++ rest.filterMap project) := by omega
  obtain ⟨high, left⟩ := split_at update weight s tag x _ _ gap
  exact ⟨high, by omega⟩

/-- Select by the sum of two actual early counts. No global ordering
    agreement is assumed between the two runs. -/
def retained (p m : Site → Nat) (q : Nat) (sites : List Site) :=
  sites.filter fun a => decide (2 * (p a + m a) < q)

private theorem account (p m : Site → Nat) (q : Nat) (sites : List Site) :
    sites.length * q ≤ (retained p m q sites).length * q +
      2 * ((sites.map p).sum + (sites.map m).sum) := by
  unfold retained
  induction sites with
  | nil => simp
  | cons a xs ih =>
    simp only [List.length_cons, List.filter_cons, List.map_cons, List.sum_cons,
      Nat.add_mul, Nat.one_mul]
    split
    · simp only [List.length_cons, Nat.add_mul, Nat.one_mul]
      omega
    · rename_i miss
      have large : q ≤ 2 * (p a + m a) := by simpa using miss
      omega

theorem two_clocks (p m : Site → Nat) (sites : List Site) (q k : Nat)
    (pos : 0 < q) (small : 8 * k ≤ sites.length * q)
    (left : (sites.map p).sum ≤ k) (right : (sites.map m).sum ≤ k) :
    sites.length ≤ 2 * (retained p m q sites).length ∧
      ∀ a ∈ retained p m q sites, 2 * p a < q ∧ 2 * m a < q := by
  constructor
  · apply Nat.le_of_mul_le_mul_right _ pos
    rw [Nat.mul_assoc]
    have := account p m q sites
    omega
  · intro a ha
    have h : 2 * (p a + m a) < q := of_decide_eq_true (List.mem_filter.mp ha).2
    omega

private theorem capacity (occupancy : List Nat) (W g : Nat)
    (fit : ∀ v ∈ occupancy, v ≤ W) :
    occupancy.sum ≤ occupancy.length * g +
      (occupancy.filter fun v => decide (g ≤ v)).length * W := by
  induction occupancy with
  | nil => simp
  | cons v vs ih =>
    have next := ih (fun a ha => fit a (List.mem_cons_of_mem v ha))
    have lim := fit v (by simp)
    simp only [List.sum_cons, List.filter_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    split
    · simp only [List.length_cons, Nat.add_mul, Nat.one_mul]
      omega
    · rename_i small
      have : v < g := by simpa using small
      omega

/-- Even deleting both extreme tiles leaves a lower bound after
    charging their entire capacity. Each retained site is counted once. -/
theorem populated (occupancy : List Nat) (W g r : Nat)
    (fit : ∀ v ∈ occupancy, v ≤ W) (enough : r ≤ 2 * occupancy.sum)
    (light : 4 * (occupancy.length * g) ≤ r) (edges : 16 * W ≤ r) :
    r ≤ 8 * (((occupancy.filter fun v => decide (g ≤ v)).length - 2) * W) := by
  have total := capacity occupancy W g fit
  rw [Nat.sub_mul]
  omega

#print axioms lose_one
#print axioms extend
#print axioms still_due
#print axioms two_clocks
#print axioms populated

end FirstHit
